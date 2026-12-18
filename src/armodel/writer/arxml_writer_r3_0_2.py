"""AUTOSAR 3.0.2 writer."""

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
    Unit,
    UnitGroup,
    VariationPointCapable,
    WorstCaseHeapUsage,
    WorstCaseStackUsage,
    Xfile,
    cast,
)


class ARXMLWriterR3_0_2(ARXMLWriter):
    """Writer for AUTOSAR 3.0.2.

    Generated from the 3.0.2 XSD by scripts/generate_version_writer_overrides.py.
    """

    # BEGIN GENERATED VERSION OVERRIDES

    PACKAGE_ELEMENT_CLASSES = frozenset((
        'BswImplementation',
        'BswModuleDescription',
        'BswModuleEntry',
        'CanCluster',
        'ClientServerInterface',
        'CompuMethod',
        'ConstantSpecification',
        'DataConstr',
        'DcmIPdu',
        'EcuInstance',
        'Gateway',
        'ISignal',
        'LinCluster',
        'ModeDeclarationGroup',
        'NPdu',
        'NmPdu',
        'PhysicalDimension',
        'SenderReceiverInterface',
        'SwAddrMethod',
        'SwBaseType',
        'SwRecordLayout',
        'SwcImplementation',
        'System',
        'SystemSignal',
        'Unit',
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
        if base_type_definition.getNativeDeclaration() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "NATIVE-DECLARATION", "3.0.2")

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
            if timing.getTimeOffset() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "TIME-OFFSET", "3.0.2")
            if timing.getTimePeriod() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "TIME-PERIOD", "3.0.2")

    def setEventControlledTiming(self, element: ET.Element, key: str, timing: Optional[EventControlledTiming]):
        if timing is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, timing)
            if timing.getNumberOfRepetitions() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "NUMBER-OF-REPETITIONS", "3.0.2")
            if timing.getRepetitionPeriod() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "REPETITION-PERIOD", "3.0.2")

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
            if indexed.getApplicationArrayElementRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "APPLICATION-ARRAY-ELEMENT-REF", "3.0.2")
            if indexed.getImplementationArrayElementRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "IMPLEMENTATION-ARRAY-ELEMENT-REF", "3.0.2")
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
                self.logger.warning("%s is marked removed in %s; not written", "SCALE-CONSTRS", "3.0.2")
            if constrs.getMaxGradient() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MAX-GRADIENT", "3.0.2")
            if constrs.getMaxDiff() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MAX-DIFF", "3.0.2")
            if constrs.getMonotony() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MONOTONY", "3.0.2")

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
                self.logger.warning("%s is marked removed in %s; not written", "SCALE-CONSTRS", "3.0.2")
            if constrs.getMaxGradient() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MAX-GRADIENT", "3.0.2")
            if constrs.getMaxDiff() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MAX-DIFF", "3.0.2")
            if constrs.getMonotony() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MONOTONY", "3.0.2")
            if constrs.getUnitRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "UNIT-REF", "3.0.2")

    def setPortPrototype(self, element: ET.Element, prototype: PortPrototype):
        client_server_annotations = prototype.getClientServerAnnotations()
        if len(client_server_annotations) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "CLIENT-SERVER-ANNOTATIONS", "3.0.2")
        delegated_port_annotation = prototype.getDelegatedPortAnnotation()
        if delegated_port_annotation is not None:
            self.writeDelegatedPortAnnotation(element, delegated_port_annotation)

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
                self.logger.warning("%s is marked removed in %s; not written", "SDX-REF", "3.0.2")
                self.logger.warning("%s is marked removed in %s; not written", "SDXF", "3.0.2")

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
        if props.getSharedAxisTypeRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SHARED-AXIS-TYPE-REF", "3.0.2")
        if props.getSwAxisIndex() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SW-AXIS-INDEX", "3.0.2")
        self.writeSwCalprmRefProxyContent(child_element, props.getSwCalprmRef())

    def setSwAxisIndividual(self, element: ET.Element, props: SwAxisIndividual):
        child_element = ET.SubElement(element, "SW-AXIS-INDIVIDUAL")
        self.writeARObject(child_element, props)
        self.writeSwCalprmAxisTypeProps(child_element, props)
        if props.getInputVariableTypeRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "INPUT-VARIABLE-TYPE-REF", "3.0.2")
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
            self.logger.warning("%s is marked removed in %s; not written", "SW-DATA-DEF-PROPS-VARIANTS", "3.0.2")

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
            if group.getShortLabel() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SHORT-LABEL", "3.0.2")
            if group.getCategory() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CATEGORY", "3.0.2")
            if group.getDesc() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "DESC", "3.0.2")
            self.setChildElementOptionalLiteral(child_element, "SW-RECORD-LAYOUT-GROUP-AXIS", group.getSwRecordLayoutGroupAxis())
            self.setChildElementOptionalLiteral(child_element, "SW-RECORD-LAYOUT-GROUP-INDEX", group.getSwRecordLayoutGroupIndex())
            if group.getSwGenericAxisParamTypeRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SW-GENERIC-AXIS-PARAM-TYPE-REF", "3.0.2")
            self.setChildElementOptionalLiteral(child_element, "SW-RECORD-LAYOUT-GROUP-FROM", group.getSwRecordLayoutGroupFrom())
            self.setChildElementOptionalLiteral(child_element, "SW-RECORD-LAYOUT-GROUP-TO", group.getSwRecordLayoutGroupTo())
            self.setChildElementOptionalIntegerValue(child_element, "SW-RECORD-LAYOUT-GROUP-STEP", group.getSwRecordLayoutGroupStep())
            self.setChildElementOptionalLiteral(child_element, "SW-RECORD-LAYOUT-COMPONENT", group.getSwRecordLayoutComponent())
            self.writeSwRecordLayoutGroupSwRecordLayoutGroupContentType(child_element, group)

    def setSwRecordLayoutV(self, element: ET.Element, key: str, layout_v: SwRecordLayoutV):
        if layout_v is not None:
            child_element = ET.SubElement(element, key)
            self.writeARObject(child_element, layout_v)
            if layout_v.getShortLabel() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SHORT-LABEL", "3.0.2")
            if layout_v.getCategory() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "CATEGORY", "3.0.2")
            if layout_v.getDesc() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "DESC", "3.0.2")
            self.setChildElementOptionalRefType(child_element, "BASE-TYPE-REF", layout_v.getBaseTypeRef())
            self.setChildElementOptionalAxisIndexType(child_element, "SW-RECORD-LAYOUT-V-AXIS", layout_v.getSwRecordLayoutVAxis())
            self.setChildElementOptionalNameToken(child_element, "SW-RECORD-LAYOUT-V-PROP", layout_v.getSwRecordLayoutVProp())
            self.setChildElementOptionalNameTokens(child_element, "SW-RECORD-LAYOUT-V-INDEX", layout_v.getSwRecordLayoutVIndex())
            if layout_v.getSwGenericAxisParamTypeRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SW-GENERIC-AXIS-PARAM-TYPE-REF", "3.0.2")
            self.setChildElementOptionalIntegerValue(child_element, "SW-RECORD-LAYOUT-V-FIX-VALUE", layout_v.getSwRecordLayoutVFixValue())

    def setSwServiceArg(self, element: ET.Element, key: str, arg: Optional[SwServiceArg]):
        if arg is not None:
            self.logger.debug("Set SwServiceArg <%s>" % arg.getShortName())
            child_element = ET.SubElement(element, key)
            self.writeIdentifiable(child_element, arg, write_variation_point=False)
            if arg.getDirection() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "DIRECTION", "3.0.2")
            self.setValueList(child_element, "SW-ARRAYSIZE", arg.getSwArraysize())
            self.setSwDataDefProps(child_element, "SW-DATA-DEF-PROPS", arg.getSwDataDefProps())
            self.writeVariationPointCapable(child_element, arg)

    def setSwTextProps(self, element: ET.Element, props: Optional[SwTextProps]):
        if props is not None:
            child_element = ET.SubElement(element, "SW-TEXT-PROPS")
            self.writeARObject(child_element, props)
            if props.getArraySizeSemantics() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "ARRAY-SIZE-SEMANTICS", "3.0.2")
            self.setChildElementOptionalIntegerValue(child_element, "SW-MAX-TEXT-SIZE", props.getSwMaxTextSize())
            if props.getBaseTypeRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "BASE-TYPE-REF", "3.0.2")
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
                self.logger.warning("%s is marked removed in %s; not written", "MODE-DRIVEN-FALSE-CONDITIONS", "3.0.2")
            true_conditions = decl.getModeDrivenTrueConditions()
            if len(true_conditions) > 0:
                self.logger.warning("%s is marked removed in %s; not written", "MODE-DRIVEN-TRUE-CONDITIONS", "3.0.2")
            self.setTransmissionModeConditions(child_element, "TRANSMISSION-MODE-CONDITIONS", decl.getTransmissionModeConditions())
            self.setTransmissionModeTiming(child_element, "TRANSMISSION-MODE-FALSE-TIMING", decl.getTransmissionModeFalseTiming())
            if decl.getTransmissionModeTrueTiming() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "TRANSMISSION-MODE-TRUE-TIMING", "3.0.2")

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
            self.logger.warning("%s is marked removed in %s; not written", "CONTEXT-LIMITATION-REFS", "3.0.2")
        self.setChildElementOptionalRefType(element, "STARTS-ON-EVENT-REF", event.getStartsOnEventRef())

    def writeBswImplementation(self, element: ET.Element, impl: BswImplementation):
        self.logger.debug("writeBswModuleDescription %s" % impl.getShortName())
        child_element = ET.SubElement(element, "BSW-IMPLEMENTATION")
        self.writeImplementation(child_element, impl)
        if impl.getArReleaseVersion() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "AR-RELEASE-VERSION", "3.0.2")
        self.setChildElementOptionalRefType(child_element, "BEHAVIOR-REF", impl.getBehaviorRef())
        debug_info_value = impl.getDebugInfo()
        if debug_info_value is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DEBUG-INFOS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "PRECONFIGURED-CONFIGURATION-REFS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "RECOMMENDED-CONFIGURATION-REFS", "3.0.2")
        self.setChildElementOptionalLiteral(child_element, "VENDOR-API-INFIX", impl.getVendorApiInfix())
        self.logger.warning("%s is marked removed in %s; not written", "VENDOR-SPECIFIC-MODULE-DEF-REFS", "3.0.2")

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
        self.logger.warning("%s is marked removed in %s; not written", "EXPECTED-ENTRYS", "3.0.2")
        self.setChildElementOptionalNumericalValue(child_element, "MODULE-ID", desc.getModuleId())
        self.logger.warning("%s is marked removed in %s; not written", "BSW-MODULE-DOCUMENTATIONS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "PROVIDED-ENTRYS", "3.0.2")
        self.writeBswModuleDescriptionBswModuleDependencies(child_element, desc)
        self.logger.warning("%s is marked removed in %s; not written", "PROVIDED-MODE-GROUPS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "REQUIRED-MODE-GROUPS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "RELEASED-TRIGGERS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "REQUIRED-TRIGGERS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "PROVIDED-CLIENT-SERVER-ENTRYS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "REQUIRED-CLIENT-SERVER-ENTRYS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "PROVIDED-DATAS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "REQUIRED-DATAS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "INTERNAL-BEHAVIORS", "3.0.2")

    def writeBswModuleEntity(self, element: ET.Element, entity: BswModuleEntity):
        self.writeExecutableEntity(element, entity)
        self.logger.warning("%s is marked removed in %s; not written", "ACCESSED-MODE-GROUPS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "ACTIVATION-POINTS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "CALL-POINTS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "DATA-RECEIVE-POINTS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "DATA-SEND-POINTS", "3.0.2")
        self.setChildElementOptionalRefType(element, "IMPLEMENTED-ENTRY-REF", entity.implementedEntryRef)
        self.logger.warning("%s is marked removed in %s; not written", "ISSUED-TRIGGERS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "MANAGED-MODE-GROUPS", "3.0.2")
        if entity.getSchedulerNamePrefixRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SCHEDULER-NAME-PREFIX-REF", "3.0.2")

    def writeBswModuleEntry(self, element: ET.Element, entry: BswModuleEntry):
        self.logger.debug("writeBswModuleDescription %s" % entry.getShortName())
        child_element = ET.SubElement(element, "BSW-MODULE-ENTRY")
        self.writeIdentifiable(child_element, entry)
        if entry.getFunctionPrototypeEmitter() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "FUNCTION-PROTOTYPE-EMITTER", "3.0.2")
        self.setChildElementOptionalNumericalValue(child_element, "SERVICE-ID", entry.getServiceId())
        if entry.getRole() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ROLE", "3.0.2")
        if entry.getIsReentrant() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "IS-REENTRANT", "3.0.2")
        self.setChildElementOptionalBooleanValue(child_element, "IS-SYNCHRONOUS", entry.getIsSynchronous())
        self.setChildElementOptionalLiteral(child_element, "CALL-TYPE", entry.getCallType())
        self.setChildElementOptionalLiteral(child_element, "EXECUTION-CONTEXT", entry.getExecutionContext())
        if entry.getSwServiceImplPolicy() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SW-SERVICE-IMPL-POLICY", "3.0.2")
        if entry.getBswEntryKind() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "BSW-ENTRY-KIND", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "RETURN-TYPE", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "ARGUMENTS", "3.0.2")

    def writeCanCluster(self, element: ET.Element, cluster: CanCluster):
        if cluster is not None:
            self.logger.debug("CanCluster %s" % cluster.getShortName())
            child_element = ET.SubElement(element, "CAN-CLUSTER")
            self.writeIdentifiable(child_element, cluster)
            self.logger.warning("%s is marked removed in %s; not written", "CAN-CLUSTER-VARIANTS", "3.0.2")

    def writeCanCommunicationController(self, element: ET.Element, controller: CanCommunicationController):
        child_element = ET.SubElement(element, "CAN-COMMUNICATION-CONTROLLER")
        self.logger.debug("Write CanCommunicationController %s" % controller.getShortName())
        self.writeIdentifiable(child_element, controller)
        self.logger.warning("%s is marked removed in %s; not written", "CAN-COMMUNICATION-CONTROLLER-VARIANTS", "3.0.2")

    def writeCanFrameTriggering(self, element: ET.Element, triggering: CanFrameTriggering):
        self.logger.debug("WRite CanFrameTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "CAN-FRAME-TRIGGERING")
        self.writeFrameTriggering(child_element, triggering)
        timings = triggering.getAbsolutelyScheduledTimings()
        if len(timings) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "ABSOLUTELY-SCHEDULED-TIMINGS", "3.0.2")
        addressing_mode = triggering.getCanAddressingMode()
        if addressing_mode is not None:
            addressing_mode_element = ET.SubElement(child_element, "CAN-ADDRESSING-MODE")
            addressing_mode_element.text = addressing_mode.getValue()
        rx_behavior = triggering.getCanFrameRxBehavior()
        if rx_behavior is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CAN-FRAME-RX-BEHAVIOR", "3.0.2")
        tx_behavior = triggering.getCanFrameTxBehavior()
        if tx_behavior is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CAN-FRAME-TX-BEHAVIOR", "3.0.2")
        props = triggering.getCanXlFrameTriggeringProps()
        if props is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CAN-XL-FRAME-TRIGGERING-PROPS", "3.0.2")
        self.setChildElementOptionalNumericalValue(child_element, "IDENTIFIER", triggering.getIdentifier())
        if triggering.getJ1939requestable() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "J-1939-REQUESTABLE", "3.0.2")
        if triggering.getRxIdentifierRange() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RX-IDENTIFIER-RANGE", "3.0.2")
        if cast(Integer, triggering.getRxMask()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RX-MASK", "3.0.2")
        if cast(Integer, triggering.getTxMask()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TX-MASK", "3.0.2")

    def writeClientComSpec(self, element: ET.Element, com_spec: ClientComSpec):
        self.logger.debug("writeClientComSpec")
        child_element = ET.SubElement(element, "CLIENT-COM-SPEC")
        self.writeARObject(child_element, com_spec)
        if com_spec.getEndToEndCallResponseTimeout() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "END-TO-END-CALL-RESPONSE-TIMEOUT", "3.0.2")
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
            if mapping.getSystemSignal() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SYSTEM-SIGNAL-REF", "3.0.2")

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
            if mapping.getApplicationRecordElement() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "APPLICATION-RECORD-ELEMENT-REF", "3.0.2")
            complex_type_mapping = mapping.getComplexTypeMapping()
            if complex_type_mapping is not None:
                complex_element = ET.SubElement(child_element, "COMPLEX-TYPE-MAPPING")
                if isinstance(complex_type_mapping, ClientServerArrayTypeMapping):
                    self.writeClientServerArrayTypeMapping(complex_element, "CLIENT-SERVER-ARRAY-TYPE-MAPPING", complex_type_mapping)
                elif isinstance(complex_type_mapping, ClientServerRecordTypeMapping):
                    self.writeClientServerRecordTypeMapping(complex_element, "CLIENT-SERVER-RECORD-TYPE-MAPPING", complex_type_mapping)
                else:
                    self.notImplemented("Unsupported ComplexTypeMapping %s" % type(complex_type_mapping))
            if mapping.getImplementationRecordElement() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "IMPLEMENTATION-RECORD-ELEMENT-REF", "3.0.2")
            if mapping.getSystemSignal() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SYSTEM-SIGNAL-REF", "3.0.2")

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
                if application_error is not None:
                    self.logger.warning("%s is marked removed in %s; not written", "APPLICATION-ERROR", "3.0.2")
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
        self.logger.warning("%s is marked removed in %s; not written", "CALLBACK-HEADER-REFS", "3.0.2")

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
            self.logger.warning("%s is marked removed in %s; not written", "BAUDRATE", "3.0.2")
        self.writeCommunicationClusterPhysicalChannels(element, cluster)
        self.setChildElementOptionalLiteral(element, "PROTOCOL-NAME", cluster.getProtocolName())
        self.setChildElementOptionalLiteral(element, "PROTOCOL-VERSION", cluster.getProtocolVersion())

    def writeCommunicationConnector(self, element: ET.Element, connector: CommunicationConnector):
        self.writeIdentifiable(element, connector)
        self.setChildElementOptionalRefType(element, "COMM-CONTROLLER-REF", connector.getCommControllerRef())
        if connector.getCreateEcuWakeupSource() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CREATE-ECU-WAKEUP-SOURCE", "3.0.2")
        if connector.getDynamicPncToChannelMappingEnabled() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DYNAMIC-PNC-TO-CHANNEL-MAPPING-ENABLED", "3.0.2")
        self.writeCommunicationConnectorEcuCommPortInstances(element, connector)
        masks = connector.getPncFilterArrayMasks()
        if len(masks) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-FILTER-ARRAY-MASKS", "3.0.2")
        if connector.getPncGatewayType() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-GATEWAY-TYPE", "3.0.2")

    def writeCommunicationController(self, element: ET.Element, controller: CommunicationController):
        pass

    def writeCommunicationControllerMapping(self, element: ET.Element, mapping: CommunicationControllerMapping):
        child_element = ET.SubElement(element, "COMMUNICATION-CONTROLLER-MAPPING")
        self.setChildElementOptionalRefType(child_element, "COMMUNICATION-CONTROLLER-REF", mapping.getCommunicationControllerRef())
        if mapping.getHwCommunicationControllerRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "HW-COMMUNICATION-CONTROLLER-REF", "3.0.2")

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
        if clustering.getMappingScope() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAPPING-SCOPE", "3.0.2")

    def writeComponentSeparation(self, element: ET.Element, separation: ComponentSeparation):
        self.writeMappingConstraint(element, separation)
        if separation.getMappingScope() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAPPING-SCOPE", "3.0.2")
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
                self.logger.warning("%s is marked removed in %s; not written", "A-2-L-DISPLAY-TEXT", "3.0.2")
            self.setChildElementOptionalLiteral(child_element, "SHORT-LABEL", compu_scale.getShortLabel())
            if compu_scale.getSymbol() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SYMBOL", "3.0.2")
            self.setMultiLanguageOverviewParagraph(child_element, "DESC", compu_scale.getDesc())
            if cast(Integer, compu_scale.getMask()) is not None:
                self.logger.warning("%s is marked removed in %s; not written", "MASK", "3.0.2")
            self.setChildLimitElement(child_element, "LOWER-LIMIT", compu_scale.getLowerLimit())
            self.setChildLimitElement(child_element, "UPPER-LIMIT", compu_scale.getUpperLimit())
            if compu_scale.getCompuInverseValue() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "COMPU-INVERSE-VALUE", "3.0.2")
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
            if valueSpec_value is not None:
                self.logger.warning("%s is marked removed in %s; not written", "VALUE-SPEC", "3.0.2")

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
        self.logger.warning("%s is marked removed in %s; not written", "DYNAMIC-PART-ALTERNATIVES", "3.0.2")

    def writeEcuInstance(self, element: ET.Element, instance: EcuInstance):
        self.logger.debug("EcuInstance %s" % instance.getShortName())
        child_element = ET.SubElement(element, "ECU-INSTANCE")
        self.writeIdentifiable(child_element, instance)
        self.logger.warning("%s is marked removed in %s; not written", "ASSOCIATED-COM-I-PDU-GROUP-REFS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "ASSOCIATED-CONSUMED-PROVIDED-SERVICE-INSTANCE-GROUPS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "ASSOCIATED-PDUR-I-PDU-GROUP-REFS", "3.0.2")
        if instance.getChannelSynchronousWakeup() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CHANNEL-SYNCHRONOUS-WAKEUP", "3.0.2")
        self.writeEcuInstanceClientIdRange(child_element, instance)
        if instance.getComConfigurationGwTimeBase() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COM-CONFIGURATION-GW-TIME-BASE", "3.0.2")
        if instance.getComConfigurationRxTimeBase() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COM-CONFIGURATION-RX-TIME-BASE", "3.0.2")
        if instance.getComConfigurationTxTimeBase() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COM-CONFIGURATION-TX-TIME-BASE", "3.0.2")
        if instance.getComEnableMDTForCyclicTransmission() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "COM-ENABLE-MDT-FOR-CYCLIC-TRANSMISSION", "3.0.2")
        self.writeEcuInstanceCommControllers(child_element, instance)
        self.writeEcuInstanceConnectors(child_element, instance)
        self.writeEcuInstanceDltConfig(child_element, instance)
        self.writeEcuInstanceDoIpConfig(child_element, instance)
        self.logger.warning("%s is marked removed in %s; not written", "ECU-TASK-PROXY-REFS", "3.0.2")
        if instance.getEthSwitchPortGroupDerivation() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ETH-SWITCH-PORT-GROUP-DERIVATION", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "FIREWALL-RULE-REFS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "PARTITIONS", "3.0.2")
        if instance.getPnResetTime() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PN-RESET-TIME", "3.0.2")
        if instance.getPncNmRequest() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-NM-REQUEST", "3.0.2")
        if instance.getPncPrepareSleepTimer() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-PREPARE-SLEEP-TIMER", "3.0.2")
        if instance.getPncSynchronousWakeup() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-SYNCHRONOUS-WAKEUP", "3.0.2")
        self.setChildElementOptionalBooleanValue(child_element, "SLEEP-MODE-SUPPORTED", instance.getSleepModeSupported())
        if instance.getTcpIpIcmpPropsRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TCP-IP-ICMP-PROPS-REF", "3.0.2")
        if instance.getTcpIpPropsRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TCP-IP-PROPS-REF", "3.0.2")
        if cast(ARLiteral, instance.getV2xSupported()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "V-2-X-SUPPORTED", "3.0.2")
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
                self.logger.warning("%s is marked removed in %s; not written", "HW-PORT-MAPPINGS", "3.0.2")
            self.writeVariationPoint(child_element, mapping.getVariationPoint())

    def writeEcuResourceEstimation(self, element: ET.Element, estimation: EcuResourceEstimation):
        child_element = ET.SubElement(element, "ECU-RESOURCE-ESTIMATION")
        self.writeARObject(child_element, estimation)
        if estimation.getIntroduction() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "INTRODUCTION", "3.0.2")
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
        if execution_time.getExecutableEntityRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "EXECUTABLE-ENTITY-REF", "3.0.2")
        self.writeHardwareConfiguration(element, execution_time.getHardwareConfiguration())
        if execution_time.getHwElementRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "HW-ELEMENT-REF", "3.0.2")
        included_library_refs = execution_time.getIncludedLibraryRefs()
        if len(included_library_refs) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "INCLUDED-LIBRARY-REFS", "3.0.2")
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
            self.logger.warning("%s is marked removed in %s; not written", "FLEXRAY-CLUSTER-VARIANTS", "3.0.2")

    def writeFlexrayCommunicationConnector(self, element: ET.Element, connector: FlexrayCommunicationConnector):
        self.logger.debug("Write FlexrayCommunicationConnector %s" % connector.getShortName())
        self.writeCommunicationConnector(element, connector)
        if connector.getNmReadySleepTime() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "NM-READY-SLEEP-TIME", "3.0.2")
        self.setChildElementOptionalBooleanValue(element, "WAKE-UP-CHANNEL", connector.getWakeUpChannel())

    def writeFlexrayCommunicationController(self, element: ET.Element, controller: FlexrayCommunicationController):
        if controller is not None:
            self.logger.debug("Write FlexrayCommunicationController <%s>" % controller.getShortName())
            controller_element = ET.SubElement(element, "FLEXRAY-COMMUNICATION-CONTROLLER")
            self.writeIdentifiable(controller_element, controller)
            self.logger.warning("%s is marked removed in %s; not written", "FLEXRAY-COMMUNICATION-CONTROLLER-VARIANTS", "3.0.2")

    def writeFlexrayFrameTriggering(self, element: ET.Element, triggering: FlexrayFrameTriggering):
        self.logger.debug("Write FlexrayFrameTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "FLEXRAY-FRAME-TRIGGERING")
        self.writeFrameTriggering(child_element, triggering)
        self.writeFlexrayFrameTriggeringAbsolutelyScheduledTimings(child_element, triggering)
        if triggering.getAllowDynamicLSduLength() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ALLOW-DYNAMIC-L-SDU-LENGTH", "3.0.2")
        if cast(Integer, triggering.getMessageId()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MESSAGE-ID", "3.0.2")
        if triggering.getPayloadPreambleIndicator() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PAYLOAD-PREAMBLE-INDICATOR", "3.0.2")

    def writeFlexrayTpConnection(self, element: ET.Element, connection: FlexrayTpConnection):
        if connection is not None:
            self.logger.warning("%s is marked removed in %s; not written", "FLEXRAY-TP-CONNECTION", "3.0.2")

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
        if mapping.getIntroduction() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "INTRODUCTION", "3.0.2")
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
            self.logger.warning("%s is marked removed in %s; not written", "PDU-TRIGGERINGS", "3.0.2")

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
        if usage.getHwElementRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "HW-ELEMENT-REF", "3.0.2")
        self.writeSoftwareContext(element, usage.getSoftwareContext())
        self.writeVariationPoint(element, usage.getVariationPoint())

    def writeHwElement(self, element: ET.Element, hw_element: HwElement):
        if hw_element is not None:
            self.logger.debug("Write HwElement <%s>" % hw_element.getShortName())
            child_element = ET.SubElement(element, "HW-ELEMENT")
            self.writeHwDescriptionEntity(child_element, hw_element)
            self.logger.warning("%s is marked removed in %s; not written", "NESTED-ELEMENTS", "3.0.2")
            self.logger.warning("%s is marked removed in %s; not written", "HW-PIN-GROUPS", "3.0.2")
            self.logger.warning("%s is marked removed in %s; not written", "HW-ELEMENT-CONNECTIONS", "3.0.2")

    def writeHwPortMapping(self, element: ET.Element, mapping: HwPortMapping):
        child_element = ET.SubElement(element, "HW-PORT-MAPPING")
        self.setChildElementOptionalRefType(child_element, "COMMUNICATION-CONNECTOR-REF", mapping.getCommunicationConnectorRef())
        if mapping.getHwCommunicationPortRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "HW-COMMUNICATION-PORT-REF", "3.0.2")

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
        self.logger.warning("%s is marked removed in %s; not written", "DATA-TRANSFORMATIONS", "3.0.2")
        if signal.getDataTypePolicy() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DATA-TYPE-POLICY", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "I-SIGNAL-PROPS", "3.0.2")
        if signal.getISignalType() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "I-SIGNAL-TYPE", "3.0.2")
        if signal.getInitValue() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "INIT-VALUE", "3.0.2")
        if signal.getLength() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "LENGTH", "3.0.2")
        if signal.getNetworkRepresentationProps() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "NETWORK-REPRESENTATION-PROPS", "3.0.2")
        self.setChildElementOptionalRefType(child_element, "SYSTEM-SIGNAL-REF", signal.getSystemSignalRef())
        if signal.getTimeoutSubstitutionValue() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TIMEOUT-SUBSTITUTION-VALUE", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "TRANSFORMATION-I-SIGNAL-PROPSS", "3.0.2")

    def writeISignalToIPduMapping(self, element: ET.Element, mapping: ISignalToIPduMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "I-SIGNAL-TO-I-PDU-MAPPING")
            self.writeIdentifiable(child_element, mapping, write_variation_point=False)
            if mapping.getISignalGroupRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "I-SIGNAL-GROUP-REF", "3.0.2")
            if mapping.getISignalRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "I-SIGNAL-REF", "3.0.2")
            self.setChildElementOptionalEnumValue(child_element, "PACKING-BYTE-ORDER", mapping.getPackingByteOrder())
            self.setChildElementOptionalUnlimitedInteger(child_element, "START-POSITION", mapping.getStartPosition())
            if mapping.getTransferProperty() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "TRANSFER-PROPERTY", "3.0.2")
            self.setChildElementOptionalUnlimitedInteger(child_element, "UPDATE-INDICATION-BIT-POSITION", mapping.getUpdateIndicationBitPosition())
            self.writeVariationPointCapable(child_element, mapping)

    def writeISignalTriggering(self, element: ET.Element, triggering: ISignalTriggering):
        self.logger.debug("Write ISignalTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "I-SIGNAL-TRIGGERING")
        self.writeIdentifiable(child_element, triggering, write_variation_point=False)
        if triggering.getISignalGroupRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "I-SIGNAL-GROUP-REF", "3.0.2")
        ref_list = triggering.getISignalPortRefs()
        if len(ref_list) > 0:
            i_signal_port_refs_tag = ET.SubElement(child_element, "I-SIGNAL-PORT-REFS")
            for ref in ref_list:
                self.setChildElementOptionalRefType(i_signal_port_refs_tag, "I-SIGNAL-PORT-REF", ref)
        if triggering.getISignalRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "I-SIGNAL-REF", "3.0.2")
        self.writeVariationPointCapable(child_element, triggering)

    def writeIdentifiable(self, element: ET.Element, identifiable: Identifiable, write_variation_point: bool = True):
        self.writeMultilanguageReferrable(element, identifiable)
        uuid_value = identifiable.getUuid()
        if uuid_value is not None:
            element.attrib["UUID"] = uuid_value.getValue()
        self.setMultiLanguageOverviewParagraph(element, "DESC", identifiable.getDesc())
        self.setChildElementOptionalCategoryString(element, "CATEGORY", identifiable.getCategory())
        self.setAdminData(element, identifiable.getAdminData())
        if identifiable.getIntroduction() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "INTRODUCTION", "3.0.2")
        self.setAnnotations(element, identifiable.getAnnotations())
        if write_variation_point and isinstance(identifiable, VariationPointCapable):
            self.writeVariationPoint(element, identifiable.getVariationPoint())

    def writeImplementation(self, element: ET.Element, impl: Implementation):
        self.writeIdentifiable(element, impl)
        self.logger.warning("%s is marked removed in %s; not written", "BUILD-ACTION-MANIFESTS", "3.0.2")
        self.writeCodeDescriptors(element, impl)
        self.writeCompilers(element, impl)
        self.writeDependencyOnArtifacts(element, impl, "GENERATED-ARTIFACTS", impl.getGeneratedArtifacts())
        self.logger.warning("%s is marked removed in %s; not written", "HW-ELEMENT-REFS", "3.0.2")
        self.writeLinkers(element, impl)
        self.setChildElementOptionalLiteral(element, "PROGRAMMING-LANGUAGE", impl.getProgrammingLanguage())
        self.writeDependencyOnArtifacts(element, impl, "REQUIRED-ARTIFACTS", impl.getRequiredArtifacts())
        self.writeDependencyOnArtifacts(element, impl, "REQUIRED-GENERATOR-TOOLS", impl.getRequiredGeneratorTools())
        self.setResourceConsumption(element, impl.getResourceConsumption())
        if impl.getSwVersion() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SW-VERSION", "3.0.2")
        if impl.getSwcBswMappingRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SWC-BSW-MAPPING-REF", "3.0.2")
        if impl.getUsedCodeGenerator() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "USED-CODE-GENERATOR", "3.0.2")
        self.setChildElementOptionalPositiveInteger(element, "VENDOR-ID", impl.getVendorId())
        mcSupport_value = impl.getMcSupport()
        if mcSupport_value is not None:
            self.writeMcSupportData(element, mcSupport_value)

    def writeInternalBehavior(self, element: ET.Element, behavior: InternalBehavior):
        self.writeIdentifiable(element, behavior)
        if behavior.getConstantMemories() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CONSTANT-MEMORYS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "CONSTANT-VALUE-MAPPING-REFS", "3.0.2")
        self.writeDataTypeMappingRefs(element, behavior)
        self.writeExclusiveAreas(element, behavior)
        self.writeExclusiveAreaNestingOrders(element, behavior)
        self.logger.warning("%s is marked removed in %s; not written", "STATIC-MEMORYS", "3.0.2")

    def writeIoHwAbstractionServerAnnotation(self, element: ET.Element, annotation: IoHwAbstractionServerAnnotation):
        child_element = ET.SubElement(element, "IO-HW-ABSTRACTION-SERVER-ANNOTATION")
        self.setMultidimensionalTime(child_element, "AGE", annotation.getAge())
        if annotation.getArgumentRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ARGUMENT-REF", "3.0.2")
        self.setChildElementOptionalFloatValue(child_element, "BSW-RESOLUTION", annotation.getBswResolution())
        if annotation.getDataElementRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DATA-ELEMENT-REF", "3.0.2")
        self.setChildElementOptionalRefType(child_element, "FAILURE-MONITORING-REF", annotation.getFailureMonitoringRef())
        self.setChildElementOptionalLiteral(child_element, "FILTERING-DEBOUNCING", annotation.getFilteringDebouncing())
        self.setChildElementOptionalLiteral(child_element, "PULSE-TEST", annotation.getPulseTest())
        if annotation.getTriggerRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TRIGGER-REF", "3.0.2")

    def writeLinCluster(self, element: ET.Element, cluster: LinCluster):
        if cluster is not None:
            self.logger.debug("LinCluster %s" % cluster.getShortName())
            child_element = ET.SubElement(element, "LIN-CLUSTER")
            self.writeIdentifiable(child_element, cluster)
            self.logger.warning("%s is marked removed in %s; not written", "LIN-CLUSTER-VARIANTS", "3.0.2")

    def writeLinFrameTriggering(self, element: ET.Element, triggering: LinFrameTriggering):
        self.logger.debug("Write LinFrameTriggering %s" % triggering.getShortName())
        child_element = ET.SubElement(element, "LIN-FRAME-TRIGGERING")
        self.writeFrameTriggering(child_element, triggering)
        self.setChildElementOptionalNumericalValue(child_element, "IDENTIFIER", triggering.getIdentifier())
        if triggering.getLinChecksum() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "LIN-CHECKSUM", "3.0.2")

    def writeLinMaster(self, element: ET.Element, controller: LinMaster):
        self.logger.debug("Write LinMaster <%s>" % controller.getShortName())
        child_element = ET.SubElement(element, "LIN-MASTER")
        self.writeIdentifiable(child_element, controller)
        self.logger.warning("%s is marked removed in %s; not written", "LIN-MASTER-VARIANTS", "3.0.2")

    def writeLinScheduleTable(self, element: ET.Element, table: LinScheduleTable):
        child_element = ET.SubElement(element, "LIN-SCHEDULE-TABLE")
        self.writeIdentifiable(child_element, table)
        if table.getResumePosition() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RESUME-POSITION", "3.0.2")
        self.setChildElementOptionalLiteral(child_element, "RUN-MODE", table.getRunMode())
        self.logger.warning("%s is marked removed in %s; not written", "TABLE-ENTRYS", "3.0.2")

    def writeLinSlave(self, element: ET.Element, controller: LinSlave):
        self.logger.debug("Write LinSlave <%s>" % controller.getShortName())
        child_element = ET.SubElement(element, "LIN-SLAVE")
        self.writeIdentifiable(child_element, controller)
        self.logger.warning("%s is marked removed in %s; not written", "LIN-SLAVE-VARIANTS", "3.0.2")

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
        if execution_time.getMaximumExecutionTime() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAXIMUM-EXECUTION-TIME", "3.0.2")
        if execution_time.getMinimumExecutionTime() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MINIMUM-EXECUTION-TIME", "3.0.2")
        if execution_time.getNominalExecutionTime() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "NOMINAL-EXECUTION-TIME", "3.0.2")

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
        if group.getModeManagerErrorBehavior() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MODE-MANAGER-ERROR-BEHAVIOR", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "MODE-TRANSITIONS", "3.0.2")
        if group.getModeUserErrorBehavior() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MODE-USER-ERROR-BEHAVIOR", "3.0.2")
        if cast(Integer, group.getOnTransitionValue()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ON-TRANSITION-VALUE", "3.0.2")

    def writeModeDeclarationGroupPrototype(self, element: ET.Element, prototype: ModeDeclarationGroupPrototype):
        child_element = ET.SubElement(element, "MODE-DECLARATION-GROUP-PROTOTYPE")
        self.writeIdentifiable(child_element, prototype)
        if prototype.getSwCalibrationAccess() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SW-CALIBRATION-ACCESS", "3.0.2")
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
        self.logger.warning("%s is marked removed in %s; not written", "STATIC-PARTS", "3.0.2")
        if ipdu.getTriggerMode() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TRIGGER-MODE", "3.0.2")
        if ipdu.getUnusedBitPattern() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "UNUSED-BIT-PATTERN", "3.0.2")

    def writeMultiplexedPart(self, element: ET.Element, part: MultiplexedPart):
        self.writeARObject(element, part)
        self.logger.warning("%s is marked removed in %s; not written", "SEGMENT-POSITIONS", "3.0.2")

    def writeNmPdu(self, element: ET.Element, pdu: NmPdu):
        self.logger.debug("Write NmPdu <%s>" % pdu.getShortName())
        child_element = ET.SubElement(element, "NM-PDU")
        self.writePdu(child_element, pdu)
        self.logger.warning("%s is marked removed in %s; not written", "I-SIGNAL-TO-I-PDU-MAPPINGS", "3.0.2")
        if pdu.getNmDataInformation() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "NM-DATA-INFORMATION", "3.0.2")
        if pdu.getNmVoteInformation() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "NM-VOTE-INFORMATION", "3.0.2")
        if pdu.getUnusedBitPattern() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "UNUSED-BIT-PATTERN", "3.0.2")

    def writeNvBlockNeeds(self, element: ET.Element, needs: NvBlockNeeds):
        child_element = ET.SubElement(element, "NV-BLOCK-NEEDS")
        self.logger.debug("write NvBlockNeeds %s" % needs.getShortName())
        self.writeServiceNeeds(child_element, needs)
        if needs.getCalcRamBlockCrc() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CALC-RAM-BLOCK-CRC", "3.0.2")
        if needs.getCheckStaticBlockId() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CHECK-STATIC-BLOCK-ID", "3.0.2")
        if needs.getCyclicWritingPeriod() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CYCLIC-WRITING-PERIOD", "3.0.2")
        self.setChildElementOptionalPositiveInteger(child_element, "N-DATA-SETS", cast(Integer, needs.getNDataSets()))
        if cast(Integer, needs.getNRomBlocks()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "N-ROM-BLOCKS", "3.0.2")
        if needs.getRamBlockStatusControl() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RAM-BLOCK-STATUS-CONTROL", "3.0.2")
        self.setChildElementOptionalBooleanValue(child_element, "READONLY", needs.getReadonly())
        self.setChildElementOptionalLiteral(child_element, "RELIABILITY", needs.getReliability())
        self.setChildElementOptionalBooleanValue(child_element, "RESISTANT-TO-CHANGED-SW", needs.getResistantToChangedSw())
        self.setChildElementOptionalBooleanValue(child_element, "RESTORE-AT-START", needs.getRestoreAtStart())
        if needs.getSelectBlockForFirstInitAll() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SELECT-BLOCK-FOR-FIRST-INIT-ALL", "3.0.2")
        if needs.getStoreAtShutdown() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "STORE-AT-SHUTDOWN", "3.0.2")
        if needs.getStoreCyclic() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "STORE-CYCLIC", "3.0.2")
        if needs.getStoreEmergency() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "STORE-EMERGENCY", "3.0.2")
        if needs.getStoreImmediate() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "STORE-IMMEDIATE", "3.0.2")
        if needs.getStoreOnChange() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "STORE-ON-CHANGE", "3.0.2")
        if needs.getUseAutoValidationAtShutDown() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "USE-AUTO-VALIDATION-AT-SHUT-DOWN", "3.0.2")
        if needs.getUseCRCCompMechanism() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "USE-CRC-COMP-MECHANISM", "3.0.2")
        self.setChildElementOptionalBooleanValue(child_element, "WRITE-ONLY-ONCE", needs.getWriteOnlyOnce())
        if needs.getWriteVerification() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "WRITE-VERIFICATION", "3.0.2")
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
        self.logger.warning("%s is marked removed in %s; not written", "COMM-CONNECTORS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "FRAME-TRIGGERINGS", "3.0.2")
        self.writePhysicalChannelISignalTriggerings(element, channel)
        self.logger.warning("%s is marked removed in %s; not written", "MANAGED-PHYSICAL-CHANNEL-REFS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "PDU-TRIGGERINGS", "3.0.2")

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
        if port_interface.getServiceKind() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SERVICE-KIND", "3.0.2")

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
            self.logger.warning("%s is marked removed in %s; not written", "MAY-BE-UNCONNECTED", "3.0.2")
        self.setChildElementOptionalRefType(prototype_tag, "REQUIRED-INTERFACE-TREF", prototype.getRequiredInterfaceTRef())
        self.setPortPrototype(prototype_tag, prototype)

    def writeRTEEvent(self, element: ET.Element, event: RTEEvent):
        self.writeAbstractEvent(element, event)
        irefs = event.getDisabledModeIRefs()
        if len(irefs) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "DISABLED-MODE-IREFS", "3.0.2")
        self.setChildElementOptionalRefType(element, "START-ON-EVENT-REF", event.getStartOnEventRef())

    def writeReceiverComSpec(self, element: ET.Element, com_spec: ReceiverComSpec):
        representations = com_spec.getCompositeNetworkRepresentations()
        if len(representations) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "COMPOSITE-NETWORK-REPRESENTATIONS", "3.0.2")
        self.setChildElementOptionalRefType(element, "DATA-ELEMENT-REF", com_spec.getDataElementRef())
        if com_spec.getHandleOutOfRange() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "HANDLE-OUT-OF-RANGE", "3.0.2")
        if com_spec.getHandleOutOfRangeStatus() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "HANDLE-OUT-OF-RANGE-STATUS", "3.0.2")
        if cast(Integer, com_spec.getMaxDeltaCounterInit()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAX-DELTA-COUNTER-INIT", "3.0.2")
        if cast(Integer, com_spec.getMaxNoNewOrRepeatedData()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAX-NO-NEW-OR-REPEATED-DATA", "3.0.2")
        if com_spec.getNetworkRepresentation() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "NETWORK-REPRESENTATION", "3.0.2")
        if com_spec.getReceptionProps() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "RECEPTION-PROPS", "3.0.2")
        if com_spec.getReplaceWith() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "REPLACE-WITH", "3.0.2")
        if com_spec.getSyncCounterInit() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SYNC-COUNTER-INIT", "3.0.2")
        self.writeTransformationComSpecPropss(element, com_spec.getTransformationComSpecProps())
        if com_spec.getUsesEndToEndProtection() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "USES-END-TO-END-PROTECTION", "3.0.2")

    def writeRoughEstimateHeapUsage(self, element: ET.Element, usage: RoughEstimateHeapUsage):
        child_element = ET.SubElement(element, "ROUGH-ESTIMATE-HEAP-USAGE")
        self.writeHeapUsage(child_element, usage)
        self.setChildElementOptionalPositiveInteger(child_element, "MEMORY-CONSUMPTION", cast(Integer, usage.getMemoryConsumption()))

    def writeRoughEstimateOfExecutionTime(self, element: ET.Element, execution_time: RoughEstimateOfExecutionTime):
        child_element = ET.SubElement(element, "ROUGH-ESTIMATE-OF-EXECUTION-TIME")
        self.writeExecutionTime(child_element, execution_time)
        if execution_time.getAdditionalInformation() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ADDITIONAL-INFORMATION", "3.0.2")
        if execution_time.getEstimatedExecutionTime() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ESTIMATED-EXECUTION-TIME", "3.0.2")

    def writeRoughEstimateStackUsage(self, element: ET.Element, usage: RoughEstimateStackUsage):
        if usage is not None:
            child_element = ET.SubElement(element, "ROUGH-ESTIMATE-STACK-USAGE")
            self.writeStackUsage(child_element, usage)
            self.setChildElementOptionalPositiveInteger(child_element, "MEMORY-CONSUMPTION", cast(Integer, usage.getMemoryConsumption()))

    def writeRunnableEntity(self, element: ET.Element, entity: RunnableEntity):
        if entity is not None:
            child_element = ET.SubElement(element, "RUNNABLE-ENTITY")
            self.writeExecutableEntity(child_element, entity)
            self.logger.warning("%s is marked removed in %s; not written", "ARGUMENTS", "3.0.2")
            self.logger.warning("%s is marked removed in %s; not written", "ASYNCHRONOUS-SERVER-CALL-RESULT-POINTS", "3.0.2")
            self.setChildElementOptionalBooleanValue(child_element, "CAN-BE-INVOKED-CONCURRENTLY", entity.getCanBeInvokedConcurrently())
            self.writeRunnableEntityDataReadAccesses(child_element, entity)
            self.logger.warning("%s is marked removed in %s; not written", "DATA-RECEIVE-POINT-BY-ARGUMENTS", "3.0.2")
            self.logger.warning("%s is marked removed in %s; not written", "DATA-RECEIVE-POINT-BY-VALUES", "3.0.2")
            self.writeRunnableEntityDataSendPoints(child_element, entity)
            self.writeRunnableEntityDataWriteAccesses(child_element, entity)
            self.logger.warning("%s is marked removed in %s; not written", "EXTERNAL-TRIGGERING-POINTS", "3.0.2")
            self.logger.warning("%s is marked removed in %s; not written", "INTERNAL-TRIGGERING-POINTS", "3.0.2")
            self.logger.warning("%s is marked removed in %s; not written", "MODE-ACCESS-POINTS", "3.0.2")
            self.writeRunnableEntityModeSwitchPoints(child_element, entity)
            self.logger.warning("%s is marked removed in %s; not written", "PARAMETER-ACCESSS", "3.0.2")
            self.logger.warning("%s is marked removed in %s; not written", "READ-LOCAL-VARIABLES", "3.0.2")
            self.writeRunnableEntityServerCallPoints(child_element, entity)
            self.setChildElementOptionalCIdentifier(child_element, "SYMBOL", entity.getSymbol())
            self.writeRunnableEntityWaitPoints(child_element, entity)
            self.logger.warning("%s is marked removed in %s; not written", "WRITTEN-LOCAL-VARIABLES", "3.0.2")

    def writeSenderComSpec(self, element: ET.Element, com_spec: SenderComSpec):
        self.writeARObject(element, com_spec)
        representations = com_spec.getCompositeNetworkRepresentations()
        if len(representations) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "COMPOSITE-NETWORK-REPRESENTATIONS", "3.0.2")
        self.setChildElementOptionalRefType(element, "DATA-ELEMENT-REF", com_spec.getDataElementRef())
        if com_spec.getHandleOutOfRange() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "HANDLE-OUT-OF-RANGE", "3.0.2")
        if com_spec.getNetworkRepresentation() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "NETWORK-REPRESENTATION", "3.0.2")
        self.writeTransmissionAcknowledgementRequest(element, com_spec.getTransmissionAcknowledge())
        self.writeTransmissionComSpecProps(element, com_spec.getTransmissionProps())
        if com_spec.getUsesEndToEndProtection() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "USES-END-TO-END-PROTECTION", "3.0.2")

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
            if mapping.getSystemSignalRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SYSTEM-SIGNAL-REF", "3.0.2")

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
            if mapping.getApplicationRecordElementRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "APPLICATION-RECORD-ELEMENT-REF", "3.0.2")
            complex_type_mapping = mapping.getComplexTypeMapping()
            if complex_type_mapping is not None:
                complex_element = ET.SubElement(child_element, "COMPLEX-TYPE-MAPPING")
                if isinstance(complex_type_mapping, SenderRecArrayTypeMapping):
                    self.writeSenderRecArrayTypeMapping(complex_element, complex_type_mapping)
                elif isinstance(complex_type_mapping, SenderRecRecordTypeMapping):
                    self.writeSenderRecRecordTypeMapping(complex_element, complex_type_mapping)
                else:
                    self.notImplemented("Unsupported ComplexTypeMapping %s" % type(complex_type_mapping))
            if mapping.getImplementationRecordElementRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "IMPLEMENTATION-RECORD-ELEMENT-REF", "3.0.2")
            senderToSignalTextTableMapping_value = mapping.getSenderToSignalTextTableMapping()
            if senderToSignalTextTableMapping_value is not None:
                self.setTextTableMapping(child_element, senderToSignalTextTableMapping_value, "SENDER-TO-SIGNAL-TEXT-TABLE-MAPPING")
            signalToReceiverTextTableMapping_value = mapping.getSignalToReceiverTextTableMapping()
            if signalToReceiverTextTableMapping_value is not None:
                self.setTextTableMapping(child_element, signalToReceiverTextTableMapping_value, "SIGNAL-TO-RECEIVER-TEXT-TABLE-MAPPING")
            if mapping.getSystemSignalRef() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SYSTEM-SIGNAL-REF", "3.0.2")

    def writeSenderRecRecordTypeMapping(self, element: ET.Element, mapping: SenderRecRecordTypeMapping):
        if mapping is not None:
            child_element = ET.SubElement(element, "SENDER-REC-RECORD-TYPE-MAPPING")
            self.writeSenderRecCompositeTypeMapping(child_element, mapping)
            self.writeSenderRecArrayTypeMappingRecordElementMapping(child_element, mapping)

    def writeSenderReceiverAnnotation(self, element: ET.Element, annotation: SenderReceiverAnnotation):
        if isinstance(annotation, ReceiverAnnotation):
            self.logger.warning("%s is marked removed in %s; not written", "RECEIVER-ANNOTATION", "3.0.2")

    def writeSenderReceiverInterface(self, element: ET.Element, sr_interface: SenderReceiverInterface):
        self.logger.debug("writeSenderReceiverInterface %s" % sr_interface.getShortName())
        child_element = ET.SubElement(element, "SENDER-RECEIVER-INTERFACE")
        self.writePortInterface(child_element, sr_interface)
        self.writeSenderReceiverInterfaceDataElements(child_element, sr_interface)
        self.logger.warning("%s is marked removed in %s; not written", "INVALIDATION-POLICYS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "META-DATA-ITEM-SETS", "3.0.2")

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
        if mapping.getSystemSignalRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SYSTEM-SIGNAL-REF", "3.0.2")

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
        if execution_time.getMaximumExecutionTime() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MAXIMUM-EXECUTION-TIME", "3.0.2")
        if execution_time.getMinimumExecutionTime() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "MINIMUM-EXECUTION-TIME", "3.0.2")
        if execution_time.getNominalExecutionTime() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "NOMINAL-EXECUTION-TIME", "3.0.2")

    def writeSoftwareContext(self, element: ET.Element, context):
        if context is not None:
            child_element = ET.SubElement(element, "SOFTWARE-CONTEXT")
            self.writeARObject(child_element, context)
            self.setChildElementOptionalLiteral(child_element, "INPUT", context.getInput())
            self.setChildElementOptionalLiteral(child_element, "STATE", context.getState())

    def writeStackUsage(self, element: ET.Element, usage: StackUsage):
        self.logger.debug("Write StackUsage %s" % usage.getShortName())
        self.writeIdentifiable(element, usage, write_variation_point=False)
        if usage.getExecutableEntityRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "EXECUTABLE-ENTITY-REF", "3.0.2")
        self.writeHardwareConfiguration(element, usage.getHardwareConfiguration())
        if usage.getHwElementRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "HW-ELEMENT-REF", "3.0.2")
        self.writeSoftwareContext(element, usage.getSoftwareContext())
        self.writeVariationPoint(element, usage.getVariationPoint())

    def writeSupervisedEntityNeeds(self, element: ET.Element, needs: SupervisedEntityNeeds):
        child_element = ET.SubElement(element, "SUPERVISED-ENTITY-NEEDS")
        self.writeServiceNeeds(child_element, needs)
        self.setChildElementOptionalBooleanValue(child_element, "ACTIVATE-AT-START", needs.getActivateAtStart())
        refs = needs.getCheckpointsRefs()
        if len(refs) > 0:
            self.logger.warning("%s is marked removed in %s; not written", "CHECKPOINTSS", "3.0.2")
        self.setChildElementOptionalBooleanValue(child_element, "ENABLE-DEACTIVATION", needs.getEnableDeactivation())
        self.setChildElementOptionalTimeValue(child_element, "EXPECTED-ALIVE-CYCLE", needs.getExpectedAliveCycle())
        self.setChildElementOptionalTimeValue(child_element, "MAX-ALIVE-CYCLE", needs.getMaxAliveCycle())
        self.setChildElementOptionalTimeValue(child_element, "MIN-ALIVE-CYCLE", needs.getMinAliveCycle())
        self.setChildElementOptionalPositiveInteger(child_element, "TOLERATED-FAILED-CYCLES", cast(Integer, needs.getToleratedFailedCycles()))

    def writeSwAxisType(self, element: ET.Element, axis_type: SwAxisType):
        if axis_type is not None:
            child_element = ET.SubElement(element, "SW-AXIS-TYPE")
            self.writeIdentifiable(child_element, axis_type)
            if axis_type.getSwGenericAxisDesc() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "SW-GENERIC-AXIS-DESC", "3.0.2")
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
        if mapping.getControlledHwElementRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CONTROLLED-HW-ELEMENT-REF", "3.0.2")
        self.setChildElementOptionalRefType(child_element, "ECU-INSTANCE-REF", mapping.getEcuInstanceRef())
        if mapping.getProcessingUnitRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PROCESSING-UNIT-REF", "3.0.2")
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
        self.logger.warning("%s is marked removed in %s; not written", "SYSTEM-DOCUMENTATIONS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "CLIENT-ID-DEFINITION-SET-REFS", "3.0.2")
        if system.getContainerIPduHeaderByteOrder() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "CONTAINER-I-PDU-HEADER-BYTE-ORDER", "3.0.2")
        if system.getEcuExtractVersion() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "ECU-EXTRACT-VERSION", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "FIBEX-ELEMENTS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "INTERPOLATION-ROUTINE-MAPPING-SET-REFS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "J-1939-SHARED-ADDRESS-CLUSTERS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "MAPPINGS", "3.0.2")
        if cast(Integer, system.getPncVectorLength()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-VECTOR-LENGTH", "3.0.2")
        if cast(Integer, system.getPncVectorOffset()) is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PNC-VECTOR-OFFSET", "3.0.2")
        self.writeRootSwCompositionPrototype(child_element, system)
        self.logger.warning("%s is marked removed in %s; not written", "SW-CLUSTERS", "3.0.2")
        if system.getSystemVersion() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "SYSTEM-VERSION", "3.0.2")

    def writeSystemMapping(self, element: ET.Element, mapping: SystemMapping):
        self.logger.debug("Write SystemMapping <%s>" % mapping.getShortName())
        child_element = ET.SubElement(element, "SYSTEM-MAPPING")
        self.writeIdentifiable(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "APP-OS-TASK-PROXY-TO-ECU-TASK-PROXY-MAPPINGS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "APPLICATION-PARTITION-TO-ECU-PARTITION-MAPPINGS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "COM-MANAGEMENT-MAPPINGS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "CRYPTO-SERVICE-MAPPINGS", "3.0.2")
        self.writeSystemMappingDataMappings(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "DDS-I-SIGNAL-TO-TOPIC-MAPPINGS", "3.0.2")
        self.writeSystemMappingEcuResourceMappings(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "J-1939-CONTROLLER-APPLICATION-TO-J-1939-NM-NODE-MAPPINGS", "3.0.2")
        self.writeSystemMappingMappingConstraints(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "PNC-MAPPINGS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "PORT-ELEMENT-TO-COM-RESOURCE-MAPPINGS", "3.0.2")
        self.writeSystemMappingResourceEstimations(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "RESOURCE-TO-APPLICATION-PARTITION-MAPPINGS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "RTE-EVENT-SEPARATIONS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "RTE-EVENT-TO-OS-TASK-PROXY-MAPPINGS", "3.0.2")
        self.writeSystemMappingSignalPathConstraints(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "SOFTWARE-CLUSTER-TO-APPLICATION-PARTITION-MAPPINGS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "SOFTWARE-CLUSTER-TO-RESOURCE-MAPPINGS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "SW-CLUSTER-MAPPINGS", "3.0.2")
        self.writeSystemMappingSwImplMappings(child_element, mapping)
        self.writeSystemMappingSwMappings(child_element, mapping)
        self.logger.warning("%s is marked removed in %s; not written", "SWC-TO-APPLICATION-PARTITION-MAPPINGS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "SYSTEM-SIGNAL-GROUP-TO-COM-RESOURCE-MAPPINGS", "3.0.2")
        self.logger.warning("%s is marked removed in %s; not written", "SYSTEM-SIGNAL-TO-COM-RESOURCE-MAPPINGS", "3.0.2")

    def writeSystemSignal(self, element: ET.Element, signal: SystemSignal):
        self.logger.debug("SystemSignal %s" % signal.getShortName())
        child_element = ET.SubElement(element, "SYSTEM-SIGNAL")
        self.writeIdentifiable(child_element, signal)
        if signal.getDynamicLength() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "DYNAMIC-LENGTH", "3.0.2")
        if signal.getPhysicalProps() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "PHYSICAL-PROPS", "3.0.2")

    def writeSystemSignalGroup(self, element: ET.Element, group: SystemSignalGroup):
        self.logger.debug("Write SystemSignalGroup %s" % group.getShortName())
        child_element = ET.SubElement(element, "SYSTEM-SIGNAL-GROUP")
        self.writeIdentifiable(child_element, group)
        signal_refs = group.getSystemSignalRefs()
        if len(signal_refs) > 0:
            signal_refs_tag = ET.SubElement(child_element, "SYSTEM-SIGNAL-REFS")
            for signal_ref in signal_refs:
                self.setChildElementOptionalRefType(signal_refs_tag, "SYSTEM-SIGNAL-REF", signal_ref)
        if group.getTransformingSystemSignalRef() is not None:
            self.logger.warning("%s is marked removed in %s; not written", "TRANSFORMING-SYSTEM-SIGNAL-REF", "3.0.2")

    def writeTimingEvent(self, element: ET.Element, event: TimingEvent):
        if event is not None:
            child_element = ET.SubElement(element, "TIMING-EVENT")
            self.writeRTEEvent(child_element, event)
            if event.getOffset() is not None:
                self.logger.warning("%s is marked removed in %s; not written", "OFFSET", "3.0.2")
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
