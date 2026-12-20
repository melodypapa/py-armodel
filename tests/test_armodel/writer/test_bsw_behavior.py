"""Writer tests for BswBehavior classes (BswVariableAccess, BSW events, BSW policies).

Builds the model via the model API, saves with ARXMLWriterR4_0_3, reloads with ARXMLParser
and asserts field values round-trip.

Round-trip counterpart: tests/test_armodel/parser/test_bsw_behavior.py
"""

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import (
    BswExclusiveAreaPolicy,
    BswModeReceiverPolicy,
    BswModeSenderPolicy,
    BswModeSwitchAckRequest,
    BswTriggerDirectImplementation,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.InternalBehavior import ApiPrincipleEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    Boolean,
    DateTime,
    Identifier,
    PositiveInteger,
    RefType,
    TimeValue,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


def _ref(value, dest=None):
    ref = RefType()
    ref.setValue(value)
    if dest is not None:
        ref.setDest(dest)
    return ref


def _new_document():
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R23-11")
    return document


def _make_behavior():
    document = _new_document()
    pkg = document.createARPackage("Pkg")
    desc = pkg.createBswModuleDescription("BswMd")
    return document, desc.createBswInternalBehavior("Beh")


def _reload(tmp_path, document, filename: str):
    out_file = tmp_path / filename
    ARXMLWriterR4_0_3().save(str(out_file), document)
    reloaded = AUTOSAR.getInstance()
    reloaded.clear()
    reloaded.setARRelease("R23-11")
    ARXMLParser().load(str(out_file), reloaded)
    behavior = reloaded.getARPackages()[0].getBswModuleDescriptions()[0].getInternalBehaviors()[0]
    return out_file.read_text(), behavior


class TestBswVariableAccess:
    def test_round_trip_data_send_point_full(self, tmp_path):
        document, behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("Ent")
        entity.setImplementedEntryRef(_ref("/Pkg/Entry", "BSW-MODULE-ENTRY"))
        point = entity.createDataSendPoint("Dsp")
        point.setAccessedVariableRef(_ref("/Pkg/Vdp", "VARIABLE-DATA-PROTOTYPE"))
        point.addContextLimitationRef(_ref("/Pkg/Part1", "BSW-DISTINGUISHED-PARTITION"))
        point.addContextLimitationRef(_ref("/Pkg/Part2", "BSW-DISTINGUISHED-PARTITION"))

        raw, behavior_2 = _reload(tmp_path, document, "dsp.arxml")
        entity_2 = behavior_2.getBswSchedulableEntities()[0]
        points = entity_2.getDataSendPoints()
        assert len(points) == 1
        assert points[0].getShortName() == "Dsp"
        assert points[0].getAccessedVariableRef().getValue() == "/Pkg/Vdp"
        assert points[0].getAccessedVariableRef().getDest() == "VARIABLE-DATA-PROTOTYPE"
        limitations = points[0].getContextLimitationRefs()
        assert len(limitations) == 2
        assert limitations[0].getValue() == "/Pkg/Part1"
        assert limitations[0].getDest() == "BSW-DISTINGUISHED-PARTITION"
        assert limitations[1].getValue() == "/Pkg/Part2"
        assert "CONTEXT-LIMITATION-REFS" in raw

    def test_round_trip_data_receive_point_full(self, tmp_path):
        document, behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("Ent")
        entity.setImplementedEntryRef(_ref("/Pkg/Entry", "BSW-MODULE-ENTRY"))
        point = entity.createDataReceivePoint("Drp")
        point.setAccessedVariableRef(_ref("/Pkg/RVdp", "VARIABLE-DATA-PROTOTYPE"))
        point.addContextLimitationRef(_ref("/Pkg/Part1", "BSW-DISTINGUISHED-PARTITION"))

        _, behavior_2 = _reload(tmp_path, document, "drp.arxml")
        entity_2 = behavior_2.getBswSchedulableEntities()[0]
        points = entity_2.getDataReceivePoints()
        assert len(points) == 1
        assert points[0].getShortName() == "Drp"
        assert points[0].getAccessedVariableRef().getValue() == "/Pkg/RVdp"
        limitations = points[0].getContextLimitationRefs()
        assert len(limitations) == 1
        assert limitations[0].getValue() == "/Pkg/Part1"

    def test_round_trip_variation_point(self, tmp_path):
        document, behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("Ent")
        entity.setImplementedEntryRef(_ref("/Pkg/Entry", "BSW-MODULE-ENTRY"))
        point = entity.createDataSendPoint("Dsp")
        point.setAccessedVariableRef(_ref("/Pkg/Vdp", "VARIABLE-DATA-PROTOTYPE"))
        variation_point = VariationPoint()
        variation_point.setShortLabel(Identifier().setValue("vpLabel"))
        point.setVariationPoint(variation_point)

        raw, behavior_2 = _reload(tmp_path, document, "dsp_vp.arxml")
        entity_2 = behavior_2.getBswSchedulableEntities()[0]
        point_2 = entity_2.getDataSendPoints()[0]
        assert point_2.getVariationPoint() is not None
        assert point_2.getVariationPoint().getShortLabel().getValue() == "vpLabel"
        assert raw.index("ACCESSED-VARIABLE-REF") < raw.index("VARIATION-POINT")

    def test_round_trip_empty_wrapper(self, tmp_path):
        document, behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("Ent")
        entity.setImplementedEntryRef(_ref("/Pkg/Entry", "BSW-MODULE-ENTRY"))
        point = entity.createDataSendPoint("Dsp")
        point.setAccessedVariableRef(_ref("/Pkg/Vdp", "VARIABLE-DATA-PROTOTYPE"))

        raw, behavior_2 = _reload(tmp_path, document, "dsp_empty.arxml")
        assert "CONTEXT-LIMITATION-REFS" not in raw
        entity_2 = behavior_2.getBswSchedulableEntities()[0]
        assert len(entity_2.getDataSendPoints()) == 1
        assert entity_2.getDataSendPoints()[0].getContextLimitationRefs() == []

    def test_no_wrapper_when_no_points(self, tmp_path):
        document, behavior = _make_behavior()
        behavior.createBswSchedulableEntity("Ent").setImplementedEntryRef(_ref("/Pkg/Entry", "BSW-MODULE-ENTRY"))

        raw, behavior_2 = _reload(tmp_path, document, "no_points.arxml")
        assert "DATA-SEND-POINTS" not in raw
        assert "DATA-RECEIVE-POINTS" not in raw
        assert behavior_2.getBswSchedulableEntities()[0].getDataSendPoints() == []


class TestBswExclusiveAreaPolicy:
    def test_round_trip_full(self, tmp_path):
        document, behavior = _make_behavior()
        policy = BswExclusiveAreaPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setApiPrinciple(ApiPrincipleEnum().setValue(ApiPrincipleEnum.COMMON))
        policy.setExclusiveAreaRef(_ref("/Pkg/Ea", "EXCLUSIVE-AREA"))
        behavior.addExclusiveAreaPolicy(policy)

        out_file = tmp_path / "eap.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)
        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)
        behavior_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0].getInternalBehaviors()[0]

        policies = behavior_2.getExclusiveAreaPolicies()
        assert len(policies) == 1
        assert policies[0].getEnableTakeAddress().getValue() is True
        assert policies[0].getApiPrinciple().getValue() == ApiPrincipleEnum.COMMON
        assert policies[0].getExclusiveAreaRef().getValue() == "/Pkg/Ea"
        assert policies[0].getExclusiveAreaRef().getDest() == "EXCLUSIVE-AREA"
        raw = out_file.read_text()
        assert raw.index("ENABLE-TAKE-ADDRESS") < raw.index("API-PRINCIPLE") < raw.index("EXCLUSIVE-AREA-REF")

    def test_no_wrapper_when_no_policies(self, tmp_path):
        document, _ = _make_behavior()

        raw, behavior_2 = _reload(tmp_path, document, "eap_empty.arxml")
        assert "EXCLUSIVE-AREA-POLICYS" not in raw
        assert behavior_2.getExclusiveAreaPolicies() == []


class TestBswExternalTriggerOccurredEvent:
    def test_round_trip_full(self, tmp_path):
        document, behavior = _make_behavior()
        event = behavior.createBswExternalTriggerOccurredEvent("Evt")
        event.setStartsOnEventRef(_ref("/Pkg/Ent", "BSW-SCHEDULABLE-ENTITY"))
        event.addContextLimitationRef(_ref("/Pkg/Part1", "BSW-DISTINGUISHED-PARTITION"))
        event.setTriggerRef(_ref("/Pkg/Trig", "TRIGGER"))

        raw, behavior_2 = _reload(tmp_path, document, "etoe.arxml")
        events = behavior_2.getBswExternalTriggerOccurredEvents()
        assert len(events) == 1
        assert events[0].getShortName() == "Evt"
        assert events[0].getTriggerRef().getValue() == "/Pkg/Trig"
        assert events[0].getTriggerRef().getDest() == "TRIGGER"
        assert events[0].getStartsOnEventRef().getValue() == "/Pkg/Ent"
        limitations = events[0].getContextLimitationRefs()
        assert len(limitations) == 1
        assert limitations[0].getValue() == "/Pkg/Part1"
        assert raw.index("CONTEXT-LIMITATION-REFS") < raw.index("STARTS-ON-EVENT-REF") < raw.index("TRIGGER-REF")

    def test_round_trip_empty(self, tmp_path):
        document, behavior = _make_behavior()
        behavior.createBswExternalTriggerOccurredEvent("Evt")

        raw, behavior_2 = _reload(tmp_path, document, "etoe_empty.arxml")
        events = behavior_2.getBswExternalTriggerOccurredEvents()
        assert len(events) == 1
        assert events[0].getTriggerRef() is None
        assert events[0].getContextLimitationRefs() == []
        assert "TRIGGER-REF" not in raw


class TestBswOperationInvokedEvent:
    def test_round_trip_full(self, tmp_path):
        document, behavior = _make_behavior()
        event = behavior.createBswOperationInvokedEvent("Evt")
        event.setStartsOnEventRef(_ref("/Pkg/Ent", "BSW-SCHEDULABLE-ENTITY"))
        event.addContextLimitationRef(_ref("/Pkg/Part1", "BSW-DISTINGUISHED-PARTITION"))
        event.setEntryRef(_ref("/Pkg/CsEntry", "BSW-MODULE-CLIENT-SERVER-ENTRY"))

        raw, behavior_2 = _reload(tmp_path, document, "oie.arxml")
        events = behavior_2.getBswOperationInvokedEvents()
        assert len(events) == 1
        assert events[0].getShortName() == "Evt"
        assert events[0].getEntryRef().getValue() == "/Pkg/CsEntry"
        assert events[0].getEntryRef().getDest() == "BSW-MODULE-CLIENT-SERVER-ENTRY"
        assert events[0].getStartsOnEventRef().getValue() == "/Pkg/Ent"
        limitations = events[0].getContextLimitationRefs()
        assert len(limitations) == 1
        assert limitations[0].getValue() == "/Pkg/Part1"
        assert raw.index("CONTEXT-LIMITATION-REFS") < raw.index("STARTS-ON-EVENT-REF") < raw.index("ENTRY-REF")

    def test_round_trip_empty(self, tmp_path):
        document, behavior = _make_behavior()
        behavior.createBswOperationInvokedEvent("Evt")

        raw, behavior_2 = _reload(tmp_path, document, "oie_empty.arxml")
        events = behavior_2.getBswOperationInvokedEvents()
        assert len(events) == 1
        assert events[0].getEntryRef() is None
        assert events[0].getContextLimitationRefs() == []
        assert "ENTRY-REF" not in raw


class TestBswTriggerDirectImplementation:
    def test_round_trip_full(self, tmp_path):
        document, behavior = _make_behavior()
        implementation = BswTriggerDirectImplementation()
        implementation.setCat2Isr(Identifier().setValue("OsIsr1"))
        implementation.setMasteredTriggerRef(_ref("/Pkg/Trig", "TRIGGER"))
        implementation.setTask(Identifier().setValue("OsTask1"))
        implementation.setTimestamp(DateTime().setValue("2024-01-01T00:00:00Z"))
        behavior.addTriggerDirectImplementation(implementation)

        raw, behavior_2 = _reload(tmp_path, document, "tdi.arxml")
        implementations = behavior_2.getTriggerDirectImplementations()
        assert len(implementations) == 1
        assert implementations[0].getCat2Isr().getValue() == "OsIsr1"
        assert implementations[0].getMasteredTriggerRef().getValue() == "/Pkg/Trig"
        assert implementations[0].getMasteredTriggerRef().getDest() == "TRIGGER"
        assert implementations[0].getTask().getValue() == "OsTask1"
        assert implementations[0].getTimestamp().getValue() == "2024-01-01T00:00:00Z"
        assert raw.index("CAT-2-ISR") < raw.index("MASTERED-TRIGGER-REF") < raw.index("TASK")

    def test_no_wrapper_when_no_implementations(self, tmp_path):
        document, _ = _make_behavior()

        raw, behavior_2 = _reload(tmp_path, document, "tdi_empty.arxml")
        assert "TRIGGER-DIRECT-IMPLEMENTATIONS" not in raw
        assert behavior_2.getTriggerDirectImplementations() == []


class TestBswModeSenderPolicy:
    def test_round_trip_full(self, tmp_path):
        document, behavior = _make_behavior()
        policy = BswModeSenderPolicy()
        ack_request = BswModeSwitchAckRequest()
        ack_request.setTimeout(_time(5.0))
        policy.setAckRequest(ack_request)
        policy.setEnhancedModeApi(_bool(True))
        policy.setProvidedModeGroupRef(_ref("/Pkg/Mdg", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        policy.setQueueLength(_posint(4))
        policy.setTimestamp(DateTime().setValue("2024-01-01T00:00:00Z"))
        behavior.addModeSenderPolicy(policy)

        raw, behavior_2 = _reload(tmp_path, document, "msp.arxml")
        policies = behavior_2.getModeSenderPolicies()
        assert len(policies) == 1
        assert policies[0].getAckRequest().getTimeout().getValue() == 5.0
        assert policies[0].getEnhancedModeApi().getValue() is True
        assert policies[0].getProvidedModeGroupRef().getValue() == "/Pkg/Mdg"
        assert policies[0].getProvidedModeGroupRef().getDest() == "MODE-DECLARATION-GROUP-PROTOTYPE"
        assert policies[0].getQueueLength().getValue() == 4
        assert policies[0].getTimestamp().getValue() == "2024-01-01T00:00:00Z"
        assert raw.index("ACK-REQUEST") < raw.index("ENHANCED-MODE-API") < raw.index("PROVIDED-MODE-GROUP-REF") < raw.index("QUEUE-LENGTH")

    def test_round_trip_empty_policy(self, tmp_path):
        document, behavior = _make_behavior()
        behavior.addModeSenderPolicy(BswModeSenderPolicy())

        raw, behavior_2 = _reload(tmp_path, document, "msp_empty.arxml")
        assert "ACK-REQUEST" not in raw
        assert "ENHANCED-MODE-API" not in raw
        policies = behavior_2.getModeSenderPolicies()
        assert len(policies) == 1
        assert policies[0].getAckRequest() is None

    def test_no_wrapper_when_no_policies(self, tmp_path):
        document, _ = _make_behavior()

        raw, behavior_2 = _reload(tmp_path, document, "msp_none.arxml")
        assert "MODE-SENDER-POLICYS" not in raw
        assert behavior_2.getModeSenderPolicies() == []


class TestBswModeReceiverPolicy:
    def test_round_trip_full(self, tmp_path):
        document, behavior = _make_behavior()
        policy = BswModeReceiverPolicy()
        policy.setEnhancedModeApi(_bool(False))
        policy.setRequiredModeGroupRef(_ref("/Pkg/RMdg", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        policy.setSupportsAsynchronousModeSwitch(_bool(True))
        policy.setTimestamp(DateTime().setValue("2024-01-01T00:00:00Z"))
        behavior.addModeReceiverPolicy(policy)

        raw, behavior_2 = _reload(tmp_path, document, "mrp.arxml")
        policies = behavior_2.getModeReceiverPolicies()
        assert len(policies) == 1
        assert policies[0].getEnhancedModeApi().getValue() is False
        assert policies[0].getRequiredModeGroupRef().getValue() == "/Pkg/RMdg"
        assert policies[0].getRequiredModeGroupRef().getDest() == "MODE-DECLARATION-GROUP-PROTOTYPE"
        assert policies[0].getSupportsAsynchronousModeSwitch().getValue() is True
        assert policies[0].getTimestamp().getValue() == "2024-01-01T00:00:00Z"
        assert raw.index("ENHANCED-MODE-API") < raw.index("REQUIRED-MODE-GROUP-REF") < raw.index("SUPPORTS-ASYNCHRONOUS-MODE-SWITCH")

    def test_round_trip_empty_policy(self, tmp_path):
        document, behavior = _make_behavior()
        behavior.addModeReceiverPolicy(BswModeReceiverPolicy())

        raw, behavior_2 = _reload(tmp_path, document, "mrp_empty.arxml")
        assert "ENHANCED-MODE-API" not in raw
        policies = behavior_2.getModeReceiverPolicies()
        assert len(policies) == 1
        assert policies[0].getRequiredModeGroupRef() is None

    def test_no_wrapper_when_no_policies(self, tmp_path):
        document, _ = _make_behavior()

        raw, behavior_2 = _reload(tmp_path, document, "mrp_none.arxml")
        assert "MODE-RECEIVER-POLICYS" not in raw
        assert behavior_2.getModeReceiverPolicies() == []


def _bool(value):
    b = Boolean()
    b.setValue(value)
    return b


def _posint(value):
    p = PositiveInteger()
    p.setValue(str(value))
    return p


def _time(value):
    t = TimeValue()
    t.setValue(value)
    return t
