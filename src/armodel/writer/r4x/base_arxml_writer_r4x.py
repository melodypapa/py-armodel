"""Abstract base for the AUTOSAR 4.x ARXML writers."""

import xml.etree.cElementTree as ET
from typing import Optional, Union, cast

from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import (
    BswBackgroundEvent,
    BswCalledEntity,
    BswExternalTriggerOccurredEvent,
    BswInternalBehavior,
    BswInternalTriggeringPoint,
    BswInternalTriggerOccurredEvent,
    BswModeReceiverPolicy,
    BswModeSenderPolicy,
    BswModeSwitchAckRequest,
    BswModeSwitchedAckEvent,
    BswModeSwitchEvent,
    BswSchedulerNamePrefix,
    BswServiceDependency,
    BswTimingEvent,
    BswTriggerDirectImplementation,
    RoleBasedBswModuleEntryAssignment,
)
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswImplementation import BswDebugInfo
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswOverview.InstanceRefs import ModeInBswModuleDescriptionInstanceRef
from armodel.models.M2.AUTOSARTemplates.CommonStructure import (
    ApplicationRuleBasedValueSpecification,
    ApplicationValueSpecification,
    ArrayValueSpecification,
    CompositeRuleBasedValueSpecification,
    ConstantReference,
    NumericalValueSpecification,
    RecordValueSpecification,
    ReferenceValueSpecification,
    TextValueSpecification,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import (
    ConstantSpecificationMapping,
    ConstantSpecificationMappingSet,
    NotAvailableValueSpecification,
    NumericalRuleBasedValueSpecification,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.FlatMap import AliasNameSet, FlatInstanceDescriptor, FlatMap
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Implementation import DependencyOnArtifact
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ImplementationDataTypes import ImplementationDataType, ImplementationDataTypeElement
from armodel.models.M2.AUTOSARTemplates.CommonStructure.MeasurementCalibrationSupport import (
    McSupportData,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ResourceConsumption.ExecutionTime import AnalyzedExecutionTime
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import (
    BswMgrNeeds,
    CryptoServiceNeeds,
    DiagEventDebounceCounterBased,
    DiagEventDebounceMonitorInternal,
    DiagEventDebounceTimeBased,
    DiagnosticCapabilityElement,
    DiagnosticCommunicationManagerNeeds,
    DiagnosticEventManagerNeeds,
    DiagnosticEventNeeds,
    DiagnosticIoControlNeeds,
    DiagnosticRoutineNeeds,
    DiagnosticValueNeeds,
    DltUserNeeds,
    RoleBasedDataAssignment,
    ServiceDependency,
    SyncTimeBaseMgrUserNeeds,
)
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
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.ExecutionOrderConstraint import (
    EOCExecutableEntityRef,
    ExecutionOrderConstraint,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.ExecutionTimeConstraint import ExecutionTimeConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.LatencyTimingConstraint import LatencyTimingConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription import TimingDescriptionEvent, TimingDescriptionEventChain
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventBsw import TDEventBswModeDeclaration, TDEventBswModule
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventBswInternalBehavior import TDEventBswInternalBehavior
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventCom import (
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
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventSLLET import TDEventSLLETPort
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventSwcInternalBehavior import (
    TDEventSwcInternalBehavior,
    TDEventSwcInternalBehaviorReference,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventVfb import (
    TDEventModeDeclaration,
    TDEventOperation,
    TDEventTrigger,
    TDEventVariableDataPrototype,
    TDEventVfb,
    TDEventVfbReference,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingExtensions import BswModuleTiming, EcuTiming, SwcTiming, SystemTiming, TimingExtension, VfbTiming
from armodel.models.M2.AUTOSARTemplates.CommonStructure.TriggerDeclaration import Trigger, TriggerMapping
from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import (
    EcucAddInfoParamValue,
    EcucInstanceReferenceValue,
    EcucModuleConfigurationValues,
    EcucNumericalParamValue,
    EcucTextualParamValue,
    EcucValueCollection,
)
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
    EcucAbstractReferenceDef,
    EcucAddInfoParamDef,
    EcucBooleanParamDef,
    EcucChoiceContainerDef,
    EcucChoiceReferenceDef,
    EcucConditionFormula,
    EcucConditionSpecification,
    EcucDefinitionCollection,
    EcucDerivationSpecification,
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
    EcucQuery,
    EcucReferenceDef,
    EcucStringParamDef,
    EcucSymbolicNameReferenceDef,
)
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwDescriptionEntity, HwElementConnector, HwPinConnector, HwPinGroup, HwPinGroupConnector, HwPinGroupContent
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate.HwElementCategory import HwAttributeDef, HwAttributeValue, HwCategory, HwType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.DocumentationOnM1 import Documentation, DocumentationContext
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.AnyInstanceRef import AnyInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import CalibrationParameterValue
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import (
    ARElement,
    CalibrationParameterValueSet,
    PostBuildVariantCriterionValueSet,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ElementCollection import Collection
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.EngineeringObject import AutosarEngineeringObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable, Referrable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.MultidimensionalTime import MultidimensionalTime
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Integer, RefType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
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
from armodel.models.M2.AUTOSARTemplates.StandardizationTemplate.BlueprintDedicated.PortInterfaceBlueprint import PortInterfaceBlueprintMapping
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import (
    ClientServerAnnotation,
    ModePortAnnotation,
    ParameterPortAnnotation,
    TriggerPortAnnotation,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Communication import (
    ClientComSpec,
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
    RPortComSpec,
    ServerComSpec,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import (
    AbstractProvidedPortPrototype,
    AbstractRequiredPortPrototype,
    ApplicationSwComponentType,
    AtomicSwComponentType,
    ComplexDeviceDriverSwComponentType,
    EcuAbstractionSwComponentType,
    ParameterSwComponentType,
    SensorActuatorSwComponentType,
    ServiceProxySwComponentType,
    ServiceSwComponentType,
    SwComponentType,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import (
    ModeGroupInAtomicSwcInstanceRef,
    PModeGroupInAtomicSwcInstanceRef,
    POperationInAtomicSwcInstanceRef,
    PTriggerInAtomicSwcTypeInstanceRef,
    RModeGroupInAtomicSWCInstanceRef,
    RModeInAtomicSwcInstanceRef,
    ROperationInAtomicSwcInstanceRef,
    RTriggerInAtomicSwcInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition import (
    AssemblySwConnector,
    CompositionSwComponentType,
    DelegationSwConnector,
    SwComponentPrototype,
    SwConnector,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition.InstanceRefs import ComponentInCompositionInstanceRef, PPortInCompositionInstanceRef, RPortInCompositionInstanceRef
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import (
    ApplicationRecordElement,
    ParameterDataPrototype,
    VariableDataPrototype,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.Datatypes import (
    ApplicationArrayDataType,
    ApplicationCompositeDataType,
    ApplicationDataType,
    ApplicationPrimitiveDataType,
    ApplicationRecordDataType,
    DataTypeMappingSet,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.EndToEndProtection import EndToEndProtectionVariablePrototype
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.MeasurementAndCalibration.InterpolationRoutineMappingSet import (
    InterpolationRoutine,
    InterpolationRoutineMapping,
    InterpolationRoutineMappingSet,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import (
    ArgumentDataPrototype,
    ClientServerInterfaceMapping,
    ClientServerOperation,
    ClientServerOperationMapping,
    DataInterface,
    DataPrototypeMapping,
    ModeInterfaceMapping,
    ModeSwitchInterface,
    ParameterInterface,
    PortInterfaceMappingSet,
    SubElementMapping,
    TextTableMapping,
    TextTableValuePair,
    TriggerInterface,
    TriggerInterfaceMapping,
    VariableAndParameterInterfaceMapping,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface.InstanceRefs import ApplicationCompositeElementInPortInterfaceInstanceRef
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior import (
    InternalTriggeringPoint,
    SwcInternalBehavior,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements import AutosarParameterRef, AutosarVariableRef, ParameterAccess, VariableAccess
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements.InstanceRefsUsage import ParameterInAtomicSWCTypeInstanceRef, VariableInAtomicSWCTypeInstanceRef
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ModeDeclarationGroup import IncludedModeDeclarationGroupSet, ModeAccessPoint
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import (
    BackgroundEvent,
    DataWriteCompletedEvent,
    ExternalTriggerOccurredEvent,
    InternalTriggerOccurredEvent,
    SwcModeSwitchEvent,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ServiceMapping import SwcServiceDependency
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.VariantHandling import VariationPointProxy
from armodel.models.M2.AUTOSARTemplates.SystemTemplate import System
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
    SenderRecCompositeTypeMapping,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanCommunication import CanFrame
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanTopology import (
    AbstractCanCommunicationController,
    AbstractCanCommunicationControllerAttributes,
    CanPhysicalChannel,
    TtcanCommunicationConnector,
    TtcanCommunicationController,
    TtcanPhysicalChannel,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetCommunication import SocketConnectionIpduIdentifier
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetFrame import EthernetFrameTriggering
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import (
    EthernetCluster,
    EthernetCommunicationConnector,
    EthernetCommunicationController,
    EthernetPhysicalChannel,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ObsoleteModel import SocketConnection
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ServiceInstances import (
    SoAdConfig,
    SocketAddress,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Flexray.FlexrayCommunication import FlexrayAbsolutelyScheduledTiming, FlexrayFrame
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
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinTopology import (
    LinCommunicationConnector,
    LinConfigurableFrame,
    LinOrderedConfigurableFrame,
    LinPhysicalChannel,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ttcan.TtcanCommunication import TtcanAbsolutelyScheduledTiming
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    ISignal,
    ISignalGroup,
    ISignalIPdu,
    ISignalIPduGroup,
    ISignalPort,
    PduTriggering,
    SignalIPduCounter,
    SignalIPduReplication,
    XcpPdu,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication.Timing import (
    ModeDrivenTransmissionModeCondition,
    TransmissionModeTiming,
    TriggerIPduSendCondition,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreTopology import (
    AbstractCanCluster,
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
    EcuPartition,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.TransportProtocols import (
    CanTpAddress,
    CanTpChannel,
    CanTpConfig,
    CanTpConnection,
    CanTpEcu,
    FlexrayArTpChannel,
    FlexrayArTpConfig,
    FlexrayArTpConnection,
    FlexrayArTpNode,
    FlexrayTpConfig,
    FlexrayTpConnection,
    FlexrayTpConnectionControl,
    FlexrayTpEcu,
    FlexrayTpPduPool,
    J1939TpConfig,
    J1939TpConnection,
    J1939TpNode,
    LinTpConfig,
    LinTpConnection,
    TpConfig,
)
from armodel.models.M2.MSR.AsamHdo.ComputationMethod import (
    CompuScale,
    CompuScaleConstantContents,
    CompuScaleRationalFormula,
)
from armodel.models.M2.MSR.AsamHdo.SpecialData import Sd
from armodel.models.M2.MSR.AsamHdo.Units import SingleLanguageUnitNames
from armodel.models.M2.MSR.CalibrationData.CalibrationValue import SwAxisCont, SwValueCont, SwValues, ValueGroup
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwPointerTargetProps, ValueList
from armodel.models.M2.MSR.DataDictionary.DatadictionaryProxies import SwVariableRefProxy
from armodel.models.M2.MSR.DataDictionary.SystemConstant import SwSystemconst
from armodel.models.M2.MSR.Documentation.BlockElements import Caption, Colspec, Row, Table, Tbody, Tgroup
from armodel.models.M2.MSR.Documentation.BlockElements.Figure import Area, Graphic, LGraphic, Map
from armodel.models.M2.MSR.Documentation.BlockElements.Formula import MlFormula
from armodel.models.M2.MSR.Documentation.BlockElements.GerneralParameters import GeneralParameter, PrmChar, Prms
from armodel.models.M2.MSR.Documentation.BlockElements.ListElements import DefItem, DefList, IndentSample, LabeledItem, LabeledList
from armodel.models.M2.MSR.Documentation.BlockElements.Note import Note
from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import DocumentViewSelectable, Paginateable
from armodel.models.M2.MSR.Documentation.BlockElements.RequirementsTracing import StructuredReq, Traceable, TraceableText
from armodel.models.M2.MSR.Documentation.Chapters import Chapter, ChapterContent, ChapterModel, ChapterOrMsrQuery, PredefinedChapter, Topic1, TopicContent, TopicContentOrMsrQuery, TopicOrMsrQuery
from armodel.models.M2.MSR.Documentation.MsrQuery import MsrQueryArg, MsrQueryChapter, MsrQueryP1, MsrQueryProps, MsrQueryResultChapter, MsrQueryResultTopic1, MsrQueryTopic1
from armodel.models.M2.MSR.Documentation.TextModel.InlineTextElements import Br, EmphasisText, IndexEntry, Std, Tt, Xdoc, Xref, XrefTarget
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import (
    LanguageSpecific,
    MixedContentForLongName,
    MixedContentForOverviewParagraph,
    MixedContentForUnitNames,
    MixedContentForVerbatim,
    WhitespaceControlled,
)
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultiLanguageOverviewParagraph, MultiLanguagePlainText, MultiLanguageVerbatim
from armodel.models.M2.MSR.Documentation.TextModel.SingleLanguageData import SingleLanguageLongName
from armodel.writer.base.arxml_writer import VALUE_ACCESS_CLASS_TO_TAG, ARXMLWriter


class BaseARXMLWriterR4x(ARXMLWriter):
    def __init__(self, options=None) -> None:
        if type(self) is BaseARXMLWriterR4x:
            raise TypeError("BaseARXMLWriterR4x is an abstract class.")
        super().__init__(options)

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

    def writeReferrable(self, element: ET.Element, referrable: Referrable):
        self.writeARObject(element, referrable)
        self.setShortName(element, referrable.getShortName())
        if isinstance(referrable, Referrable):
            self.setShortNameFragments(element, referrable.getShortNameFragments())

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

    def setMultiLanguageOverviewParagraph(self, element: ET.Element, key: str, paragraph: Optional[MultiLanguageOverviewParagraph]):
        if paragraph is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, paragraph)
            for l2 in paragraph.getL2s():
                self.setLOverviewParagraph(child_element, l2)

    def setCaption(self, element: ET.Element, key: str, caption: Optional[Caption]):
        if caption is not None:
            child_element = ET.SubElement(element, key)
            self.writeMultilanguageReferrable(child_element, caption)
            self.setMultiLanguageOverviewParagraph(child_element, "DESC", caption.getDesc())

    def setMultiLanguagePlainText(self, element: ET.Element, key: str, paragraph: Optional[MultiLanguagePlainText]):
        if paragraph is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, paragraph)
            for l10 in paragraph.getL10s():
                self.setLPlainText(child_element, l10)

    def writeARElement(self, parent: ET.Element, ar_element: ARElement):
        self.writeIdentifiable(parent, ar_element)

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
        self.setModeSwitchedAckRequest(child_element, "MODE-SWITCHED-ACK", com_spec.getModeSwitchedAck())
        self.setChildElementOptionalPositiveInteger(child_element, "QUEUE-LENGTH", cast(Integer, com_spec.getQueueLength()))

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
        self.logger.debug("writeParameterSwComponentType %s" % sw_component.getShortName())
        child_element = ET.SubElement(element, "PARAMETER-SW-COMPONENT-TYPE")
        self.writeSwComponentType(child_element, sw_component)
        self.writeParameterSwComponentTypeConstantMappingRefs(child_element, sw_component)
        self.writeParameterSwComponentTypeDataTypeMappingRefs(child_element, sw_component)
        self.writeParameterSwComponentTypeInstantiationDataDefProps(child_element, sw_component)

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

    def setSwPointerTargetProps(self, element: ET.Element, key: str, props: Optional[SwPointerTargetProps]):
        if props is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, props)
            self.setChildElementOptionalLiteral(child_element, "TARGET-CATEGORY", props.getTargetCategory())
            self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", props.getSwDataDefProps())
            self.setChildElementOptionalRefType(child_element, "FUNCTION-POINTER-SIGNATURE-REF", props.getFunctionPointerSignatureRef())

    def setSwVariableRefProxy(self, element: ET.Element, key: str, proxy: Optional[SwVariableRefProxy]):
        if proxy is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, proxy)
            self.writeSwVariableRefProxyContent(child_element, proxy)

    def setApplicationDataType(self, element: ET.Element, data_type: ApplicationDataType):
        self.writeAutosarDataType(element, data_type)

    def setApplicationCompositeDataType(self, element: ET.Element, data_type: ApplicationCompositeDataType):
        self.setApplicationDataType(element, data_type)

    def writeApplicationPrimitiveDataType(self, element: ET.Element, data_type: ApplicationPrimitiveDataType):
        self.logger.debug("writeApplicationPrimitiveDataType %s" % data_type.getShortName())
        data_type_tag = ET.SubElement(element, "APPLICATION-PRIMITIVE-DATA-TYPE")
        self.setApplicationDataType(data_type_tag, data_type)

    def writeApplicationRecordElement(self, element: ET.Element, prototype: ApplicationRecordElement):
        child_element = ET.SubElement(element, "APPLICATION-RECORD-ELEMENT")
        self.writeApplicationCompositeElementDataPrototype(child_element, prototype)
        self.setChildElementOptionalBooleanValue(child_element, "IS-OPTIONAL", prototype.getIsOptional())

    def writeApplicationRecordDataType(self, element: ET.Element, data_type: ApplicationRecordDataType):
        data_type_tag = ET.SubElement(element, "APPLICATION-RECORD-DATA-TYPE")
        self.setApplicationDataType(data_type_tag, data_type)
        self.writeApplicationRecordDataTypeElements(data_type_tag, data_type)

    def writeCompuScaleContents(self, element: ET.Element, compu_scale: CompuScale):
        if compu_scale.compuScaleContents is None:
            return
        if isinstance(compu_scale.compuScaleContents, CompuScaleConstantContents):
            self.writeCompuScaleConstantContents(element, compu_scale.compuScaleContents)
        elif isinstance(compu_scale.compuScaleContents, CompuScaleRationalFormula):
            self.writeCompuScaleRationalFormula(element, compu_scale.compuScaleContents)
        else:
            self.notImplemented("Unsupported CompuScaleContents %s" % type(compu_scale.compuScaleContents))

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

    def writeInternalTriggerOccurredEvent(self, element: ET.Element, event: InternalTriggerOccurredEvent):
        if event is not None:
            child_element = ET.SubElement(element, "INTERNAL-TRIGGER-OCCURRED-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setChildElementOptionalRefType(child_element, "EVENT-SOURCE-REF", event.getEventSourceRef())

    def writeBackgroundEvent(self, element: ET.Element, event: BackgroundEvent):
        if event is not None:
            child_element = ET.SubElement(element, "BACKGROUND-EVENT")
            self.writeRTEEvent(child_element, event)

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

    def setROperationInAtomicSwcInstanceRef(self, element: ET.Element, key: str, iref: Optional[ROperationInAtomicSwcInstanceRef]):
        if iref is not None:
            child_element = ET.SubElement(element, key)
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

    def writeParameterDataPrototype(self, element: ET.Element, prototype: ParameterDataPrototype):
        child_element = ET.SubElement(element, "PARAMETER-DATA-PROTOTYPE")
        self.writeAutosarDataPrototype(child_element, prototype)
        self.setChildValueSpecification(child_element, "INIT-VALUE", prototype.getInitValue())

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

    def writeTDEventFrClusterCycleStart(self, element: ET.Element, event: "TDEventFrClusterCycleStart"):
        self.writeTDEventCycleStart(element, event)
        self.setChildElementOptionalRefType(element, "FR-CLUSTER-REF", event.getFrClusterRef())

    def writeTDEventTTCanCycleStart(self, element: ET.Element, event: "TDEventTTCanCycleStart"):
        self.writeTDEventCycleStart(element, event)
        self.setChildElementOptionalRefType(element, "TT-CAN-CLUSTER-REF", event.getTtCanClusterRef())

    def writeTDEventVfb(self, element: ET.Element, event: TDEventVfb):
        self.writeTimingDescriptionEvent(element, event)
        self.writeEOCComponentIRef(element, event.getComponentIRef())

    def writeTDEventBswInternalBehavior(self, element: ET.Element, event: TDEventBswInternalBehavior):
        self.writeTimingDescriptionEvent(element, event)
        self.setChildElementOptionalRefType(element, "BSW-MODULE-ENTITY-REF", event.getBswModuleEntityRef())
        enum = event.getTdEventBswInternalBehaviorType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-BSW-INTERNAL-BEHAVIOR-TYPE", enum)

    def writeTDEventBswModule(self, element: ET.Element, event: TDEventBswModule):
        self.writeTDEventBsw(element, event)
        self.setChildElementOptionalRefType(element, "BSW-MODULE-ENTRY-REF", event.getBswModuleEntryRef())
        enum = event.getTdEventBswModuleType()
        if enum is not None:
            self.setChildElementOptionalLiteral(element, "TD-EVENT-BSW-MODULE-TYPE", enum)

    def writeTDEventComplex(self, element: ET.Element, event: TDEventComplex):
        self.writeTimingDescriptionEvent(element, event)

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

    def writeAutosarVariableInstance(self, element: ET.Element, instance: AutosarVariableInstance):
        self.writeIdentifiable(element, instance)
        iref = instance.getVariableInstanceIRef()
        if iref is not None:
            iref_tag = ET.SubElement(element, "VARIABLE-INSTANCE-IREF")
            self.writeVariableInComponentInstanceRef(iref_tag, iref)

    def writeTimingConstraint(self, element: ET.Element, constraint: TimingConstraint):
        self.writeIdentifiable(element, constraint)
        self.writeTraceableLevel(element, constraint)
        self.setChildElementOptionalRefType(element, "TIMING-CONDITION-REF", constraint.getTimingConditionRef())

    def writeLatencyTimingConstraint(self, element: ET.Element, constraint: LatencyTimingConstraint):
        self.logger.debug("writeLatencyTimingConstraint %s" % constraint.getShortName())
        self.writeTimingConstraint(element, constraint)
        self.setChildElementOptionalLiteral(element, "LATENCY-CONSTRAINT-TYPE", constraint.getLatencyConstraintType())
        self.setChildElementOptionalRefType(element, "SCOPE-REF", constraint.getScopeRef())
        self.setMultidimensionalTime(element, "MINIMUM", constraint.getMinimum())
        self.setMultidimensionalTime(element, "MAXIMUM", constraint.getMaximum())
        self.setMultidimensionalTime(element, "NOMINAL", constraint.getNominal())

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

    def writeEOCExecutableEntityRef(self, element: ET.Element, entity_ref: EOCExecutableEntityRef):
        child_element = ET.SubElement(element, "EOC-EXECUTABLE-ENTITY-REF")
        self.writeEOCExecutableEntityRefAbstract(child_element, entity_ref)
        self.setChildElementOptionalRefType(child_element, "BSW-MODULE-INSTANCE-REF", entity_ref.getBswModuleInstanceRef())
        self.writeEOCComponentIRef(child_element, entity_ref.getComponentIRef())
        self.setChildElementOptionalRefType(child_element, "EXECUTABLE-REF", entity_ref.getExecutableRef())
        self.setEOCExecutableEntityRefSuccessorRefs(child_element, entity_ref.getSuccessorRefs())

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

    def writeCryptoServiceNeeds(self, element: ET.Element, needs: CryptoServiceNeeds):
        # self.logger.debug("Write CryptoServiceNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "CRYPTO-SERVICE-NEEDS")
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalString(child_element, "ALGORITHM-FAMILY", needs.getAlgorithmFamily())
        self.setChildElementOptionalString(child_element, "ALGORITHM-MODE", needs.getAlgorithmMode())
        self.setChildElementOptionalString(child_element, "CRYPTO-KEY-DESCRIPTION", needs.getCryptoKeyDescription())
        self.setChildElementOptionalPositiveInteger(child_element, "MAXIMUM-KEY-LENGTH", cast(Integer, needs.getMaximumKeyLength()))

    def writeDltUserNeeds(self, element: ET.Element, needs: DltUserNeeds):
        # self.logger.debug("Write DtcStatusChangeNotificationNeeds %s" % needs.getShortName())
        child_element = ET.SubElement(element, "DLT-USER-NEEDS")
        self.writeServiceNeeds(child_element, needs)

    def writeSyncTimeBaseMgrUserNeeds(self, element: ET.Element, needs: SyncTimeBaseMgrUserNeeds):
        child_element = ET.SubElement(element, "SYNC-TIME-BASE-MGR-USER-NEEDS")
        self.logger.debug("write SyncTimeBaseMgrUserNeeds %s" % needs.getShortName())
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

    def writeAtomicSwComponentType(self, element: ET.Element, sw_component: AtomicSwComponentType):
        self.writeSwComponentType(element, sw_component)
        self.writeAtomicSwComponentTypeInternalBehaviors(element, sw_component.getInternalBehavior())
        self.writeSymbolProps(element, sw_component.getSymbolProps())

    def writeComplexDeviceDriverSwComponentType(self, element: ET.Element, sw_component: ComplexDeviceDriverSwComponentType):
        self.logger.debug("writeComplexDeviceDriverSwComponentType %s" % sw_component.getShortName())
        child_element = ET.SubElement(element, "COMPLEX-DEVICE-DRIVER-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)
        self.writeHardwareElementRefs(child_element, sw_component.getHardwareElementRefs())

    def setMultidimensionalTime(self, element: ET.Element, key: str, value: Optional[MultidimensionalTime]):
        if value is not None:
            child_element = ET.SubElement(element, key)
            self.setChildElementOptionalCseCodeType(child_element, "CSE-CODE", value.getCseCode())
            self.setChildElementOptionalIntegerValue(child_element, "CSE-CODE-FACTOR", value.getCseCodeFactor())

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

    def writeVariableDataPrototype(self, element: ET.Element, prototype: VariableDataPrototype):
        self.logger.debug("writeVariableDataPrototype %s" % prototype.getShortName())
        child_element = ET.SubElement(element, "VARIABLE-DATA-PROTOTYPE")
        self.writeAutosarDataPrototype(child_element, prototype)
        self.setChildValueSpecification(child_element, "INIT-VALUE", prototype.getInitValue())

    def writeBswCalledEntity(self, element: ET.Element, entity: BswCalledEntity):
        self.logger.debug("Write BswCalledEntity <%s>" % entity.getShortName())
        child_element = ET.SubElement(element, "BSW-CALLED-ENTITY")
        self.writeBswModuleEntity(child_element, entity)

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

    def writeBswInternalTriggeringPoint(self, element: ET.Element, point: BswInternalTriggeringPoint):
        child_element = ET.SubElement(element, "BSW-INTERNAL-TRIGGERING-POINT")
        self.writeIdentifiable(child_element, point, write_variation_point=False)
        policy = point.getSwImplPolicy()
        if policy is not None:
            policy_element = ET.SubElement(child_element, "SW-IMPL-POLICY")
            policy_element.text = policy.getValue()
        if isinstance(point, VariationPointCapable):
            self.writeVariationPoint(child_element, point.getVariationPoint())

    def setBswModeReceiverPolicy(self, element: ET.Element, policy: BswModeReceiverPolicy):
        child_element = ET.SubElement(element, "BSW-MODE-RECEIVER-POLICY")
        self.writeARObject(child_element, policy)
        self.setChildElementOptionalBooleanValue(child_element, "ENHANCED-MODE-API", policy.getEnhancedModeApi())
        self.setChildElementOptionalRefType(child_element, "REQUIRED-MODE-GROUP-REF", policy.getRequiredModeGroupRef())
        self.setChildElementOptionalBooleanValue(child_element, "SUPPORTS-ASYNCHRONOUS-MODE-SWITCH", policy.getSupportsAsynchronousModeSwitch())
        self.writeVariationPointCapable(child_element, policy)

    def setBswTriggerDirectImplementation(self, element: ET.Element, implementation: BswTriggerDirectImplementation):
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
        self.writeImplementationProps(element, prefix)
        self.writeVariationPointCapable(element, prefix)

    def writeTrigger(self, element: ET.Element, trigger: Trigger):
        child_element = ET.SubElement(element, "TRIGGER")
        self.writeIdentifiable(child_element, trigger)
        policy = trigger.getSwImplPolicy()
        if policy is not None:
            policy_element = ET.SubElement(child_element, "SW-IMPL-POLICY")
            policy_element.text = policy.getValue()
        self.setMultidimensionalTime(child_element, "TRIGGER-PERIOD", trigger.getTriggerPeriod())

    def setSwcBswRunnableMapping(self, element: ET.Element, mapping: SwcBswRunnableMapping):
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
        self.writePTriggerInAtomicSwcTypeInstanceRef(child_element, "SWC-TRIGGER-IREF", trigger.getSwcTriggerIRef())
        self.writeVariationPoint(child_element, trigger.getVariationPoint())

    def writeSwcBswMapping(self, element: ET.Element, mapping: SwcBswMapping):
        self.logger.debug("writeBswModuleDescription %s" % mapping.getShortName())
        child_element = ET.SubElement(element, "SWC-BSW-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "BSW-BEHAVIOR-REF", mapping.getBswBehaviorRef())
        self.writeSwcBswRunnableMappings(child_element, mapping)
        self.setChildElementOptionalRefType(child_element, "SWC-BEHAVIOR-REF", mapping.getSwcBehaviorRef())
        self.writeSwcBswSynchronizedModeGroups(child_element, mapping)
        self.writeSwcBswSynchronizedTriggers(child_element, mapping)

    def writeAutosarEngineeringObject(self, element: ET.Element, obj: AutosarEngineeringObject):
        # self.logger.debug("write ArtifactDescriptor %s", obj.getShortLabel())
        child_element = ET.SubElement(element, "AUTOSAR-ENGINEERING-OBJECT")
        self.writeEngineeringObject(child_element, obj)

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

    def writeClientServerOperation(self, element: ET.Element, operation: ClientServerOperation):
        self.logger.debug("writeClientServerOperation %s" % operation.getShortName())
        child_element = ET.SubElement(element, "CLIENT-SERVER-OPERATION")
        self.writeIdentifiable(child_element, operation)
        self.writeClientServerOperationArguments(child_element, operation)
        self.setChildElementOptionalBooleanValue(child_element, "DIAG-ARG-INTEGRITY", operation.getDiagArgIntegrity())
        self.writeClientServerOperationPossibleErrorRefs(child_element, operation)

    def writeDataInterface(self, element: ET.Element, interface: DataInterface):
        self.writePortInterface(element, interface)

    def writeParameterInterface(self, element: ET.Element, interface: ParameterInterface):
        self.logger.debug("Write ParameterInterface %s" % interface.getShortName())
        child_element = ET.SubElement(element, "PARAMETER-INTERFACE")
        self.writeDataInterface(child_element, interface)
        self.writeSwcInternalBehaviorParameterDataPrototypes(child_element, "PARAMETERS", interface.getParameters())

    def writeApplicationSwComponentType(self, element: ET.Element, sw_component: ApplicationSwComponentType):
        self.logger.debug("writeApplicationSwComponentType %s" % sw_component.getShortName())
        child_element = ET.SubElement(element, "APPLICATION-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)

    def writeEcuAbstractionSwComponentType(self, element: ET.Element, sw_component: EcuAbstractionSwComponentType):
        self.logger.debug("writeEcuAbstractionSwComponentType %s" % sw_component.getShortName())
        child_element = ET.SubElement(element, "ECU-ABSTRACTION-SW-COMPONENT-TYPE")
        self.writeAtomicSwComponentType(child_element, sw_component)
        self.writeHardwareElementRefs(child_element, sw_component.getHardwareElementRefs())

    def writeApplicationArrayDataType(self, element: ET.Element, data_type: ApplicationArrayDataType):
        self.logger.debug("writeApplicationArrayDataType %s" % data_type.getShortName())
        child_element = ET.SubElement(element, "APPLICATION-ARRAY-DATA-TYPE")
        self.setApplicationCompositeDataType(child_element, data_type)
        self.setChildElementOptionalLiteral(child_element, "DYNAMIC-ARRAY-SIZE-PROFILE", data_type.getDynamicArraySizeProfile())
        self.setApplicationArrayElement(child_element, data_type.getApplicationArrayElement())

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

    def writeDataTypeMappingSet(self, element: ET.Element, mapping_set: DataTypeMappingSet):
        self.logger.debug("writeDataTypeMappingSet %s" % mapping_set.getShortName())
        child_element = ET.SubElement(element, "DATA-TYPE-MAPPING-SET")
        self.writeIdentifiable(child_element, mapping_set)
        self.writeDataTypeMaps(child_element, mapping_set)
        self.writeModeRequestTypeMaps(child_element, mapping_set)

    def writeModeSwitchInterface(self, element: ET.Element, mode_interface: ModeSwitchInterface):
        self.logger.debug("writeModeSwitchInterface %s" % mode_interface.getShortName())
        child_element = ET.SubElement(element, "MODE-SWITCH-INTERFACE")
        self.writePortInterface(child_element, mode_interface)
        self.writeModeSwitchInterfaceModeGroup(child_element, mode_interface)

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

    def writeNmConfig(self, element: ET.Element, config: NmConfig):
        self.logger.debug("Write NmConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "NM-CONFIG")
        self.writeIdentifiable(child_element, config)
        self.writeNmConfigNmClusters(child_element, config)
        self.writeNmConfigNmClusterCouplings(child_element, config)
        self.writeNmConfigNmIfEcus(child_element, config)

    def writeXcpPdu(self, element: ET.Element, pdu: XcpPdu):
        self.logger.debug("Write XcpPdu <%s>" % pdu.getShortName())
        child_element = ET.SubElement(element, "XCP-PDU")
        self.writeIPdu(child_element, pdu)

    def writeTpConfig(self, element: ET.Element, config: TpConfig):
        self.writeIdentifiable(element, config)
        self.setChildElementOptionalRefType(element, "COMMUNICATION-CLUSTER-REF", config.getCommunicationClusterRef())

    def writeCanTpAddress(self, element: ET.Element, address: CanTpAddress):
        if address is not None:
            child_element = ET.SubElement(element, "CAN-TP-ADDRESS")
            self.writeIdentifiable(child_element, address)
            self.setChildElementOptionalIntegerValue(child_element, "TP-ADDRESS", address.getTpAddress())
            self.setChildElementOptionalIntegerValue(child_element, "TP-ADDRESS-EXTENSION-VALUE", address.getTpAddressExtensionValue())

    def writeCanTpChannel(self, element: ET.Element, channel: CanTpChannel):
        if channel is not None:
            child_element = ET.SubElement(element, "CAN-TP-CHANNEL")
            self.writeIdentifiable(child_element, channel)
            self.setChildElementOptionalPositiveInteger(child_element, "CHANNEL-ID", cast(Integer, channel.getChannelId()))
            channel_mode = channel.getChannelMode()
            if channel_mode is not None:
                channel_mode_element = ET.SubElement(child_element, "CHANNEL-MODE")
                channel_mode_element.text = channel_mode.getValue()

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
        self.logger.debug("Write CanTpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "CAN-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeCanTpConfigTpAddresses(child_element, config)
        self.writeCanTpConfigTpChannels(child_element, config)
        self.writeCanTpConfigTpConnections(child_element, config)
        self.writeCanTpConfigTpEcus(child_element, config)
        self.writeCanTpConfigTpNodes(child_element, config)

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
        self.logger.debug("Write J1939TpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "J-1939-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeJ1939TpConfigTpAddresses(child_element, config)
        self.writeJ1939TpConfigTpConnections(child_element, config)
        self.writeJ1939TpConfigTpNodes(child_element, config)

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
        self.logger.debug("Write FlexrayTpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "FLEXRAY-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeFlexrayTpConfigPduPools(child_element, config)
        self.writeFlexrayTpConfigTpAddresses(child_element, config)
        self.writeFlexrayTpConfigTpConnections(child_element, config)
        self.writeFlexrayTpConfigTpConnectionControls(child_element, config)
        self.writeFlexrayTpConfigTpEcus(child_element, config)
        self.writeFlexrayTpConfigTpNodes(child_element, config)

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

    def writeFlexrayArTpConfig(self, element: ET.Element, config: FlexrayArTpConfig):
        self.logger.debug("Write FlexrayArTpConfig <%s>" % config.getShortName())
        child_element = ET.SubElement(element, "FLEXRAY-AR-TP-CONFIG")
        self.writeTpConfig(child_element, config)
        self.writeFlexrayArTpConfigTpAddresses(child_element, config)
        self.writeFlexrayArTpConfigTpChannels(child_element, config)
        self.writeFlexrayArTpConfigTpNodes(child_element, config)

    def writeEthernetFrameTriggering(self, element: ET.Element, triggering: EthernetFrameTriggering):
        self.logger.debug("Write EthernetFrameTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "ETHERNET-FRAME-TRIGGERING")
        self.writeFrameTriggering(child_element, triggering)

    def writeFlexrayAbsolutelyScheduledTiming(self, element: ET.Element, timing: FlexrayAbsolutelyScheduledTiming):
        if timing is not None:
            child_element = ET.SubElement(element, "FLEXRAY-ABSOLUTELY-SCHEDULED-TIMING")
            self.writeARObject(child_element, timing)
            self.writeFlexrayAbsolutelyScheduledTimingCommunicationCycle(child_element, timing)
            self.setChildElementOptionalPositiveInteger(child_element, "SLOT-ID", cast(Integer, timing.getSlotID()))

    def writeTtcanAbsolutelyScheduledTiming(self, element: ET.Element, timing: TtcanAbsolutelyScheduledTiming):
        if timing is not None:
            child_element = ET.SubElement(element, "TTCAN-ABSOLUTELY-SCHEDULED-TIMING")
            self.writeARObject(child_element, timing)
            self.writeTtcanAbsolutelyScheduledTimingCommunicationCycle(child_element, timing)
            self.setChildElementOptionalIntegerValue(child_element, "TIME-MARK", timing.getTimeMark())
            self.setChildElementOptionalLiteral(child_element, "TRIGGER", timing.getTrigger())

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

    def writeCanPhysicalChannel(self, element: ET.Element, channel: CanPhysicalChannel):
        self.logger.debug("Set CanPhysicalChannel %s" % channel.getShortName())
        child_element = ET.SubElement(element, "CAN-PHYSICAL-CHANNEL")
        self.writePhysicalChannel(child_element, channel)

    def writeTtcanPhysicalChannel(self, element: ET.Element, channel: TtcanPhysicalChannel):
        self.logger.debug("Set TtcanPhysicalChannel %s" % channel.getShortName())
        child_element = ET.SubElement(element, "TTCAN-PHYSICAL-CHANNEL")
        self.writePhysicalChannel(child_element, channel)

    def setApplicationEntry(self, element: ET.Element, key: str, entry: ApplicationEntry):
        if entry is not None:
            child_element = ET.SubElement(element, key)
            self.writeScheduleTableEntry(child_element, entry)
            self.setChildElementOptionalRefType(child_element, "FRAME-TRIGGERING-REF", entry.getFrameTriggeringRef())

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

    def writeAbstractCanCluster(self, element: ET.Element, cluster: AbstractCanCluster):
        self.writeCommunicationCluster(element, cluster)
        self.setCanClusterBusOffRecovery(element, "BUS-OFF-RECOVERY", cluster.getBusOffRecovery())
        self.setChildElementOptionalNumericalValue(element, "CAN-FD-BAUDRATE", cluster.getCanFdBaudrate())
        self.setChildElementOptionalNumericalValue(element, "CAN-XL-BAUDRATE", cluster.getCanXlBaudrate())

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

    def writeKeyword(self, element: ET.Element, keyword: Keyword):
        if keyword is not None:
            # self.logger.debug("Write Keyword <%s>" % keyword.getShortName())
            child_element = ET.SubElement(element, "KEYWORD")
            self.writeIdentifiable(child_element, keyword)
            self.setChildElementOptionalLiteral(child_element, "ABBR-NAME", keyword.getAbbrName())
            self.writeKeywordClassifications(child_element, keyword)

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

    def writePortPrototypeBlueprintInitValue(self, element: ET.Element, init_value: PortPrototypeBlueprintInitValue):
        if init_value is not None:
            child_element = ET.SubElement(element, "PORT-PROTOTYPE-BLUEPRINT-INIT-VALUE")
            self.writeARObject(child_element, init_value)
            self.setChildElementOptionalRefType(child_element, "DATA-PROTOTYPE-REF", init_value.getDataPrototypeRef())
            self.setChildValueSpecification(child_element, "VALUE", init_value.getValue())

    def writeEcucImplementationConfigurationClass(self, element: ET.Element, cfg_class: EcucImplementationConfigurationClass):
        if cfg_class is not None:
            child_element = ET.SubElement(element, "ECUC-IMPLEMENTATION-CONFIGURATION-CLASS")
            self.writeARObject(child_element, cfg_class)
            self.setChildElementOptionalEnumValue(child_element, "CONFIG-CLASS", cfg_class.getConfigClass())
            self.setChildElementOptionalEnumValue(child_element, "CONFIG-VARIANT", cfg_class.getConfigVariant())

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
            self.logger.debug("Write EcucModuleDef <%s>" % module_def.getShortName())
            child_element = ET.SubElement(element, "ECUC-MODULE-DEF")
            self.writeEcucDefinitionElement(child_element, module_def)
            self.setChildElementOptionalCIdentifier(child_element, "API-SERVICE-PREFIX", module_def.getApiServicePrefix())
            self.setChildElementOptionalBooleanValue(child_element, "POST-BUILD-VARIANT-SUPPORT", module_def.getPostBuildVariantSupport())
            self.setChildElementOptionalRefType(child_element, "REFINED-MODULE-DEF-REF", module_def.getRefinedModuleDefRef())
            self.writeEcucModuleDefSupportedConfigVariants(child_element, module_def)
            self.writeEcucModuleDefContainers(child_element, module_def)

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
        self.setCanControllerFdConfigurationRequirements(element, "CAN-CONTROLLER-FD-REQUIREMENTS", attributes.getCanControllerFdRequirements())
        self.setCanControllerXlConfiguration(element, "CAN-CONTROLLER-XL-ATTRIBUTES", attributes.getCanControllerXlAttributes())
        self.setCanControllerXlConfigurationRequirements(element, "CAN-CONTROLLER-XL-REQUIREMENTS", attributes.getCanControllerXlRequirements())

    def writeAbstractCanCommunicationController(self, element: ET.Element, controller: AbstractCanCommunicationController):
        self.writeCommunicationController(element, controller)
        self.writeAbstractCanCommunicationControllerCanControllerAttributes(element, controller)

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

    def writeTtcanCommunicationConnector(self, element: ET.Element, connector: TtcanCommunicationConnector):
        self.logger.debug("Write TtcanCommunicationConnector %s" % connector.getShortName())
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

    def writeEcuPartition(self, element: ET.Element, partition: EcuPartition):
        child_element = ET.SubElement(element, "ECU-PARTITION")
        self.writeIdentifiable(child_element, partition)
        self.setChildElementOptionalBooleanValue(child_element, "EXEC-IN-USER-MODE", partition.getExecInUserMode())

    def writeSenderRecCompositeTypeMapping(self, element: ET.Element, mapping: SenderRecCompositeTypeMapping):
        self.writeARObject(element, mapping)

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

    def writeClientServerInterfaceMapping(self, element: ET.Element, mapping: ClientServerInterfaceMapping):
        # self.logger.debug("Read ClientServerInterfaceMapping %s" % mapping.getShortName())
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-INTERFACE-MAPPING")
            self.writeIdentifiable(child_element, mapping)
            self.writeClientServerInterfaceMappingErrorMappings(child_element, mapping)
            self.writeClientServerInterfaceMappingOperationMappings(child_element, mapping)

    def writeModeInterfaceMapping(self, element: ET.Element, mapping: ModeInterfaceMapping):
        # self.logger.debug("Read ClientServerInterfaceMapping %s" % mapping.getShortName())
        if mapping is not None:
            child_element = ET.SubElement(element, "MODE-INTERFACE-MAPPING")
            self.writeIdentifiable(child_element, mapping)
            self.writeModeInterfaceMappingModeMapping(child_element, mapping)

    def writeTriggerMapping(self, element: ET.Element, trigger_mapping: TriggerMapping):
        self.setChildElementOptionalRefType(element, "FIRST-TRIGGER-REF", trigger_mapping.getFirstTriggerRef())
        self.setChildElementOptionalRefType(element, "SECOND-TRIGGER-REF", trigger_mapping.getSecondTriggerRef())

    def writeTriggerInterfaceMapping(self, element: ET.Element, mapping: TriggerInterfaceMapping):
        # self.logger.debug("Write TriggerInterfaceMapping %s" % mapping.getShortName())
        if mapping is not None:
            child_element = ET.SubElement(element, "TRIGGER-INTERFACE-MAPPING")
            self.writeIdentifiable(child_element, mapping)
            self.writeTriggerInterfaceMappingTriggerMappings(child_element, mapping)

    def writePortInterfaceMappingSet(self, element: ET.Element, mapping_set: PortInterfaceMappingSet):
        self.logger.debug("Set PortInterfaceMappingSet %s" % mapping_set.getShortName())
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
        self.logger.debug("EcucValueCollection %s" % collection.getShortName())
        child_element = ET.SubElement(element, "ECUC-VALUE-COLLECTION")
        self.writeIdentifiable(child_element, collection)
        self.setChildElementOptionalRefType(child_element, "ECU-EXTRACT-REF", collection.getEcuExtractRef())
        self.writeEcucValueCollectionEcucValues(child_element, collection)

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
            self.writeAnyInstanceRef(child_element, instance_ref)
        return instance_ref

    def writeEcucInstanceReferenceValue(self, element: ET.Element, value: EcucInstanceReferenceValue):
        child_element = ET.SubElement(element, "ECUC-INSTANCE-REFERENCE-VALUE")
        self.writeEcucAbstractReferenceValue(child_element, value)
        self.setAnyInstanceRef(child_element, "VALUE-IREF", value.getValueIRef())
        return value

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

    def writeSwSystemconstantValueSet(self, element: ET.Element, value_set: SwSystemconstantValueSet):
        self.logger.debug("SwSystemconstantValueSet %s" % value_set.getShortName())
        child_element = ET.SubElement(element, "SW-SYSTEMCONSTANT-VALUE-SET")
        self.writeIdentifiable(child_element, value_set)
        self.writeSwSystemconstantValueSetSwSystemconstantValues(child_element, value_set)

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
        self.logger.debug("write HwCategory <%s>" % hw_category.getShortName())
        child_element = ET.SubElement(element, "HW-CATEGORY")
        self.writeARElement(child_element, hw_category)
        self.writeHwCategoryHwAttributeDef(child_element, hw_category)

    def writeHwType(self, element: ET.Element, type: HwType):
        self.logger.debug("Write HwType <%s>" % type.getShortName())
        child_element = ET.SubElement(element, "HW-TYPE")
        # Matched pair of readHwType: emit the HwDescriptionEntity aggregations too.
        self.writeHwDescriptionEntity(child_element, type)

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

    def setTransmissionModeTiming(self, element: ET.Element, key: str, timing: Optional[TransmissionModeTiming]):
        if timing is not None:
            self.logger.debug("Set TransmissionModeTiming of <%s>" % key)
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, timing)
            self.setCyclicTiming(child_element, "CYCLIC-TIMING", timing.getCyclicTiming())
            self.setEventControlledTiming(child_element, "EVENT-CONTROLLED-TIMING", timing.getEventControlledTiming())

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
