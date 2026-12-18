"""AUTOSAR 4.2.1 writer."""

from typing import Optional

from armodel.writer.arxml_writer import (
    ET,
    AbsoluteTolerance,
    AdminData,
    Annotation,
    ApplicationError,
    ApplicationErrorMapping,
    ARElement,
    ARLiteral,
    ARPackage,
    ARXMLWriter,
    AsynchronousServerCallReturnsEvent,
    BaseTypeDirectDefinition,
    BswEvent,
    BswImplementation,
    BswInterruptEntity,
    BswModuleDescription,
    BswModuleEntity,
    BswModuleEntry,
    CanCluster,
    CanCommunicationController,
    CanFrameTriggering,
    ClientComSpec,
    ClientIdMapping,
    ClientServerArrayElementMapping,
    ClientServerArrayTypeMapping,
    ClientServerInterface,
    ClientServerPrimitiveTypeMapping,
    ClientServerRecordElementMapping,
    ClientServerRecordTypeMapping,
    ClientServerToSignalGroupMapping,
    Code,
    CommConnectorPort,
    ComMgrUserNeeds,
    CommonSignalPath,
    CommunicationCluster,
    CommunicationConnector,
    CommunicationController,
    CommunicationControllerMapping,
    Compiler,
    ComponentClustering,
    ComponentSeparation,
    Compu,
    CompuConst,
    CompuConstTextContent,
    CompuMethod,
    CompuNominatorDenominator,
    CompuScale,
    CompuScaleConstantContents,
    CompuScaleRationalFormula,
    CompuScales,
    ConstantReference,
    ConstantSpecification,
    CycleCounter,
    CycleRepetition,
    CyclicTiming,
    DataConstr,
    DataPrototype,
    DataReceivedEvent,
    DataReceiveErrorEvent,
    DataSendCompletedEvent,
    DefaultValueElement,
    DelegatedPortAnnotation,
    DocRevision,
    DynamicPart,
    EcuInstance,
    ECUMapping,
    EcuResourceEstimation,
    EmptySignalMapping,
    EventControlledTiming,
    FlexrayCluster,
    FlexrayCommunicationConnector,
    FlexrayCommunicationController,
    FlexrayFrameTriggering,
    FlexrayTpConnection,
    ForbiddenSignalPath,
    Frame,
    FrameMapping,
    FrameTriggering,
    FreeFormat,
    Gateway,
    HwElement,
    HwPortMapping,
    Identifiable,
    Implementation,
    IndexedArrayElement,
    Integer,
    InternalBehavior,
    InternalConstrs,
    IoHwAbstractionServerAnnotation,
    IPdu,
    IPduTiming,
    ISignal,
    ISignalToIPduMapping,
    ISignalTriggering,
    LinCluster,
    LinFrameTriggering,
    Linker,
    LinMaster,
    LinScheduleTable,
    LinSlave,
    MeasuredExecutionTime,
    MeasuredHeapUsage,
    MeasuredStackUsage,
    ModeDeclarationGroup,
    ModeDeclarationGroupPrototype,
    ModeSwitchedAckEvent,
    ModeSwitchedAckRequest,
    ModeSwitchPoint,
    Modification,
    MultiplexedIPdu,
    MultiplexedPart,
    NmPdu,
    NvBlockNeeds,
    OperationInvokedEvent,
    PerInstanceMemorySize,
    PermissibleSignalPath,
    PhysConstrs,
    PhysicalChannel,
    PhysicalDimension,
    PortInterface,
    PortPrototype,
    PPortPrototype,
    QueuedReceiverComSpec,
    ReceiverAnnotation,
    ReceiverComSpec,
    RelativeTolerance,
    ResourceConsumption,
    RoughEstimateHeapUsage,
    RoughEstimateOfExecutionTime,
    RoughEstimateStackUsage,
    RPortPrototype,
    RTEEvent,
    RunnableEntity,
    ScaleConstr,
    Sdg,
    SenderComSpec,
    SenderRecArrayElementMapping,
    SenderRecArrayTypeMapping,
    SenderReceiverAnnotation,
    SenderReceiverInterface,
    SenderReceiverToSignalGroupMapping,
    SenderReceiverToSignalMapping,
    SenderRecRecordElementMapping,
    SenderRecRecordTypeMapping,
    SeparateSignalPath,
    SequenceCounterMapping,
    ServerCallPoint,
    ServerComSpec,
    SimulatedExecutionTime,
    StackUsage,
    SupervisedEntityNeeds,
    SwAxisGeneric,
    SwAxisGrouped,
    SwAxisIndividual,
    SwAxisType,
    SwBitRepresentation,
    SwCalprmAxis,
    SwCalprmAxisSet,
    SwcImplementation,
    SwcToEcuMapping,
    SwcToEcuMappingConstraint,
    SwcToImplMapping,
    SwcToSwcOperationArguments,
    SwcToSwcSignal,
    SwDataDefProps,
    SwDataDependency,
    SwGenericAxisParam,
    SwRecordLayout,
    SwRecordLayoutGroup,
    SwRecordLayoutV,
    SwServiceArg,
    SwTextProps,
    System,
    SystemMapping,
    SystemSignal,
    SystemSignalGroup,
    TargetIPduRef,
    TimeRangeType,
    TimingEvent,
    TransmissionAcknowledgementRequest,
    TransmissionModeDeclaration,
    TtcanAbsolutelyScheduledTiming,
    Unit,
    UnitGroup,
    WorstCaseHeapUsage,
    WorstCaseStackUsage,
    Xfile,
    cast,
)


class ARXMLWriterR4_2_1(ARXMLWriter):
    """Writer for AUTOSAR 4.2.1.

    Generated from the 4.2.1 XSD by scripts/generate_version_writer_overrides.py.
    """

    # BEGIN GENERATED VERSION OVERRIDES

    PACKAGE_ELEMENT_CLASSES = frozenset((
        'AclObjectSet',
        'AclOperation',
        'AclPermission',
        'AclRole',
        'AliasNameSet',
        'ApplicationArrayDataType',
        'ApplicationPrimitiveDataType',
        'ApplicationRecordDataType',
        'ApplicationSwComponentType',
        'BswImplementation',
        'BswModuleDescription',
        'BswModuleEntry',
        'BswModuleTiming',
        'CalibrationParameterValueSet',
        'CanCluster',
        'CanFrame',
        'CanTpConfig',
        'ClientIdDefinitionSet',
        'ClientServerInterface',
        'Collection',
        'ComplexDeviceDriverSwComponentType',
        'CompositionSwComponentType',
        'CompuMethod',
        'ConstantSpecification',
        'ContainerIPdu',
        'CouplingElement',
        'DataConstr',
        'DataTypeMappingSet',
        'DcmIPdu',
        'DiagnosticConnection',
        'DiagnosticContributionSet',
        'DiagnosticCustomServiceClass',
        'DiagnosticDataIdentifier',
        'DiagnosticDataIdentifierSet',
        'DiagnosticDynamicDataIdentifier',
        'DiagnosticDynamicallyDefineDataIdentifier',
        'DiagnosticDynamicallyDefineDataIdentifierClass',
        'DiagnosticOperationCycle',
        'DiagnosticSecurityAccess',
        'DiagnosticSecurityAccessClass',
        'DiagnosticSecurityLevel',
        'DiagnosticServiceTable',
        'DiagnosticSession',
        'DiagnosticSessionControl',
        'DiagnosticSessionControlClass',
        'EcuAbstractionSwComponentType',
        'EcuInstance',
        'EcuTiming',
        'EndToEndProtectionSet',
        'EthernetCluster',
        'FMFeature',
        'FMFeatureMap',
        'FMFeatureModel',
        'FMFeatureSelectionSet',
        'FlatMap',
        'FlexrayArTpConfig',
        'FlexrayTpConfig',
        'Gateway',
        'GenericEthernetFrame',
        'GlobalTimeDomain',
        'ISignal',
        'ISignalIPdu',
        'ISignalIPduGroup',
        'Ieee1722TpEthernetFrame',
        'ImplementationDataType',
        'InterpolationRoutineMappingSet',
        'J1939Cluster',
        'J1939DcmIPdu',
        'J1939TpConfig',
        'LifeCycleInfoSet',
        'LifeCycleStateDefinitionGroup',
        'LinCluster',
        'LinEventTriggeredFrame',
        'LinSporadicFrame',
        'LinTpConfig',
        'LinUnconditionalFrame',
        'ModeDeclarationGroup',
        'ModeSwitchInterface',
        'NPdu',
        'NmConfig',
        'NmPdu',
        'NvBlockSwComponentType',
        'NvDataInterface',
        'ParameterInterface',
        'ParameterSwComponentType',
        'PdurIPduGroup',
        'PhysicalDimension',
        'PhysicalDimensionMappingSet',
        'PortInterfaceMappingSet',
        'PostBuildVariantCriterionValueSet',
        'RapidPrototypingScenario',
        'SecuredIPdu',
        'SenderReceiverInterface',
        'SensorActuatorSwComponentType',
        'ServiceProxySwComponentType',
        'ServiceSwComponentType',
        'SwAddrMethod',
        'SwBaseType',
        'SwRecordLayout',
        'SwcBswMapping',
        'SwcImplementation',
        'SwcTiming',
        'System',
        'SystemSignal',
        'SystemTiming',
        'TriggerInterface',
        'TtcanCluster',
        'Unit',
        'UnitGroup',
        'UserDefinedCluster',
        'UserDefinedEthernetFrame',
        'VfbTiming',
        'ViewMapSet',
        'XcpPdu',
    ))
    def setAdminData(self, element: ET.Element, admin_data: Optional[AdminData]):
        if admin_data is not None:
            self.logger.debug("Write AdminData")
            child_element = ET.SubElement(element, "ADMIN-DATA")
            self.writeARObject(child_element, admin_data)
            self.setChildElementOptionalLiteral(child_element, "LANGUAGE", admin_data.getLanguage())
            self.setMultiLanguagePlainText(child_element, "USED-LANGUAGES", admin_data.getUsedLanguages())
            self.writeAdminDataDocRevisions(child_element, admin_data)
            self.writeAdminDataSdgs(child_element, admin_data)

    def setBaseTypeDirectDefinition(self, element: ET.Element, base_type_definition: BaseTypeDirectDefinition):
        self.setChildElementOptionalPositiveInteger(element, "BASE-TYPE-SIZE", cast(Integer, base_type_definition.getBaseTypeSize()))
        self.setChildElementOptionalLiteral(element, "BASE-TYPE-ENCODING", base_type_definition.getBaseTypeEncoding())
        self.setChildElementOptionalPositiveInteger(element, "MEM-ALIGNMENT", base_type_definition.getMemAlignment())
        self.setChildElementOptionalEnumValue(element, "BYTE-ORDER", base_type_definition.getByteOrder())
        self.setChildElementOptionalLiteral(element, "NATIVE-DECLARATION", base_type_definition.getNativeDeclaration())

    def setCompu(self, element: ET.Element, key: str, compu: Optional[Compu]):
        if compu is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, compu)
            self.setCompuScales(child_element, cast(CompuScales, compu.getCompuContent()))
            self.setCompuConst(child_element, "COMPU-DEFAULT-VALUE", compu.getCompuDefaultValue())

    def setCompuConst(self, element: ET.Element, key: str, compu_const: Optional[CompuConst]):
        if compu_const is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, compu_const)
            self.setCompuConstContent(child_element, compu_const.getCompuConstContentType())

    def setCompuScales(self, element: ET.Element, compu_scales: CompuScales):
        if compu_scales is not None:
            child_element = ET.SubElement(element, "COMPU-SCALES")
            for compu_scale in compu_scales.getCompuScales():
                self.writeCompuScale(child_element, "COMPU-SCALE", compu_scale)

    def setConstantReference(self, element: ET.Element, value_spec: ConstantReference):
        value_spec_tag = ET.SubElement(element, "CONSTANT-REFERENCE")
        self.writeValueSpecification(value_spec_tag, value_spec)
        self.setChildElementOptionalRefType(value_spec_tag, "CONSTANT-REF", value_spec.getConstantRef())

    def setCyclicTiming(self, element: ET.Element, key: str, timing: Optional[CyclicTiming]):
        if timing is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, timing)
            self.setTimeRangeType(child_element, "TIME-OFFSET", timing.getTimeOffset())
            self.setTimeRangeType(child_element, "TIME-PERIOD", timing.getTimePeriod())

    def setEventControlledTiming(self, element: ET.Element, key: str, timing: Optional[EventControlledTiming]):
        if timing is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, timing)
            self.setChildElementOptionalIntegerValue(child_element, "NUMBER-OF-REPETITIONS", timing.getNumberOfRepetitions())
            self.setTimeRangeType(child_element, "REPETITION-PERIOD", timing.getRepetitionPeriod())

    def setFreeFormat(self, element: ET.Element, key: str, entry: FreeFormat):
        if entry is not None:
            child_element = ET.SubElement(element, key)
            self.writeScheduleTableEntry(child_element, entry)
            if len(entry.getByteValues()) > 0:
                byte_values_element = ET.SubElement(child_element, "BYTE-VALUES")
                for byte_value in entry.getByteValues():
                    self.setChildElementOptionalIntegerValue(byte_values_element, "BYTE-VALUE", byte_value)

    def setIndexedArrayElement(self, element: ET.Element, key: str, indexed: Optional[IndexedArrayElement]):
        if indexed is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, indexed)
            self.setChildElementOptionalRefType(child_element, "APPLICATION-ARRAY-ELEMENT-REF", indexed.getApplicationArrayElementRef())
            self.setChildElementOptionalRefType(child_element, "IMPLEMENTATION-ARRAY-ELEMENT-REF", indexed.getImplementationArrayElementRef())
            self.setChildElementOptionalIntegerValue(child_element, "INDEX", indexed.getIndex())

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

    def setModeSwitchedAckRequest(self, element: ET.Element, key: str, request: Optional[ModeSwitchedAckRequest]):
        if request is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, request)
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT", request.getTimeout())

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

    def setServerCallPoint(self, element: ET.Element, call_point: ServerCallPoint):
        self.setROperationInAtomicSwcInstanceRef(element, "OPERATION-IREF", call_point.getOperationIRef())
        self.setChildElementOptionalTimeValue(element, "TIMEOUT", call_point.getTimeout())

    def setSwAxisGeneric(self, element: ET.Element, axis: Optional[SwAxisGeneric]):
        if axis is not None:
            child_element = ET.SubElement(element, "SW-AXIS-GENERIC")
            self.writeARObject(child_element, axis)
            self.setChildElementOptionalRefType(child_element, "SW-AXIS-TYPE-REF", axis.getSwAxisTypeRef())
            if axis.getSwGenericAxisParams():
                params_wrapper = ET.SubElement(child_element, "SW-GENERIC-AXIS-PARAMS")
                for param in axis.getSwGenericAxisParams():
                    self.setSwGenericAxisParam(params_wrapper, param)

    def setSwAxisGrouped(self, element: ET.Element, props: SwAxisGrouped):
        child_element = ET.SubElement(element, "SW-AXIS-GROUPED")
        self.writeARObject(child_element, props)
        self.writeSwCalprmAxisTypeProps(child_element, props)
        self.setChildElementOptionalRefType(child_element, "SHARED-AXIS-TYPE-REF", props.getSharedAxisTypeRef())
        self.setChildElementOptionalLiteral(child_element, "SW-AXIS-INDEX", props.getSwAxisIndex())
        self.writeSwCalprmRefProxyContent(child_element, props.getSwCalprmRef())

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

    def setSwBitRepresentation(self, element: ET.Element, bit_representation: Optional[SwBitRepresentation]):
        if bit_representation is not None:
            child_element = ET.SubElement(element, "SW-BIT-REPRESENTATION")
            self.writeARObject(child_element, bit_representation)
            self.setChildElementOptionalIntegerValue(child_element, "BIT-POSITION", bit_representation.getBitPosition())
            self.setChildElementOptionalIntegerValue(child_element, "NUMBER-OF-BITS", bit_representation.getNumberOfBits())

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

    def setSwGenericAxisParam(self, element: ET.Element, param: SwGenericAxisParam):
        param_element = ET.SubElement(element, "SW-GENERIC-AXIS-PARAM")
        self.writeARObject(param_element, param)
        self.setChildElementOptionalRefType(param_element, "SW-GENERIC-AXIS-PARAM-TYPE-REF", param.getSwGenericAxisParamTypeRef())
        for vf in param.getVfs():
            self.setChildElementOptionalNumericalValue(param_element, "VF", vf)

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

    def setSwServiceArg(self, element: ET.Element, key: str, arg: Optional[SwServiceArg]):
        if arg is not None:
            self.logger.debug("Set SwServiceArg <%s>" % arg.getShortName())
            child_element = ET.SubElement(element, key)
            self.writeIdentifiable(child_element, arg, write_variation_point=False)
            self.setChildElementOptionalLiteral(child_element, "DIRECTION", arg.getDirection())
            self.setValueList(child_element, "SW-ARRAYSIZE", arg.getSwArraysize())
            self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", arg.getSwDataDefProps())
            self.writeVariationPointCapable(child_element, arg)

    def setSwTextProps(self, element: ET.Element, props: Optional[SwTextProps]):
        if props is not None:
            child_element = ET.SubElement(element, "SW-TEXT-PROPS")
            self.writeARObject(child_element, props)
            self.setChildElementOptionalEnumValue(child_element, "ARRAY-SIZE-SEMANTICS", props.getArraySizeSemantics())
            self.setChildElementOptionalIntegerValue(child_element, "SW-MAX-TEXT-SIZE", props.getSwMaxTextSize())
            self.setChildElementOptionalRefType(child_element, "BASE-TYPE-REF", props.getBaseTypeRef())
            self.setChildElementOptionalIntegerValue(child_element, "SW-FILL-CHARACTER", props.getSwFillCharacter())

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

    def setXfile(self, element: ET.Element, key: str, xfile: Xfile):
        if xfile is not None:
            child_element = ET.SubElement(element, key)
            self.writeSingleLanguageReferrable(child_element, xfile)
            self.setUrl(child_element, "URL", xfile.getUrl())
            self.setChildElementOptionalString(child_element, "TOOL", xfile.getTool())
            self.setChildElementOptionalString(child_element, "TOOL-VERSION", xfile.getToolVersion())

    def writeARPackage(self, element: ET.Element, pkg: ARPackage):
        self.logger.debug("Write ARPackage %s" % pkg.getFullName())
        child_element = ET.SubElement(element, "AR-PACKAGE")
        self.writeIdentifiable(child_element, pkg)
        if not self._legacy_namespace:
            self.writeReferenceBases(child_element, pkg.getReferenceBases())
        self.writeARPackageElements(child_element, pkg)
        self.writeARPackages(child_element, pkg.getARPackages())

    def writeApplicationError(self, element: ET.Element, error: ApplicationError):
        self.logger.debug("writeApplicationError %s" % error.getShortName())
        child_element = ET.SubElement(element, "APPLICATION-ERROR")
        self.writeIdentifiable(child_element, error)
        self.setChildElementOptionalIntegerValue(child_element, "ERROR-CODE", error.getErrorCode())

    def writeApplicationErrorMapping(self, element: ET.Element, key: str, mapping: ApplicationErrorMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

    def writeAsynchronousServerCallReturnsEvent(self, element: ET.Element, event: AsynchronousServerCallReturnsEvent):
        if event is not None:
            child_element = ET.SubElement(element, "ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setChildElementOptionalRefType(child_element, "EVENT-SOURCE-REF", event.getEventSourceRef())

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

    def writeBswInterruptEntity(self, element: ET.Element, entity: BswInterruptEntity):
        self.logger.debug("Write BswInterruptEntity <%s>" % entity.getShortName())
        child_element = ET.SubElement(element, "BSW-INTERRUPT-ENTITY")
        self.writeBswModuleEntity(child_element, entity)
        category = entity.getInterruptCategory()
        if category is not None:
            category_element = ET.SubElement(child_element, "INTERRUPT-CATEGORY")
            category_element.text = category.getValue()
        self.setChildElementOptionalString(child_element, "INTERRUPT-SOURCE", entity.getInterruptSource())

    def writeBswModuleDescription(self, element: ET.Element, desc: BswModuleDescription):
        self.logger.debug("writeBswModuleDescription %s" % desc.getShortName())
        child_element = ET.SubElement(element, "BSW-MODULE-DESCRIPTION")
        self.writeIdentifiable(child_element, desc)
        self.logger.warning("%s is marked removed in %s; not written", "EXPECTED-ENTRYS", "4.2.1")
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

    def writeBswModuleEntry(self, element: ET.Element, entry: BswModuleEntry):
        self.logger.debug("writeBswModuleDescription %s" % entry.getShortName())
        child_element = ET.SubElement(element, "BSW-MODULE-ENTRY")
        self.writeIdentifiable(child_element, entry)
        if entry.getFunctionPrototypeEmitter() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "FUNCTION-PROTOTYPE-EMITTER", "4.2.1")
        self.setChildElementOptionalNumericalValue(child_element, "SERVICE-ID", entry.getServiceId())
        self.setChildElementOptionalLiteral(child_element, "ROLE", entry.getRole())
        self.setChildElementOptionalBooleanValue(child_element, "IS-REENTRANT", entry.getIsReentrant())
        self.setChildElementOptionalBooleanValue(child_element, "IS-SYNCHRONOUS", entry.getIsSynchronous())
        self.setChildElementOptionalLiteral(child_element, "CALL-TYPE", entry.getCallType())
        self.setChildElementOptionalLiteral(child_element, "EXECUTION-CONTEXT", entry.getExecutionContext())
        self.setChildElementOptionalLiteral(child_element, "SW-SERVICE-IMPL-POLICY", entry.getSwServiceImplPolicy())
        if entry.getBswEntryKind() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "BSW-ENTRY-KIND", "4.2.1")
        self.writeBswModuleEntryReturnType(child_element, entry)
        self.writeBswModuleEntryArguments(child_element, entry)

    def writeCanCluster(self, element: ET.Element, cluster: CanCluster):
        if cluster is not None:
            self.logger.debug("CanCluster %s" % cluster.getShortName())
            child_element = ET.SubElement(element, "CAN-CLUSTER")
            self.writeIdentifiable(child_element, cluster)
            child_element = ET.SubElement(child_element, "CAN-CLUSTER-VARIANTS")
            child_element = ET.SubElement(child_element, "CAN-CLUSTER-CONDITIONAL")
            self.writeAbstractCanCluster(child_element, cluster)

    def writeCanCommunicationController(self, element: ET.Element, controller: CanCommunicationController):
        child_element = ET.SubElement(element, "CAN-COMMUNICATION-CONTROLLER")
        self.logger.debug("Write CanCommunicationController %s" % controller.getShortName())
        self.writeIdentifiable(child_element, controller)
        variants_tag = ET.SubElement(child_element, "CAN-COMMUNICATION-CONTROLLER-VARIANTS")
        cond_tag = ET.SubElement(variants_tag, "CAN-COMMUNICATION-CONTROLLER-CONDITIONAL")
        self.writeAbstractCanCommunicationController(cond_tag, controller)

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
            self.logger.warning("%s is marked removed in %s; not written", "CAN-XL-FRAME-TRIGGERING-PROPS", "4.2.1")
        self.setChildElementOptionalNumericalValue(child_element, "IDENTIFIER", triggering.getIdentifier())
        if triggering.getJ1939requestable() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "J-1939-REQUESTABLE", "4.2.1")
        self.setRxIdentifierRange(child_element, "RX-IDENTIFIER-RANGE", triggering.getRxIdentifierRange())
        self.setChildElementOptionalPositiveInteger(child_element, "RX-MASK", cast(Integer, triggering.getRxMask()))
        self.setChildElementOptionalPositiveInteger(child_element, "TX-MASK", cast(Integer, triggering.getTxMask()))

    def writeClientComSpec(self, element: ET.Element, com_spec: ClientComSpec):
        self.logger.debug("writeClientComSpec")
        child_element = ET.SubElement(element, "CLIENT-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        if com_spec.getEndToEndCallResponseTimeout() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "END-TO-END-CALL-RESPONSE-TIMEOUT", "4.2.1")
        self.setChildElementOptionalRefType(child_element, "OPERATION-REF", com_spec.getOperationRef())
        self.writeTransformationComSpecPropss(child_element, com_spec.getTransformationComSpecProps())

    def writeClientIdMapping(self, element: ET.Element, key: str, mapping: ClientIdMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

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

    def writeClientServerInterface(self, element: ET.Element, cs_interface: ClientServerInterface):
        self.logger.debug("writeClientServerInterface %s" % cs_interface.getShortName())
        child_element = ET.SubElement(element, "CLIENT-SERVER-INTERFACE")
        self.writePortInterface(child_element, cs_interface)
        self.writeClientServerInterfaceOperations(child_element, cs_interface)
        self.writePossibleErrors(child_element, cs_interface)

    def writeClientServerPrimitiveTypeMapping(self, element: ET.Element, key: str, mapping: ClientServerPrimitiveTypeMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "ARGUMENT-REF", mapping.getArgument())
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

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

    def writeCode(self, element: ET.Element, code_desc: Code):
        child_element = ET.SubElement(element, "CODE")
        self.writeIdentifiable(child_element, code_desc)
        self.writeArtifactDescriptor(child_element, code_desc)
        self.logger.warning("%s is marked removed in %s; not written", "CALLBACK-HEADER-REFS", "4.2.1")

    def writeComMgrUserNeeds(self, element: ET.Element, needs: ComMgrUserNeeds):
        child_element = ET.SubElement(element, "COM-MGR-USER-NEEDS")
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalLiteral(child_element, "MAX-COMM-MODE", needs.getMaxCommMode())

    def writeCommConnectorPort(self, element: ET.Element, port: CommConnectorPort):
        self.writeIdentifiable(element, port, write_variation_point=False)
        self.setChildElementOptionalLiteral(element, "COMMUNICATION-DIRECTION", port.getCommunicationDirection())
        self.writeVariationPointCapable(element, port)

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

    def writeCommunicationCluster(self, element: ET.Element, cluster: CommunicationCluster):
        self.writeARObject(element, cluster)
        if cluster.getBaudrate() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "BAUDRATE", "4.2.1")
        self.logger.warning("%s is marked removed in %s; not written", "PHYSICAL-CHANNELS", "4.2.1")
        if cluster.getProtocolName() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PROTOCOL-NAME", "4.2.1")
        if cluster.getProtocolVersion() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PROTOCOL-VERSION", "4.2.1")

    def writeCommunicationConnector(self, element: ET.Element, connector: CommunicationConnector):
        self.writeIdentifiable(element, connector)
        self.setChildElementOptionalRefType(element, "COMM-CONTROLLER-REF", connector.getCommControllerRef())
        if connector.getCreateEcuWakeupSource() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CREATE-ECU-WAKEUP-SOURCE", "4.2.1")
        if connector.getDynamicPncToChannelMappingEnabled() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DYNAMIC-PNC-TO-CHANNEL-MAPPING-ENABLED", "4.2.1")
        self.writeCommunicationConnectorEcuCommPortInstances(element, connector)
        masks = connector.getPncFilterArrayMasks()
        if len(masks) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-FILTER-ARRAY-MASKS", "4.2.1")
        self.setChildElementOptionalLiteral(element, "PNC-GATEWAY-TYPE", connector.getPncGatewayType())

    def writeCommunicationController(self, element: ET.Element, controller: CommunicationController):
        self.setChildElementOptionalBooleanValue(element, "WAKE-UP-BY-CONTROLLER-SUPPORTED", controller.getWakeUpByControllerSupported())

    def writeCommunicationControllerMapping(self, element: ET.Element, mapping: CommunicationControllerMapping):
        child_element = ET.SubElement(element, "COMMUNICATION-CONTROLLER-MAPPING")
        self.setChildElementOptionalRefType(child_element, "COMMUNICATION-CONTROLLER-REF", mapping.getCommunicationControllerRef())
        self.setChildElementOptionalRefType(child_element, "HW-COMMUNICATION-CONTROLLER-REF", mapping.getHwCommunicationControllerRef())

    def writeCompiler(self, element: ET.Element, compiler: Compiler):
        child_element = ET.SubElement(element, "COMPILER")
        self.writeIdentifiable(child_element, compiler)
        self.setChildElementOptionalLiteral(child_element, "NAME", compiler.getName())
        self.setChildElementOptionalLiteral(child_element, "OPTIONS", compiler.getOptions())
        self.setChildElementOptionalLiteral(child_element, "VENDOR", compiler.getVendor())
        self.setChildElementOptionalLiteral(child_element, "VERSION", compiler.getVersion())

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

    def writeCompuMethod(self, element: ET.Element, compu_method: CompuMethod):
        child_element = ET.SubElement(element, "COMPU-METHOD")
        self.logger.debug("write CompuMethods %s" % compu_method.getShortName())
        self.writeIdentifiable(child_element, compu_method)
        self.setChildElementOptionalLiteral(child_element, "DISPLAY-FORMAT", compu_method.getDisplayFormat())
        self.setChildElementOptionalRefType(child_element, "UNIT-REF", compu_method.getUnitRef())
        self.setCompu(child_element, "COMPU-INTERNAL-TO-PHYS", compu_method.getCompuInternalToPhys())
        self.setCompu(child_element, "COMPU-PHYS-TO-INTERNAL", compu_method.getCompuPhysToInternal())

    def writeCompuNominatorDenominator(self, element: ET.Element, key: str, parent: CompuNominatorDenominator):
        child_element = ET.SubElement(element, key)
        self.writeARObject(child_element, parent)
        for v in parent.getVs():
            v_tag = ET.SubElement(child_element, "V")
            v_tag.text = str(v)

    def writeCompuScale(self, element: ET.Element, key: str, compu_scale: CompuScale):
        if compu_scale is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, compu_scale)
            if compu_scale.getA2lDisplayText() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "A-2-L-DISPLAY-TEXT", "4.2.1")
            self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", compu_scale.getShortLabel())
            self.setChildElementOptionalLiteral(child_element, "SYMBOL", compu_scale.getSymbol())
            self.setMultiLanguageOverviewParagraph(child_element, "DESC", compu_scale.getDesc())
            self.setChildElementOptionalPositiveInteger(child_element, "MASK", cast(Integer, compu_scale.getMask()))
            self.setChildLimitElement(child_element, "LOWER-LIMIT", compu_scale.getLowerLimit())
            self.setChildLimitElement(child_element, "UPPER-LIMIT", compu_scale.getUpperLimit())
            self.setCompuConst(child_element, "COMPU-INVERSE-VALUE", compu_scale.getCompuInverseValue())
            self.writeCompuScaleContents(child_element, compu_scale)

    def writeCompuScaleConstantContents(self, element: ET.Element, contents: CompuScaleConstantContents):
        compu_const_tag = ET.SubElement(element, "COMPU-CONST")
        compu_const_content = contents.compuConst
        if compu_const_content is not None and isinstance(compu_const_content.compuConstContentType, CompuConstTextContent):
            self.setChildElementOptionalLiteral(compu_const_tag, "VT", compu_const_content.compuConstContentType.vt)

    def writeCompuScaleRationalFormula(self, element: ET.Element, contents: CompuScaleRationalFormula):
        if contents.compuRationalCoeffs is not None:
            coeffs_tag = ET.SubElement(element, "COMPU-RATIONAL-COEFFS")
            if contents.compuRationalCoeffs.compuNumerator:
                self.writeCompuNominatorDenominator(coeffs_tag, "COMPU-NUMERATOR", contents.compuRationalCoeffs.compuNumerator)
            if contents.compuRationalCoeffs.compuDenominator:
                self.writeCompuNominatorDenominator(coeffs_tag, "COMPU-DENOMINATOR", contents.compuRationalCoeffs.compuDenominator)

    def writeConstantSpecification(self, element: ET.Element, spec: ConstantSpecification):
        spec_tag = ET.SubElement(element, "CONSTANT-SPECIFICATION")
        self.writeIdentifiable(spec_tag, spec)
        valueSpec_value = spec.getValueSpec()
        if valueSpec_value is not None:
            self.setChildValueSpecification(spec_tag, "VALUE-SPEC", valueSpec_value)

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

    def writeDataConstr(self, element: ET.Element, constr: DataConstr):
        child_element = ET.SubElement(element, "DATA-CONSTR")
        self.writeIdentifiable(child_element, constr)
        self.writeDataConstrRules(child_element, constr)

    def writeDataPrototype(self, element: ET.Element, prototype: DataPrototype):
        self.writeIdentifiable(element, prototype)
        self.setSwDataDefProps(element, "SW-DATA-DEF-PROPS", prototype.getSwDataDefProps())

    def writeDataReceiveErrorEvent(self, element: ET.Element, event: DataReceiveErrorEvent):
        if event is not None:
            child_element = ET.SubElement(element, "DATA-RECEIVE-ERROR-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setRVariableInAtomicSwcInstanceRef(child_element, event.getDataIRef())

    def writeDataReceivedEvent(self, element: ET.Element, event: DataReceivedEvent):
        if event is not None:
            child_element = ET.SubElement(element, "DATA-RECEIVED-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setRVariableInAtomicSwcInstanceRef(child_element, event.getDataIRef())

    def writeDataSendCompletedEvent(self, element: ET.Element, event: DataSendCompletedEvent):
        if event is not None:
            child_element = ET.SubElement(element, "DATA-SEND-COMPLETED-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setChildElementOptionalRefType(child_element, "EVENT-SOURCE-REF", event.getEventSourceRef())

    def writeDefaultValueElement(self, element: ET.Element, default_value: DefaultValueElement):
        child_element = ET.SubElement(element, "DEFAULT-VALUE-ELEMENT")
        self.writeARObject(child_element, default_value)
        self.setChildElementOptionalIntegerValue(child_element, "ELEMENT-BYTE-VALUE", default_value.getElementByteValue())
        self.setChildElementOptionalIntegerValue(child_element, "ELEMENT-POSITION", default_value.getElementPosition())

    def writeDelegatedPortAnnotation(self, element: ET.Element, annotation: DelegatedPortAnnotation):
        child_element = ET.SubElement(element, "DELEGATED-PORT-ANNOTATION")
        self.setChildElementOptionalLiteral(child_element, "SIGNAL-FAN", annotation.getSignalFan())

    def writeDocRevision(self, element: ET.Element, revision: DocRevision):
        if revision is not None:
            child_element = ET.SubElement(element, "DOC-REVISION")
            self.setChildElementOptionalRevisionLabelString(child_element, "REVISION-LABEL", revision.getRevisionLabel())
            self.setChildElementOptionalRevisionLabelString(child_element, "REVISION-LABEL-P-1", revision.getRevisionLabelP1())
            self.setChildElementOptionalRevisionLabelString(child_element, "REVISION-LABEL-P-2", revision.getRevisionLabelP2())
            self.setChildElementOptionalLiteral(child_element, "STATE", revision.getState())
            self.setChildElementOptionalLiteral(child_element, "ISSUED-BY", revision.getIssuedBy())
            self.setChildElementOptionalDateTime(child_element, "DATE", revision.getDate())
            self.writeDocRevisionModifications(child_element, revision)

    def writeDynamicPart(self, element: ET.Element, part: DynamicPart):
        child_element = ET.SubElement(element, "DYNAMIC-PART")
        self.writeMultiplexedPart(child_element, part)
        self.writeDynamicPartDynamicPartAlternatives(child_element, part)

    def writeEcuInstance(self, element: ET.Element, instance: EcuInstance):
        self.logger.debug("EcuInstance %s" % instance.getShortName())
        child_element = ET.SubElement(element, "ECU-INSTANCE")
        self.writeIdentifiable(child_element, instance)
        self.writeEcuInstanceAssociatedComIPduGroupRefs(child_element, instance)
        self.logger.warning("%s is marked removed in %s; not written", "ASSOCIATED-CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUPS", "4.2.1")
        self.writeEcuInstanceAssociatedPdurIPduGroupRefs(child_element, instance)
        if instance.getChannelSynchronousWakeup() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CHANNEL-SYNCHRONOUS-WAKEUP", "4.2.1")
        self.writeEcuInstanceClientIdRange(child_element, instance)
        self.setChildElementOptionalTimeValue(child_element, "COM-CONFIGURATION-GW-TIME-BASE", instance.getComConfigurationGwTimeBase())
        self.setChildElementOptionalTimeValue(child_element, "COM-CONFIGURATION-RX-TIME-BASE", instance.getComConfigurationRxTimeBase())
        self.setChildElementOptionalTimeValue(child_element, "COM-CONFIGURATION-TX-TIME-BASE", instance.getComConfigurationTxTimeBase())
        self.setChildElementOptionalBooleanValue(child_element, "COM-ENABLE-MDT-FOR-CYCLIC-TRANSMISSION", instance.getComEnableMDTForCyclicTransmission())
        self.writeEcuInstanceCommControllers(child_element, instance)
        self.writeEcuInstanceConnectors(child_element, instance)
        self.writeEcuInstanceDltConfig(child_element, instance)
        self.writeEcuInstanceDoIpConfig(child_element, instance)
        self.logger.warning("%s is marked removed in %s; not written", "ECU-TASK-PROXY-REFS", "4.2.1")
        if instance.getEthSwitchPortGroupDerivation() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ETH-SWITCH-PORT-GROUP-DERIVATION", "4.2.1")
        self.logger.warning("%s is marked removed in %s; not written", "FIREWALL-RULE-REFS", "4.2.1")
        self.writeEcuInstancePartitions(child_element, instance)
        self.setChildElementOptionalTimeValue(child_element, "PN-RESET-TIME", instance.getPnResetTime())
        if instance.getPncNmRequest() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-NM-REQUEST", "4.2.1")
        self.setChildElementOptionalTimeValue(child_element, "PNC-PREPARE-SLEEP-TIMER", instance.getPncPrepareSleepTimer())
        if instance.getPncSynchronousWakeup() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-SYNCHRONOUS-WAKEUP", "4.2.1")
        self.setChildElementOptionalBooleanValue(child_element, "SLEEP-MODE-SUPPORTED", instance.getSleepModeSupported())
        if instance.getTcpIpIcmpPropsRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TCP-IP-ICMP-PROPS-REF", "4.2.1")
        if instance.getTcpIpPropsRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TCP-IP-PROPS-REF", "4.2.1")
        if cast(ARLiteral, instance.getV2xSupported()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "V-2-X-SUPPORTED", "4.2.1")
        self.setChildElementOptionalBooleanValue(child_element, "WAKE-UP-OVER-BUS-SUPPORTED", instance.getWakeUpOverBusSupported())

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

    def writeEmptySignalMapping(self, element: ET.Element, key: str, mapping: EmptySignalMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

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

    def writeFlexrayCluster(self, element: ET.Element, cluster: FlexrayCluster):
        if cluster is not None:
            self.logger.debug("Write FlexrayCluster <%s>" % cluster.getShortName())
            child_element = ET.SubElement(element, "FLEXRAY-CLUSTER")
            self.writeIdentifiable(child_element, cluster)
            child_element = ET.SubElement(child_element, "FLEXRAY-CLUSTER-VARIANTS")
            child_element = ET.SubElement(child_element, "FLEXRAY-CLUSTER-CONDITIONAL")
            self.writeCommunicationCluster(child_element, cluster)
            if cluster.getActionPointOffset() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "ACTION-POINT-OFFSET", "4.2.1")
            if cluster.getBit() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "BIT", "4.2.1")
            if cluster.getCasRxLowMax() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CAS-RX-LOW-MAX", "4.2.1")
            if cluster.getColdStartAttempts() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "COLD-START-ATTEMPTS", "4.2.1")
            if cluster.getCycle() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CYCLE", "4.2.1")
            if cluster.getCycleCountMax() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CYCLE-COUNT-MAX", "4.2.1")
            if cluster.getDetectNitError() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "DETECT-NIT-ERROR", "4.2.1")
            if cluster.getDynamicSlotIdlePhase() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "DYNAMIC-SLOT-IDLE-PHASE", "4.2.1")
            if cluster.getIgnoreAfterTx() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "IGNORE-AFTER-TX", "4.2.1")
            if cluster.getListenNoise() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "LISTEN-NOISE", "4.2.1")
            if cluster.getMacroPerCycle() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MACRO-PER-CYCLE", "4.2.1")
            if cluster.getMacrotickDuration() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MACROTICK-DURATION", "4.2.1")
            if cluster.getMaxWithoutClockCorrectionFatal() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MAX-WITHOUT-CLOCK-CORRECTION-FATAL", "4.2.1")
            if cluster.getMaxWithoutClockCorrectionPassive() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MAX-WITHOUT-CLOCK-CORRECTION-PASSIVE", "4.2.1")
            if cluster.getMinislotActionPointOffset() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MINISLOT-ACTION-POINT-OFFSET", "4.2.1")
            if cluster.getMinislotDuration() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MINISLOT-DURATION", "4.2.1")
            if cluster.getNetworkIdleTime() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "NETWORK-IDLE-TIME", "4.2.1")
            if cluster.getNetworkManagementVectorLength() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "NETWORK-MANAGEMENT-VECTOR-LENGTH", "4.2.1")
            if cluster.getNumberOfMinislots() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "NUMBER-OF-MINISLOTS", "4.2.1")
            if cluster.getNumberOfStaticSlots() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "NUMBER-OF-STATIC-SLOTS", "4.2.1")
            if cluster.getOffsetCorrectionStart() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "OFFSET-CORRECTION-START", "4.2.1")
            if cluster.getPayloadLengthStatic() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "PAYLOAD-LENGTH-STATIC", "4.2.1")
            if cluster.getSafetyMargin() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SAFETY-MARGIN", "4.2.1")
            if cluster.getSampleClockPeriod() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SAMPLE-CLOCK-PERIOD", "4.2.1")
            if cluster.getStaticSlotDuration() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "STATIC-SLOT-DURATION", "4.2.1")
            if cluster.getSymbolWindow() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SYMBOL-WINDOW", "4.2.1")
            if cluster.getSymbolWindowActionPointOffset() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SYMBOL-WINDOW-ACTION-POINT-OFFSET", "4.2.1")
            if cluster.getSyncFrameIdCountMax() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SYNC-FRAME-ID-COUNT-MAX", "4.2.1")
            if cluster.getTranceiverStandbyDelay() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "TRANCEIVER-STANDBY-DELAY", "4.2.1")
            if cluster.getTransmissionStartSequenceDuration() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "TRANSMISSION-START-SEQUENCE-DURATION", "4.2.1")
            if cluster.getWakeupRxIdle() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "WAKEUP-RX-IDLE", "4.2.1")
            if cluster.getWakeupRxLow() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "WAKEUP-RX-LOW", "4.2.1")
            if cluster.getWakeupRxWindow() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "WAKEUP-RX-WINDOW", "4.2.1")
            if cluster.getWakeupTxActive() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "WAKEUP-TX-ACTIVE", "4.2.1")
            if cluster.getWakeupTxIdle() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "WAKEUP-TX-IDLE", "4.2.1")

    def writeFlexrayCommunicationConnector(self, element: ET.Element, connector: FlexrayCommunicationConnector):
        self.logger.debug("Write FlexrayCommunicationConnector %s" % connector.getShortName())
        self.writeCommunicationConnector(element, connector)
        self.setChildElementOptionalFloatValue(element, "NM-READY-SLEEP-TIME", connector.getNmReadySleepTime())
        self.setChildElementOptionalBooleanValue(element, "WAKE-UP-CHANNEL", connector.getWakeUpChannel())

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

    def writeFlexrayFrameTriggering(self, element: ET.Element, triggering: FlexrayFrameTriggering):
        self.logger.debug("Write FlexrayFrameTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "FLEXRAY-FRAME-TRIGGERING")
        self.writeFrameTriggering(child_element, triggering)
        self.writeFlexrayFrameTriggeringAbsolutelyScheduledTimings(child_element, triggering)
        self.setChildElementOptionalBooleanValue(child_element, "ALLOW-DYNAMIC-L-SDU-LENGTH", triggering.getAllowDynamicLSduLength())
        self.setChildElementOptionalPositiveInteger(child_element, "MESSAGE-ID", cast(Integer, triggering.getMessageId()))
        self.setChildElementOptionalBooleanValue(child_element, "PAYLOAD-PREAMBLE-INDICATOR", triggering.getPayloadPreambleIndicator())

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

    def writeFrame(self, element: ET.Element, frame: Frame):
        self.writeIdentifiable(element, frame)
        self.setChildElementOptionalIntegerValue(element, "FRAME-LENGTH", frame.getFrameLength())
        self.writePduToFrameMappings(element, frame)

    def writeFrameMapping(self, element: ET.Element, mapping: FrameMapping):
        self.writeARObject(element, mapping)
        self.writeDocumentationBlock(element, "INTRODUCTION", mapping.getIntroduction())
        self.setChildElementOptionalRefType(element, "SOURCE-FRAME-REF", mapping.getSourceFrameRef())
        self.setChildElementOptionalRefType(element, "TARGET-FRAME-REF", mapping.getTargetFrameRef())
        self.writeVariationPoint(element, mapping.getVariationPoint())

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

    def writeGateway(self, element: ET.Element, gateway: Gateway):
        self.logger.debug("Gateway %s" % gateway.getShortName())
        child_element = ET.SubElement(element, "GATEWAY")
        self.writeIdentifiable(child_element, gateway)
        self.setChildElementOptionalRefType(child_element, "ECU-REF", gateway.getEcuRef())
        self.setFrameMappings(child_element, gateway.getFrameMappings())
        self.setIPduMappings(child_element, gateway.getIPduMappings())
        self.setISignalMappings(child_element, gateway.getSignalMappings())

    def writeGeneralAnnotation(self, element: ET.Element, annotation: Annotation):
        self.setMultiLongName(element, "LABEL", annotation.getLabel())
        self.setChildElementOptionalString(element, "ANNOTATION-ORIGIN", annotation.getAnnotationOrigin())
        self.writeDocumentationBlock(element, "ANNOTATION-TEXT", annotation.getAnnotationText())

    def writeHardwareConfiguration(self, element: ET.Element, config):
        if config is not None:
            child_element = ET.SubElement(element, "HARDWARE-CONFIGURATION")
            self.writeARObject(child_element, config)
            self.setChildElementOptionalLiteral(child_element, "ADDITIONAL-INFORMATION", config.getAdditionalInformation())
            self.setChildElementOptionalLiteral(child_element, "PROCESSOR-MODE", config.getProcessorMode())
            self.setChildElementOptionalLiteral(child_element, "PROCESSOR-SPEED", config.getProcessorSpeed())

    def writeHeapUsage(self, element: ET.Element, usage):
        self.writeIdentifiable(element, usage, write_variation_point=False)
        self.writeHardwareConfiguration(element, usage.getHardwareConfiguration())
        self.setChildElementOptionalRefType(element, "HW-ELEMENT-REF", usage.getHwElementRef())
        self.writeSoftwareContext(element, usage.getSoftwareContext())
        self.writeVariationPoint(element, usage.getVariationPoint())

    def writeHwElement(self, element: ET.Element, hw_element: HwElement):
        if hw_element is not None:
            self.logger.debug("Write HwElement <%s>" % hw_element.getShortName())
            child_element = ET.SubElement(element, "HW-ELEMENT")
            self.writeHwDescriptionEntity(child_element, hw_element)
            self.writeHwElementHwNestedElementRefs(child_element, hw_element)
            self.writeHwElementHwPinGroups(child_element, hw_element)
            self.writeHwElementHwElementConnections(child_element, hw_element)

    def writeHwPortMapping(self, element: ET.Element, mapping: HwPortMapping):
        child_element = ET.SubElement(element, "HW-PORT-MAPPING")
        self.setChildElementOptionalRefType(child_element, "COMMUNICATION-CONNECTOR-REF", mapping.getCommunicationConnectorRef())
        self.setChildElementOptionalRefType(child_element, "HW-COMMUNICATION-PORT-REF", mapping.getHwCommunicationPortRef())

    def writeIPdu(self, element: ET.Element, pdu: IPdu):
        self.writePdu(element, pdu)
        self.writeContainedIPduProps(element, pdu.getContainedIPduProps())

    def writeIPduTiming(self, element: ET.Element, timing: IPduTiming):
        self.writeDescribable(element, timing)
        self.setChildElementOptionalTimeValue(element, "MINIMUM-DELAY", timing.getMinimumDelay())
        self.setTransmissionModeDeclaration(element, "TRANSMISSION-MODE-DECLARATION", timing.getTransmissionModeDeclaration())
        self.writeVariationPointCapable(element, timing)

    def writeISignal(self, element: ET.Element, signal: ISignal):
        self.logger.debug("ISignal %s" % signal.getShortName())
        child_element = ET.SubElement(element, "I-SIGNAL")
        self.writeIdentifiable(child_element, signal)
        self.writeISignalDataTransformation(child_element, signal)
        self.setChildElementOptionalLiteral(child_element, "DATA-TYPE-POLICY", signal.getDataTypePolicy())
        self.writeISignalProps(child_element, signal)
        if signal.getISignalType() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "I-SIGNAL-TYPE", "4.2.1")
        self.setChildValueSpecification(child_element, "INIT-VALUE", signal.getInitValue())
        self.setChildElementOptionalNumericalValue(child_element, "LENGTH", signal.getLength())
        self.setSwDataDefProps(child_element, "NETWORK-REPRESENTATION-PROPS", signal.getNetworkRepresentationProps())
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", signal.getSystemSignalRef())
        if signal.getTimeoutSubstitutionValue() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TIMEOUT-SUBSTITUTION-VALUE", "4.2.1")
        self.writeISignalTransformationISignalProps(child_element, signal)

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

    def writeIdentifiable(self, element: ET.Element, identifiable: Identifiable, write_variation_point: bool = True):
        self.writeMultilanguageReferrable(element, identifiable)
        self.writeIdentifiableLevel(element, identifiable, write_variation_point=write_variation_point)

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

    def writeInternalBehavior(self, element: ET.Element, behavior: InternalBehavior):
        self.writeIdentifiable(element, behavior)
        self.writeSwcInternalBehaviorParameterDataPrototypes(element, "CONSTANT-MEMORYS", behavior.getConstantMemories())
        self.writeInternalBehaviorConstantValueMappingRefs(element, behavior)
        self.writeDataTypeMappingRefs(element, behavior)
        self.writeExclusiveAreas(element, behavior)
        self.writeExclusiveAreaNestingOrders(element, behavior)
        self.writeInternalBehaviorStaticMemories(element, behavior)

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

    def writeLinCluster(self, element: ET.Element, cluster: LinCluster):
        if cluster is not None:
            self.logger.debug("LinCluster %s" % cluster.getShortName())
            child_element = ET.SubElement(element, "LIN-CLUSTER")
            self.writeIdentifiable(child_element, cluster)
            child_element = ET.SubElement(child_element, "LIN-CLUSTER-VARIANTS")
            child_element = ET.SubElement(child_element, "LIN-CLUSTER-CONDITIONAL")
            self.writeCommunicationCluster(child_element, cluster)

    def writeLinFrameTriggering(self, element: ET.Element, triggering: LinFrameTriggering):
        self.logger.debug("Write LinFrameTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "LIN-FRAME-TRIGGERING")
        self.writeFrameTriggering(child_element, triggering)
        self.setChildElementOptionalNumericalValue(child_element, "IDENTIFIER", triggering.getIdentifier())
        self.setChildElementOptionalLiteral(child_element, "LIN-CHECKSUM", triggering.getLinChecksum())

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

    def writeLinScheduleTable(self, element: ET.Element, table: LinScheduleTable):
        child_element = ET.SubElement(element, "LIN-SCHEDULE-TABLE")
        self.writeIdentifiable(child_element, table)
        self.setChildElementOptionalLiteral(child_element, "RESUME-POSITION", table.getResumePosition())
        self.setChildElementOptionalLiteral(child_element, "RUN-MODE", table.getRunMode())
        self.writeLinScheduleTableTableEntries(child_element, table)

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

    def writeLinker(self, element: ET.Element, linker: Linker):
        child_element = ET.SubElement(element, "LINKER")
        self.writeIdentifiable(child_element, linker)
        self.setChildElementOptionalLiteral(child_element, "NAME", linker.getName())
        self.setChildElementOptionalLiteral(child_element, "OPTIONS", linker.getOptions())
        self.setChildElementOptionalLiteral(child_element, "VENDOR", linker.getVendor())
        self.setChildElementOptionalLiteral(child_element, "VERSION", linker.getVersion())

    def writeMeasuredExecutionTime(self, element: ET.Element, execution_time: MeasuredExecutionTime):
        child_element = ET.SubElement(element, "MEASURED-EXECUTION-TIME")
        self.writeExecutionTime(child_element, execution_time)
        self.setMultidimensionalTime(child_element, "MAXIMUM-EXECUTION-TIME", execution_time.getMaximumExecutionTime())
        self.setMultidimensionalTime(child_element, "MINIMUM-EXECUTION-TIME", execution_time.getMinimumExecutionTime())
        self.setMultidimensionalTime(child_element, "NOMINAL-EXECUTION-TIME", execution_time.getNominalExecutionTime())

    def writeMeasuredHeapUsage(self, element: ET.Element, usage: MeasuredHeapUsage):
        child_element = ET.SubElement(element, "MEASURED-HEAP-USAGE")
        self.writeHeapUsage(child_element, usage)
        self.setChildElementOptionalPositiveInteger(child_element, "AVERAGE-MEMORY-CONSUMPTION", cast(Integer, usage.getAverageMemoryConsumption()))
        self.setChildElementOptionalPositiveInteger(child_element, "MAXIMUM-MEMORY-CONSUMPTION", cast(Integer, usage.getMaximumMemoryConsumption()))
        self.setChildElementOptionalPositiveInteger(child_element, "MINIMUM-MEMORY-CONSUMPTION", cast(Integer, usage.getMinimumMemoryConsumption()))
        self.setChildElementOptionalLiteral(child_element, "TEST-PATTERN", usage.getTestPattern())

    def writeMeasuredStackUsage(self, element: ET.Element, usage: MeasuredStackUsage):
        if usage is not None:
            child_element = ET.SubElement(element, "MEASURED-STACK-USAGE")
            self.writeStackUsage(child_element, usage)
            self.setChildElementOptionalPositiveInteger(child_element, "AVERAGE-MEMORY-CONSUMPTION", cast(Integer, usage.getAverageMemoryConsumption()))
            self.setChildElementOptionalPositiveInteger(child_element, "MAXIMUM-MEMORY-CONSUMPTION", cast(Integer, usage.getMaximumMemoryConsumption()))
            self.setChildElementOptionalPositiveInteger(child_element, "MINIMUM-MEMORY-CONSUMPTION", cast(Integer, usage.getMinimumMemoryConsumption()))
            self.setChildElementOptionalLiteral(child_element, "TEST-PATTERN", usage.getTestPattern())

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

    def writeModeDeclarationGroupPrototype(self, element: ET.Element, prototype: ModeDeclarationGroupPrototype):
        child_element = ET.SubElement(element, "MODE-DECLARATION-GROUP-PROTOTYPE")
        self.writeIdentifiable(child_element, prototype)
        self.setChildElementOptionalEnumValue(child_element, "SW-CALIBRATION-ACCESS", prototype.getSwCalibrationAccess())
        self.setChildElementOptionalRefType(child_element, "TYPE-TREF", prototype.getTypeTRef())

    def writeModeSwitchPoint(self, element: ET.Element, point: ModeSwitchPoint):
        if point is not None:
            child_element = ET.SubElement(element, "MODE-SWITCH-POINT")
            self.writeAbstractAccessPoint(child_element, point)
            self.writeModeSwitchPointModeGroupIRef(child_element, point)

    def writeModeSwitchedAckEvent(self, element: ET.Element, event: ModeSwitchedAckEvent):
        if event is not None:
            child_element = ET.SubElement(element, "MODE-SWITCHED-ACK-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setChildElementOptionalRefType(child_element, "EVENT-SOURCE-REF", event.getEventSourceRef())

    def writeModification(self, element: ET.Element, modification: Modification):
        if modification is not None:
            child_element = ET.SubElement(element, "MODIFICATION")
            self.setMultiLanguageOverviewParagraph(child_element, "CHANGE", modification.getChange())
            self.setMultiLanguageOverviewParagraph(child_element, "REASON", modification.getReason())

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

    def writeMultiplexedPart(self, element: ET.Element, part: MultiplexedPart):
        self.writeARObject(element, part)
        self.writeMultiplexedPartSegmentPositions(element, part)

    def writeNmPdu(self, element: ET.Element, pdu: NmPdu):
        self.logger.debug("Write NmPdu <%s>" % pdu.getShortName())
        child_element = ET.SubElement(element, "NM-PDU")
        self.writePdu(child_element, pdu)
        self.writeNmPduISignalToIPduMappings(child_element, pdu)
        self.setChildElementOptionalBooleanValue(child_element, "NM-DATA-INFORMATION", pdu.getNmDataInformation())
        self.setChildElementOptionalBooleanValue(child_element, "NM-VOTE-INFORMATION", pdu.getNmVoteInformation())
        self.setChildElementOptionalIntegerValue(child_element, "UNUSED-BIT-PATTERN", pdu.getUnusedBitPattern())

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
        if needs.getSelectBlockForFirstInitAll() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SELECT-BLOCK-FOR-FIRST-INIT-ALL", "4.2.1")
        self.setChildElementOptionalBooleanValue(child_element, "STORE-AT-SHUTDOWN", needs.getStoreAtShutdown())
        self.setChildElementOptionalBooleanValue(child_element, "STORE-CYCLIC", needs.getStoreCyclic())
        self.setChildElementOptionalBooleanValue(child_element, "STORE-EMERGENCY", needs.getStoreEmergency())
        self.setChildElementOptionalBooleanValue(child_element, "STORE-IMMEDIATE", needs.getStoreImmediate())
        if needs.getStoreOnChange() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "STORE-ON-CHANGE", "4.2.1")
        self.setChildElementOptionalBooleanValue(child_element, "USE-AUTO-VALIDATION-AT-SHUT-DOWN", needs.getUseAutoValidationAtShutDown())
        self.setChildElementOptionalBooleanValue(child_element, "USE-CRC-COMP-MECHANISM", needs.getUseCRCCompMechanism())
        self.setChildElementOptionalBooleanValue(child_element, "WRITE-ONLY-ONCE", needs.getWriteOnlyOnce())
        self.setChildElementOptionalBooleanValue(child_element, "WRITE-VERIFICATION", needs.getWriteVerification())
        self.setChildElementOptionalPositiveInteger(child_element, "WRITING-FREQUENCY", cast(Integer, needs.getWritingFrequency()))
        self.setChildElementOptionalLiteral(child_element, "WRITING-PRIORITY", needs.getWritingPriority())

    def writeOperationInvokedEvent(self, element: ET.Element, event: OperationInvokedEvent):
        if event is not None:
            child_element = ET.SubElement(element, "OPERATION-INVOKED-EVENT")
            self.writeRTEEvent(child_element, event)
            self.setPOperationInAtomicSwcInstanceRef(child_element, "OPERATION-IREF", event.getOperationIRef())

    def writePPortPrototype(self, ports_tag: ET.Element, prototype: PPortPrototype):
        prototype_tag = ET.SubElement(ports_tag, "P-PORT-PROTOTYPE")
        self.writeIdentifiable(prototype_tag, prototype)
        self.logger.debug("write PPortPrototype %s" % prototype.getShortName())
        self.setAbstractProvidedPortPrototype(prototype_tag, prototype)
        self.setChildElementOptionalRefType(prototype_tag, "PROVIDED-INTERFACE-TREF", prototype.getProvidedInterfaceTRef())
        self.setPortPrototype(prototype_tag, prototype)

    def writePerInstanceMemorySize(self, element: ET.Element, value: PerInstanceMemorySize):
        child_element = ET.SubElement(element, "PER-INSTANCE-MEMORY-SIZE")
        self.writeARObject(child_element, value)
        self.setChildElementOptionalPositiveInteger(child_element, "ALIGNMENT", cast(Integer, value.getAlignment()))
        self.setChildElementOptionalRefType(child_element, "PER-INSTANCE-MEMORY-REF", value.getPerInstanceMemoryRef())
        self.setChildElementOptionalPositiveInteger(child_element, "SIZE", cast(Integer, value.getSize()))
        self.writeVariationPoint(child_element, value.getVariationPoint())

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

    def writePhysicalChannel(self, element: ET.Element, channel: PhysicalChannel):
        self.writeIdentifiable(element, channel)
        self.writePhysicalChannelCommConnectorRefs(element, channel)
        self.writePhysicalChannelFrameTriggerings(element, channel)
        self.writePhysicalChannelISignalTriggerings(element, channel)
        self.logger.warning("%s is marked removed in %s; not written", "MANAGED-PHYSICAL-CHANNEL-REFS", "4.2.1")
        self.writePhysicalChannelPduTriggerings(element, channel)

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

    def writePortInterface(self, element: ET.Element, port_interface: PortInterface):
        self.writeIdentifiable(element, port_interface)
        self.setChildElementOptionalBooleanValue(element, "IS-SERVICE", port_interface.getIsService())
        self.setChildElementOptionalLiteral(element, "SERVICE-KIND", port_interface.getServiceKind())

    def writeQueuedReceiverComSpec(self, element: ET.Element, com_spec: QueuedReceiverComSpec):
        child_element = ET.SubElement(element, "QUEUED-RECEIVER-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        self.writeReceiverComSpec(child_element, com_spec)
        self.setChildElementOptionalPositiveInteger(child_element, "QUEUE-LENGTH", cast(Integer, com_spec.getQueueLength()))

    def writeRPortPrototype(self, ports_tag: ET.Element, prototype: RPortPrototype):
        self.logger.debug("write RPortPrototype %s" % prototype.getShortName())
        prototype_tag = ET.SubElement(ports_tag, "R-PORT-PROTOTYPE")
        self.writeIdentifiable(prototype_tag, prototype)
        self.setAbstractRequiredPortPrototype(prototype_tag, prototype)
        if prototype.getMayBeUnconnected() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAY-BE-UNCONNECTED", "4.2.1")
        self.setChildElementOptionalRefType(prototype_tag, "REQUIRED-INTERFACE-TREF", prototype.getRequiredInterfaceTRef())
        self.setPortPrototype(prototype_tag, prototype)

    def writeRTEEvent(self, element: ET.Element, event: RTEEvent):
        self.writeAbstractEvent(element, event)
        irefs = event.getDisabledModeIRefs()
        if len(irefs) > 0:
            child_element = ET.SubElement(element, "DISABLED-MODE-IREFS")
            for iref in irefs:
                self.setRModeInAtomicSwcInstanceRef(child_element, "DISABLED-MODE-IREF", iref)
        self.setChildElementOptionalRefType(element, "START-ON-EVENT-REF", event.getStartOnEventRef())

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
        if com_spec.getReceptionProps() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RECEPTION-PROPS", "4.2.1")
        self.writeReceiverReplaceWith(element, "REPLACE-WITH", com_spec.getReplaceWith())
        self.setChildElementOptionalPositiveInteger(element, "SYNC-COUNTER-INIT", com_spec.getSyncCounterInit())
        self.writeTransformationComSpecPropss(element, com_spec.getTransformationComSpecProps())
        self.setChildElementOptionalBooleanValue(element, "USES-END-TO-END-PROTECTION", com_spec.getUsesEndToEndProtection())

    def writeRoughEstimateHeapUsage(self, element: ET.Element, usage: RoughEstimateHeapUsage):
        child_element = ET.SubElement(element, "ROUGH-ESTIMATE-HEAP-USAGE")
        self.writeHeapUsage(child_element, usage)
        self.setChildElementOptionalPositiveInteger(child_element, "MEMORY-CONSUMPTION", cast(Integer, usage.getMemoryConsumption()))

    def writeRoughEstimateOfExecutionTime(self, element: ET.Element, execution_time: RoughEstimateOfExecutionTime):
        child_element = ET.SubElement(element, "ROUGH-ESTIMATE-OF-EXECUTION-TIME")
        self.writeExecutionTime(child_element, execution_time)
        self.setChildElementOptionalLiteral(child_element, "ADDITIONAL-INFORMATION", execution_time.getAdditionalInformation())
        self.setMultidimensionalTime(child_element, "ESTIMATED-EXECUTION-TIME", execution_time.getEstimatedExecutionTime())

    def writeRoughEstimateStackUsage(self, element: ET.Element, usage: RoughEstimateStackUsage):
        if usage is not None:
            child_element = ET.SubElement(element, "ROUGH-ESTIMATE-STACK-USAGE")
            self.writeStackUsage(child_element, usage)
            self.setChildElementOptionalPositiveInteger(child_element, "MEMORY-CONSUMPTION", cast(Integer, usage.getMemoryConsumption()))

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

    def writeSenderRecRecordTypeMapping(self, element: ET.Element, mapping: SenderRecRecordTypeMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "SENDER-REC-RECORD-TYPE-MAPPING")
            self.writeSenderRecCompositeTypeMapping(child_element, mapping)
            self.writeSenderRecArrayTypeMappingRecordElementMapping(child_element, mapping)

    def writeSenderReceiverAnnotation(self, element: ET.Element, annotation: SenderReceiverAnnotation):
        if isinstance(annotation, ReceiverAnnotation):
            self.logger.warning("%s is marked removed in %s; not written", "RECEIVER-ANNOTATION", "4.2.1")

    def writeSenderReceiverInterface(self, element: ET.Element, sr_interface: SenderReceiverInterface):
        self.logger.debug("writeSenderReceiverInterface %s" % sr_interface.getShortName())
        child_element = ET.SubElement(element, "SENDER-RECEIVER-INTERFACE")
        self.writePortInterface(child_element, sr_interface)
        self.writeSenderReceiverInterfaceDataElements(child_element, sr_interface)
        self.writeSenderReceiverInterfaceInvalidationPolicies(child_element, sr_interface)
        self.logger.warning("%s is marked removed in %s; not written", "META-DATA-ITEM-SETS", "4.2.1")

    def writeSenderReceiverToSignalGroupMapping(self, element: ET.Element, mapping: SenderReceiverToSignalGroupMapping):
        child_element = ET.SubElement(element, "SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING")
        self.writeDataMapping(child_element, mapping)
        self.setVariableDataPrototypeInSystemInstanceRef(child_element, "DATA-ELEMENT-IREF", mapping.getDataElementIRef())
        self.setChildElementOptionalRefType(child_element, "SIGNAL-GROUP-REF", mapping.getSignalGroupRef())
        self.writeSenderReceiverToSignalGroupMappingTypeMapping(child_element, mapping)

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

    def writeSequenceCounterMapping(self, element: ET.Element, key: str, mapping: SequenceCounterMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, mapping)
            self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", mapping.getSystemSignal())

    def writeServerComSpec(self, element: ET.Element, com_spec: ServerComSpec):
        child_element = ET.SubElement(element, "SERVER-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        self.setChildElementOptionalRefType(child_element, "OPERATION-REF", com_spec.getOperationRef())
        self.setChildElementOptionalPositiveInteger(child_element, "QUEUE-LENGTH", cast(Integer, com_spec.getQueueLength()))
        self.writeServerComSpecTransformationComSpecProps(child_element, com_spec)

    def writeSimulatedExecutionTime(self, element: ET.Element, execution_time: SimulatedExecutionTime):
        child_element = ET.SubElement(element, "SIMULATED-EXECUTION-TIME")
        self.writeExecutionTime(child_element, execution_time)
        self.setMultidimensionalTime(child_element, "MAXIMUM-EXECUTION-TIME", execution_time.getMaximumExecutionTime())
        self.setMultidimensionalTime(child_element, "MINIMUM-EXECUTION-TIME", execution_time.getMinimumExecutionTime())
        self.setMultidimensionalTime(child_element, "NOMINAL-EXECUTION-TIME", execution_time.getNominalExecutionTime())

    def writeSoftwareContext(self, element: ET.Element, context):
        if context is not None:
            child_element = ET.SubElement(element, "SOFTWARE-CONTEXT")
            self.writeARObject(child_element, context)
            self.setChildElementOptionalLiteral(child_element, "INPUT", context.getInput())
            self.setChildElementOptionalLiteral(child_element, "STATE", context.getState())

    def writeStackUsage(self, element: ET.Element, usage: StackUsage):
        self.logger.debug("Write StackUsage %s" % usage.getShortName())
        self.writeIdentifiable(element, usage, write_variation_point=False)
        self.setChildElementOptionalRefType(element, "EXECUTABLE-ENTITY-REF", usage.getExecutableEntityRef())
        self.writeHardwareConfiguration(element, usage.getHardwareConfiguration())
        self.setChildElementOptionalRefType(element, "HW-ELEMENT-REF", usage.getHwElementRef())
        self.writeSoftwareContext(element, usage.getSoftwareContext())
        self.writeVariationPoint(element, usage.getVariationPoint())

    def writeSupervisedEntityNeeds(self, element: ET.Element, needs: SupervisedEntityNeeds):
        child_element = ET.SubElement(element, "SUPERVISED-ENTITY-NEEDS")
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalBooleanValue(child_element, "ACTIVATE-AT-START", needs.getActivateAtStart())
        refs = needs.getCheckpointsRefs()
        if len(refs) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "CHECKPOINTSS", "4.2.1")
        self.setChildElementOptionalBooleanValue(child_element, "ENABLE-DEACTIVATION", needs.getEnableDeactivation())
        self.setChildElementOptionalTimeValue(child_element, "EXPECTED-ALIVE-CYCLE", needs.getExpectedAliveCycle())
        self.setChildElementOptionalTimeValue(child_element, "MAX-ALIVE-CYCLE", needs.getMaxAliveCycle())
        self.setChildElementOptionalTimeValue(child_element, "MIN-ALIVE-CYCLE", needs.getMinAliveCycle())
        self.setChildElementOptionalPositiveInteger(child_element, "TOLERATED-FAILED-CYCLES", cast(Integer, needs.getToleratedFailedCycles()))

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

    def writeSwRecordLayout(self, element: ET.Element, layout: SwRecordLayout):
        self.logger.debug("writeSwRecordLayout %s" % layout.getShortName())
        child_element = ET.SubElement(element, "SW-RECORD-LAYOUT")
        self.writeIdentifiable(child_element, layout)
        self.setSwRecordLayoutGroup(child_element, "SW-RECORD-LAYOUT-GROUP", layout.getSwRecordLayoutGroup())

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

    def writeSwcToEcuMappingConstraint(self, element: ET.Element, constraint: SwcToEcuMappingConstraint):
        self.writeMappingConstraint(element, constraint)
        self.setComponentInSystemInstanceRef(element, "COMPONENT-IREF", constraint.getComponentIRef())
        ecu_instance_refs = constraint.getEcuInstanceRefs()
        if len(ecu_instance_refs) > 0:
            refs_tag = ET.SubElement(element, "ECU-INSTANCE-REFS")
            for ecu_instance_ref in ecu_instance_refs:
                self.setChildElementOptionalRefType(refs_tag, "ECU-INSTANCE-REF", ecu_instance_ref)
        self.setChildElementOptionalEnumValue(element, "SWC-TO-ECU-MAPPING-CONSTRAINT-TYPE", constraint.getSwcToEcuMappingConstraintType())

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

    def writeSwcToSwcOperationArguments(self, element: ET.Element, arguments: SwcToSwcOperationArguments):
        child_element = ET.SubElement(element, "SWC-TO-SWC-OPERATION-ARGUMENTS")
        self.writeARObject(child_element, arguments)
        self.setChildElementOptionalLiteral(child_element, "DIRECTION", arguments.getDirection())
        irefs = arguments.getOperationIRefs()
        if len(irefs) > 0:
            irefs_tag = ET.SubElement(child_element, "OPERATION-IREFS")
            for iref in irefs:
                self.setOperationInSystemInstanceRef(irefs_tag, "OPERATION-IREF", iref)

    def writeSwcToSwcSignal(self, element: ET.Element, signal: SwcToSwcSignal):
        child_element = ET.SubElement(element, "SWC-TO-SWC-SIGNAL")
        self.writeARObject(child_element, signal)
        irefs = signal.getDataElementIRefs()
        if len(irefs) > 0:
            irefs_tag = ET.SubElement(child_element, "DATA-ELEMENT-IREFS")
            for iref in irefs:
                self.setVariableDataPrototypeInSystemInstanceRef(irefs_tag, "DATA-ELEMENT-IREF", iref)

    def writeSystem(self, element: ET.Element, system: System):
        self.logger.debug("Write System %s" % system.getShortName())
        child_element = ET.SubElement(element, "SYSTEM")
        self.writeARElement(child_element, cast(ARElement, system))
        self.writeSystemDocumentations(child_element, system)
        self.writeSystemClientIdDefinitionSetRefs(child_element, system)
        self.setChildElementOptionalEnumValue(child_element, "CONTAINER-I-PDU-HEADER-BYTE-ORDER", system.getContainerIPduHeaderByteOrder())
        self.setChildElementOptionalRevisionLabelString(child_element, "ECU-EXTRACT-VERSION", system.getEcuExtractVersion())
        self.writeSystemFibexElementRefs(child_element, system)
        self.logger.warning("%s is marked removed in %s; not written", "INTERPOLATION-ROUTINE-MAPPING-SET-REFS", "4.2.1")
        self.logger.warning("%s is marked removed in %s; not written", "J-1939-SHARED-ADDRESS-CLUSTERS", "4.2.1")
        self.writeSystemMappings(child_element, system)
        self.setChildElementOptionalPositiveInteger(child_element, "PNC-VECTOR-LENGTH", cast(Integer, system.getPncVectorLength()))
        self.setChildElementOptionalPositiveInteger(child_element, "PNC-VECTOR-OFFSET", cast(Integer, system.getPncVectorOffset()))
        self.writeRootSwCompositionPrototype(child_element, system)
        self.logger.warning("%s is marked removed in %s; not written", "SW-CLUSTERS", "4.2.1")
        self.setChildElementOptionalRevisionLabelString(child_element, "SYSTEM-VERSION", system.getSystemVersion())

    def writeSystemMapping(self, element: ET.Element, mapping: SystemMapping):
        self.logger.debug("Write SystemMapping <%s>" % mapping.getShortName())
        child_element = ET.SubElement(element, "SYSTEM-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "APP-OS-TASK-PROXY-TO-ECU-TASK-PROXY-MAPPINGS", "4.2.1")
        self.logger.warning("%s is marked removed in %s; not written", "APPLICATION-PARTITION-TO-ECU-PARTITION-MAPPINGS", "4.2.1")
        self.logger.warning("%s is marked removed in %s; not written", "COM-MANAGEMENT-MAPPINGS", "4.2.1")
        self.logger.warning("%s is marked removed in %s; not written", "CRYPTO-SERVICE-MAPPINGS", "4.2.1")
        self.writeSystemMappingDataMappings(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "DDS-I-SIGNAL-TO-TOPIC-MAPPINGS", "4.2.1")
        self.writeSystemMappingEcuResourceMappings(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "J-1939-CONTROLLER-APPLICATION-TO-J-1939-NM-NODE-MAPPINGS", "4.2.1")
        self.writeSystemMappingMappingConstraints(child_element, mapping)
        self.writeSystemMappingPncMappings(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "PORT-ELEMENT-TO-COM-RESOURCE-MAPPINGS", "4.2.1")
        self.writeSystemMappingResourceEstimations(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "RESOURCE-TO-APPLICATION-PARTITION-MAPPINGS", "4.2.1")
        self.logger.warning("%s is marked removed in %s; not written", "RTE-EVENT-SEPARATIONS", "4.2.1")
        self.logger.warning("%s is marked removed in %s; not written", "RTE-EVENT-TO-OS-TASK-PROXY-MAPPINGS", "4.2.1")
        self.writeSystemMappingSignalPathConstraints(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "SOFTWARE-CLUSTER-TO-APPLICATION-PARTITION-MAPPINGS", "4.2.1")
        self.logger.warning("%s is marked removed in %s; not written", "SOFTWARE-CLUSTER-TO-RESOURCE-MAPPINGS", "4.2.1")
        self.logger.warning("%s is marked removed in %s; not written", "SW-CLUSTER-MAPPINGS", "4.2.1")
        self.writeSystemMappingSwImplMappings(child_element, mapping)
        self.writeSystemMappingSwMappings(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "SWC-TO-APPLICATION-PARTITION-MAPPINGS", "4.2.1")
        self.logger.warning("%s is marked removed in %s; not written", "SYSTEM-SIGNAL-GROUP-TO-COM-RESOURCE-MAPPINGS", "4.2.1")
        self.logger.warning("%s is marked removed in %s; not written", "SYSTEM-SIGNAL-TO-COM-RESOURCE-MAPPINGS", "4.2.1")

    def writeSystemSignal(self, element: ET.Element, signal: SystemSignal):
        self.logger.debug("SystemSignal %s" % signal.getShortName())
        child_element = ET.SubElement(element, "SYSTEM-SIGNAL")
        self.writeIdentifiable(child_element, signal)
        self.setChildElementOptionalBooleanValue(child_element, "DYNAMIC-LENGTH", signal.getDynamicLength())
        self.setSwDataDefProps(child_element, "PHYSICAL-PROPS", signal.getPhysicalProps())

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

    def writeTimingEvent(self, element: ET.Element, event: TimingEvent):
        if event is not None:
            child_element = ET.SubElement(element, "TIMING-EVENT")
            self.writeRTEEvent(child_element, event)
            if event.getOffset() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "OFFSET", "4.2.1")
            self.setChildElementOptionalTimeValue(child_element, "PERIOD", event.getPeriod())

    def writeTransmissionAcknowledgementRequest(self, element: ET.Element, acknowledge: Optional[TransmissionAcknowledgementRequest]):
        if acknowledge is not None:
            child_element = ET.SubElement(element, "TRANSMISSION-ACKNOWLEDGE")
            self.writeARObject(child_element, acknowledge)
            self.setChildElementOptionalTimeValue(child_element, "TIMEOUT", acknowledge.getTimeout())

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

    def writeWorstCaseHeapUsage(self, element: ET.Element, usage: WorstCaseHeapUsage):
        child_element = ET.SubElement(element, "WORST-CASE-HEAP-USAGE")
        self.writeHeapUsage(child_element, usage)
        self.setChildElementOptionalPositiveInteger(child_element, "MEMORY-CONSUMPTION", cast(Integer, usage.getMemoryConsumption()))

    def writeWorstCaseStackUsage(self, element: ET.Element, usage: WorstCaseStackUsage):
        if usage is not None:
            child_element = ET.SubElement(element, "WORST-CASE-STACK-USAGE")
            self.writeStackUsage(child_element, usage)
            self.setChildElementOptionalPositiveInteger(child_element, "MEMORY-CONSUMPTION", cast(Integer, usage.getMemoryConsumption()))

    # END GENERATED VERSION OVERRIDES
