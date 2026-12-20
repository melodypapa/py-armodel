"""Tests for writer SWC internal behavior handlers."""

import xml.etree.cElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import TextValueSpecification  # noqa E501
from armodel.models.M2.AUTOSARTemplates.CommonStructure.InternalBehavior import ApiPrincipleEnum  # noqa E501
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import (
    DiagEventDebounceCounterBased,
    DiagEventDebounceMonitorInternal,
    DiagEventDebounceTimeBased,
    MaxCommModeEnum,
    RoleBasedDataAssignment,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (  # noqa E501
    ARLiteral,
    Boolean,
    DateTime,
    Identifier,
    Integer,
    PositiveInteger,
    RefType,
    String,
    TimeValue,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint  # noqa E501
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import (  # noqa E501  # noqa E501
    PModeGroupInAtomicSwcInstanceRef,
    POperationInAtomicSwcInstanceRef,
    PTriggerInAtomicSwcTypeInstanceRef,
    RModeGroupInAtomicSWCInstanceRef,
    RModeInAtomicSwcInstanceRef,
    ROperationInAtomicSwcInstanceRef,
    RVariableInAtomicSwcInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior import (  # noqa E501
    RunnableEntityArgument,
    SwcExclusiveAreaPolicy,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements import (  # noqa E501
    AutosarParameterRef,  # noqa E501
    AutosarVariableRef,  # noqa E501
    ParameterAccess,
    VariableAccess,
    VariableAccessScopeEnum,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements.InstanceRefsUsage import (  # noqa E501
    ParameterInAtomicSWCTypeInstanceRef,
    VariableInAtomicSWCTypeInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.IncludedDataTypes import IncludedDataTypeSet  # noqa E501
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ModeDeclarationGroup import (  # noqa E501
    IncludedModeDeclarationGroupSet,
    ModeAccessPoint,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.PortAPIOptions import (  # noqa E501
    PortAPIOption,
    PortDefinedArgumentValue,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ServiceMapping import (  # noqa E501
    RoleBasedDataTypeAssignment,
    RoleBasedPortAssignment,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.Trigger import (  # noqa E501
    ExternalTriggeringPoint,
)
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwCalibrationAccessEnum, SwDataDefProps, SwImplPolicyEnum
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def writer():
    AUTOSAR.getInstance().new()
    return ARXMLWriterR4_0_3()


def _parent():
    return ET.Element("PARENT")


def _make_behavior():
    app = AUTOSAR.getInstance().createARPackage("Pkg").createApplicationSwComponentType("App")  # noqa E501
    return app.createSwcInternalBehavior("Behavior")


def _ref(value, dest=None):
    ref = RefType()
    ref.setValue(value)
    if dest is not None:
        ref.setDest(dest)
    return ref


def _literal(value):
    lit = ARLiteral()
    lit.setValue(value)
    return lit


def _variation_point():
    variation_point = VariationPoint()
    label = Identifier()
    label.setValue("vp1")
    variation_point.setShortLabel(label)
    return variation_point


def _time(value):
    t = TimeValue()
    t.setValue(value)
    return t


def _bool(value):
    b = Boolean()
    b.setValue(value)
    return b


def _int(value):
    i = Integer()
    i.setValue(str(value))
    return i


def _posint(value):
    p = PositiveInteger()
    p.setValue(str(value))
    return p


# ==================== RTE Event Writers ====================


class TestWriterRteEvents:
    def test_writeTimingEvent_full(self, writer):
        behavior = _make_behavior()
        event = behavior.createTimingEvent("te")
        event.setPeriod(_time(0.1))
        event.setOffset(_time(0.05))
        parent = _parent()
        writer.writeTimingEvent(parent, event)
        assert len(parent) == 1
        evt = parent[0]
        assert evt.tag == "TIMING-EVENT"
        assert evt.find("OFFSET").text == "0.05"
        assert evt.find("PERIOD").text == "0.1"

    def test_writeTimingEvent_activation_reason_representation(self, writer):
        behavior = _make_behavior()
        event = behavior.createTimingEvent("te")
        event.setActivationReasonRepresentationRef(_ref("/ar", "EXECUTABLE-ENTITY-ACTIVATION-REASON"))
        parent = _parent()
        writer.writeTimingEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "TIMING-EVENT"
        assert evt.find("ACTIVATION-REASON-REPRESENTATION-REF") is not None

    def test_writeTimingEvent_no_activation_reason_representation(self, writer):
        behavior = _make_behavior()
        event = behavior.createTimingEvent("te")
        parent = _parent()
        writer.writeTimingEvent(parent, event)
        evt = parent[0]
        assert evt.find("ACTIVATION-REASON-REPRESENTATION-REF") is None

    def test_writeTimingEvent_none(self, writer):
        parent = _parent()
        writer.writeTimingEvent(parent, None)
        assert len(parent) == 0

    def test_writeOperationInvokedEvent(self, writer):
        behavior = _make_behavior()
        event = behavior.createOperationInvokedEvent("oe")
        iref = POperationInAtomicSwcInstanceRef()
        iref.setContextPPortRef(_ref("/p", "P-PORT-PROTOTYPE"))
        iref.setTargetProvidedOperationRef(_ref("/op", "CLIENT-SERVER-OPERATION"))
        event.setOperationIRef(iref)
        parent = _parent()
        writer.writeOperationInvokedEvent(parent, event)
        assert parent[0].tag == "OPERATION-INVOKED-EVENT"
        op_iref = parent[0].find("OPERATION-IREF")
        assert op_iref is not None

    def test_writeOperationInvokedEvent_none(self, writer):
        parent = _parent()
        writer.writeOperationInvokedEvent(parent, None)
        assert len(parent) == 0

    def test_writeSwcModeSwitchEvent(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ModeDeclaration import ModeActivationKind

        behavior = _make_behavior()
        event = behavior.createSwcModeSwitchEvent("mse")
        event.setActivation(ModeActivationKind().setValue(ModeActivationKind.ON_ENTRY))
        mode_iref = RModeInAtomicSwcInstanceRef()
        mode_iref.setContextPortRef(_ref("/p", "R-PORT-PROTOTYPE"))
        event.addModeIRef(mode_iref)
        parent = _parent()
        writer.writeSwcModeSwitchEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "SWC-MODE-SWITCH-EVENT"
        assert evt.find("ACTIVATION").text == "ON-ENTRY"
        mode_irefs_tag = evt.find("MODE-IREFS")
        assert mode_irefs_tag is not None
        mode_iref_tag = mode_irefs_tag.find("MODE-IREF")
        assert mode_iref_tag is not None
        assert mode_iref_tag.find("CONTEXT-PORT-REF").text == "/p"

    def test_writeSwcModeSwitchEvent_empty_irefs(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ModeDeclaration import ModeActivationKind

        behavior = _make_behavior()
        event = behavior.createSwcModeSwitchEvent("mse")
        event.setActivation(ModeActivationKind().setValue(ModeActivationKind.ON_EXIT))
        parent = _parent()
        writer.writeSwcModeSwitchEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "SWC-MODE-SWITCH-EVENT"
        assert evt.find("ACTIVATION").text == "ON-EXIT"
        assert evt.find("MODE-IREFS") is None

    def test_writeSwcModeSwitchEvent_none(self, writer):
        parent = _parent()
        writer.writeSwcModeSwitchEvent(parent, None)
        assert len(parent) == 0

    def test_writeDataReceivedEvent(self, writer):
        behavior = _make_behavior()
        event = behavior.createDataReceivedEvent("dre")
        iref = RVariableInAtomicSwcInstanceRef()
        iref.setContextRPortRef(_ref("/rp", "R-PORT-PROTOTYPE"))
        iref.setTargetDataElementRef(_ref("/de", "VARIABLE-DATA-PROTOTYPE"))
        event.setDataIRef(iref)
        parent = _parent()
        writer.writeDataReceivedEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "DATA-RECEIVED-EVENT"
        data_iref = evt.find("DATA-IREF")
        assert data_iref is not None
        assert data_iref.find("CONTEXT-R-PORT-REF").text == "/rp"
        assert data_iref.find("CONTEXT-R-PORT-REF").get("DEST") == "R-PORT-PROTOTYPE"
        assert data_iref.find("TARGET-DATA-ELEMENT-REF").text == "/de"
        assert data_iref.find("TARGET-DATA-ELEMENT-REF").get("DEST") == "VARIABLE-DATA-PROTOTYPE"

    def test_writeDataReceivedEvent_optional_children_omitted(self, writer):
        behavior = _make_behavior()
        event = behavior.createDataReceivedEvent("dre")
        parent = _parent()
        writer.writeDataReceivedEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "DATA-RECEIVED-EVENT"
        assert evt.find("DATA-IREF") is None

    def test_writeDataReceivedEvent_none(self, writer):
        parent = _parent()
        writer.writeDataReceivedEvent(parent, None)
        assert len(parent) == 0

    def test_writeDataReceiveErrorEvent(self, writer):
        behavior = _make_behavior()
        event = behavior.createDataReceiveErrorEvent("dree")
        iref = RVariableInAtomicSwcInstanceRef()
        iref.setContextRPortRef(_ref("/rp", "R-PORT-PROTOTYPE"))
        iref.setTargetDataElementRef(_ref("/de", "VARIABLE-DATA-PROTOTYPE"))
        event.setDataIRef(iref)
        parent = _parent()
        writer.writeDataReceiveErrorEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "DATA-RECEIVE-ERROR-EVENT"
        data_iref = evt.find("DATA-IREF")
        assert data_iref is not None
        assert data_iref.find("CONTEXT-R-PORT-REF").text == "/rp"
        assert data_iref.find("CONTEXT-R-PORT-REF").get("DEST") == "R-PORT-PROTOTYPE"
        assert data_iref.find("TARGET-DATA-ELEMENT-REF").text == "/de"
        assert data_iref.find("TARGET-DATA-ELEMENT-REF").get("DEST") == "VARIABLE-DATA-PROTOTYPE"

    def test_writeDataReceiveErrorEvent_optional_children_omitted(self, writer):
        behavior = _make_behavior()
        event = behavior.createDataReceiveErrorEvent("dree")
        parent = _parent()
        writer.writeDataReceiveErrorEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "DATA-RECEIVE-ERROR-EVENT"
        assert evt.find("DATA-IREF") is None

    def test_writeDataReceiveErrorEvent_none(self, writer):
        parent = _parent()
        writer.writeDataReceiveErrorEvent(parent, None)
        assert len(parent) == 0

    def test_writeInternalTriggerOccurredEvent(self, writer):
        behavior = _make_behavior()
        event = behavior.createInternalTriggerOccurredEvent("ito")
        event.setEventSourceRef(_ref("/tp", "INTERNAL-TRIGGERING-POINT"))
        parent = _parent()
        writer.writeInternalTriggerOccurredEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "INTERNAL-TRIGGER-OCCURRED-EVENT"
        assert evt.find("EVENT-SOURCE-REF") is not None
        assert evt.find("EVENT-SOURCE-REF").get("DEST") == "INTERNAL-TRIGGERING-POINT"

    def test_writeInternalTriggerOccurredEvent_none(self, writer):
        parent = _parent()
        writer.writeInternalTriggerOccurredEvent(parent, None)
        assert len(parent) == 0

    def test_writeInitEvent(self, writer):
        behavior = _make_behavior()
        event = behavior.createInitEvent("ie")
        parent = _parent()
        writer.writeInitEvent(parent, event)
        assert parent[0].tag == "INIT-EVENT"

    def test_writeInitEvent_none(self, writer):
        parent = _parent()
        writer.writeInitEvent(parent, None)
        assert len(parent) == 0

    def test_writeAsynchronousServerCallReturnsEvent(self, writer):
        behavior = _make_behavior()
        event = behavior.createAsynchronousServerCallReturnsEvent("ascr")
        event.setEventSourceRef(_ref("/acp", "ASYNCHRONOUS-SERVER-CALL-RESULT-POINT"))
        parent = _parent()
        writer.writeAsynchronousServerCallReturnsEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT"
        assert evt.find("EVENT-SOURCE-REF").text == "/acp"
        assert evt.find("EVENT-SOURCE-REF").get("DEST") == "ASYNCHRONOUS-SERVER-CALL-RESULT-POINT"

    def test_writeAsynchronousServerCallReturnsEvent_optional_children_omitted(self, writer):
        behavior = _make_behavior()
        event = behavior.createAsynchronousServerCallReturnsEvent("ascr")
        parent = _parent()
        writer.writeAsynchronousServerCallReturnsEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT"
        assert evt.find("EVENT-SOURCE-REF") is None

    def test_writeAsynchronousServerCallReturnsEvent_none(self, writer):
        parent = _parent()
        writer.writeAsynchronousServerCallReturnsEvent(parent, None)
        assert len(parent) == 0

    def test_writeModeSwitchedAckEvent(self, writer):
        behavior = _make_behavior()
        event = behavior.createModeSwitchedAckEvent("msa")
        event.setEventSourceRef(_ref("/src", "MODE-SWITCH-POINT"))
        parent = _parent()
        writer.writeModeSwitchedAckEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "MODE-SWITCHED-ACK-EVENT"
        assert evt.find("EVENT-SOURCE-REF") is not None

    def test_writeModeSwitchedAckEvent_none(self, writer):
        parent = _parent()
        writer.writeModeSwitchedAckEvent(parent, None)
        assert len(parent) == 0

    def test_writeBackgroundEvent(self, writer):
        behavior = _make_behavior()
        event = behavior.createBackgroundEvent("be")
        parent = _parent()
        writer.writeBackgroundEvent(parent, event)
        assert parent[0].tag == "BACKGROUND-EVENT"
        assert parent[0].find("START-ON-EVENT-REF") is None

    def test_writeBackgroundEvent_inherited_rte_fields(self, writer):
        behavior = _make_behavior()
        event = behavior.createBackgroundEvent("be")
        event.setStartOnEventRef(_ref("/runnable", "RUNNABLE-ENTITY"))
        parent = _parent()
        writer.writeBackgroundEvent(parent, event)
        assert parent[0].find("START-ON-EVENT-REF").text == "/runnable"
        assert parent[0].find("START-ON-EVENT-REF").get("DEST") == "RUNNABLE-ENTITY"

    def test_writeBackgroundEvent_none(self, writer):
        parent = _parent()
        writer.writeBackgroundEvent(parent, None)
        assert len(parent) == 0

    def test_writeDataSendCompletedEvent(self, writer):
        behavior = _make_behavior()
        event = behavior.createDataSendCompletedEvent("dsc")
        event.setEventSourceRef(_ref("/va", "VARIABLE-ACCESS"))
        parent = _parent()
        writer.writeDataSendCompletedEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "DATA-SEND-COMPLETED-EVENT"
        assert evt.find("EVENT-SOURCE-REF").text == "/va"
        assert evt.find("EVENT-SOURCE-REF").get("DEST") == "VARIABLE-ACCESS"

    def test_writeDataSendCompletedEvent_optional_children_omitted(self, writer):
        behavior = _make_behavior()
        event = behavior.createDataSendCompletedEvent("dsc")
        parent = _parent()
        writer.writeDataSendCompletedEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "DATA-SEND-COMPLETED-EVENT"
        assert evt.find("EVENT-SOURCE-REF") is None

    def test_writeDataSendCompletedEvent_none(self, writer):
        parent = _parent()
        writer.writeDataSendCompletedEvent(parent, None)
        assert len(parent) == 0

    def test_writeDataWriteCompletedEvent(self, writer):
        behavior = _make_behavior()
        event = behavior.createDataWriteCompletedEvent("dwc")
        event.setEventSourceRef(_ref("/va", "VARIABLE-ACCESS"))
        parent = _parent()
        writer.writeDataWriteCompletedEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "DATA-WRITE-COMPLETED-EVENT"
        assert evt.find("EVENT-SOURCE-REF").text == "/va"
        assert evt.find("EVENT-SOURCE-REF").get("DEST") == "VARIABLE-ACCESS"

    def test_writeDataWriteCompletedEvent_optional_children_omitted(self, writer):
        behavior = _make_behavior()
        event = behavior.createDataWriteCompletedEvent("dwc")
        parent = _parent()
        writer.writeDataWriteCompletedEvent(parent, event)
        evt = parent[0]
        assert evt.tag == "DATA-WRITE-COMPLETED-EVENT"
        assert evt.find("EVENT-SOURCE-REF") is None

    def test_writeDataWriteCompletedEvent_none(self, writer):
        parent = _parent()
        writer.writeDataWriteCompletedEvent(parent, None)
        assert len(parent) == 0


class TestWriterSwcInternalBehaviorEventsDispatch:
    def test_dispatches_all_event_types(self, writer):
        behavior = _make_behavior()
        behavior.createTimingEvent("te")
        behavior.createInitEvent("ie")
        behavior.createBackgroundEvent("be")
        behavior.createModeSwitchedAckEvent("msa")
        behavior.createDataSendCompletedEvent("dsc")
        behavior.createAsynchronousServerCallReturnsEvent("ascr")
        behavior.createInternalTriggerOccurredEvent("ito")
        behavior.createDataWriteCompletedEvent("dwc")
        behavior.createExternalTriggerOccurredEvent("eto")
        behavior.createTransformerHardErrorEvent("the")
        behavior.createOsTaskExecutionEvent("ote")
        parent = _parent()
        writer.writeSwcInternalBehaviorEvents(parent, behavior)
        events_tag = parent.find("EVENTS")
        assert events_tag is not None
        tags = {c.tag for c in events_tag}
        assert "TIMING-EVENT" in tags
        assert "INIT-EVENT" in tags
        assert "BACKGROUND-EVENT" in tags
        assert "MODE-SWITCHED-ACK-EVENT" in tags
        assert "DATA-SEND-COMPLETED-EVENT" in tags
        assert "ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT" in tags
        assert "INTERNAL-TRIGGER-OCCURRED-EVENT" in tags
        assert "DATA-WRITE-COMPLETED-EVENT" in tags
        assert "EXTERNAL-TRIGGER-OCCURRED-EVENT" in tags
        assert "TRANSFORMER-HARD-ERROR-EVENT" in tags
        assert "OS-TASK-EXECUTION-EVENT" in tags

    def test_dispatches_operation_and_data_events(self, writer):
        behavior = _make_behavior()
        e1 = behavior.createOperationInvokedEvent("oe")
        iref = POperationInAtomicSwcInstanceRef()
        iref.setContextPPortRef(_ref("/p"))
        e1.setOperationIRef(iref)
        e2 = behavior.createDataReceivedEvent("dre")
        dref = RVariableInAtomicSwcInstanceRef()
        dref.setContextRPortRef(_ref("/rp"))
        e2.setDataIRef(dref)
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ModeDeclaration import ModeActivationKind

        e3 = behavior.createSwcModeSwitchEvent("mse")
        e3.setActivation(ModeActivationKind().setValue(ModeActivationKind.ON_ENTRY))
        parent = _parent()
        writer.writeSwcInternalBehaviorEvents(parent, behavior)
        tags = {c.tag for c in parent.find("EVENTS")}
        assert "OPERATION-INVOKED-EVENT" in tags
        assert "DATA-RECEIVED-EVENT" in tags
        assert "SWC-MODE-SWITCH-EVENT" in tags

    def test_no_events_no_tag(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeSwcInternalBehaviorEvents(parent, behavior)
        assert parent.find("EVENTS") is None


# ==================== InternalBehavior writers ====================


class TestWriterInternalBehavior:
    def test_writeExclusiveAreas(self, writer):
        behavior = _make_behavior()
        behavior.createExclusiveArea("ea1")
        parent = _parent()
        writer.writeExclusiveAreas(parent, behavior)
        areas = parent.find("EXCLUSIVE-AREAS")
        assert areas is not None
        assert areas[0].tag == "EXCLUSIVE-AREA"
        assert areas[0].find("SHORT-NAME").text == "ea1"

    def test_writeExclusiveAreas_multiple(self, writer):
        behavior = _make_behavior()
        behavior.createExclusiveArea("ea1")
        behavior.createExclusiveArea("ea2")
        parent = _parent()
        writer.writeExclusiveAreas(parent, behavior)
        areas = parent.find("EXCLUSIVE-AREAS")
        names = [a.find("SHORT-NAME").text for a in areas.findall("EXCLUSIVE-AREA")]
        assert names == ["ea1", "ea2"]

    def test_writeExclusiveAreas_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeExclusiveAreas(parent, behavior)
        assert parent.find("EXCLUSIVE-AREAS") is None

    def test_writeSwcInternalBehaviorExclusiveAreaPolicies_s_t(self, writer):
        behavior = _make_behavior()
        policy = SwcExclusiveAreaPolicy()
        policy.setChecksum(String().setValue("9001"))
        policy.setTimestamp(DateTime().setValue("2024-01-01T00:00:00Z"))
        policy.setApiPrinciple(ApiPrincipleEnum().setValue(ApiPrincipleEnum.PER_EXECUTABLE))
        policy.setExclusiveAreaRef(_ref("/ea1", "EXCLUSIVE-AREA"))
        behavior.addExclusiveAreaPolicy(policy)
        parent = _parent()
        writer.writeSwcInternalBehaviorExclusiveAreaPolicies(parent, behavior)
        wrapper = parent.find("EXCLUSIVE-AREA-POLICYS")
        assert wrapper is not None
        policy_element = wrapper.find("SWC-EXCLUSIVE-AREA-POLICY")
        assert policy_element is not None
        assert policy_element.attrib["S"] == "9001"
        assert policy_element.attrib["T"] == "2024-01-01T00:00:00Z"
        assert policy_element.find("API-PRINCIPLE").text == "PER-EXECUTABLE"
        assert policy_element.find("EXCLUSIVE-AREA-REF").text == "/ea1"

    def test_writeSwcInternalBehaviorExclusiveAreaPolicies_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeSwcInternalBehaviorExclusiveAreaPolicies(parent, behavior)
        assert parent.find("EXCLUSIVE-AREA-POLICYS") is None

    def test_writeConstantValueMappingRefs(self, writer):
        behavior = _make_behavior()
        behavior.addConstantValueMappingRef(_ref("/cvm1", "CONSTANT-SPECIFICATION-MAPPING-SET"))
        behavior.addConstantValueMappingRef(_ref("/cvm2", "CONSTANT-SPECIFICATION-MAPPING-SET"))
        parent = _parent()
        writer.writeInternalBehaviorConstantValueMappingRefs(parent, behavior)
        refs_tag = parent.find("CONSTANT-VALUE-MAPPING-REFS")
        assert refs_tag is not None
        refs = refs_tag.findall("CONSTANT-VALUE-MAPPING-REF")
        assert len(refs) == 2
        assert refs[0].text == "/cvm1"
        assert refs[0].get("DEST") == "CONSTANT-SPECIFICATION-MAPPING-SET"
        assert refs[1].text == "/cvm2"

    def test_writeConstantValueMappingRefs_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeInternalBehaviorConstantValueMappingRefs(parent, behavior)
        assert parent.find("CONSTANT-VALUE-MAPPING-REFS") is None

    def test_writeExclusiveAreaNestingOrders(self, writer):
        behavior = _make_behavior()
        nesting_order = behavior.createExclusiveAreaNestingOrder("o1")
        nesting_order.addExclusiveAreaRef(_ref("/ea1", "EXCLUSIVE-AREA"))
        nesting_order.addExclusiveAreaRef(_ref("/ea2", "EXCLUSIVE-AREA"))
        parent = _parent()
        writer.writeExclusiveAreaNestingOrders(parent, behavior)
        orders = parent.find("EXCLUSIVE-AREA-NESTING-ORDERS")
        assert orders is not None
        assert orders[0].tag == "EXCLUSIVE-AREA-NESTING-ORDER"
        assert orders[0].find("SHORT-NAME").text == "o1"
        refs = orders[0].findall("EXCLUSIVE-AREA-REFS/EXCLUSIVE-AREA-REF")
        assert len(refs) == 2
        assert refs[0].text == "/ea1"
        assert refs[1].text == "/ea2"

    def test_writeExclusiveAreaNestingOrders_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeExclusiveAreaNestingOrders(parent, behavior)
        assert parent.find("EXCLUSIVE-AREA-NESTING-ORDERS") is None

    def test_writeDataTypeMappingRefs(self, writer):
        behavior = _make_behavior()
        behavior.addDataTypeMappingRef(_ref("/dtm", "DATA-TYPE-MAPPING"))
        parent = _parent()
        writer.writeDataTypeMappingRefs(parent, behavior)
        refs = parent.find("DATA-TYPE-MAPPING-REFS")
        assert refs is not None
        assert refs[0].tag == "DATA-TYPE-MAPPING-REF"

    def test_writeDataTypeMappingRefs_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeDataTypeMappingRefs(parent, behavior)
        assert parent.find("DATA-TYPE-MAPPING-REFS") is None

    def test_writeInternalBehaviorStaticMemories(self, writer):
        behavior = _make_behavior()
        behavior.createStaticMemory("sm1")
        parent = _parent()
        writer.writeInternalBehaviorStaticMemories(parent, behavior)
        mem = parent.find("STATIC-MEMORYS")
        assert mem is not None
        assert mem[0].tag == "VARIABLE-DATA-PROTOTYPE"

    def test_writeInternalBehaviorStaticMemories_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeInternalBehaviorStaticMemories(parent, behavior)
        assert parent.find("STATIC-MEMORYS") is None

    def test_writeInternalBehavior(self, writer):
        behavior = _make_behavior()
        behavior.createConstantMemory("cm1")
        behavior.addDataTypeMappingRef(_ref("/dtm"))
        behavior.createExclusiveArea("ea1")
        behavior.createStaticMemory("sm1")
        parent = _parent()
        writer.writeInternalBehavior(parent, behavior)
        assert parent.find("SHORT-NAME") is not None
        assert parent.find("CONSTANT-MEMORYS") is not None
        assert parent.find("DATA-TYPE-MAPPING-REFS") is not None
        assert parent.find("EXCLUSIVE-AREAS") is not None
        assert parent.find("STATIC-MEMORYS") is not None


# ==================== VariableAccess / ParameterAccess writers ====================


class TestWriterVariableAccess:
    def test_setVariableInAtomicSWCTypeInstanceRef(self, writer):
        iref = VariableInAtomicSWCTypeInstanceRef()
        iref.setPortPrototypeRef(_ref("/pp", "P-PORT-PROTOTYPE"))
        iref.setTargetDataPrototypeRef(_ref("/dp", "VARIABLE-DATA-PROTOTYPE"))
        parent = _parent()
        writer.setVariableInAtomicSWCTypeInstanceRef(parent, "VARIABLE-IREF", iref)
        assert parent[0].tag == "VARIABLE-IREF"
        assert parent[0].find("PORT-PROTOTYPE-REF") is not None

    def test_setVariableInAtomicSWCTypeInstanceRef_none(self, writer):
        parent = _parent()
        writer.setVariableInAtomicSWCTypeInstanceRef(parent, "VARIABLE-IREF", None)
        assert len(parent) == 0

    def test_setAutosarVariableRef(self, writer):
        ref = AutosarVariableRef()
        iref = VariableInAtomicSWCTypeInstanceRef()
        iref.setPortPrototypeRef(_ref("/pp"))
        ref.setAutosarVariableIRef(iref)
        ref.setLocalVariableRef(_ref("/lv"))
        parent = _parent()
        writer.setAutosarVariableRef(parent, "ACCESSED-VARIABLE", ref)
        av = parent.find("ACCESSED-VARIABLE")
        assert av is not None
        assert av.find("AUTOSAR-VARIABLE-IREF") is not None
        assert av.find("LOCAL-VARIABLE-REF") is not None

    def test_setAutosarVariableRef_none(self, writer):
        parent = _parent()
        writer.setAutosarVariableRef(parent, "ACCESSED-VARIABLE", None)
        assert len(parent) == 0

    def test_writeVariableAccess(self, writer):
        behavior = _make_behavior()
        runnable = behavior.createRunnableEntity("r1")
        access = runnable.createDataReadAccess("va")
        ref = AutosarVariableRef()
        iref = VariableInAtomicSWCTypeInstanceRef()
        iref.setPortPrototypeRef(_ref("/pp"))
        ref.setAutosarVariableIRef(iref)
        access.setAccessedVariable(ref)
        parent = _parent()
        writer.writeVariableAccess(parent, access)
        va = parent.find("VARIABLE-ACCESS")
        assert va is not None
        assert va.find("ACCESSED-VARIABLE") is not None

    def test_writeVariableAccess_full(self, writer):
        behavior = _make_behavior()
        runnable = behavior.createRunnableEntity("r1")
        access = runnable.createDataReadAccess("va")
        ref = AutosarVariableRef()
        iref = VariableInAtomicSWCTypeInstanceRef()
        iref.setPortPrototypeRef(_ref("/pp", "R-PORT-PROTOTYPE"))
        iref.setTargetDataPrototypeRef(_ref("/Var", "VARIABLE-DATA-PROTOTYPE"))
        ref.setAutosarVariableIRef(iref)
        access.setAccessedVariable(ref)
        access.setScope(VariableAccessScopeEnum().setValue(VariableAccessScopeEnum.COMMUNICATION_INTRA_PARTITION))
        parent = _parent()
        writer.writeVariableAccess(parent, access)
        va = parent.find("VARIABLE-ACCESS")
        assert va is not None
        assert va.find("ACCESSED-VARIABLE/AUTOSAR-VARIABLE-IREF/PORT-PROTOTYPE-REF").text == "/pp"
        assert va.find("ACCESSED-VARIABLE/AUTOSAR-VARIABLE-IREF/TARGET-DATA-PROTOTYPE-REF").text == "/Var"
        assert va.find("SCOPE").text == "COMMUNICATION-INTRA-PARTITION"
        children = [child.tag for child in va]
        assert children.index("ACCESSED-VARIABLE") < children.index("SCOPE")

    def test_writeVariableAccess_optional_children_omitted(self, writer):
        behavior = _make_behavior()
        runnable = behavior.createRunnableEntity("r1")
        runnable.createDataReadAccess("va")
        parent = _parent()
        writer.writeVariableAccess(parent, runnable.getDataReadAccesses()[0])
        va = parent.find("VARIABLE-ACCESS")
        assert va is not None
        assert va.find("SHORT-NAME").text == "va"
        assert va.find("ACCESSED-VARIABLE") is None
        assert va.find("SCOPE") is None


class TestWriterParameterAccess:
    def test_setParameterInAtomicSWCTypeInstanceRef(self, writer):
        iref = ParameterInAtomicSWCTypeInstanceRef()
        iref.setPortPrototypeRef(_ref("/pp"))
        iref.setTargetDataPrototypeRef(_ref("/dp"))
        parent = _parent()
        writer.setParameterInAtomicSWCTypeInstanceRef(parent, "PARAM-IREF", iref)
        assert parent[0].tag == "PARAM-IREF"
        assert parent[0].find("PORT-PROTOTYPE-REF") is not None

    def test_setParameterInAtomicSWCTypeInstanceRef_none(self, writer):
        parent = _parent()
        writer.setParameterInAtomicSWCTypeInstanceRef(parent, "PARAM-IREF", None)
        assert len(parent) == 0

    def test_setParameterInAtomicSWCTypeInstanceRef_atpDerived_base_not_written(self, writer):
        iref = ParameterInAtomicSWCTypeInstanceRef()
        iref.setBaseRef(_ref("/base"))
        parent = _parent()
        writer.setParameterInAtomicSWCTypeInstanceRef(parent, "PARAM-IREF", iref)
        # base is <<atpDerived>> and must NOT be serialized as BASE-REF
        assert parent[0].find("BASE-REF") is None

    def test_setParameterInAtomicSWCTypeInstanceRef_context_list(self, writer):
        iref = ParameterInAtomicSWCTypeInstanceRef()
        iref.addContextDataPrototypeRef(_ref("/c1"))
        iref.addContextDataPrototypeRef(_ref("/c2"))
        parent = _parent()
        writer.setParameterInAtomicSWCTypeInstanceRef(parent, "PARAM-IREF", iref)
        ctx_refs = parent[0].findall("CONTEXT-DATA-PROTOTYPE-REF")
        assert len(ctx_refs) == 2

    def test_setAutosarParameterRef(self, writer):
        pref = AutosarParameterRef()
        iref = ParameterInAtomicSWCTypeInstanceRef()
        iref.setPortPrototypeRef(_ref("/pp"))
        pref.setAutosarParameterIRef(iref)
        pref.setLocalParameterRef(_ref("/lp"))
        parent = _parent()
        writer.setAutosarParameterRef(parent, "ACCESSED-PARAMETER", pref)
        ap = parent.find("ACCESSED-PARAMETER")
        assert ap is not None
        assert ap.find("AUTOSAR-PARAMETER-IREF") is not None
        assert ap.find("LOCAL-PARAMETER-REF") is not None

    def test_setAutosarParameterRef_none(self, writer):
        parent = _parent()
        writer.setAutosarParameterRef(parent, "ACCESSED-PARAMETER", None)
        assert len(parent) == 0

    def test_writeParameterAccess(self, writer):
        behavior = _make_behavior()
        runnable = behavior.createRunnableEntity("r1")
        pa = runnable.createParameterAccess("pa1")
        pref = AutosarParameterRef()
        iref = ParameterInAtomicSWCTypeInstanceRef()
        iref.setPortPrototypeRef(_ref("/pp"))
        pref.setAutosarParameterIRef(iref)
        pa.setAccessedParameter(pref)
        parent = _parent()
        writer.writeParameterAccess(parent, pa)
        elem = parent.find("PARAMETER-ACCESS")
        assert elem is not None
        assert elem.find("ACCESSED-PARAMETER") is not None

    def test_writeParameterAccess_full(self, writer):
        behavior = _make_behavior()
        runnable = behavior.createRunnableEntity("r1")
        pa = runnable.createParameterAccess("pa1")
        pref = AutosarParameterRef()
        iref = ParameterInAtomicSWCTypeInstanceRef()
        iref.setPortPrototypeRef(_ref("/pp"))
        pref.setAutosarParameterIRef(iref)
        pref.setLocalParameterRef(_ref("/lp", "PARAMETER-DATA-PROTOTYPE"))
        pa.setAccessedParameter(pref)
        props = SwDataDefProps()
        props.setSwCalibrationAccess(SwCalibrationAccessEnum().setValue(SwCalibrationAccessEnum.NOT_ACCESSIBLE))
        pa.setSwDataDefProps(props)
        parent = _parent()
        writer.writeParameterAccess(parent, pa)
        elem = parent.find("PARAMETER-ACCESS")
        assert elem is not None
        assert elem.find("ACCESSED-PARAMETER/AUTOSAR-PARAMETER-IREF/PORT-PROTOTYPE-REF").text == "/pp"
        assert elem.find("ACCESSED-PARAMETER/LOCAL-PARAMETER-REF").text == "/lp"
        props_elem = elem.find("SW-DATA-DEF-PROPS")
        assert props_elem is not None
        assert props_elem.find("SW-DATA-DEF-PROPS-VARIANTS/SW-DATA-DEF-PROPS-CONDITIONAL/SW-CALIBRATION-ACCESS").text == "NOT-ACCESSIBLE"
        children = [child.tag for child in elem]
        assert children.index("ACCESSED-PARAMETER") < children.index("SW-DATA-DEF-PROPS")

    def test_writeParameterAccess_optional_children_omitted(self, writer):
        behavior = _make_behavior()
        runnable = behavior.createRunnableEntity("r1")
        pa = runnable.createParameterAccess("pa1")
        parent = _parent()
        writer.writeParameterAccess(parent, pa)
        elem = parent.find("PARAMETER-ACCESS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "pa1"
        assert elem.find("ACCESSED-PARAMETER") is None
        assert elem.find("SW-DATA-DEF-PROPS") is None


class TestParameterAccessRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of a ParameterAccess with accessedParameter and swDataDefProps."""
        import os
        import tempfile

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        runnable = behavior.createRunnableEntity("r1")
        pa = runnable.createParameterAccess("pa1")
        pref = AutosarParameterRef()
        iref = ParameterInAtomicSWCTypeInstanceRef()
        iref.setPortPrototypeRef(_ref("/pp", "R-PORT-PROTOTYPE"))
        iref.setTargetDataPrototypeRef(_ref("/Prm", "PARAMETER-DATA-PROTOTYPE"))
        pref.setAutosarParameterIRef(iref)
        pa.setAccessedParameter(pref)
        props = SwDataDefProps()
        props.setSwCalibrationAccess(SwCalibrationAccessEnum().setValue(SwCalibrationAccessEnum.NOT_ACCESSIBLE))
        pa.setSwDataDefProps(props)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            pa_2 = behavior_2.getRunnableEntities()[0].getParameterAccesses()[0]
            assert pa_2.getShortName() == "pa1"
            assert pa_2.getAccessedParameter() is not None
            iref_2 = pa_2.getAccessedParameter().getAutosarParameterIRef()
            assert iref_2.getPortPrototypeRef().getValue() == "/pp"
            assert iref_2.getTargetDataPrototypeRef().getValue() == "/Prm"
            assert pa_2.getAccessedParameter().getLocalParameterRef() is None
            assert pa_2.getSwDataDefProps() is not None
            assert pa_2.getSwDataDefProps().getSwCalibrationAccess().getValue() == SwCalibrationAccessEnum.NOT_ACCESSIBLE
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that an empty ParameterAccess round-trips with no optional children."""
        import os
        import tempfile

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        runnable = behavior.createRunnableEntity("r1")
        runnable.createParameterAccess("pa1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            pa_2 = app_2.getInternalBehavior().getRunnableEntities()[0].getParameterAccesses()[0]
            assert pa_2.getShortName() == "pa1"
            assert pa_2.getAccessedParameter() is None
            assert pa_2.getSwDataDefProps() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestVariableAccessRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of a VariableAccess with accessedVariable and scope."""
        import os
        import tempfile

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        runnable = behavior.createRunnableEntity("r1")
        va = runnable.createDataReadAccess("va1")
        ref = AutosarVariableRef()
        iref = VariableInAtomicSWCTypeInstanceRef()
        iref.setPortPrototypeRef(_ref("/pp", "R-PORT-PROTOTYPE"))
        iref.setTargetDataPrototypeRef(_ref("/Var", "VARIABLE-DATA-PROTOTYPE"))
        ref.setAutosarVariableIRef(iref)
        va.setAccessedVariable(ref)
        va.setScope(VariableAccessScopeEnum().setValue(VariableAccessScopeEnum.COMMUNICATION_INTRA_PARTITION))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            va_2 = app_2.getInternalBehavior().getRunnableEntities()[0].getDataReadAccesses()[0]
            assert va_2.getShortName() == "va1"
            assert va_2.getAccessedVariable() is not None
            iref_2 = va_2.getAccessedVariable().getAutosarVariableIRef()
            assert iref_2.getPortPrototypeRef().getValue() == "/pp"
            assert iref_2.getTargetDataPrototypeRef().getValue() == "/Var"
            assert va_2.getAccessedVariable().getLocalVariableRef() is None
            assert va_2.getScope() is not None
            assert va_2.getScope().getValue() == VariableAccessScopeEnum.COMMUNICATION_INTRA_PARTITION
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that an empty VariableAccess round-trips with no optional children."""
        import os
        import tempfile

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        runnable = behavior.createRunnableEntity("r1")
        runnable.createDataReadAccess("va1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            va_2 = app_2.getInternalBehavior().getRunnableEntities()[0].getDataReadAccesses()[0]
            assert va_2.getShortName() == "va1"
            assert va_2.getAccessedVariable() is None
            assert va_2.getScope() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


# ==================== InternalTriggeringPoint writers ====================


class TestWriterInternalTriggeringPoint:
    def test_writeRunnableEntityInternalTriggeringPoints(self, writer):
        behavior = _make_behavior()
        runnable = behavior.createRunnableEntity("r1")
        point = runnable.createInternalTriggeringPoint("itp")
        point.setSwImplPolicy(SwImplPolicyEnum().setValue(SwImplPolicyEnum.QUEUED))
        parent = _parent()
        writer.writeRunnableEntityInternalTriggeringPoints(parent, runnable)
        wrapper = parent.find("INTERNAL-TRIGGERING-POINTS")
        assert wrapper is not None
        itp = wrapper.find("INTERNAL-TRIGGERING-POINT")
        assert itp is not None
        assert itp.find("SHORT-NAME").text == "itp"
        assert itp.find("SW-IMPL-POLICY").text == "QUEUED"

    def test_writeRunnableEntityInternalTriggeringPoints_empty(self, writer):
        behavior = _make_behavior()
        runnable = behavior.createRunnableEntity("r1")
        parent = _parent()
        writer.writeRunnableEntityInternalTriggeringPoints(parent, runnable)
        assert parent.find("INTERNAL-TRIGGERING-POINTS") is None

    def test_writeInternalTriggeringPoint(self, writer):
        behavior = _make_behavior()
        runnable = behavior.createRunnableEntity("r1")
        point = runnable.createInternalTriggeringPoint("itp")
        point.setSwImplPolicy(SwImplPolicyEnum().setValue(SwImplPolicyEnum.STANDARD))
        parent = _parent()
        writer.writeInternalTriggeringPoint(parent, point)
        itp = parent.find("INTERNAL-TRIGGERING-POINT")
        assert itp is not None
        assert itp.find("SHORT-NAME").text == "itp"
        assert itp.find("SW-IMPL-POLICY").text == "STANDARD"

    def test_writeInternalTriggeringPoint_optional_children_omitted(self, writer):
        behavior = _make_behavior()
        runnable = behavior.createRunnableEntity("r1")
        runnable.createInternalTriggeringPoint("itp")
        parent = _parent()
        writer.writeInternalTriggeringPoint(parent, list(runnable.getInternalTriggeringPoints())[0])
        itp = parent.find("INTERNAL-TRIGGERING-POINT")
        assert itp is not None
        assert itp.find("SHORT-NAME").text == "itp"
        assert itp.find("SW-IMPL-POLICY") is None

    def test_writeInternalTriggeringPoint_none(self, writer):
        parent = _parent()
        writer.writeInternalTriggeringPoint(parent, None)
        assert len(parent) == 0


class TestInternalTriggeringPointRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of an InternalTriggeringPoint with swImplPolicy."""
        import os
        import tempfile

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        runnable = behavior.createRunnableEntity("r1")
        point = runnable.createInternalTriggeringPoint("itp1")
        point.setSwImplPolicy(SwImplPolicyEnum().setValue(SwImplPolicyEnum.QUEUED))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            itp_2 = list(app_2.getInternalBehavior().getRunnableEntities()[0].getInternalTriggeringPoints())[0]
            assert itp_2.getShortName() == "itp1"
            policy = itp_2.getSwImplPolicy()
            assert isinstance(policy, SwImplPolicyEnum)
            assert policy.getValue() == "QUEUED"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that an InternalTriggeringPoint without swImplPolicy round-trips without the element."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        runnable = behavior.createRunnableEntity("r1")
        runnable.createInternalTriggeringPoint("itp1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            assert saved.find(".//INTERNAL-TRIGGERING-POINT/SW-IMPL-POLICY") is None
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            itp_2 = list(app_2.getInternalBehavior().getRunnableEntities()[0].getInternalTriggeringPoints())[0]
            assert itp_2.getShortName() == "itp1"
            assert itp_2.getSwImplPolicy() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


# ==================== RunnableEntity writers ====================


class TestWriterRunnableEntity:
    def test_writeRunnableEntity_minimal(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        parent = _parent()
        writer.writeRunnableEntity(parent, entity)
        re_elem = parent.find("RUNNABLE-ENTITY")
        assert re_elem is not None
        assert re_elem.find("SHORT-NAME").text == "re1"

    def test_writeRunnableEntity_full(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        entity.setCanBeInvokedConcurrently(_bool(True))
        entity.setSymbol(_literal("sym"))
        arg = RunnableEntityArgument()
        arg.setSymbol(_literal("argSym"))
        entity.addArgument(arg)
        entity.createDataReadAccess("dr1")
        entity.createDataWriteAccess("dw1")
        entity.createDataReceivePointByArgument("drp1")
        entity.createDataReceivePointByValue("drpv1")
        entity.createDataSendPoint("ds1")
        entity.createReadLocalVariable("rl1")
        entity.createWrittenLocalVariable("wl1")
        entity.createParameterAccess("pa1")
        sync = entity.createSynchronousServerCallPoint("scp1")
        rop = ROperationInAtomicSwcInstanceRef()
        rop.setContextRPortRef(_ref("/rp"))
        rop.setTargetRequiredOperationRef(_ref("/op"))
        sync.operationIRef = rop
        entity.createAsynchronousServerCallPoint("acp1")
        entity.createAsynchronousServerCallResultPoint("arp1")
        parent = _parent()
        writer.writeRunnableEntity(parent, entity)
        re_elem = parent.find("RUNNABLE-ENTITY")
        assert re_elem.find("CAN-BE-INVOKED-CONCURRENTLY").text == "true"
        assert re_elem.find("SYMBOL").text == "sym"
        assert re_elem.find("ARGUMENTS") is not None
        assert re_elem.find("DATA-READ-ACCESSS") is not None
        assert re_elem.find("DATA-WRITE-ACCESSS") is not None
        assert re_elem.find("DATA-RECEIVE-POINT-BY-ARGUMENTS") is not None
        assert re_elem.find("DATA-RECEIVE-POINT-BY-VALUES") is not None
        assert re_elem.find("DATA-SEND-POINTS") is not None
        assert re_elem.find("READ-LOCAL-VARIABLES") is not None
        assert re_elem.find("WRITTEN-LOCAL-VARIABLES") is not None
        assert re_elem.find("PARAMETER-ACCESSS") is not None
        assert re_elem.find("SERVER-CALL-POINTS") is not None
        assert re_elem.find("ASYNCHRONOUS-SERVER-CALL-RESULT-POINTS") is not None

    def test_writeRunnableEntity_none(self, writer):
        parent = _parent()
        writer.writeRunnableEntity(parent, None)
        assert len(parent) == 0

    def test_writeRunnableEntity_wait_point(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        wp = entity.createWaitPoint("wp1")
        wp.setTimeout(_time(5.0))
        wp.setTriggerRef(_ref("/Event", dest="RTEEvent"))
        parent = _parent()
        writer.writeRunnableEntity(parent, entity)
        re_elem = parent.find("RUNNABLE-ENTITY")
        wait_points = re_elem.find("WAIT-POINTS")
        assert wait_points is not None
        wp_elem = wait_points.find("WAIT-POINT")
        assert wp_elem is not None
        assert wp_elem.find("SHORT-NAME").text == "wp1"
        assert wp_elem.find("TIMEOUT").text == "5.0"
        assert wp_elem.find("TRIGGER-REF").text == "/Event"

    def test_writeRunnableEntity_wait_point_empty_no_wrapper(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        parent = _parent()
        writer.writeRunnableEntity(parent, entity)
        re_elem = parent.find("RUNNABLE-ENTITY")
        assert re_elem.find("WAIT-POINTS") is None

    def test_writeRunnableEntityModeAccessPoints_pmode(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        point = ModeAccessPoint()
        iref = PModeGroupInAtomicSwcInstanceRef()
        iref.setContextPPortRef(_ref("/pp"))
        iref.setTargetModeGroupRef(_ref("/mg"))
        point.setModeGroupIRef(iref)
        entity.addModeAccessPoint(point)
        parent = _parent()
        writer.writeRunnableEntityModeAccessPoints(parent, entity)
        assert parent.find("MODE-ACCESS-POINTS") is not None

    def test_writeRunnableEntityModeAccessPoints_with_ident(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        point = ModeAccessPoint()
        point.createIdent("map_ident")
        iref = PModeGroupInAtomicSwcInstanceRef()
        iref.setContextPPortRef(_ref("/pp"))
        iref.setTargetModeGroupRef(_ref("/mg"))
        point.setModeGroupIRef(iref)
        entity.addModeAccessPoint(point)
        parent = _parent()
        writer.writeRunnableEntityModeAccessPoints(parent, entity)
        point_elem = parent.find("MODE-ACCESS-POINTS").find("MODE-ACCESS-POINT")
        ident_elem = point_elem.find("IDENT")
        assert ident_elem is not None
        assert ident_elem.find("SHORT-NAME").text == "map_ident"

    def test_writeRunnableEntityModeAccessPoints_rmode(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        point = ModeAccessPoint()
        iref = RModeGroupInAtomicSWCInstanceRef()
        iref.setContextRPortRef(_ref("/rp"))
        iref.setTargetModeGroupRef(_ref("/mg"))
        point.setModeGroupIRef(iref)
        entity.addModeAccessPoint(point)
        parent = _parent()
        writer.writeRunnableEntityModeAccessPoints(parent, entity)
        assert parent.find("MODE-ACCESS-POINTS") is not None

    def test_writeRunnableEntityModeAccessPoints_empty(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        parent = _parent()
        writer.writeRunnableEntityModeAccessPoints(parent, entity)
        assert parent.find("MODE-ACCESS-POINTS") is None

    def test_writeRunnableEntityModeAccessPoints_rmode_values(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        point = ModeAccessPoint()
        iref = RModeGroupInAtomicSWCInstanceRef()
        iref.setContextRPortRef(_ref("/rp", "R-PORT-PROTOTYPE"))
        iref.setTargetModeGroupRef(_ref("/mg", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        point.setModeGroupIRef(iref)
        entity.addModeAccessPoint(point)
        parent = _parent()
        writer.writeRunnableEntityModeAccessPoints(parent, entity)
        wrapper = parent.find("MODE-ACCESS-POINTS")
        point_elem = wrapper.find("MODE-ACCESS-POINT")
        mode_group_iref = point_elem.find("MODE-GROUP-IREF")
        assert mode_group_iref is not None
        r_iref_elem = mode_group_iref.find("R-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF")
        assert r_iref_elem is not None
        context_ref = r_iref_elem.find("CONTEXT-R-PORT-REF")
        assert context_ref.get("DEST") == "R-PORT-PROTOTYPE"
        assert context_ref.text == "/rp"
        target_ref = r_iref_elem.find("TARGET-MODE-GROUP-REF")
        assert target_ref.get("DEST") == "MODE-DECLARATION-GROUP-PROTOTYPE"
        assert target_ref.text == "/mg"

    def test_writeRunnableEntityModeAccessPoints_pmode_values(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        point = ModeAccessPoint()
        iref = PModeGroupInAtomicSwcInstanceRef()
        iref.setContextPPortRef(_ref("/pp", "P-PORT-PROTOTYPE"))
        iref.setTargetModeGroupRef(_ref("/mg", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        point.setModeGroupIRef(iref)
        entity.addModeAccessPoint(point)
        parent = _parent()
        writer.writeRunnableEntityModeAccessPoints(parent, entity)
        point_elem = parent.find("MODE-ACCESS-POINTS").find("MODE-ACCESS-POINT")
        mode_group_iref = point_elem.find("MODE-GROUP-IREF")
        assert mode_group_iref is not None
        p_iref_elem = mode_group_iref.find("P-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF")
        assert p_iref_elem is not None
        context_ref = p_iref_elem.find("CONTEXT-P-PORT-REF")
        assert context_ref.get("DEST") == "P-PORT-PROTOTYPE"
        assert context_ref.text == "/pp"
        target_ref = p_iref_elem.find("TARGET-MODE-GROUP-REF")
        assert target_ref.get("DEST") == "MODE-DECLARATION-GROUP-PROTOTYPE"
        assert target_ref.text == "/mg"

    def test_writeRunnableEntityModeAccessPoints_optional_children_omitted(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        point = ModeAccessPoint()
        entity.addModeAccessPoint(point)
        parent = _parent()
        writer.writeRunnableEntityModeAccessPoints(parent, entity)
        point_elem = parent.find("MODE-ACCESS-POINTS").find("MODE-ACCESS-POINT")
        assert point_elem.find("IDENT") is None
        assert point_elem.find("MODE-GROUP-IREF") is None

    def test_writeRunnableEntityExternalTriggeringPoints(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        point = ExternalTriggeringPoint()
        point.createIdent("ExtTrigger")
        trigger = PTriggerInAtomicSwcTypeInstanceRef()
        trigger.setContextPPortRef(_ref("/pp"))
        trigger.setTargetTriggerRef(_ref("/trig"))
        point.setTrigger(trigger)
        point.setChecksum(String().setValue("7001"))
        point.setTimestamp(DateTime().setValue("2024-01-01T00:00:00Z"))
        point.setVariationPoint(_variation_point())
        entity.addExternalTriggeringPoint(point)
        parent = _parent()
        writer.writeRunnableEntity(parent, entity)
        re_elem = parent.find("RUNNABLE-ENTITY")
        points_tag = re_elem.find("EXTERNAL-TRIGGERING-POINTS")
        assert points_tag is not None
        etp = points_tag.find("EXTERNAL-TRIGGERING-POINT")
        assert etp.attrib["S"] == "7001"
        assert etp.attrib["T"] == "2024-01-01T00:00:00Z"
        assert etp.find("IDENT/SHORT-NAME").text == "ExtTrigger"
        assert etp.find("TRIGGER-IREF/CONTEXT-P-PORT-REF").text == "/pp"
        assert etp.find("TRIGGER-IREF/TARGET-TRIGGER-REF").text == "/trig"
        assert [elem.tag for elem in etp] == ["IDENT", "TRIGGER-IREF", "VARIATION-POINT"]
        assert etp.find("VARIATION-POINT").find("SHORT-LABEL").text == "vp1"

    def test_writeRunnableEntityExternalTriggeringPoints_empty(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        parent = _parent()
        writer.writeRunnableEntity(parent, entity)
        re_elem = parent.find("RUNNABLE-ENTITY")
        assert re_elem.find("EXTERNAL-TRIGGERING-POINTS") is None

    def test_writeRunnableEntityModeSwitchPoints(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        point = entity.createModeSwitchPoint("msp1")
        iref = PModeGroupInAtomicSwcInstanceRef()
        iref.setContextPPortRef(_ref("/pp"))
        iref.setTargetModeGroupRef(_ref("/mg"))
        point.setModeGroupIRef(iref)
        parent = _parent()
        writer.writeRunnableEntityModeSwitchPoints(parent, entity)
        pts = parent.find("MODE-SWITCH-POINTS")
        assert pts is not None
        assert pts[0].tag == "MODE-SWITCH-POINT"

    def test_writeRunnableEntityModeSwitchPoints_empty(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        parent = _parent()
        writer.writeRunnableEntityModeSwitchPoints(parent, entity)
        assert parent.find("MODE-SWITCH-POINTS") is None

    def test_writeRunnableEntityModeSwitchPoints_values(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        point = entity.createModeSwitchPoint("msp1")
        iref = PModeGroupInAtomicSwcInstanceRef()
        iref.setContextPPortRef(_ref("/pp", "P-PORT-PROTOTYPE"))
        iref.setTargetModeGroupRef(_ref("/mg", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        point.setModeGroupIRef(iref)
        parent = _parent()
        writer.writeRunnableEntityModeSwitchPoints(parent, entity)
        wrapper = parent.find("MODE-SWITCH-POINTS")
        point_elem = wrapper.find("MODE-SWITCH-POINT")
        assert point_elem is not None
        mode_group_iref = point_elem.find("MODE-GROUP-IREF")
        assert mode_group_iref is not None
        context_ref = mode_group_iref.find("CONTEXT-P-PORT-REF")
        assert context_ref.get("DEST") == "P-PORT-PROTOTYPE"
        assert context_ref.text == "/pp"
        target_ref = mode_group_iref.find("TARGET-MODE-GROUP-REF")
        assert target_ref.get("DEST") == "MODE-DECLARATION-GROUP-PROTOTYPE"
        assert target_ref.text == "/mg"

    def test_writeRunnableEntityModeSwitchPoints_optional_children_omitted(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        entity.createModeSwitchPoint("msp1")
        parent = _parent()
        writer.writeRunnableEntityModeSwitchPoints(parent, entity)
        point_elem = parent.find("MODE-SWITCH-POINTS").find("MODE-SWITCH-POINT")
        assert point_elem.find("MODE-GROUP-IREF") is None

    def test_writeRunnableEntityServerCallPoints(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        sync = entity.createSynchronousServerCallPoint("sync1")
        rop = ROperationInAtomicSwcInstanceRef()
        rop.setContextRPortRef(_ref("/rp"))
        rop.setTargetRequiredOperationRef(_ref("/op"))
        sync.operationIRef = rop
        async_pt = entity.createAsynchronousServerCallPoint("async1")
        arop = ROperationInAtomicSwcInstanceRef()
        arop.setContextRPortRef(_ref("/rp2"))
        arop.setTargetRequiredOperationRef(_ref("/op2"))
        async_pt.operationIRef = arop
        parent = _parent()
        writer.writeRunnableEntityServerCallPoints(parent, entity)
        pts = parent.find("SERVER-CALL-POINTS")
        assert pts is not None
        tags = {c.tag for c in pts}
        assert "SYNCHRONOUS-SERVER-CALL-POINT" in tags
        assert "ASYNCHRONOUS-SERVER-CALL-POINT" in tags

    def test_writeRunnableEntityServerCallPoints_empty(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        parent = _parent()
        writer.writeRunnableEntityServerCallPoints(parent, entity)
        assert parent.find("SERVER-CALL-POINTS") is None

    def test_writeRunnableEntityArguments_invalid(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        entity.addArgument(object())
        parent = _parent()
        with pytest.raises(NotImplementedError):
            writer.writeRunnableEntityArguments(parent, entity)

    def test_writeRunnableEntityDataReadAccesses(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        entity.createDataReadAccess("dr1")
        parent = _parent()
        writer.writeRunnableEntityDataReadAccesses(parent, entity)
        assert parent.find("DATA-READ-ACCESSS") is not None

    def test_writeRunnableEntityDataWriteAccesses(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        entity.createDataWriteAccess("dw1")
        parent = _parent()
        writer.writeRunnableEntityDataWriteAccesses(parent, entity)
        assert parent.find("DATA-WRITE-ACCESSS") is not None

    def test_writeRunnableEntityDataReceivePointByArguments(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        entity.createDataReceivePointByArgument("drp1")
        parent = _parent()
        writer.writeRunnableEntityDataReceivePointByArguments(parent, entity)
        assert parent.find("DATA-RECEIVE-POINT-BY-ARGUMENTS") is not None

    def test_writeRunnableEntityDataSendPoints(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        entity.createDataSendPoint("ds1")
        parent = _parent()
        writer.writeRunnableEntityDataSendPoints(parent, entity)
        assert parent.find("DATA-SEND-POINTS") is not None

    def test_writeRunnableEntityReadLocalVariables(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        entity.createReadLocalVariable("rl1")
        parent = _parent()
        writer.writeRunnableEntityReadLocalVariables(parent, entity)
        assert parent.find("READ-LOCAL-VARIABLES") is not None

    def test_writeRunnableEntityWrittenLocalVariable(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        entity.createWrittenLocalVariable("wl1")
        parent = _parent()
        writer.writeRunnableEntityWrittenLocalVariable(parent, entity)
        assert parent.find("WRITTEN-LOCAL-VARIABLES") is not None

    def test_writeRunnableEntityParameterAccesses(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        entity.createParameterAccess("pa1")
        parent = _parent()
        writer.writeRunnableEntityParameterAccesses(parent, entity)
        assert parent.find("PARAMETER-ACCESSS") is not None

    def test_writeRunnableEntityAsynchronousServerCallResultPoint(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        result_point = entity.createAsynchronousServerCallResultPoint("arp1")
        result_point.setAsynchronousServerCallPointRef(_ref("/points/acp", "ASYNCHRONOUS-SERVER-CALL-POINT"))
        parent = _parent()
        writer.writeRunnableEntityAsynchronousServerCallResultPoint(parent, entity)
        assert parent.find("ASYNCHRONOUS-SERVER-CALL-RESULT-POINTS") is not None
        ref = parent.find("ASYNCHRONOUS-SERVER-CALL-RESULT-POINTS/ASYNCHRONOUS-SERVER-CALL-RESULT-POINT/ASYNCHRONOUS-SERVER-CALL-POINT-REF")
        assert ref.text == "/points/acp"
        assert ref.get("DEST") == "ASYNCHRONOUS-SERVER-CALL-POINT"

    def test_writeRunnableEntityActivationReasons(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        reason = entity.createActivationReason("reason1")
        reason.setSymbol(_literal("sym"))
        reason.setBitPosition(_posint(7))
        parent = _parent()
        writer.writeRunnableEntity(parent, entity)
        re_elem = parent.find("RUNNABLE-ENTITY")
        reasons = re_elem.find("ACTIVATION-REASONS")
        assert reasons is not None
        reason_elem = reasons.find("EXECUTABLE-ENTITY-ACTIVATION-REASON")
        assert reason_elem is not None
        assert reason_elem.find("SHORT-NAME").text == "reason1"
        assert reason_elem.find("SYMBOL").text == "sym"
        assert reason_elem.find("BIT-POSITION").text == "7"

    def test_writeRunnableEntityActivationReasons_empty(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        parent = _parent()
        writer.writeRunnableEntity(parent, entity)
        re_elem = parent.find("RUNNABLE-ENTITY")
        assert re_elem.find("ACTIVATION-REASONS") is None


# ==================== SwcInternalBehavior collection writers ====================


class TestWriterSwcInternalBehaviorCollections:
    def test_writeSwcInternalBehaviorRunnables(self, writer):
        behavior = _make_behavior()
        behavior.createRunnableEntity("re1")
        parent = _parent()
        writer.writeSwcInternalBehaviorRunnables(parent, behavior)
        rs = parent.find("RUNNABLES")
        assert rs is not None
        assert rs[0].tag == "RUNNABLE-ENTITY"

    def test_writeSwcInternalBehaviorRunnables_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeSwcInternalBehaviorRunnables(parent, behavior)
        assert parent.find("RUNNABLES") is None

    def test_writeSwcInternalBehaviorImplicitInterRunnableVariables(self, writer):
        behavior = _make_behavior()
        behavior.createImplicitInterRunnableVariable("irv")
        parent = _parent()
        writer.writeSwcInternalBehaviorImplicitInterRunnableVariables(parent, behavior)
        wrapper = parent.find("IMPLICIT-INTER-RUNNABLE-VARIABLES")
        assert wrapper is not None
        proto = wrapper.find("VARIABLE-DATA-PROTOTYPE")
        assert proto is not None
        assert proto.find("SHORT-NAME").text == "irv"

    def test_writeSwcInternalBehaviorImplicitInterRunnableVariables_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeSwcInternalBehaviorImplicitInterRunnableVariables(parent, behavior)
        assert parent.find("IMPLICIT-INTER-RUNNABLE-VARIABLES") is None

    def test_writeSwcInternalBehaviorArTypedPerInstanceMemories(self, writer):
        behavior = _make_behavior()
        behavior.createArTypedPerInstanceMemory("ar1")
        parent = _parent()
        writer.writeSwcInternalBehaviorArTypedPerInstanceMemories(parent, behavior)
        m = parent.find("AR-TYPED-PER-INSTANCE-MEMORYS")
        assert m is not None
        assert m[0].tag == "VARIABLE-DATA-PROTOTYPE"

    def test_writeSwcInternalBehaviorArTypedPerInstanceMemories_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeSwcInternalBehaviorArTypedPerInstanceMemories(parent, behavior)
        assert parent.find("AR-TYPED-PER-INSTANCE-MEMORYS") is None

    def test_writeSwcInternalBehaviorExplicitInterRunnableVariables(self, writer):
        behavior = _make_behavior()
        behavior.createExplicitInterRunnableVariable("eiv1")
        parent = _parent()
        writer.writeSwcInternalBehaviorExplicitInterRunnableVariables(parent, behavior)
        e = parent.find("EXPLICIT-INTER-RUNNABLE-VARIABLES")
        assert e is not None
        assert e[0].tag == "VARIABLE-DATA-PROTOTYPE"

    def test_writeSwcInternalBehaviorExplicitInterRunnableVariables_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeSwcInternalBehaviorExplicitInterRunnableVariables(parent, behavior)
        assert parent.find("EXPLICIT-INTER-RUNNABLE-VARIABLES") is None

    def test_writeSwcInternalBehaviorInstantiationDataDefProps(self, writer):
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.InstantiationDataDefProps import (  # noqa E501
            InstantiationDataDefProps,
        )
        from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps

        behavior = _make_behavior()
        props = InstantiationDataDefProps()
        vref = AutosarVariableRef()
        props.setVariableInstance(vref)
        sddp = SwDataDefProps()
        props.setSwDataDefProps(sddp)
        behavior.addInstantiationDataDefProps(props)
        parent = _parent()
        writer.writeSwcInternalBehaviorInstantiationDataDefProps(parent, behavior)
        p = parent.find("INSTANTIATION-DATA-DEF-PROPSS")
        assert p is not None
        assert p[0].tag == "INSTANTIATION-DATA-DEF-PROPS"

    def test_writeSwcInternalBehaviorInstantiationDataDefProps_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeSwcInternalBehaviorInstantiationDataDefProps(parent, behavior)
        assert parent.find("INSTANTIATION-DATA-DEF-PROPSS") is None

    def test_writeSwcInternalBehaviorPerInstanceMemories(self, writer):
        behavior = _make_behavior()
        mem = behavior.createPerInstanceMemory("pim1")
        mem.setInitValue(_literal("0"))
        mem.setType(_literal("uint8"))
        mem.setTypeDefinition(_literal("typedef"))
        parent = _parent()
        writer.writeSwcInternalBehaviorPerInstanceMemories(parent, behavior)
        m = parent.find("PER-INSTANCE-MEMORYS")
        assert m is not None
        assert m[0].tag == "PER-INSTANCE-MEMORY"
        assert m[0].find("INIT-VALUE").text == "0"
        assert m[0].find("TYPE").text == "uint8"
        assert m[0].find("TYPE-DEFINITION").text == "typedef"

    def test_writeSwcInternalBehaviorPerInstanceMemories_field_values(self, writer):
        behavior = _make_behavior()
        mem = behavior.createPerInstanceMemory("pim1")
        mem.setInitValue(_literal("0"))
        mem.setSwDataDefProps(SwDataDefProps())
        mem.setType(_literal("uint8"))
        mem.setTypeDefinition(_literal("typedef uint8_t uint8;"))
        parent = _parent()
        writer.writeSwcInternalBehaviorPerInstanceMemories(parent, behavior)
        child = parent.find("PER-INSTANCE-MEMORYS/PER-INSTANCE-MEMORY")
        assert [item.tag for item in child] == ["SHORT-NAME", "INIT-VALUE", "SW-DATA-DEF-PROPS", "TYPE", "TYPE-DEFINITION"]
        assert child.find("SW-DATA-DEF-PROPS") is not None
        assert child.find("TYPE-DEFINITION").text == "typedef uint8_t uint8;"

    def test_writeSwcInternalBehaviorPerInstanceMemories_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeSwcInternalBehaviorPerInstanceMemories(parent, behavior)
        assert parent.find("PER-INSTANCE-MEMORYS") is None


# ==================== Parameter / PortAPIOption writers ====================


class TestWriterParameterAndPortApi:
    def test_writeParameterDataPrototype(self, writer):
        behavior = _make_behavior()
        proto = behavior.createPerInstanceParameter("pp1")
        parent = _parent()
        writer.writeParameterDataPrototype(parent, proto)
        assert parent[0].tag == "PARAMETER-DATA-PROTOTYPE"

    def test_writeSwcInternalBehaviorParameterDataPrototypes(self, writer):
        behavior = _make_behavior()
        behavior.createPerInstanceParameter("pp1")
        behavior.createPerInstanceParameter("pp2")
        parent = _parent()
        writer.writeSwcInternalBehaviorParameterDataPrototypes(parent, "PER-INSTANCE-PARAMETERS", behavior.getPerInstanceParameters())
        assert parent[0].tag == "PER-INSTANCE-PARAMETERS"
        assert len(parent[0]) == 2

    def test_writeSwcInternalBehaviorParameterDataPrototypes_empty(self, writer):
        parent = _parent()
        writer.writeSwcInternalBehaviorParameterDataPrototypes(parent, "PER-INSTANCE-PARAMETERS", [])
        assert len(parent) == 0

    def test_writePortDefinedArgumentValues(self, writer):
        arg = PortDefinedArgumentValue()
        val = TextValueSpecification()
        val.setValue(_literal("v"))
        arg.setValue(val)
        arg.setValueTypeTRef(_ref("/vt", "DATA-TYPE"))
        parent = _parent()
        writer.writePortDefinedArgumentValues(parent, [arg])
        pav = parent.find("PORT-ARG-VALUES")
        assert pav is not None
        assert pav[0].tag == "PORT-DEFINED-ARGUMENT-VALUE"
        assert pav[0].find("VALUE") is not None
        assert pav[0].find("VALUE-TYPE-TREF") is not None

    def test_writePortDefinedArgumentValues_empty(self, writer):
        parent = _parent()
        writer.writePortDefinedArgumentValues(parent, [])
        assert len(parent) == 0

    def test_writeSwcInternalBehaviorPortAPIOptions(self, writer):
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.PortAPIOptions import (
            CommunicationBufferLocking,
            DataTransformationErrorHandlingEnum,
            DataTransformationStatusForwardingEnum,
            SupportBufferLockingEnum,
        )

        behavior = _make_behavior()
        opt = PortAPIOption()
        opt.setEnableTakeAddress(_bool(True))
        opt.setErrorHandling(DataTransformationErrorHandlingEnum().setValue(DataTransformationErrorHandlingEnum.TRANSFORMER_ERROR_HANDLING))
        opt.setIndirectAPI(_bool(False))
        opt.setPortRef(_ref("/port", "P-PORT-PROTOTYPE"))
        arg = PortDefinedArgumentValue()
        val = TextValueSpecification()
        val.setValue(_literal("v"))
        arg.setValue(val)
        opt.addPortArgValue(arg)
        feature = CommunicationBufferLocking()
        feature.setSupportBufferLocking(SupportBufferLockingEnum().setValue(SupportBufferLockingEnum.SUPPORTS_BUFFER_LOCKING))
        opt.addSupportedFeature(feature)
        opt.setTransformerStatusForwarding(DataTransformationStatusForwardingEnum().setValue(DataTransformationStatusForwardingEnum.TRANSFORMER_STATUS_FORWARDING))
        behavior.addPortAPIOption(opt)
        parent = _parent()
        writer.writeSwcInternalBehaviorPortAPIOptions(parent, behavior)
        opts = parent.find("PORT-API-OPTIONS")
        assert opts is not None
        opt_elem = opts[0]
        assert opt_elem.find("ENABLE-TAKE-ADDRESS").text == "true"
        assert opt_elem.find("ERROR-HANDLING").text == "TRANSFORMER-ERROR-HANDLING"
        assert opt_elem.find("INDIRECT-API").text == "false"
        assert opt_elem.find("PORT-REF") is not None
        assert opt_elem.find("PORT-ARG-VALUES") is not None
        supported = opt_elem.find("SUPPORTED-FEATURES")
        assert supported is not None
        cbl = supported.find("COMMUNICATION-BUFFER-LOCKING")
        assert cbl is not None
        assert cbl.find("SUPPORT-BUFFER-LOCKING").text == "SUPPORTS-BUFFER-LOCKING"
        assert opt_elem.find("TRANSFORMER-STATUS-FORWARDING").text == "TRANSFORMER-STATUS-FORWARDING"

    def test_writeSwcInternalBehaviorPortAPIOptions_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeSwcInternalBehaviorPortAPIOptions(parent, behavior)
        assert parent.find("PORT-API-OPTIONS") is None


# ==================== Service Dependency writers ====================


class TestWriterServiceDependency:
    def test_writeRoleBasedDataTypeAssignment(self, writer):
        a = RoleBasedDataTypeAssignment()
        a.setRole(_literal("role1"))
        a.setUsedImplementationDataTypeRef(_ref("/idt", "IMPLEMENTATION-DATA-TYPE"))
        parent = _parent()
        writer.writeRoleBasedDataTypeAssignment(parent, a)
        elem = parent.find("ROLE-BASED-DATA-TYPE-ASSIGNMENT")
        assert elem is not None
        assert elem.find("ROLE").text == "role1"
        ref_elem = elem.find("USED-IMPLEMENTATION-DATA-TYPE-REF")
        assert ref_elem is not None
        assert ref_elem.text == "/idt"
        assert ref_elem.get("DEST") == "IMPLEMENTATION-DATA-TYPE"

    def test_writeServiceDependencyAssignedDataType(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        a = RoleBasedDataTypeAssignment()
        a.setRole(_literal("role1"))
        dep.setAssignedDataType(a)
        parent = _parent()
        writer.writeServiceDependencyAssignedDataType(parent, dep)
        adt = parent.find("ASSIGNED-DATA-TYPES")
        assert adt is not None
        assert adt[0].tag == "ROLE-BASED-DATA-TYPE-ASSIGNMENT"

    def test_writeServiceDependencyAssignedDataType_empty(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        parent = _parent()
        writer.writeServiceDependencyAssignedDataType(parent, dep)
        assert parent.find("ASSIGNED-DATA-TYPES") is None

    def test_writeServiceDependency(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        a = RoleBasedDataTypeAssignment()
        a.setRole(_literal("r1"))
        dep.setAssignedDataType(a)
        dep.setDiagnosticRelevance(_literal("IS-RELEVANT"))
        parent = _parent()
        writer.writeServiceDependency(parent, dep)
        assert parent.find("SHORT-NAME").text == "dep1"
        assert parent.find("ASSIGNED-DATA-TYPES") is not None
        assert parent.find("DIAGNOSTIC-RELEVANCE").text == "IS-RELEVANT"
        assert parent.find("SYMBOLIC-NAME-PROPS") is None

    def test_writeServiceDependency_no_diagnostic_relevance(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        parent = _parent()
        writer.writeServiceDependency(parent, dep)
        assert parent.find("DIAGNOSTIC-RELEVANCE") is None

    def test_writeRoleBasedDataAssignment(self, writer):
        a = RoleBasedDataAssignment()
        a.setRole(Identifier().setValue("r1"))
        vref = AutosarVariableRef()
        v_iref = VariableInAtomicSWCTypeInstanceRef()
        v_iref.setPortPrototypeRef(_ref("/pp"))
        vref.setAutosarVariableIRef(v_iref)
        a.setUsedDataElement(vref)
        pref = AutosarParameterRef()
        p_iref = ParameterInAtomicSWCTypeInstanceRef()
        p_iref.setPortPrototypeRef(_ref("/pp"))
        pref.setAutosarParameterIRef(p_iref)
        a.setUsedParameterElement(pref)
        a.setUsedPimRef(_ref("/pim"))
        parent = _parent()
        writer.writeRoleBasedDataAssignment(parent, a)
        elem = parent.find("ROLE-BASED-DATA-ASSIGNMENT")
        assert elem is not None
        assert elem.find("ROLE").text == "r1"
        assert elem.find("USED-DATA-ELEMENT") is not None
        assert elem.find("USED-PARAMETER-ELEMENT") is not None
        assert elem.find("USED-PIM-REF") is not None

    def test_writeRoleBasedPortAssignment(self, writer):
        a = RoleBasedPortAssignment()
        a.setPortPrototypeRef(_ref("/pp", "P-PORT-PROTOTYPE"))
        a.setRole(_literal("r1"))
        parent = _parent()
        writer.writeRoleBasedPortAssignment(parent, a)
        elem = parent.find("ROLE-BASED-PORT-ASSIGNMENT")
        assert elem is not None
        assert elem.find("PORT-PROTOTYPE-REF") is not None
        assert elem.find("ROLE").text == "r1"

    def test_writeSwcServiceDependencyAssignedData(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        a = RoleBasedDataAssignment()
        a.setRole(Identifier().setValue("r1"))
        dep.AddAssignedData(a)
        parent = _parent()
        writer.writeSwcServiceDependencyAssignedData(parent, dep)
        ad = parent.find("ASSIGNED-DATAS")
        assert ad is not None
        assert ad[0].tag == "ROLE-BASED-DATA-ASSIGNMENT"

    def test_writeSwcServiceDependencyAssignedData_empty(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        parent = _parent()
        writer.writeSwcServiceDependencyAssignedData(parent, dep)
        assert parent.find("ASSIGNED-DATAS") is None

    def test_writeSwcServiceDependencyAssignedPorts(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        a = RoleBasedPortAssignment()
        a.setRole(_literal("r1"))
        dep.AddAssignedPort(a)
        parent = _parent()
        writer.writeSwcServiceDependencyAssignedPorts(parent, dep)
        ap = parent.find("ASSIGNED-PORTS")
        assert ap is not None
        assert ap[0].tag == "ROLE-BASED-PORT-ASSIGNMENT"

    def test_writeSwcServiceDependencyAssignedPorts_empty(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        parent = _parent()
        writer.writeSwcServiceDependencyAssignedPorts(parent, dep)
        assert parent.find("ASSIGNED-PORTS") is None

    def test_writeSwcServiceDependency(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        a = RoleBasedDataTypeAssignment()
        a.setRole(_literal("r1"))
        dep.setAssignedDataType(a)
        parent = _parent()
        writer.writeSwcServiceDependency(parent, dep)
        ssd = parent.find("SWC-SERVICE-DEPENDENCY")
        assert ssd is not None
        assert ssd.find("ASSIGNED-DATA-TYPES") is not None


# ==================== ServiceNeeds writers ====================


class TestWriterServiceNeeds:
    def test_writeServiceNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createEcuStateMgrUserNeeds("needs1")
        parent = _parent()
        writer.writeServiceNeeds(parent, needs)
        assert parent.find("SHORT-NAME").text == "needs1"

    def test_writeNvBlockNeeds_full(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createNvBlockNeeds("nv1")
        needs.setCalcRamBlockCrc(_bool(True))
        needs.setCheckStaticBlockId(_bool(False))
        needs.setNDataSets(_posint(2))
        needs.setNRomBlocks(_posint(3))
        needs.setRamBlockStatusControl(_literal("API"))
        needs.setReadonly(_bool(False))
        needs.setReliability(_literal("critical"))
        needs.setResistantToChangedSw(_bool(True))
        needs.setRestoreAtStart(_bool(False))
        needs.setStoreAtShutdown(_bool(True))
        needs.setStoreCyclic(_bool(False))
        needs.setStoreEmergency(_bool(True))
        needs.setStoreImmediate(_bool(False))
        needs.setUseAutoValidationAtShutDown(_bool(True))
        needs.setUseCRCCompMechanism(_bool(False))
        needs.setWriteOnlyOnce(_bool(True))
        needs.setWriteVerification(_bool(False))
        needs.setWritingFrequency(_posint(10))
        needs.setWritingPriority(_literal("HIGH"))
        parent = _parent()
        writer.writeNvBlockNeeds(parent, needs)
        elem = parent.find("NV-BLOCK-NEEDS")
        assert elem is not None
        assert elem.find("CALC-RAM-BLOCK-CRC").text == "true"
        assert elem.find("CHECK-STATIC-BLOCK-ID").text == "false"
        assert elem.find("N-DATA-SETS").text == "2"
        assert elem.find("N-ROM-BLOCKS").text == "3"
        assert elem.find("RAM-BLOCK-STATUS-CONTROL").text == "API"
        assert elem.find("READONLY").text == "false"
        assert elem.find("RELIABILITY").text == "critical"
        assert elem.find("WRITING-FREQUENCY").text == "10"
        assert elem.find("WRITING-PRIORITY").text == "HIGH"

    def test_writeDiagnosticCommunicationManagerNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticCommunicationManagerNeeds("dcm1")
        needs.setServiceRequestCallbackType(_literal("REQUEST-CALLBACK-TYPE-MANUFACTURER"))
        parent = _parent()
        writer.writeDiagnosticCommunicationManagerNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-COMMUNICATION-MANAGER-NEEDS")
        assert elem is not None
        assert elem.find("SERVICE-REQUEST-CALLBACK-TYPE") is not None

    def test_writeDiagnosticRoutineNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticRoutineNeeds("drn1")
        needs.setDiagRoutineType(_literal("ASYNCHRONOUS"))
        needs.setRidNumber(_int("16"))
        parent = _parent()
        writer.writeDiagnosticRoutineNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-ROUTINE-NEEDS")
        assert elem is not None
        assert elem.find("DIAG-ROUTINE-TYPE") is not None
        assert elem.find("RID-NUMBER").text == "16"

    def test_writeDiagnosticValueNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticValueNeeds("dvn1")
        needs.setDataLength(_posint(8))
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticValueAccessEnum

        needs.setDiagnosticValueAccess(DiagnosticValueAccessEnum().setValue("READ-WRITE"))
        needs.setDidNumber(_int("32"))
        needs.setFixedLength(_bool(True))
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticProcessingStyleEnum

        needs.setProcessingStyle(DiagnosticProcessingStyleEnum().setValue(DiagnosticProcessingStyleEnum.PROCESSING_STYLE_SYNCHRONOUS))
        parent = _parent()
        writer.writeDiagnosticValueNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-VALUE-NEEDS")
        assert elem is not None
        assert elem.find("DATA-LENGTH").text == "8"
        assert elem.find("DIAGNOSTIC-VALUE-ACCESS").text == "READ-WRITE"
        assert elem.find("DID-NUMBER").text == "32"
        assert elem.find("FIXED-LENGTH").text == "true"
        assert elem.find("PROCESSING-STYLE").text == "PROCESSING-STYLE-SYNCHRONOUS"

    def test_writeDiagnosticEventNeeds_with_algorithm(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticEventNeeds("den1")
        algo = DiagEventDebounceMonitorInternal(behavior, "deb1")
        needs.diagEventDebounceAlgorithm = algo
        needs.setInhibitingFidRef(_ref("/Fim/Inhibit"))
        needs.addInhibitingSecondaryFidRef(_ref("/Fim/Secondary"))
        needs.setPrestoredFreezeframeStoredInNvm(_bool(True))
        needs.setUsesMonitorData(_bool(True))
        parent = _parent()
        writer.writeDiagnosticEventNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-EVENT-NEEDS")
        assert elem is not None
        algo_elem = elem.find("DIAG-EVENT-DEBOUNCE-ALGORITHM")
        assert algo_elem is not None
        assert algo_elem.find("DIAG-EVENT-DEBOUNCE-MONITOR-INTERNAL") is not None
        assert elem.find("INHIBITING-FID-REF").text == "/Fim/Inhibit"
        assert elem.find("INHIBITING-SECONDARY-FID-REFS/INHIBITING-SECONDARY-FID-REF").text == "/Fim/Secondary"
        assert elem.find("PRESTORED-FREEZEFRAME-STORED-IN-NVM").text == "true"
        assert elem.find("USES-MONITOR-DATA").text == "true"

    def test_writeDiagnosticEventNeeds_counter_based_dispatch(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticEventNeeds("den1")
        algo = DiagEventDebounceCounterBased(behavior, "deb1")
        needs.diagEventDebounceAlgorithm = algo
        parent = _parent()
        writer.writeDiagnosticEventNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-EVENT-NEEDS")
        assert elem is not None
        algo_elem = elem.find("DIAG-EVENT-DEBOUNCE-ALGORITHM")
        assert algo_elem is not None
        assert algo_elem.find("DIAG-EVENT-DEBOUNCE-COUNTER-BASED") is not None

    def test_writeDiagnosticEventNeeds_counter_based_emits_short_name(self, writer):
        """DIAG-EVENT-DEBOUNCE-COUNTER-BASED derives from Identifiable, so SHORT-NAME must be emitted (XSD requires it)."""
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticEventNeeds("den1")
        algo = DiagEventDebounceCounterBased(behavior, "deb1")
        needs.diagEventDebounceAlgorithm = algo
        parent = _parent()
        writer.writeDiagnosticEventNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-EVENT-NEEDS/DIAG-EVENT-DEBOUNCE-ALGORITHM/DIAG-EVENT-DEBOUNCE-COUNTER-BASED")
        assert elem is not None
        assert elem.find("SHORT-NAME") is not None
        assert elem.find("SHORT-NAME").text == "deb1"

    def test_writeDiagnosticEventNeeds_counter_based_round_trip(self, tmp_path):
        """A counter-based debounce algorithm survives save -> load with XSD validation on (identity included)."""
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        swc = pkg.createApplicationSwComponentType("Swc")
        behavior = swc.createSwcInternalBehavior("Bh")
        dep = behavior.createSwcServiceDependency("Dep")
        needs = dep.createDiagnosticEventNeeds("Den")
        algo = needs.createDiagEventDebounceCounterBased("Cb")
        algo.setCounterFailedThreshold(_int(3))
        algo.setCounterPassedThreshold(_int(7))

        out_file = tmp_path / "cb_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)
        document.clear()
        ARXMLParser().load(str(out_file), document)
        needs_2 = document.getARPackages()[0].getReferrableElements()[0].getInternalBehavior().getSwcServiceDependencies()[0].getServiceNeeds()
        algo_2 = needs_2.getDiagEventDebounceAlgorithm()
        assert isinstance(algo_2, DiagEventDebounceCounterBased)
        assert algo_2.getShortName() == "Cb"
        assert algo_2.getCounterFailedThreshold().getValue() == 3
        assert algo_2.getCounterPassedThreshold().getValue() == 7

    def test_writeDiagnosticEventNeeds_time_based_dispatch(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticEventNeeds("den1")
        algo = DiagEventDebounceTimeBased(behavior, "deb1")
        needs.diagEventDebounceAlgorithm = algo
        parent = _parent()
        writer.writeDiagnosticEventNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-EVENT-NEEDS")
        assert elem is not None
        algo_elem = elem.find("DIAG-EVENT-DEBOUNCE-ALGORITHM")
        assert algo_elem is not None
        assert algo_elem.find("DIAG-EVENT-DEBOUNCE-TIME-BASED") is not None

    def test_writeErrorTracerNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createErrorTracerNeeds("etn1")
        dev = needs.createDevelopmentError("dev1")
        dev.setId(_posint("10"))
        needs.createRuntimeError("rt1")
        tf = needs.createTransientFault("tf1")
        reaction = tf.createPossibleErrorReaction("reac1")
        reaction.setReactionCode(_posint("99"))
        parent = _parent()
        writer.writeErrorTracerNeeds(parent, needs)
        elem = parent.find("ERROR-TRACER-NEEDS")
        assert elem is not None
        failures = elem.find("TRACED-FAILURES")
        assert failures is not None
        assert failures.find("DEVELOPMENT-ERROR") is not None
        assert failures.find("DEVELOPMENT-ERROR/ID").text == "10"
        assert failures.find("RUNTIME-ERROR") is not None
        transient = failures.find("TRANSIENT-FAULT")
        assert transient is not None
        assert transient.find("POSSIBLE-ERROR-REACTIONS/POSSIBLE-ERROR-REACTION/REACTION-CODE").text == "99"

    def test_writeErrorTracerNeeds_no_failures(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createErrorTracerNeeds("etn1")
        parent = _parent()
        writer.writeErrorTracerNeeds(parent, needs)
        elem = parent.find("ERROR-TRACER-NEEDS")
        assert elem is not None
        assert elem.find("TRACED-FAILURES") is None

    def test_writeDiagnosticEventNeeds_no_algorithm(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticEventNeeds("den1")
        parent = _parent()
        writer.writeDiagnosticEventNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-EVENT-NEEDS")
        assert elem is not None
        assert elem.find("DIAG-EVENT-DEBOUNCE-ALGORITHM") is None

    def test_writeDiagnosticEventInfoNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticEventInfoNeeds("dei1")
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DtcKindEnum

        needs.setDtcKind(DtcKindEnum().setValue(DtcKindEnum.EMISSION_RELATED_DTC))
        needs.setUdsDtcNumber(_posint("64"))
        parent = _parent()
        writer.writeDiagnosticEventInfoNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-EVENT-INFO-NEEDS")
        assert elem is not None
        assert elem.find("DTC-KIND").text == "EMISSION-RELATED-DTC"
        assert elem.find("UDS-DTC-NUMBER").text == "64"

    def test_writeDiagnosticIoControlNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticIoControlNeeds("io1")
        needs.setCurrentValueRef(_ref("/Needs/Value"))
        needs.setFreezeCurrentStateSupported(_bool(True))
        needs.setResetToDefaultSupported(_bool(False))
        needs.setShortTermAdjustmentSupported(_bool(True))
        parent = _parent()
        writer.writeDiagnosticIoControlNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-IO-CONTROL-NEEDS")
        assert elem is not None
        assert elem.find("CURRENT-VALUE-REF").text == "/Needs/Value"
        assert elem.find("FREEZE-CURRENT-STATE-SUPPORTED").text == "true"
        assert elem.find("RESET-TO-DEFAULT-SUPPORTED").text == "false"
        assert elem.find("SHORT-TERM-ADJUSTMENT-SUPPORTED").text == "true"

    def test_writeCryptoServiceNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createCryptoServiceNeeds("csn1")
        needs.setMaximumKeyLength(_posint("128"))
        parent = _parent()
        writer.writeCryptoServiceNeeds(parent, needs)
        elem = parent.find("CRYPTO-SERVICE-NEEDS")
        assert elem is not None
        assert elem.find("MAXIMUM-KEY-LENGTH").text == "128"

    def test_writeEcuStateMgrUserNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createEcuStateMgrUserNeeds("esm1")
        parent = _parent()
        writer.writeEcuStateMgrUserNeeds(parent, needs)
        elem = parent.find("ECU-STATE-MGR-USER-NEEDS")
        assert elem is not None

    def test_writeDtcStatusChangeNotificationNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDtcStatusChangeNotificationNeeds("dsc1")
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DtcFormatTypeEnum

        needs.setDtcFormatType(DtcFormatTypeEnum().setValue("OBD"))
        parent = _parent()
        writer.writeDtcStatusChangeNotificationNeeds(parent, needs)
        elem = parent.find("DTC-STATUS-CHANGE-NOTIFICATION-NEEDS")
        assert elem is not None
        assert elem.find("DTC-FORMAT-TYPE") is not None

    def test_writeDiagnosticComponentNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticComponentNeeds("dcn1")
        parent = _parent()
        writer.writeDiagnosticComponentNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-COMPONENT-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "dcn1"

    def test_writeDiagnosticUploadDownloadNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticUploadDownloadNeeds("dudn1")
        parent = _parent()
        writer.writeDiagnosticUploadDownloadNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-UPLOAD-DOWNLOAD-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "dudn1"

    def test_writeDiagnosticsCommunicationSecurityNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticsCommunicationSecurityNeeds("dcsn1")
        parent = _parent()
        writer.writeDiagnosticsCommunicationSecurityNeeds(parent, needs)
        elem = parent.find("DIAGNOSTICS-COMMUNICATION-SECURITY-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "dcsn1"

    def test_writeFunctionInhibitionNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createFunctionInhibitionNeeds("fin1")
        parent = _parent()
        writer.writeFunctionInhibitionNeeds(parent, needs)
        elem = parent.find("FUNCTION-INHIBITION-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "fin1"

    def test_writeGlobalSupervisionNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createGlobalSupervisionNeeds("gsn1")
        parent = _parent()
        writer.writeGlobalSupervisionNeeds(parent, needs)
        elem = parent.find("GLOBAL-SUPERVISION-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "gsn1"

    def test_writeHardwareTestNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createHardwareTestNeeds("htn1")
        parent = _parent()
        writer.writeHardwareTestNeeds(parent, needs)
        elem = parent.find("HARDWARE-TEST-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "htn1"

    def test_writeDltUserNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDltUserNeeds("dlt1")
        parent = _parent()
        writer.writeDltUserNeeds(parent, needs)
        elem = parent.find("DLT-USER-NEEDS")
        assert elem is not None

    def test_writeComMgrUserNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createComMgrUserNeeds("com1")
        needs.setMaxCommMode(MaxCommModeEnum().setValue(MaxCommModeEnum.FULL))
        parent = _parent()
        writer.writeComMgrUserNeeds(parent, needs)
        elem = parent.find("COM-MGR-USER-NEEDS")
        assert elem is not None
        assert elem.find("MAX-COMM-MODE").text == "FULL"

    def test_writeSupervisedEntityCheckpointNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createSupervisedEntityCheckpointNeeds("secn1")
        parent = _parent()
        writer.writeSupervisedEntityCheckpointNeeds(parent, needs)
        elem = parent.find("SUPERVISED-ENTITY-CHECKPOINT-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "secn1"

    def test_writeSyncTimeBaseMgrUserNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createSyncTimeBaseMgrUserNeeds("stbn1")
        parent = _parent()
        writer.writeSyncTimeBaseMgrUserNeeds(parent, needs)
        elem = parent.find("SYNC-TIME-BASE-MGR-USER-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "stbn1"

    def test_writeCryptoKeyManagementNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createCryptoKeyManagementNeeds("ckmn1")
        parent = _parent()
        writer.writeCryptoKeyManagementNeeds(parent, needs)
        elem = parent.find("CRYPTO-KEY-MANAGEMENT-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "ckmn1"

    def test_writeCryptoServiceJobNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createCryptoServiceJobNeeds("csjn1")
        parent = _parent()
        writer.writeCryptoServiceJobNeeds(parent, needs)
        elem = parent.find("CRYPTO-SERVICE-JOB-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "csjn1"

    def test_writeDiagnosticControlNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticControlNeeds("dcn1")
        parent = _parent()
        writer.writeDiagnosticControlNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-CONTROL-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "dcn1"

    def test_writeDiagnosticEventManagerNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticEventManagerNeeds("demn1")
        parent = _parent()
        writer.writeDiagnosticEventManagerNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-EVENT-MANAGER-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "demn1"

    def test_writeDiagnosticRequestFileTransferNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDiagnosticRequestFileTransferNeeds("drfn1")
        parent = _parent()
        writer.writeDiagnosticRequestFileTransferNeeds(parent, needs)
        elem = parent.find("DIAGNOSTIC-REQUEST-FILE-TRANSFER-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "drfn1"

    def test_writeDoIpActivationLineNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDoIpActivationLineNeeds("daln1")
        parent = _parent()
        writer.writeDoIpActivationLineNeeds(parent, needs)
        elem = parent.find("DO-IP-ACTIVATION-LINE-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "daln1"

    def test_writeDoIpGidNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDoIpGidNeeds("dgn1")
        parent = _parent()
        writer.writeDoIpGidNeeds(parent, needs)
        elem = parent.find("DO-IP-GID-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "dgn1"

    def test_writeDoIpGidSynchronizationNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDoIpGidSynchronizationNeeds("dgsn1")
        parent = _parent()
        writer.writeDoIpGidSynchronizationNeeds(parent, needs)
        elem = parent.find("DO-IP-GID-SYNCHRONIZATION-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "dgsn1"

    def test_writeDoIpPowerModeStatusNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createDoIpPowerModeStatusNeeds("dpmn1")
        parent = _parent()
        writer.writeDoIpPowerModeStatusNeeds(parent, needs)
        elem = parent.find("DO-IP-POWER-MODE-STATUS-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "dpmn1"

    def test_writeFurtherActionByteNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createFurtherActionByteNeeds("fbn1")
        parent = _parent()
        writer.writeFurtherActionByteNeeds(parent, needs)
        elem = parent.find("FURTHER-ACTION-BYTE-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "fbn1"

    def test_writeIdsMgrCustomTimestampNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createIdsMgrCustomTimestampNeeds("imctn1")
        parent = _parent()
        writer.writeIdsMgrCustomTimestampNeeds(parent, needs)
        elem = parent.find("IDS-MGR-CUSTOM-TIMESTAMP-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "imctn1"

    def test_writeJ1939DcmDm19Support(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createJ1939DcmDm19Support("jdcm191")
        parent = _parent()
        writer.writeJ1939DcmDm19Support(parent, needs)
        elem = parent.find("J-1939-DCM-DM-19-SUPPORT")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "jdcm191"

    def test_writeJ1939RmIncomingRequestServiceNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createJ1939RmIncomingRequestServiceNeeds("jrmin1")
        parent = _parent()
        writer.writeJ1939RmIncomingRequestServiceNeeds(parent, needs)
        elem = parent.find("J-1939-RM-INCOMING-REQUEST-SERVICE-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "jrmin1"

    def test_writeJ1939RmOutgoingRequestServiceNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createJ1939RmOutgoingRequestServiceNeeds("jrmout1")
        parent = _parent()
        writer.writeJ1939RmOutgoingRequestServiceNeeds(parent, needs)
        elem = parent.find("J-1939-RM-OUTGOING-REQUEST-SERVICE-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "jrmout1"

    def test_writeV2xDataManagerNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createV2xDataManagerNeeds("v2xdm1")
        parent = _parent()
        writer.writeV2xDataManagerNeeds(parent, needs)
        elem = parent.find("V-2-X-DATA-MANAGER-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "v2xdm1"

    def test_writeV2xFacUserNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createV2xFacUserNeeds("v2xfac1")
        parent = _parent()
        writer.writeV2xFacUserNeeds(parent, needs)
        elem = parent.find("V-2-X-FAC-USER-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "v2xfac1"

    def test_writeV2xMUserNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createV2xMUserNeeds("v2xm1")
        parent = _parent()
        writer.writeV2xMUserNeeds(parent, needs)
        elem = parent.find("V-2-X-M-USER-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "v2xm1"

    def test_writeVendorSpecificServiceNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createVendorSpecificServiceNeeds("vendor1")
        parent = _parent()
        writer.writeVendorSpecificServiceNeeds(parent, needs)
        elem = parent.find("VENDOR-SPECIFIC-SERVICE-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "vendor1"

    def test_writeWarningIndicatorRequestedBitNeeds(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createWarningIndicatorRequestedBitNeeds("warn1")
        parent = _parent()
        writer.writeWarningIndicatorRequestedBitNeeds(parent, needs)
        elem = parent.find("WARNING-INDICATOR-REQUESTED-BIT-NEEDS")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "warn1"

    def test_writeWarningIndicatorRequestedBitNeeds_diagnostic_capability_round_trip(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticAudienceEnum, DiagRequirementIdString
        from armodel.parser.arxml_parser import ARXMLParser

        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        needs = dep.createWarningIndicatorRequestedBitNeeds("warn1")
        needs.addAudience(DiagnosticAudienceEnum().setValue(DiagnosticAudienceEnum.DEVELOPMENT))
        needs.setDiagRequirement(DiagRequirementIdString().setValue("REQ-42"))
        needs.setSecurityAccessLevel(PositiveInteger().setValue(2))

        parent = _parent()
        writer.writeWarningIndicatorRequestedBitNeeds(parent, needs)
        elem = parent.find("WARNING-INDICATOR-REQUESTED-BIT-NEEDS")
        assert elem.find("AUDIENCES/AUDIENCE").text == "DEVELOPMENT"
        assert elem.find("DIAG-REQUIREMENT").text == "REQ-42"
        assert elem.find("SECURITY-ACCESS-LEVEL").text == "2"

        xml = ET.tostring(elem, encoding="unicode")
        reloaded_element = ET.fromstring("<AUTOSAR xmlns='http://autosar.org/schema/r4.0'>%s</AUTOSAR>" % xml)[0]
        reloaded = behavior.createSwcServiceDependency("dep2").createWarningIndicatorRequestedBitNeeds("warn2")
        ARXMLParser(options={"warning": True}).readWarningIndicatorRequestedBitNeeds(reloaded_element, reloaded)
        assert [audience.getValue() for audience in reloaded.getAudiences()] == ["DEVELOPMENT"]
        assert reloaded.getDiagRequirement().getValue() == "REQ-42"
        assert reloaded.getSecurityAccessLevel().getValue() == 2


class TestWriterSwcServiceDependencyServiceNeeds:
    def test_dispatch_all_needs_types(self, writer):
        """Each concrete ServiceNeeds subtype dispatches to its own XSD element; one child per SERVICE-NEEDS (0..1 slot)."""
        cases = [
            ("createNvBlockNeeds", "NV-BLOCK-NEEDS"),
            ("createDiagnosticCommunicationManagerNeeds", "DIAGNOSTIC-COMMUNICATION-MANAGER-NEEDS"),
            ("createDiagnosticComponentNeeds", "DIAGNOSTIC-COMPONENT-NEEDS"),
            ("createDiagnosticUploadDownloadNeeds", "DIAGNOSTIC-UPLOAD-DOWNLOAD-NEEDS"),
            ("createDiagnosticsCommunicationSecurityNeeds", "DIAGNOSTICS-COMMUNICATION-SECURITY-NEEDS"),
            ("createDiagnosticRoutineNeeds", "DIAGNOSTIC-ROUTINE-NEEDS"),
            ("createDiagnosticValueNeeds", "DIAGNOSTIC-VALUE-NEEDS"),
            ("createDiagnosticEventNeeds", "DIAGNOSTIC-EVENT-NEEDS"),
            ("createDiagnosticEventInfoNeeds", "DIAGNOSTIC-EVENT-INFO-NEEDS"),
            ("createDiagnosticIoControlNeeds", "DIAGNOSTIC-IO-CONTROL-NEEDS"),
            ("createCryptoServiceNeeds", "CRYPTO-SERVICE-NEEDS"),
            ("createEcuStateMgrUserNeeds", "ECU-STATE-MGR-USER-NEEDS"),
            ("createDtcStatusChangeNotificationNeeds", "DTC-STATUS-CHANGE-NOTIFICATION-NEEDS"),
            ("createDltUserNeeds", "DLT-USER-NEEDS"),
            ("createComMgrUserNeeds", "COM-MGR-USER-NEEDS"),
            ("createErrorTracerNeeds", "ERROR-TRACER-NEEDS"),
            ("createFunctionInhibitionNeeds", "FUNCTION-INHIBITION-NEEDS"),
            ("createGlobalSupervisionNeeds", "GLOBAL-SUPERVISION-NEEDS"),
            ("createHardwareTestNeeds", "HARDWARE-TEST-NEEDS"),
            ("createSupervisedEntityCheckpointNeeds", "SUPERVISED-ENTITY-CHECKPOINT-NEEDS"),
            ("createSyncTimeBaseMgrUserNeeds", "SYNC-TIME-BASE-MGR-USER-NEEDS"),
            ("createCryptoKeyManagementNeeds", "CRYPTO-KEY-MANAGEMENT-NEEDS"),
            ("createCryptoServiceJobNeeds", "CRYPTO-SERVICE-JOB-NEEDS"),
            ("createDiagnosticControlNeeds", "DIAGNOSTIC-CONTROL-NEEDS"),
            ("createDiagnosticEventManagerNeeds", "DIAGNOSTIC-EVENT-MANAGER-NEEDS"),
            ("createDiagnosticRequestFileTransferNeeds", "DIAGNOSTIC-REQUEST-FILE-TRANSFER-NEEDS"),
            ("createDoIpActivationLineNeeds", "DO-IP-ACTIVATION-LINE-NEEDS"),
            ("createDoIpGidNeeds", "DO-IP-GID-NEEDS"),
            ("createDoIpGidSynchronizationNeeds", "DO-IP-GID-SYNCHRONIZATION-NEEDS"),
            ("createDoIpPowerModeStatusNeeds", "DO-IP-POWER-MODE-STATUS-NEEDS"),
            ("createFurtherActionByteNeeds", "FURTHER-ACTION-BYTE-NEEDS"),
            ("createIdsMgrCustomTimestampNeeds", "IDS-MGR-CUSTOM-TIMESTAMP-NEEDS"),
            ("createJ1939DcmDm19Support", "J-1939-DCM-DM-19-SUPPORT"),
            ("createJ1939RmIncomingRequestServiceNeeds", "J-1939-RM-INCOMING-REQUEST-SERVICE-NEEDS"),
            ("createJ1939RmOutgoingRequestServiceNeeds", "J-1939-RM-OUTGOING-REQUEST-SERVICE-NEEDS"),
            ("createV2xDataManagerNeeds", "V-2-X-DATA-MANAGER-NEEDS"),
            ("createV2xFacUserNeeds", "V-2-X-FAC-USER-NEEDS"),
            ("createV2xMUserNeeds", "V-2-X-M-USER-NEEDS"),
            ("createVendorSpecificServiceNeeds", "VENDOR-SPECIFIC-SERVICE-NEEDS"),
            ("createWarningIndicatorRequestedBitNeeds", "WARNING-INDICATOR-REQUESTED-BIT-NEEDS"),
            ("createBswMgrNeeds", "BSW-MGR-NEEDS"),
        ]
        for index, (factory, tag) in enumerate(cases):
            behavior = _make_behavior()
            dep = behavior.createSwcServiceDependency("dep%d" % index)
            getattr(dep, factory)("need")
            parent = _parent()
            writer.writeSwcServiceDependencyServiceNeeds(parent, dep)
            needs_tag = parent.find("SERVICE-NEEDS")
            assert needs_tag is not None, factory
            children = list(needs_tag)
            assert len(children) == 1, factory
            assert children[0].tag == tag, factory
            assert children[0].find("SHORT-NAME").text == "need", factory

    def test_no_needs_no_tag(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        parent = _parent()
        writer.writeSwcServiceDependencyServiceNeeds(parent, dep)
        assert parent.find("SERVICE-NEEDS") is None

    def test_round_trip_bsw_mgr_needs_on_swc_dependency(self):
        """A BswMgrNeeds attached to a SwcServiceDependency survives save -> load with XSD validation on."""
        import os
        import tempfile

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        dependency = behavior.createSwcServiceDependency("dep1")
        dependency.createBswMgrNeeds("bmn1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            needs_2 = app_2.getInternalBehavior().getSwcServiceDependencies()[0].getBswMgrNeeds()
            assert len(needs_2) == 1
            assert needs_2[0].getShortName() == "bmn1"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestWriterSwcServiceDependencyRepresentedPortGroup:
    def test_writeRepresentedPortGroup(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        ref = RefType()
        ref.setValue("/PortGroup/Ref")
        dep.setRepresentedPortGroupRef(ref)
        parent = _parent()
        writer.writeSwcServiceDependencyRepresentedPortGroup(parent, dep)
        ref_tag = parent.find("REPRESENTED-PORT-GROUP-REF")
        assert ref_tag is not None
        assert ref_tag.text == "/PortGroup/Ref"

    def test_writeRepresentedPortGroup_none_no_tag(self, writer):
        behavior = _make_behavior()
        dep = behavior.createSwcServiceDependency("dep1")
        parent = _parent()
        writer.writeSwcServiceDependencyRepresentedPortGroup(parent, dep)
        assert parent.find("REPRESENTED-PORT-GROUP-REF") is None


# ==================== SwcInternalBehavior hub & helpers ====================


class TestWriterSwcInternalBehaviorHub:
    def test_writeSwcInternalBehavior_minimal(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeSwcInternalBehavior(parent, behavior)
        elem = parent.find("SWC-INTERNAL-BEHAVIOR")
        assert elem is not None
        assert elem.find("SHORT-NAME").text == "Behavior"

    def test_writeSwcInternalBehavior_full(self, writer):
        behavior = _make_behavior()
        behavior.setHandleTerminationAndRestart(_literal("KEEP-UNLESS-RESTARTED"))
        behavior.setSupportsMultipleInstantiation(_bool(True))
        behavior.createArTypedPerInstanceMemory("ar1")
        behavior.createTimingEvent("te")
        behavior.createExplicitInterRunnableVariable("eiv1")
        behavior.createPerInstanceMemory("pim1")
        behavior.createPerInstanceParameter("pp1")
        behavior.createSharedParameter("sp1")
        behavior.createRunnableEntity("re1")
        dep = behavior.createSwcServiceDependency("dep1")
        dep.createNvBlockNeeds("nv1")
        dt_set = IncludedDataTypeSet()
        dt_set.addDataTypeRef(_ref("/dt1", "DATA-TYPE"))
        behavior.addIncludedDataTypeSet(dt_set)
        mset = IncludedModeDeclarationGroupSet()
        mset.addModeDeclarationGroupRef(_ref("/mdg1", "MODE-DECLARATION-GROUP"))
        mset.setPrefix(_literal("p_"))
        behavior.addIncludedModeDeclarationGroupSet(mset)
        opt = PortAPIOption()
        opt.setEnableTakeAddress(_bool(True))
        behavior.addPortAPIOption(opt)
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.InternalBehavior import ApiPrincipleEnum
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior import SwcExclusiveAreaPolicy

        policy = SwcExclusiveAreaPolicy()
        policy.setApiPrinciple(ApiPrincipleEnum().setValue(ApiPrincipleEnum.PER_EXECUTABLE))
        policy.setExclusiveAreaRef(_ref("/ea1", "EXCLUSIVE-AREA"))
        behavior.addExclusiveAreaPolicy(policy)
        parent = _parent()
        writer.writeSwcInternalBehavior(parent, behavior)
        elem = parent.find("SWC-INTERNAL-BEHAVIOR")
        assert elem is not None
        htr = elem.find("HANDLE-TERMINATION-AND-RESTART")
        assert htr.text == "KEEP-UNLESS-RESTARTED"
        smi = elem.find("SUPPORTS-MULTIPLE-INSTANTIATION")
        assert smi.text == "true"
        assert elem.find("AR-TYPED-PER-INSTANCE-MEMORYS") is not None
        assert elem.find("EVENTS") is not None
        assert elem.find("EXPLICIT-INTER-RUNNABLE-VARIABLES") is not None
        assert elem.find("INCLUDED-DATA-TYPE-SETS") is not None
        assert elem.find("INCLUDED-MODE-DECLARATION-GROUP-SETS") is not None
        assert elem.find("PER-INSTANCE-MEMORYS") is not None
        assert elem.find("PER-INSTANCE-PARAMETERS") is not None
        assert elem.find("PORT-API-OPTIONS") is not None
        assert elem.find("RUNNABLES") is not None
        assert elem.find("SERVICE-DEPENDENCYS") is not None
        assert elem.find("SHARED-PARAMETERS") is not None
        policies = elem.find("EXCLUSIVE-AREA-POLICYS")
        assert policies is not None
        assert policies[0].tag == "SWC-EXCLUSIVE-AREA-POLICY"
        assert policies[0].find("API-PRINCIPLE").text == "PER-EXECUTABLE"
        assert policies[0].find("EXCLUSIVE-AREA-REF").text == "/ea1"

    def test_writeAtomicSwComponentTypeInternalBehaviors_swc(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeAtomicSwComponentTypeInternalBehaviors(parent, behavior)
        assert parent.find("INTERNAL-BEHAVIORS") is not None
        assert parent[0][0].tag == "SWC-INTERNAL-BEHAVIOR"

    def test_writeAtomicSwComponentTypeInternalBehaviors_none(self, writer):
        parent = _parent()
        writer.writeAtomicSwComponentTypeInternalBehaviors(parent, None)
        assert len(parent) == 0


class TestWriterIncludedModeDeclarationGroupSet:
    def test_writeIncludedModeDeclarationGroupSet(self, writer):
        mset = IncludedModeDeclarationGroupSet()
        mset.addModeDeclarationGroupRef(_ref("/mdg1", "MODE-DECLARATION-GROUP"))
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Identifier

        mset.setPrefix(Identifier().setValue("p_"))
        parent = _parent()
        writer.writeIncludedModeDeclarationGroupSet(parent, mset)
        elem = parent.find("INCLUDED-MODE-DECLARATION-GROUP-SET")
        assert elem is not None
        assert elem.find("MODE-DECLARATION-GROUP-REFS/MODE-DECLARATION-GROUP-REF").text == "/mdg1"
        assert elem.find("PREFIX").text == "p_"

    def test_writeIncludedModeDeclarationGroupSet_empty(self, writer):
        parent = _parent()
        writer.writeIncludedModeDeclarationGroupSet(parent, IncludedModeDeclarationGroupSet())
        elem = parent.find("INCLUDED-MODE-DECLARATION-GROUP-SET")
        assert elem is not None
        assert len(elem) == 0

    def test_writeIncludedModeDeclarationGroupSet_none(self, writer):
        parent = _parent()
        writer.writeIncludedModeDeclarationGroupSet(parent, None)
        assert len(parent) == 0

    def test_writeSwcInternalBehaviorIncludedModeDeclarationGroupSets(self, writer):
        behavior = _make_behavior()
        mset = IncludedModeDeclarationGroupSet()
        mset.addModeDeclarationGroupRef(_ref("/mdg1", "MODE-DECLARATION-GROUP"))
        behavior.addIncludedModeDeclarationGroupSet(mset)
        parent = _parent()
        writer.writeSwcInternalBehaviorIncludedModeDeclarationGroupSets(parent, behavior)
        elem = parent.find("INCLUDED-MODE-DECLARATION-GROUP-SETS")
        assert elem is not None
        assert elem[0].tag == "INCLUDED-MODE-DECLARATION-GROUP-SET"

    def test_writeSwcInternalBehaviorIncludedModeDeclarationGroupSets_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeSwcInternalBehaviorIncludedModeDeclarationGroupSets(parent, behavior)
        assert parent.find("INCLUDED-MODE-DECLARATION-GROUP-SETS") is None


class TestWriterSetIncludedDataTypeSets:
    def test_setIncludedDataTypeSets(self, writer):
        dt_set = IncludedDataTypeSet()
        dt_set.addDataTypeRef(_ref("/dt1", "DATA-TYPE"))
        dt_set.addDataTypeRef(_ref("/dt2", "DATA-TYPE"))
        dt_set.setLiteralPrefix(_literal("CalVal_"))
        parent = _parent()
        writer.writeIncludedDataTypeSets(parent, [dt_set])
        elem = parent.find("INCLUDED-DATA-TYPE-SETS")
        assert elem is not None
        assert elem[0].tag == "INCLUDED-DATA-TYPE-SET"
        assert elem[0].find("LITERAL-PREFIX").text == "CalVal_"
        refs = elem[0].find("DATA-TYPE-REFS")
        assert refs is not None
        assert len(refs) == 2

    def test_setIncludedDataTypeSets_empty(self, writer):
        parent = _parent()
        writer.writeIncludedDataTypeSets(parent, [])
        assert parent.find("INCLUDED-DATA-TYPE-SETS") is None


class TestWriterModeAccessPointHelpers:
    def test_writeModeAccessPoint(self, writer):
        point = ModeAccessPoint()
        iref = PModeGroupInAtomicSwcInstanceRef()
        iref.setContextPPortRef(_ref("/pp"))
        iref.setTargetModeGroupRef(_ref("/mg"))
        point.setModeGroupIRef(iref)
        parent = _parent()
        writer.writeModeAccessPoint(parent, point)
        assert parent.find("MODE-ACCESS-POINT") is not None

    def test_writeModeAccessPoint_none(self, writer):
        parent = _parent()
        writer.writeModeAccessPoint(parent, None)
        assert len(parent) == 0

    def test_writeModeSwitchPoint(self, writer):
        behavior = _make_behavior()
        entity = behavior.createRunnableEntity("re1")
        point = entity.createModeSwitchPoint("msp1")
        iref = PModeGroupInAtomicSwcInstanceRef()
        iref.setContextPPortRef(_ref("/pp"))
        iref.setTargetModeGroupRef(_ref("/mg"))
        point.setModeGroupIRef(iref)
        parent = _parent()
        writer.writeModeSwitchPoint(parent, point)
        assert parent.find("MODE-SWITCH-POINT") is not None

    def test_writeModeSwitchPoint_none(self, writer):
        parent = _parent()
        writer.writeModeSwitchPoint(parent, None)
        assert len(parent) == 0


class TestWriterComponentInSystemInstanceRef:
    def test_setComponentInSystemInstanceRef(self, writer):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.InstanceRefs import ComponentInSystemInstanceRef  # noqa E501

        ref = ComponentInSystemInstanceRef()
        ref.setBaseRef(_ref("/base"))
        ref.setContextCompositionRef(_ref("/cc"))
        ref.setTargetComponentRef(_ref("/tc"))
        parent = _parent()
        writer.setComponentInSystemInstanceRef(parent, "CONTEXT-COMPONENT-IREF", ref)
        elem = parent.find("CONTEXT-COMPONENT-IREF")
        assert elem is not None
        assert elem.find("BASE-REF") is not None
        assert elem.find("CONTEXT-COMPOSITION-REF") is not None
        assert elem.find("TARGET-COMPONENT-REF") is not None

    def test_setComponentInSystemInstanceRef_none(self, writer):
        parent = _parent()
        writer.setComponentInSystemInstanceRef(parent, "CONTEXT-COMPONENT-IREF", None)
        assert len(parent) == 0


class TestAsynchronousServerCallReturnsEventRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of an AsynchronousServerCallReturnsEvent with eventSourceRef."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import AsynchronousServerCallReturnsEvent
        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        event = behavior.createAsynchronousServerCallReturnsEvent("ascr1")
        event.setEventSourceRef(_ref("/Pkg/App/Acp1", "ASYNCHRONOUS-SERVER-CALL-RESULT-POINT"))
        event.setStartOnEventRef(_ref("/Pkg/App/Behavior/r1", "RUNNABLE-ENTITY"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "ascr1")
            assert isinstance(event_2, AsynchronousServerCallReturnsEvent)
            ref = event_2.getEventSourceRef()
            assert ref is not None
            assert ref.getValue() == "/Pkg/App/Acp1"
            assert ref.getDest() == "ASYNCHRONOUS-SERVER-CALL-RESULT-POINT"
            start_ref = event_2.getStartOnEventRef()
            assert start_ref is not None
            assert start_ref.getValue() == "/Pkg/App/Behavior/r1"
            assert start_ref.getDest() == "RUNNABLE-ENTITY"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that an AsynchronousServerCallReturnsEvent without eventSourceRef round-trips without the element."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        behavior.createAsynchronousServerCallReturnsEvent("ascr1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            evt = next(e for e in saved.iter() if e.tag.endswith("ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT"))
            assert all(not c.tag.endswith("EVENT-SOURCE-REF") for c in evt)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "ascr1")
            assert event_2.getEventSourceRef() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestDataReceiveErrorEventRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of a DataReceiveErrorEvent with dataIRef."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import DataReceiveErrorEvent
        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        event = behavior.createDataReceiveErrorEvent("dree1")
        iref = RVariableInAtomicSwcInstanceRef()
        iref.setContextRPortRef(_ref("/Pkg/App/rp1", "R-PORT-PROTOTYPE"))
        iref.setTargetDataElementRef(_ref("/Pkg/App/de1", "VARIABLE-DATA-PROTOTYPE"))
        event.setDataIRef(iref)
        event.setStartOnEventRef(_ref("/Pkg/App/Behavior/r1", "RUNNABLE-ENTITY"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "dree1")
            assert isinstance(event_2, DataReceiveErrorEvent)
            data_iref = event_2.getDataIRef()
            assert data_iref is not None
            assert data_iref.getContextRPortRef().getValue() == "/Pkg/App/rp1"
            assert data_iref.getContextRPortRef().getDest() == "R-PORT-PROTOTYPE"
            assert data_iref.getTargetDataElementRef().getValue() == "/Pkg/App/de1"
            assert data_iref.getTargetDataElementRef().getDest() == "VARIABLE-DATA-PROTOTYPE"
            start_ref = event_2.getStartOnEventRef()
            assert start_ref is not None
            assert start_ref.getValue() == "/Pkg/App/Behavior/r1"
            assert start_ref.getDest() == "RUNNABLE-ENTITY"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a DataReceiveErrorEvent without dataIRef round-trips without the element."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        behavior.createDataReceiveErrorEvent("dree1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            evt = next(e for e in saved.iter() if e.tag.endswith("DATA-RECEIVE-ERROR-EVENT"))
            assert all(not c.tag.endswith("DATA-IREF") for c in evt)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "dree1")
            assert event_2.getDataIRef() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestDataReceivedEventRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of a DataReceivedEvent with dataIRef."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import DataReceivedEvent
        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        event = behavior.createDataReceivedEvent("dre1")
        iref = RVariableInAtomicSwcInstanceRef()
        iref.setContextRPortRef(_ref("/Pkg/App/rp1", "R-PORT-PROTOTYPE"))
        iref.setTargetDataElementRef(_ref("/Pkg/App/de1", "VARIABLE-DATA-PROTOTYPE"))
        event.setDataIRef(iref)
        event.setStartOnEventRef(_ref("/Pkg/App/Behavior/r1", "RUNNABLE-ENTITY"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "dre1")
            assert isinstance(event_2, DataReceivedEvent)
            data_iref = event_2.getDataIRef()
            assert data_iref is not None
            assert data_iref.getContextRPortRef().getValue() == "/Pkg/App/rp1"
            assert data_iref.getContextRPortRef().getDest() == "R-PORT-PROTOTYPE"
            assert data_iref.getTargetDataElementRef().getValue() == "/Pkg/App/de1"
            assert data_iref.getTargetDataElementRef().getDest() == "VARIABLE-DATA-PROTOTYPE"
            start_ref = event_2.getStartOnEventRef()
            assert start_ref is not None
            assert start_ref.getValue() == "/Pkg/App/Behavior/r1"
            assert start_ref.getDest() == "RUNNABLE-ENTITY"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a DataReceivedEvent without dataIRef round-trips without the element."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        behavior.createDataReceivedEvent("dre1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            evt = next(e for e in saved.iter() if e.tag.endswith("DATA-RECEIVED-EVENT"))
            assert all(not c.tag.endswith("DATA-IREF") for c in evt)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "dre1")
            assert event_2.getDataIRef() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestDataSendCompletedEventRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of a DataSendCompletedEvent with eventSourceRef."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import DataSendCompletedEvent
        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        event = behavior.createDataSendCompletedEvent("dsc1")
        event.setEventSourceRef(_ref("/Pkg/App/Va1", "VARIABLE-ACCESS"))
        event.setStartOnEventRef(_ref("/Pkg/App/Behavior/r1", "RUNNABLE-ENTITY"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "dsc1")
            assert isinstance(event_2, DataSendCompletedEvent)
            ref = event_2.getEventSourceRef()
            assert ref is not None
            assert ref.getValue() == "/Pkg/App/Va1"
            assert ref.getDest() == "VARIABLE-ACCESS"
            start_ref = event_2.getStartOnEventRef()
            assert start_ref is not None
            assert start_ref.getValue() == "/Pkg/App/Behavior/r1"
            assert start_ref.getDest() == "RUNNABLE-ENTITY"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a DataSendCompletedEvent without eventSourceRef round-trips without the element."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        behavior.createDataSendCompletedEvent("dsc1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            evt = next(e for e in saved.iter() if e.tag.endswith("DATA-SEND-COMPLETED-EVENT"))
            assert all(not c.tag.endswith("EVENT-SOURCE-REF") for c in evt)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "dsc1")
            assert event_2.getEventSourceRef() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestDataWriteCompletedEventRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of a DataWriteCompletedEvent with eventSourceRef."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import DataWriteCompletedEvent
        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        event = behavior.createDataWriteCompletedEvent("dwc1")
        event.setEventSourceRef(_ref("/Pkg/App/Va1", "VARIABLE-ACCESS"))
        event.setStartOnEventRef(_ref("/Pkg/App/Behavior/r1", "RUNNABLE-ENTITY"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "dwc1")
            assert isinstance(event_2, DataWriteCompletedEvent)
            ref = event_2.getEventSourceRef()
            assert ref is not None
            assert ref.getValue() == "/Pkg/App/Va1"
            assert ref.getDest() == "VARIABLE-ACCESS"
            start_ref = event_2.getStartOnEventRef()
            assert start_ref is not None
            assert start_ref.getValue() == "/Pkg/App/Behavior/r1"
            assert start_ref.getDest() == "RUNNABLE-ENTITY"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a DataWriteCompletedEvent without eventSourceRef round-trips without the element."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        behavior.createDataWriteCompletedEvent("dwc1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            evt = next(e for e in saved.iter() if e.tag.endswith("DATA-WRITE-COMPLETED-EVENT"))
            assert all(not c.tag.endswith("EVENT-SOURCE-REF") for c in evt)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "dwc1")
            assert event_2.getEventSourceRef() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestSwcModeSwitchEventRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of a SwcModeSwitchEvent with activation + mode IRefs (Table 7.17)."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ModeDeclaration import ModeActivationKind
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import SwcModeSwitchEvent
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        event = behavior.createSwcModeSwitchEvent("mse1")
        event.setActivation(ModeActivationKind().setValue(ModeActivationKind.ON_TRANSITION))
        mode_iref = RModeInAtomicSwcInstanceRef()
        mode_iref.setContextPortRef(_ref("/Pkg/App/rp", "R-PORT-PROTOTYPE"))
        mode_iref.setTargetModeDeclarationRef(_ref("/Pkg/ModeDcl/On", "MODE-DECLARATION"))
        event.addModeIRef(mode_iref)
        event.setStartOnEventRef(_ref("/Pkg/App/Behavior/r1", "RUNNABLE-ENTITY"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "mse1")
            assert isinstance(event_2, SwcModeSwitchEvent)
            assert event_2.getActivation() is not None
            assert event_2.getActivation().getValue() == ModeActivationKind.ON_TRANSITION
            irefs = event_2.getModeIRefs()
            assert len(irefs) == 1
            ctx = irefs[0].getContextPortRef()
            assert ctx.getValue() == "/Pkg/App/rp"
            assert ctx.getDest() == "R-PORT-PROTOTYPE"
            tgt = irefs[0].getTargetModeDeclarationRef()
            assert tgt.getValue() == "/Pkg/ModeDcl/On"
            assert tgt.getDest() == "MODE-DECLARATION"
            start_ref = event_2.getStartOnEventRef()
            assert start_ref is not None
            assert start_ref.getValue() == "/Pkg/App/Behavior/r1"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a SwcModeSwitchEvent without activation/mode IRefs round-trips without the elements."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        behavior.createSwcModeSwitchEvent("mse1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            evt = next(e for e in saved.iter() if e.tag.endswith("SWC-MODE-SWITCH-EVENT"))
            assert all(not c.tag.endswith("ACTIVATION") for c in evt)
            assert all(not c.tag.endswith("MODE-IREFS") for c in evt)
            document.clear()
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "mse1")
            assert event_2.getActivation() is None
            assert event_2.getModeIRefs() == []
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestModeSwitchedAckEventRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of a ModeSwitchedAckEvent with eventSourceRef (Table 7.19)."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import ModeSwitchedAckEvent
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        event = behavior.createModeSwitchedAckEvent("msa1")
        event.setEventSourceRef(_ref("/Pkg/App/Behavior/msp1", "MODE-SWITCH-POINT"))
        event.setStartOnEventRef(_ref("/Pkg/App/Behavior/r1", "RUNNABLE-ENTITY"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "msa1")
            assert isinstance(event_2, ModeSwitchedAckEvent)
            ref = event_2.getEventSourceRef()
            assert ref is not None
            assert ref.getValue() == "/Pkg/App/Behavior/msp1"
            assert ref.getDest() == "MODE-SWITCH-POINT"
            start_ref = event_2.getStartOnEventRef()
            assert start_ref is not None
            assert start_ref.getValue() == "/Pkg/App/Behavior/r1"
            assert start_ref.getDest() == "RUNNABLE-ENTITY"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a ModeSwitchedAckEvent without eventSourceRef round-trips without the element."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        behavior.createModeSwitchedAckEvent("msa1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            evt = next(e for e in saved.iter() if e.tag.endswith("MODE-SWITCHED-ACK-EVENT"))
            assert all(not c.tag.endswith("EVENT-SOURCE-REF") for c in evt)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "msa1")
            assert event_2.getEventSourceRef() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestExternalTriggerOccurredEventRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of an ExternalTriggerOccurredEvent with triggerIRef (Table 7.20)."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import RTriggerInAtomicSwcInstanceRef
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import ExternalTriggerOccurredEvent
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        event = behavior.createExternalTriggerOccurredEvent("eto1")
        iref = RTriggerInAtomicSwcInstanceRef()
        iref.setChecksum(String().setValue("csum"))
        iref.setTimestamp(DateTime().setValue("2024-11-01T09:39:52+02:00"))
        iref.setContextRPortRef(_ref("/Pkg/App/rp_trig", "R-PORT-PROTOTYPE"))
        iref.setTargetTriggerRef(_ref("/Pkg/App/trigger1", "TRIGGER"))
        event.setTriggerIRef(iref)
        event.setStartOnEventRef(_ref("/Pkg/App/Behavior/r1", "RUNNABLE-ENTITY"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "eto1")
            assert isinstance(event_2, ExternalTriggerOccurredEvent)
            got = event_2.getTriggerIRef()
            assert got is not None
            assert got.getChecksum() is not None
            assert got.getChecksum().getValue() == "csum"
            assert got.getTimestamp() is not None
            ctx = got.getContextRPortRef()
            assert ctx.getValue() == "/Pkg/App/rp_trig"
            assert ctx.getDest() == "R-PORT-PROTOTYPE"
            tgt = got.getTargetTriggerRef()
            assert tgt.getValue() == "/Pkg/App/trigger1"
            assert tgt.getDest() == "TRIGGER"
            start_ref = event_2.getStartOnEventRef()
            assert start_ref is not None
            assert start_ref.getValue() == "/Pkg/App/Behavior/r1"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that an ExternalTriggerOccurredEvent without triggerIRef round-trips without the element."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        behavior.createExternalTriggerOccurredEvent("eto1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            evt = next(e for e in saved.iter() if e.tag.endswith("EXTERNAL-TRIGGER-OCCURRED-EVENT"))
            assert all(not c.tag.endswith("TRIGGER-IREF") for c in evt)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "eto1")
            assert event_2.getTriggerIRef() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestTransformerHardErrorEventRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of a TransformerHardErrorEvent with both IRefs (Table 7.23)."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import POperationInAtomicSwcInstanceRef, RTriggerInAtomicSwcInstanceRef
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import TransformerHardErrorEvent
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        event = behavior.createTransformerHardErrorEvent("the1")
        op_iref = POperationInAtomicSwcInstanceRef()
        op_iref.setContextPPortRef(_ref("/Pkg/App/pp", "P-PORT-PROTOTYPE"))
        op_iref.setTargetProvidedOperationRef(_ref("/Pkg/If/op", "CLIENT-SERVER-OPERATION"))
        event.setOperationIRef(op_iref)
        trig_iref = RTriggerInAtomicSwcInstanceRef()
        trig_iref.setContextRPortRef(_ref("/Pkg/App/rp", "R-PORT-PROTOTYPE"))
        trig_iref.setTargetTriggerRef(_ref("/Pkg/App/trigger1", "TRIGGER"))
        event.setRequiredTriggerIRef(trig_iref)
        event.setStartOnEventRef(_ref("/Pkg/App/Behavior/r1", "RUNNABLE-ENTITY"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "the1")
            assert isinstance(event_2, TransformerHardErrorEvent)
            got_op = event_2.getOperationIRef()
            assert got_op is not None
            assert got_op.getContextPPortRef().getValue() == "/Pkg/App/pp"
            assert got_op.getTargetProvidedOperationRef().getValue() == "/Pkg/If/op"
            got_trig = event_2.getRequiredTriggerIRef()
            assert got_trig is not None
            assert got_trig.getContextRPortRef().getValue() == "/Pkg/App/rp"
            assert got_trig.getTargetTriggerRef().getValue() == "/Pkg/App/trigger1"
            start_ref = event_2.getStartOnEventRef()
            assert start_ref is not None
            assert start_ref.getValue() == "/Pkg/App/Behavior/r1"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a TransformerHardErrorEvent without IRefs round-trips without the elements."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        behavior.createTransformerHardErrorEvent("the1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            evt = next(e for e in saved.iter() if e.tag.endswith("TRANSFORMER-HARD-ERROR-EVENT"))
            assert all(not c.tag.endswith("OPERATION-IREF") for c in evt)
            assert all(not c.tag.endswith("REQUIRED-TRIGGER-IREF") for c in evt)
            assert all(not c.tag.endswith("TRIGGER-IREF") for c in evt)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "the1")
            assert event_2.getOperationIRef() is None
            assert event_2.getRequiredTriggerIRef() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestOsTaskExecutionEventRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of an OsTaskExecutionEvent with inherited RTE fields (Table 7.24)."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import OsTaskExecutionEvent
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        event = behavior.createOsTaskExecutionEvent("ote1")
        event.setStartOnEventRef(_ref("/Pkg/App/Behavior/r1", "RUNNABLE-ENTITY"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "ote1")
            assert isinstance(event_2, OsTaskExecutionEvent)
            start_ref = event_2.getStartOnEventRef()
            assert start_ref is not None
            assert start_ref.getValue() == "/Pkg/App/Behavior/r1"
            assert start_ref.getDest() == "RUNNABLE-ENTITY"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that an OsTaskExecutionEvent round-trips without own elements (attribute-less class)."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import OsTaskExecutionEvent
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        behavior.createOsTaskExecutionEvent("ote1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            evt = next(e for e in saved.iter() if e.tag.endswith("OS-TASK-EXECUTION-EVENT"))
            assert all(not c.tag.endswith(("OFFSET", "PERIOD", "EVENT-SOURCE-REF")) for c in evt)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "ote1")
            assert isinstance(event_2, OsTaskExecutionEvent)
            assert event_2.getStartOnEventRef() is None
            assert event_2.getDisabledModeIRefs() == []
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestWaitPointRoundTrip:
    def test_write_element_order_matches_xsd_group(self, writer):
        """WAIT-POINT children follow the XSD group order: TIMEOUT, TRIGGER-REF."""
        behavior = _make_behavior()
        runnable = behavior.createRunnableEntity("re")
        point = runnable.createWaitPoint("wp1")
        point.setTimeout(_time(2.5))
        point.setTriggerRef(_ref("/Pkg/App/Behavior/dre1", "DATA-RECEIVED-EVENT"))
        parent = _parent()
        writer.writeRunnableEntityWaitPoints(parent, runnable)
        wp = parent.find("WAIT-POINTS").find("WAIT-POINT")
        expected = ["SHORT-NAME", "TIMEOUT", "TRIGGER-REF"]
        children = [c.tag for c in wp if c.tag in expected]
        assert children == ["SHORT-NAME", "TIMEOUT", "TRIGGER-REF"]

    def test_round_trip_populated(self):
        """Test set -> save -> reload of a WaitPoint with timeout + triggerRef (Table 7.25)."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import WaitPoint
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        runnable = behavior.createRunnableEntity("re1")
        point = runnable.createWaitPoint("wp1")
        timeout = TimeValue()
        timeout.setValue(2.5)
        point.setTimeout(timeout)
        point.setTriggerRef(_ref("/Pkg/App/Behavior/dre1", "DATA-RECEIVED-EVENT"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            runnable_2 = next(e for e in behavior_2.getRunnableEntities() if e.getShortName() == "re1")
            points = runnable_2.getWaitPoints()
            assert len(points) == 1
            point_2 = points[0]
            assert isinstance(point_2, WaitPoint)
            assert point_2.getTimeout() is not None
            assert point_2.getTimeout().getValue() == 2.5
            ref = point_2.getTriggerRef()
            assert ref is not None
            assert ref.getValue() == "/Pkg/App/Behavior/dre1"
            assert ref.getDest() == "DATA-RECEIVED-EVENT"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a WaitPoint without timeout/triggerRef round-trips without the elements."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        runnable = behavior.createRunnableEntity("re1")
        runnable.createWaitPoint("wp1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            wp = next(e for e in saved.iter() if e.tag.endswith("WAIT-POINT"))
            assert all(not c.tag.endswith("TIMEOUT") for c in wp)
            assert all(not c.tag.endswith("TRIGGER-REF") for c in wp)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            runnable_2 = next(e for e in behavior_2.getRunnableEntities() if e.getShortName() == "re1")
            points = runnable_2.getWaitPoints()
            assert len(points) == 1
            assert points[0].getTimeout() is None
            assert points[0].getTriggerRef() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestIncludedDataTypeSetRoundTrip:
    def test_round_trip_populated(self):
        """Test that IncludedDataTypeSet round-trips field values through the SwcInternalBehavior path (Table 7.50)."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        data_type_set = IncludedDataTypeSet()
        prefix = Identifier()
        prefix.setValue("CalVal_")
        data_type_set.setLiteralPrefix(prefix)
        data_type_set.addDataTypeRef(_ref("/dt/Type1", "APPLICATION-PRIMITIVE-DATA-TYPE"))
        behavior.addIncludedDataTypeSet(data_type_set)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            idts = next(e for e in saved.iter() if e.tag.endswith("INCLUDED-DATA-TYPE-SET"))
            children = [c.tag for c in idts]
            refs_pos = next(i for i, t in enumerate(children) if t.endswith("DATA-TYPE-REFS"))
            prefix_pos = next(i for i, t in enumerate(children) if t.endswith("LITERAL-PREFIX"))
            assert refs_pos < prefix_pos
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            sets = behavior_2.getIncludedDataTypeSets()
            assert len(sets) == 1
            assert sets[0].getLiteralPrefix() is not None
            assert sets[0].getLiteralPrefix().getValue() == "CalVal_"
            refs = sets[0].getDataTypeRefs()
            assert len(refs) == 1
            assert refs[0].getValue() == "/dt/Type1"
            assert refs[0].getDest() == "APPLICATION-PRIMITIVE-DATA-TYPE"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a behavior without included data type sets writes no INCLUDED-DATA-TYPE-SETS wrapper."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        app.createSwcInternalBehavior("Behavior")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            assert next((e for e in saved.iter() if e.tag.endswith("INCLUDED-DATA-TYPE-SETS")), None) is None
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            assert behavior_2.getIncludedDataTypeSets() == []
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestSwcModeManagerErrorEventRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of a SwcModeManagerErrorEvent with a mode group IRef (Table 9.8)."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.RTEEvents import SwcModeManagerErrorEvent
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        event = behavior.createSwcModeManagerErrorEvent("mee1")
        iref = PModeGroupInAtomicSwcInstanceRef()
        iref.setContextPPortRef(_ref("/Pkg/App/pp", "P-PORT-PROTOTYPE"))
        iref.setTargetModeGroupRef(_ref("/Pkg/ModeDclGroup", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        event.setModeGroupIRef(iref)
        event.setStartOnEventRef(_ref("/Pkg/App/Behavior/r1", "RUNNABLE-ENTITY"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "mee1")
            assert isinstance(event_2, SwcModeManagerErrorEvent)
            start_ref = event_2.getStartOnEventRef()
            assert start_ref is not None
            assert start_ref.getValue() == "/Pkg/App/Behavior/r1"
            assert start_ref.getDest() == "RUNNABLE-ENTITY"
            iref_2 = event_2.getModeGroupIRef()
            assert iref_2 is not None
            ctx = iref_2.getContextPPortRef()
            assert ctx.getValue() == "/Pkg/App/pp"
            assert ctx.getDest() == "P-PORT-PROTOTYPE"
            tgt = iref_2.getTargetModeGroupRef()
            assert tgt.getValue() == "/Pkg/ModeDclGroup"
            assert tgt.getDest() == "MODE-DECLARATION-GROUP-PROTOTYPE"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a SwcModeManagerErrorEvent without a mode group IRef round-trips without the element."""
        import os
        import tempfile
        import xml.etree.ElementTree as ET

        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        app = document.createARPackage("Pkg").createApplicationSwComponentType("App")
        behavior = app.createSwcInternalBehavior("Behavior")
        behavior.createSwcModeManagerErrorEvent("mee1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            evt = next(e for e in saved.iter() if e.tag.endswith("SWC-MODE-MANAGER-ERROR-EVENT"))
            assert all(not c.tag.endswith("MODE-GROUP-IREF") for c in evt)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            app_2 = next(e for e in package.referrableElements if e.getShortName() == "App")
            behavior_2 = app_2.getInternalBehavior()
            event_2 = next(e for e in behavior_2.getRteEvents() if e.getShortName() == "mee1")
            assert event_2.getModeGroupIRef() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
