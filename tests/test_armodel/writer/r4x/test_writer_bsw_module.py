"""Tests for writer BSW module template handlers."""

import xml.etree.cElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import (
    BswAsynchronousServerCallReturnsEvent,
    BswClientPolicy,
    BswDataReceivedEvent,
    BswDataSendPolicy,
    BswDirectCallPoint,
    BswExclusiveAreaPolicy,
    BswInternalTriggeringPointPolicy,
    BswInternalTriggerOccurredEvent,
    BswInterruptCategory,
    BswModeManagerErrorEvent,
    BswModeReceiverPolicy,
    BswModeSenderPolicy,
    BswModeSwitchAckRequest,
    BswModeSwitchedAckEvent,
    BswModeSwitchEvent,
    BswParameterPolicy,
    BswPerInstanceMemoryPolicy,
    BswQueuedDataReceptionPolicy,
    BswReleasedTriggerPolicy,
    BswServiceDependency,
    BswTimingEvent,
    BswTriggerDirectImplementation,
    BswVariableAccess,
    RoleBasedBswModuleEntryAssignment,
)
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswInterfaces import BswEntryRelationship, BswEntryRelationshipSet
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswOverview.InstanceRefs import (
    ModeInBswModuleDescriptionInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import (
    BswMgrNeeds,
    RoleBasedDataAssignment,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (  # noqa E501
    ARLiteral,
    Boolean,
    CIdentifier,
    Identifier,
    Numerical,
    PositiveInteger,
    RefType,
    String,
    TimeValue,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.IncludedDataTypes import IncludedDataTypeSet
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ModeDeclarationGroup import (  # noqa E501
    IncludedModeDeclarationGroupSet,
)
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwImplPolicyEnum
from armodel.parser.arxml_parser import ARXMLParser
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


def _writer_ar_root():
    document = AUTOSAR.getInstance()
    return document.createARPackage("AUTOSAR")


def _parent():
    return ET.Element("PARENT")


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


def _bool(value):
    b = Boolean()
    b.setValue(value)
    return b


def _numerical(value):
    n = Numerical()
    n.setValue(str(value))
    return n


def _posint(value):
    p = PositiveInteger()
    p.setValue(str(value))
    return p


def _time(value):
    t = TimeValue()
    t.setValue(value)
    return t


def _make_desc():
    pkg = AUTOSAR.getInstance().createARPackage("Pkg")
    return pkg.createBswModuleDescription("BswMd")


def _make_behavior():
    desc = _make_desc()
    return desc.createBswInternalBehavior("Beh")


def _make_entry():
    pkg = AUTOSAR.getInstance().createARPackage("Pkg")
    return pkg.createBswModuleEntry("Entry")


class TestWriterBswImplementedEntryRefs:
    def test_with_refs(self, writer):
        desc = _make_desc()
        desc.addImplementedEntryRef(_ref("/e1", "BSW-MODULE-ENTRY"))
        desc.addImplementedEntryRef(_ref("/e2", "BSW-MODULE-ENTRY"))
        parent = _parent()
        writer.writeBswModuleDescriptionImplementedEntryRefs(parent, desc)
        assert len(parent) == 1
        entries = parent[0]
        assert entries.tag == "PROVIDED-ENTRYS"
        refs = entries.findall("BSW-MODULE-ENTRY-REF-CONDITIONAL")
        assert len(refs) == 2

    def test_empty(self, writer):
        desc = _make_desc()
        parent = _parent()
        writer.writeBswModuleDescriptionImplementedEntryRefs(parent, desc)
        assert len(parent) == 0


class TestWriterBswModuleDescriptionModeGroups:
    def test_provided_mode_groups(self, writer):
        desc = _make_desc()
        desc.createProvidedModeGroup("pmg").setTypeTRef(_ref("/t", "MODE-DECLARATION-GROUP"))
        parent = _parent()
        writer.writeBswModuleDescriptionProvidedModeGroups(parent, desc)
        assert parent[0].tag == "PROVIDED-MODE-GROUPS"
        assert parent[0].find("MODE-DECLARATION-GROUP-PROTOTYPE") is not None

    def test_provided_mode_groups_empty(self, writer):
        desc = _make_desc()
        parent = _parent()
        writer.writeBswModuleDescriptionProvidedModeGroups(parent, desc)
        assert len(parent) == 0

    def test_required_mode_groups(self, writer):
        desc = _make_desc()
        desc.createRequiredModeGroup("rmg").setTypeTRef(_ref("/t", "MODE-DECLARATION-GROUP"))
        parent = _parent()
        writer.writeBswModuleDescriptionRequiredModeGroups(parent, desc)
        assert parent[0].tag == "REQUIRED-MODE-GROUPS"
        assert parent[0].find("MODE-DECLARATION-GROUP-PROTOTYPE") is not None

    def test_required_mode_groups_empty(self, writer):
        desc = _make_desc()
        parent = _parent()
        writer.writeBswModuleDescriptionRequiredModeGroups(parent, desc)
        assert len(parent) == 0


class TestWriterExecutableEntity:
    def test_can_enter_exclusive_area_refs_with_refs(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.addCanEnterRef(_ref("/ea1", "EXCLUSIVE-AREA"))
        entity.addCanEnterRef(_ref("/ea2", "EXCLUSIVE-AREA"))
        parent = _parent()
        writer.writeCanEnterRefs(parent, entity)
        assert parent[0].tag == "CAN-ENTER-EXCLUSIVE-AREA-REFS"
        refs = parent[0].findall("CAN-ENTER-EXCLUSIVE-AREA-REF")
        assert len(refs) == 2

    def test_can_enter_exclusive_area_refs_empty(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        parent = _parent()
        writer.writeCanEnterRefs(parent, entity)
        assert len(parent) == 0

    def test_writeExecutableEntity_full(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.addCanEnterRef(_ref("/ea", "EXCLUSIVE-AREA"))
        entity.setMinimumStartInterval(_time(0.1))
        entity.setSwAddrMethodRef(_ref("/am", "SW-ADDR-METHOD"))
        entity.addExclusiveAreaNestingOrderRef(_ref("/o1", "EXCLUSIVE-AREA-NESTING-ORDER"))
        entity.addRunsInsideRef(_ref("/ea1", "EXCLUSIVE-AREA"))
        entity.setReentrancyLevel(_literal("MULTICORE-REENTRANT"))
        parent = _parent()
        writer.writeExecutableEntity(parent, entity)
        assert parent.find("CAN-ENTER-EXCLUSIVE-AREA-REFS") is not None
        assert parent.find("MINIMUM-START-INTERVAL").text == "0.1"
        assert parent.find("SW-ADDR-METHOD-REF") is not None
        assert parent.find("EXCLUSIVE-AREA-NESTING-ORDER-REFS") is not None
        assert parent.find("RUNS-INSIDE-EXCLUSIVE-AREA-REFS") is not None
        assert parent.find("REENTRANCY-LEVEL") is not None
        assert parent.find("REENTRANCY-LEVEL").text == "MULTICORE-REENTRANT"

    def test_exclusive_area_nesting_order_refs_with_refs(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.addExclusiveAreaNestingOrderRef(_ref("/o1", "EXCLUSIVE-AREA-NESTING-ORDER"))
        entity.addExclusiveAreaNestingOrderRef(_ref("/o2", "EXCLUSIVE-AREA-NESTING-ORDER"))
        parent = _parent()
        writer.writeExecutableEntity(parent, entity)
        assert parent.find("EXCLUSIVE-AREA-NESTING-ORDER-REFS") is not None
        refs = parent.find("EXCLUSIVE-AREA-NESTING-ORDER-REFS").findall("EXCLUSIVE-AREA-NESTING-ORDER-REF")
        assert len(refs) == 2

    def test_runs_inside_refs_with_refs(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.addRunsInsideRef(_ref("/ea1", "EXCLUSIVE-AREA"))
        parent = _parent()
        writer.writeExecutableEntity(parent, entity)
        assert parent.find("RUNS-INSIDE-EXCLUSIVE-AREA-REFS") is not None

    def test_reentrancy_level(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.setReentrancyLevel(_literal("MULTICORE-REENTRANT"))
        parent = _parent()
        writer.writeExecutableEntity(parent, entity)
        assert parent.find("REENTRANCY-LEVEL") is not None
        assert parent.find("REENTRANCY-LEVEL").text == "MULTICORE-REENTRANT"


class TestWriterBswModuleEntityFamily:
    def test_managed_mode_groups(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.addManagedModeGroupRef(_ref("/mg1", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        parent = _parent()
        writer.writeBswModuleEntityManagedModeGroups(parent, entity)
        assert parent[0].tag == "MANAGED-MODE-GROUPS"
        cond = parent[0].find("MODE-DECLARATION-GROUP-PROTOTYPE-REF-CONDITIONAL")
        assert cond is not None

    def test_managed_mode_groups_empty(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        parent = _parent()
        writer.writeBswModuleEntityManagedModeGroups(parent, entity)
        assert len(parent) == 0

    def test_accessed_mode_groups(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.addAccessedModeGroupRef(_ref("/amg1", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        parent = _parent()
        writer.writeBswModuleEntityAccessedModeGroups(parent, entity)
        assert parent[0].tag == "ACCESSED-MODE-GROUPS"
        cond = parent[0].find("MODE-DECLARATION-GROUP-PROTOTYPE-REF-CONDITIONAL")
        assert cond is not None

    def test_accessed_mode_groups_empty(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        parent = _parent()
        writer.writeBswModuleEntityAccessedModeGroups(parent, entity)
        assert len(parent) == 0

    def test_bsw_variable_access_with_data(self, writer):
        behavior = _make_behavior()
        access = BswVariableAccess(behavior, "va")
        access.setAccessedVariableRef(_ref("/v", "VARIABLE-DATA-PROTOTYPE"))
        parent = _parent()
        writer.writeBswVariableAccess(parent, access)
        assert parent[0].tag == "BSW-VARIABLE-ACCESS"
        assert parent[0].find("ACCESSED-VARIABLE-REF") is not None

    def test_bsw_variable_access_none(self, writer):
        parent = _parent()
        writer.writeBswVariableAccess(parent, None)
        assert len(parent) == 0

    def test_data_send_points(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.createDataSendPoint("dsp")
        parent = _parent()
        writer.writeBswModuleEntityDataSendPoints(parent, entity)
        assert parent[0].tag == "DATA-SEND-POINTS"

    def test_data_receive_points(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.createDataReceivePoint("drp")
        parent = _parent()
        writer.writeBswModuleEntityDataReceiverPoints(parent, entity)
        assert parent[0].tag == "DATA-RECEIVE-POINTS"

    def test_issued_trigger_refs(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.addIssuedTriggerRef(_ref("/t", "TRIGGER"))
        parent = _parent()
        writer.writeBswModuleEntityIssuedTriggerRefs(parent, entity)
        assert parent[0].tag == "ISSUED-TRIGGERS"
        assert parent[0].find("TRIGGER-REF-CONDITIONAL") is not None

    def test_activation_point_refs(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.addActivationPointRef(_ref("/ap", "BSW-INTERNAL-TRIGGERING-POINT"))
        parent = _parent()
        writer.writeBswModuleEntityActivationPointRefs(parent, entity)
        assert parent[0].tag == "ACTIVATION-POINTS"
        cond = parent[0].find("BSW-INTERNAL-TRIGGERING-POINT-REF-CONDITIONAL")
        assert cond is not None


class TestWriterBswModuleCallPoints:
    def test_async_call_point(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        point = entity.createBswAsynchronousServerCallPoint("acp")
        point.setCalledEntryRef(_ref("/e", "BSW-MODULE-ENTRY"))
        parent = _parent()
        writer.writeBswAsynchronousServerCallPoint(parent, point)
        assert parent[0].tag == "BSW-ASYNCHRONOUS-SERVER-CALL-POINT"
        assert parent[0].find("CALLED-ENTRY-REF") is not None

    def test_sync_call_point(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        point = entity.createBswSynchronousServerCallPoint("scp")
        point.setCalledEntryRef(_ref("/e", "BSW-MODULE-ENTRY"))
        parent = _parent()
        writer.writeBswSynchronousServerCallPoint(parent, point)
        assert parent[0].tag == "BSW-SYNCHRONOUS-SERVER-CALL-POINT"
        assert parent[0].find("CALLED-ENTRY-REF") is not None

    def test_entity_call_points_async_and_sync(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.createBswAsynchronousServerCallPoint("acp").setCalledEntryRef(_ref("/e1", "BSW-MODULE-ENTRY"))
        entity.createBswSynchronousServerCallPoint("scp").setCalledEntryRef(_ref("/e2", "BSW-MODULE-ENTRY"))
        parent = _parent()
        writer.writeBswModuleEntityCallPoints(parent, entity)
        assert parent[0].tag == "CALL-POINTS"
        tags = {c.tag for c in parent[0]}
        assert "BSW-ASYNCHRONOUS-SERVER-CALL-POINT" in tags
        assert "BSW-SYNCHRONOUS-SERVER-CALL-POINT" in tags

    def test_result_point(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        point = entity.createBswAsynchronousServerCallResultPoint("rp")
        point.setAsynchronousServerCallPointRef(_ref("/acp", "BSW-ASYNCHRONOUS-SERVER-CALL-POINT"))
        parent = _parent()
        writer.writeBswAsynchronousServerCallResultPoint(parent, point)
        assert parent[0].tag == "BSW-ASYNCHRONOUS-SERVER-CALL-RESULT-POINT"
        ref_elem = parent[0].find("ASYNCHRONOUS-SERVER-CALL-POINT-REF")
        assert ref_elem is not None
        assert ref_elem.text == "/acp"
        assert ref_elem.get("DEST") == "BSW-ASYNCHRONOUS-SERVER-CALL-POINT"

    def test_entity_call_points_result_point_dispatch(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        rp = entity.createBswAsynchronousServerCallResultPoint("rp")
        rp.setAsynchronousServerCallPointRef(_ref("/acp", "BSW-ASYNCHRONOUS-SERVER-CALL-POINT"))
        parent = _parent()
        writer.writeBswModuleEntityCallPoints(parent, entity)
        child_tags = [c.tag for c in parent[0]]
        assert child_tags == ["BSW-ASYNCHRONOUS-SERVER-CALL-RESULT-POINT"]

    def test_entity_call_points_empty(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        parent = _parent()
        writer.writeBswModuleEntityCallPoints(parent, entity)
        assert len(parent) == 0

    def test_context_limitation_refs(self, writer):
        point = BswDirectCallPoint(parent=AUTOSAR.getInstance(), short_name="cp")
        point.addContextLimitationRef(_ref("/pkg/part1", "BSW-DISTINGUISHED-PARTITION"))
        point.addContextLimitationRef(_ref("/pkg/part2", "BSW-DISTINGUISHED-PARTITION"))
        parent = _parent()
        writer.writeBswModuleCallPoint(parent, point)
        wrapper = parent.find("CONTEXT-LIMITATION-REFS")
        assert wrapper is not None
        refs = wrapper.findall("CONTEXT-LIMITATION-REF")
        assert len(refs) == 2
        assert refs[0].text == "/pkg/part1"
        assert refs[0].get("DEST") == "BSW-DISTINGUISHED-PARTITION"
        assert refs[1].text == "/pkg/part2"
        assert refs[1].get("DEST") == "BSW-DISTINGUISHED-PARTITION"

    def test_context_limitation_refs_empty(self, writer):
        point = BswDirectCallPoint(parent=AUTOSAR.getInstance(), short_name="cp")
        parent = _parent()
        writer.writeBswModuleCallPoint(parent, point)
        assert parent.find("CONTEXT-LIMITATION-REFS") is None

    def test_variation_point_written_after_refs(self, writer):
        point = BswDirectCallPoint(parent=AUTOSAR.getInstance(), short_name="cp")
        point.addContextLimitationRef(_ref("/pkg/part1", "BSW-DISTINGUISHED-PARTITION"))
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        point.setVariationPoint(variation_point)
        parent = _parent()
        writer.writeBswModuleCallPoint(parent, point)
        tags = [c.tag for c in parent]
        assert tags.index("CONTEXT-LIMITATION-REFS") < tags.index("VARIATION-POINT")
        vp = parent.find("VARIATION-POINT")
        assert vp is not None
        assert vp.find("SHORT-LABEL").text == "lbl"

    def test_variation_point_none_not_written(self, writer):
        point = BswDirectCallPoint(parent=AUTOSAR.getInstance(), short_name="cp")
        parent = _parent()
        writer.writeBswModuleCallPoint(parent, point)
        assert parent.find("VARIATION-POINT") is None


class TestWriterBswModuleCallPointRoundTrip:
    def test_round_trip_call_point_context_limitation_refs(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        entity = behavior.createBswSchedulableEntity("ent")
        entity.setImplementedEntryRef(_ref("/mod/Entry", "BSW-MODULE-ENTRY"))
        point = entity.createBswAsynchronousServerCallPoint("acp")
        point.setCalledEntryRef(_ref("/mod/Entry", "BSW-MODULE-CLIENT-SERVER-ENTRY"))
        point.addContextLimitationRef(_ref("/Pkg/part1", "BSW-DISTINGUISHED-PARTITION"))
        point.addContextLimitationRef(_ref("/Pkg/part2", "BSW-DISTINGUISHED-PARTITION"))
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        point.setVariationPoint(variation_point)

        out_file = tmp_path / "acp_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        entity_2 = behavior_2.getBswSchedulableEntities()[0]
        assert entity_2.getImplementedEntryRef().getValue() == "/mod/Entry"
        points = entity_2.getCallPoints()
        assert len(points) == 1
        point_2 = points[0]
        assert point_2.getShortName() == "acp"
        assert point_2.getCalledEntryRef().getValue() == "/mod/Entry"
        assert point_2.getCalledEntryRef().getDest() == "BSW-MODULE-CLIENT-SERVER-ENTRY"
        refs = point_2.getContextLimitationRefs()
        assert len(refs) == 2
        assert refs[0].getValue() == "/Pkg/part1"
        assert refs[0].getDest() == "BSW-DISTINGUISHED-PARTITION"
        assert refs[1].getValue() == "/Pkg/part2"
        assert refs[1].getDest() == "BSW-DISTINGUISHED-PARTITION"
        assert point_2.getVariationPoint() is not None
        assert point_2.getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_round_trip_call_point_empty(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        entity = behavior.createBswSchedulableEntity("ent")
        entity.setImplementedEntryRef(_ref("/mod/Entry", "BSW-MODULE-ENTRY"))
        entity.createBswAsynchronousServerCallPoint("acp")

        out_file = tmp_path / "acp_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        entity_2 = behavior_2.getBswSchedulableEntities()[0]
        points = entity_2.getCallPoints()
        assert len(points) == 1
        point_2 = points[0]
        assert point_2.getContextLimitationRefs() == []
        assert point_2.getVariationPoint() is None
        assert point_2.getCalledEntryRef() is None


class TestWriterBswDirectCallPoints:
    def test_direct_call_point(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        point = entity.createBswDirectCallPoint("dcp")
        point.setCalledEntryRef(_ref("/e", "BSW-MODULE-ENTRY"))
        point.setCalledFromWithinExclusiveAreaRef(_ref("/n", "EXCLUSIVE-AREA-NESTING-ORDER"))
        parent = _parent()
        writer.writeBswDirectCallPoint(parent, point)
        assert parent[0].tag == "BSW-DIRECT-CALL-POINT"
        entry_ref = parent[0].find("CALLED-ENTRY-REF")
        assert entry_ref is not None
        assert entry_ref.text == "/e"
        assert entry_ref.get("DEST") == "BSW-MODULE-ENTRY"
        area_ref = parent[0].find("CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF")
        assert area_ref is not None
        assert area_ref.text == "/n"
        assert area_ref.get("DEST") == "EXCLUSIVE-AREA-NESTING-ORDER"
        tags = [c.tag for c in parent[0]]
        assert tags.index("CALLED-ENTRY-REF") < tags.index("CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF")

    def test_direct_call_point_empty(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.createBswDirectCallPoint("dcp")
        parent = _parent()
        writer.writeBswDirectCallPoint(parent, entity.getCallPoints()[0])
        assert parent[0].tag == "BSW-DIRECT-CALL-POINT"
        assert parent[0].find("CALLED-ENTRY-REF") is None
        assert parent[0].find("CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF") is None

    def test_entity_call_points_direct_call_point_dispatch(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.createBswDirectCallPoint("dcp").setCalledEntryRef(_ref("/e", "BSW-MODULE-ENTRY"))
        parent = _parent()
        writer.writeBswModuleEntityCallPoints(parent, entity)
        child_tags = [c.tag for c in parent[0]]
        assert child_tags == ["BSW-DIRECT-CALL-POINT"]


class TestWriterBswDirectCallPointRoundTrip:
    def test_round_trip_direct_call_point(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        entity = behavior.createBswSchedulableEntity("ent")
        entity.setImplementedEntryRef(_ref("/mod/Entry", "BSW-MODULE-ENTRY"))
        point = entity.createBswDirectCallPoint("dcp")
        point.setCalledEntryRef(_ref("/mod/Entry", "BSW-MODULE-ENTRY"))
        point.setCalledFromWithinExclusiveAreaRef(_ref("/mod/Nesting", "EXCLUSIVE-AREA-NESTING-ORDER"))

        out_file = tmp_path / "dcp_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        entity_2 = behavior_2.getBswSchedulableEntities()[0]
        points = entity_2.getCallPoints()
        assert len(points) == 1
        point_2 = points[0]
        assert point_2.getShortName() == "dcp"
        assert point_2.getCalledEntryRef().getValue() == "/mod/Entry"
        assert point_2.getCalledEntryRef().getDest() == "BSW-MODULE-ENTRY"
        assert point_2.getCalledFromWithinExclusiveAreaRef().getValue() == "/mod/Nesting"
        assert point_2.getCalledFromWithinExclusiveAreaRef().getDest() == "EXCLUSIVE-AREA-NESTING-ORDER"

    def test_round_trip_direct_call_point_empty(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        entity = behavior.createBswSchedulableEntity("ent")
        entity.setImplementedEntryRef(_ref("/mod/Entry", "BSW-MODULE-ENTRY"))
        entity.createBswDirectCallPoint("dcp")

        out_file = tmp_path / "dcp_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        entity_2 = behavior_2.getBswSchedulableEntities()[0]
        points = entity_2.getCallPoints()
        assert len(points) == 1
        point_2 = points[0]
        assert point_2.getCalledEntryRef() is None
        assert point_2.getCalledFromWithinExclusiveAreaRef() is None


class TestWriterBswSynchronousServerCallPoints:
    def test_sync_server_call_point(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        point = entity.createBswSynchronousServerCallPoint("scp")
        point.setCalledEntryRef(_ref("/e", "BSW-MODULE-CLIENT-SERVER-ENTRY"))
        point.setCalledFromWithinExclusiveAreaRef(_ref("/n", "EXCLUSIVE-AREA-NESTING-ORDER"))
        parent = _parent()
        writer.writeBswSynchronousServerCallPoint(parent, point)
        assert parent[0].tag == "BSW-SYNCHRONOUS-SERVER-CALL-POINT"
        entry_ref = parent[0].find("CALLED-ENTRY-REF")
        assert entry_ref is not None
        assert entry_ref.text == "/e"
        assert entry_ref.get("DEST") == "BSW-MODULE-CLIENT-SERVER-ENTRY"
        area_ref = parent[0].find("CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF")
        assert area_ref is not None
        assert area_ref.text == "/n"
        assert area_ref.get("DEST") == "EXCLUSIVE-AREA-NESTING-ORDER"
        tags = [c.tag for c in parent[0]]
        assert tags.index("CALLED-ENTRY-REF") < tags.index("CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF")

    def test_sync_server_call_point_empty(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.createBswSynchronousServerCallPoint("scp")
        parent = _parent()
        writer.writeBswSynchronousServerCallPoint(parent, entity.getCallPoints()[0])
        assert parent[0].tag == "BSW-SYNCHRONOUS-SERVER-CALL-POINT"
        assert parent[0].find("CALLED-ENTRY-REF") is None
        assert parent[0].find("CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF") is None

    def test_entity_call_points_sync_server_call_point_dispatch(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.createBswSynchronousServerCallPoint("scp").setCalledEntryRef(_ref("/e", "BSW-MODULE-CLIENT-SERVER-ENTRY"))
        parent = _parent()
        writer.writeBswModuleEntityCallPoints(parent, entity)
        child_tags = [c.tag for c in parent[0]]
        assert child_tags == ["BSW-SYNCHRONOUS-SERVER-CALL-POINT"]


class TestWriterBswEntryRelationshipRoundTrip:
    def test_write_bsw_entry_relationship_serializes_members(self, writer):
        relationship = BswEntryRelationship()
        relationship.setFromRef(_ref("/mod/abstract", "BSW-MODULE-ENTRY"))
        relationship.setToRef(_ref("/mod/concrete", "BSW-MODULE-ENTRY"))
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswInterfaces import BswEntryRelationshipEnum

        relationship.setBswEntryRelationshipType(BswEntryRelationshipEnum().setValue(BswEntryRelationshipEnum.DERIVED_FROM))
        parent = _parent()
        writer.writeBswEntryRelationship(parent, relationship)
        element = parent.find("BSW-ENTRY-RELATIONSHIP")
        assert element is not None
        assert [child.tag for child in element] == ["FROM-REF", "TO-REF", "BSW-ENTRY-RELATIONSHIP-TYPE"]
        assert element.find("FROM-REF").text == "/mod/abstract"
        assert element.find("TO-REF").text == "/mod/concrete"
        assert element.find("BSW-ENTRY-RELATIONSHIP-TYPE").text == "DERIVED-FROM"

    def test_write_bsw_entry_relationship_unset_omits_elements(self, writer):
        relationship = BswEntryRelationship()
        parent = _parent()
        writer.writeBswEntryRelationship(parent, relationship)
        element = parent.find("BSW-ENTRY-RELATIONSHIP")
        assert element is not None
        assert len(element) == 0

    def test_round_trip_bsw_entry_relationship(self, writer):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswInterfaces import BswEntryRelationshipEnum

        relationship = BswEntryRelationship()
        relationship.setFromRef(_ref("/mod/abstract", "BSW-MODULE-ENTRY"))
        relationship.setToRef(_ref("/mod/concrete", "BSW-MODULE-ENTRY"))
        relationship.setBswEntryRelationshipType(BswEntryRelationshipEnum().setValue(BswEntryRelationshipEnum.DERIVED_FROM))
        parent = _parent()
        writer.writeBswEntryRelationship(parent, relationship)
        element = parent.find("BSW-ENTRY-RELATIONSHIP")
        assert element is not None
        xml_text = "".join(ET.tostring(child, encoding="unicode") for child in element)
        reloaded = ET.fromstring("<ROOT xmlns='http://autosar.org/schema/r4.0'>%s</ROOT>" % xml_text)
        parsed = BswEntryRelationship()
        ARXMLParser().readBswEntryRelationship(reloaded, parsed)
        assert parsed.getFromRef().getValue() == "/mod/abstract"
        assert parsed.getToRef().getValue() == "/mod/concrete"
        assert parsed.getBswEntryRelationshipType() is not None
        assert parsed.getBswEntryRelationshipType().getValue() == BswEntryRelationshipEnum.DERIVED_FROM


class TestWriterBswEntryRelationshipSetRoundTrip:
    def test_write_bsw_entry_relationship_set_structure(self, writer):
        entry_set = BswEntryRelationshipSet(_writer_ar_root(), "set")
        relationship = BswEntryRelationship()
        relationship.setFromRef(_ref("/mod/abstract", "BSW-MODULE-ENTRY"))
        relationship.setToRef(_ref("/mod/concrete", "BSW-MODULE-ENTRY"))
        entry_set.addBswEntryRelationship(relationship)
        parent = _parent()
        writer.writeBswEntryRelationshipSet(parent, entry_set)
        set_element = parent[0]
        assert set_element.tag == "BSW-ENTRY-RELATIONSHIP-SET"
        wrapper = set_element.find("BSW-ENTRY-RELATIONSHIPS")
        assert wrapper is not None
        items = wrapper.findall("BSW-ENTRY-RELATIONSHIP")
        assert len(items) == 1
        assert items[0].find("FROM-REF").text == "/mod/abstract"
        assert items[0].find("TO-REF").text == "/mod/concrete"

    def test_write_bsw_entry_relationship_set_empty_omits_wrapper(self, writer):
        entry_set = BswEntryRelationshipSet(_writer_ar_root(), "set")
        parent = _parent()
        writer.writeBswEntryRelationshipSet(parent, entry_set)
        assert parent[0].tag == "BSW-ENTRY-RELATIONSHIP-SET"
        assert parent[0].find("BSW-ENTRY-RELATIONSHIPS") is None

    def test_round_trip_bsw_entry_relationship_set_document(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        entry_set = pkg.createBswEntryRelationshipSet("set")
        relationship = BswEntryRelationship()
        relationship.setFromRef(_ref("/mod/abstract", "BSW-MODULE-ENTRY"))
        relationship.setToRef(_ref("/mod/concrete", "BSW-MODULE-ENTRY"))
        entry_set.addBswEntryRelationship(relationship)

        out_file = tmp_path / "set_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        pkg_2 = reloaded.getARPackages()[0]
        set_2 = pkg_2.getBswEntryRelationshipSets()[0]
        assert isinstance(set_2, BswEntryRelationshipSet)
        assert set_2.getShortName() == "set"
        relationships = set_2.getBswEntryRelationships()
        assert len(relationships) == 1
        assert relationships[0].getFromRef().getValue() == "/mod/abstract"
        assert relationships[0].getToRef().getValue() == "/mod/concrete"


class TestWriterBswModuleClientServerEntryRoundTrip:
    def test_round_trip_client_server_entry(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        entry = desc.createProvidedClientServerEntry("cse")
        entry.setEncapsulatedEntryRef(_ref("/mod/ee", "BSW-MODULE-ENTRY"))
        entry.setIsReentrant(_bool(True))
        entry.setIsSynchronous(_bool(False))

        out_file = tmp_path / "cse_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        entry_2 = desc_2.getProvidedClientServerEntries()[0]
        assert entry_2.getEncapsulatedEntryRef().getValue() == "/mod/ee"
        assert entry_2.getIsReentrant().getValue() is True
        assert entry_2.getIsSynchronous().getValue() is False

    def test_round_trip_client_server_entry_variation_point(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        entry = desc.createProvidedClientServerEntry("cse")
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        entry.setVariationPoint(variation_point)

        out_file = tmp_path / "cse_vp_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        entry_2 = desc_2.getProvidedClientServerEntries()[0]
        assert entry_2.getVariationPoint() is not None
        assert entry_2.getVariationPoint().getShortLabel().getValue() == "lbl"


class TestWriterBswModuleDependencyRoundTrip:
    def test_round_trip_module_dependency(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        dependency = desc.createBswModuleDependency("dep")
        dependency.setTargetModuleId(_posint(7))
        dependency.setTargetModuleRef(_ref("/mod/target", "BSW-MODULE-DESCRIPTION"))

        out_file = tmp_path / "dep_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        raw = out_file.read_text()
        assert "TARGET-MODULE-REFS" in raw
        assert "BSW-MODULE-DESCRIPTION-REF-CONDITIONAL" in raw
        assert "<TARGET-MODULE-REF " not in raw

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        dependency_2 = desc_2.getBswModuleDependencies()[0]
        assert dependency_2.getShortName() == "dep"
        assert dependency_2.getTargetModuleId().getValue() == 7
        assert dependency_2.getTargetModuleRef().getValue() == "/mod/target"
        assert dependency_2.getTargetModuleRef().getDest() == "BSW-MODULE-DESCRIPTION"

    def test_round_trip_module_dependency_empty(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        desc.createBswModuleDependency("dep")

        out_file = tmp_path / "dep_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        raw = out_file.read_text()
        assert "TARGET-MODULE-ID" not in raw
        assert "TARGET-MODULE-REFS" not in raw

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        dependency_2 = desc_2.getBswModuleDependencies()[0]
        assert dependency_2.getTargetModuleId() is None
        assert dependency_2.getTargetModuleRef() is None


class TestWriterBswSynchronousServerCallPointRoundTrip:
    def test_round_trip_sync_server_call_point(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        entity = behavior.createBswSchedulableEntity("ent")
        entity.setImplementedEntryRef(_ref("/mod/Entry", "BSW-MODULE-ENTRY"))
        point = entity.createBswSynchronousServerCallPoint("scp")
        point.setCalledEntryRef(_ref("/mod/Entry", "BSW-MODULE-CLIENT-SERVER-ENTRY"))
        point.setCalledFromWithinExclusiveAreaRef(_ref("/mod/Nesting", "EXCLUSIVE-AREA-NESTING-ORDER"))

        out_file = tmp_path / "scp_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        entity_2 = behavior_2.getBswSchedulableEntities()[0]
        points = entity_2.getCallPoints()
        assert len(points) == 1
        point_2 = points[0]
        assert point_2.getShortName() == "scp"
        assert point_2.getCalledEntryRef().getValue() == "/mod/Entry"
        assert point_2.getCalledEntryRef().getDest() == "BSW-MODULE-CLIENT-SERVER-ENTRY"
        assert point_2.getCalledFromWithinExclusiveAreaRef().getValue() == "/mod/Nesting"
        assert point_2.getCalledFromWithinExclusiveAreaRef().getDest() == "EXCLUSIVE-AREA-NESTING-ORDER"

    def test_round_trip_sync_server_call_point_empty(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        entity = behavior.createBswSchedulableEntity("ent")
        entity.setImplementedEntryRef(_ref("/mod/Entry", "BSW-MODULE-ENTRY"))
        entity.createBswSynchronousServerCallPoint("scp")

        out_file = tmp_path / "scp_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        entity_2 = behavior_2.getBswSchedulableEntities()[0]
        points = entity_2.getCallPoints()
        assert len(points) == 1
        point_2 = points[0]
        assert point_2.getCalledEntryRef() is None
        assert point_2.getCalledFromWithinExclusiveAreaRef() is None


class TestWriterBswInternalBehaviorSchedulerNamePrefixes:
    def test_scheduler_name_prefixes(self, writer):
        behavior = _make_behavior()
        prefix = behavior.createSchedulerNamePrefix("p1")
        symbol = CIdentifier()
        symbol.setValue("SchM_pre_")
        prefix.setSymbol(symbol)
        parent = _parent()
        writer.writeBswInternalBehaviorSchedulerNamePrefixes(parent, behavior)
        wrapper = parent.find("SCHEDULER-NAME-PREFIXS")
        assert wrapper is not None
        prefixes = wrapper.findall("BSW-SCHEDULER-NAME-PREFIX")
        assert len(prefixes) == 1
        assert prefixes[0].find("SHORT-NAME").text == "p1"
        assert prefixes[0].find("SYMBOL").text == "SchM_pre_"

    def test_scheduler_name_prefixes_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorSchedulerNamePrefixes(parent, behavior)
        assert parent.find("SCHEDULER-NAME-PREFIXS") is None

    def test_distinguished_partitions(self, writer):
        behavior = _make_behavior()
        behavior.createDistinguishedPartition("master")
        behavior.createDistinguishedPartition("satellite")
        parent = _parent()
        writer.writeBswInternalBehaviorDistinguishedPartitions(parent, behavior)
        wrapper = parent.find("DISTINGUISHED-PARTITIONS")
        assert wrapper is not None
        partitions = wrapper.findall("BSW-DISTINGUISHED-PARTITION")
        names = [p.find("SHORT-NAME").text for p in partitions]
        assert names == ["master", "satellite"]

    def test_distinguished_partitions_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorDistinguishedPartitions(parent, behavior)
        assert parent.find("DISTINGUISHED-PARTITIONS") is None

    def test_interrupt_event(self, writer):
        behavior = _make_behavior()
        behavior.createBswInterruptEvent("ie1")
        parent = _parent()
        writer.writeBswInternalBehaviorEvents(parent, behavior)
        wrapper = parent.find("EVENTS")
        assert wrapper is not None
        assert wrapper[0].tag == "BSW-INTERRUPT-EVENT"
        assert wrapper[0].find("SHORT-NAME").text == "ie1"

    def test_os_task_execution_event(self, writer):
        behavior = _make_behavior()
        behavior.createBswOsTaskExecutionEvent("ote1")
        parent = _parent()
        writer.writeBswInternalBehaviorEvents(parent, behavior)
        wrapper = parent.find("EVENTS")
        assert wrapper is not None
        assert wrapper[0].tag == "BSW-OS-TASK-EXECUTION-EVENT"
        assert wrapper[0].find("SHORT-NAME").text == "ote1"


class TestWriterBswInternalBehaviorEntities:
    def test_called_entity(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswCalledEntity("ce")
        parent = _parent()
        writer.writeBswCalledEntity(parent, entity)
        assert parent[0].tag == "BSW-CALLED-ENTITY"

    def test_schedulable_entity(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("se")
        parent = _parent()
        writer.writeBswSchedulableEntity(parent, entity)
        assert parent[0].tag == "BSW-SCHEDULABLE-ENTITY"

    def test_interrupt_entity(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswInterruptEntity("ie")
        entity.setInterruptCategory(BswInterruptCategory().setValue(BswInterruptCategory.CAT1))
        entity.setInterruptSource(String().setValue("src"))
        parent = _parent()
        writer.writeBswInterruptEntity(parent, entity)
        assert parent[0].tag == "BSW-INTERRUPT-ENTITY"
        assert parent[0].find("INTERRUPT-CATEGORY").text == "CAT-1"
        assert parent[0].find("INTERRUPT-SOURCE").text == "src"

    def test_interrupt_entity_empty(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswInterruptEntity("ie")
        parent = _parent()
        writer.writeBswInterruptEntity(parent, entity)
        assert parent[0].tag == "BSW-INTERRUPT-ENTITY"
        assert parent[0].find("INTERRUPT-CATEGORY") is None
        assert parent[0].find("INTERRUPT-SOURCE") is None

    def test_dispatches_all_entity_types(self, writer):
        behavior = _make_behavior()
        behavior.createBswCalledEntity("ce")
        behavior.createBswSchedulableEntity("se")
        behavior.createBswInterruptEntity("ie")
        parent = _parent()
        writer.writeBswInternalBehaviorEntities(parent, behavior)
        assert parent[0].tag == "ENTITYS"
        tags = {c.tag for c in parent[0]}
        assert "BSW-CALLED-ENTITY" in tags
        assert "BSW-SCHEDULABLE-ENTITY" in tags
        assert "BSW-INTERRUPT-ENTITY" in tags

    def test_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorEntities(parent, behavior)
        assert len(parent) == 0

    def test_writeBswModuleEntity_full(self, writer):
        behavior = _make_behavior()
        entity = behavior.createBswSchedulableEntity("ent")
        entity.setImplementedEntryRef(_ref("/e", "BSW-MODULE-ENTRY"))
        entity.addActivationPointRef(_ref("/ap", "BSW-INTERNAL-TRIGGERING-POINT"))
        entity.createBswSynchronousServerCallPoint("scp").setCalledEntryRef(_ref("/ce", "BSW-MODULE-ENTRY"))
        entity.createDataSendPoint("dsp")
        entity.createDataReceivePoint("drp")
        entity.addManagedModeGroupRef(_ref("/mg", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        entity.addAccessedModeGroupRef(_ref("/amg", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        entity.addIssuedTriggerRef(_ref("/t", "TRIGGER"))
        parent = _parent()
        writer.writeBswModuleEntity(parent, entity)
        assert parent.find("IMPLEMENTED-ENTRY-REF") is not None
        assert parent.find("ACTIVATION-POINTS") is not None
        assert parent.find("CALL-POINTS") is not None
        assert parent.find("DATA-SEND-POINTS") is not None
        assert parent.find("DATA-RECEIVE-POINTS") is not None
        assert parent.find("MANAGED-MODE-GROUPS") is not None
        assert parent.find("ACCESSED-MODE-GROUPS") is not None
        assert parent.find("ISSUED-TRIGGERS") is not None


class TestWriterBswInterruptEntityRoundTrip:
    def test_round_trip_interrupt_entity(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        entity = behavior.createBswInterruptEntity("ie")
        entity.setImplementedEntryRef(_ref("/mod/Entry", "BSW-MODULE-ENTRY"))
        entity.setInterruptCategory(BswInterruptCategory().setValue(BswInterruptCategory.CAT2))
        entity.setInterruptSource(String().setValue("CAN interrupt"))

        out_file = tmp_path / "ie_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        entity_2 = behavior_2.getBswInterruptEntities()[0]
        assert entity_2.getShortName() == "ie"
        assert entity_2.getImplementedEntryRef().getValue() == "/mod/Entry"
        assert isinstance(entity_2.getInterruptCategory(), BswInterruptCategory)
        assert entity_2.getInterruptCategory().getValue() == BswInterruptCategory.CAT2
        assert isinstance(entity_2.getInterruptSource(), String)
        assert entity_2.getInterruptSource().getValue() == "CAN interrupt"

    def test_round_trip_interrupt_entity_empty(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        entity = behavior.createBswInterruptEntity("ie")
        entity.setImplementedEntryRef(_ref("/mod/Entry", "BSW-MODULE-ENTRY"))

        out_file = tmp_path / "ie_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        entity_2 = behavior_2.getBswInterruptEntities()[0]
        assert entity_2.getInterruptCategory() is None
        assert entity_2.getInterruptSource() is None


class TestWriterBswAsynchronousServerCallReturnsEventRoundTrip:
    def test_round_trip_asynchronous_server_call_returns_event(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        event = behavior.createBswAsynchronousServerCallReturnsEvent("ascr")
        event.setEventSourceRef(_ref("/cp", "BSW-ASYNCHRONOUS-SERVER-CALL-RESULT-POINT"))

        out_file = tmp_path / "ascr_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        event_2 = behavior_2.getBswAsynchronousServerCallReturnsEvents()[0]
        assert isinstance(event_2, BswAsynchronousServerCallReturnsEvent)
        assert event_2.getShortName() == "ascr"
        assert event_2.getEventSourceRef().getValue() == "/cp"
        assert event_2.getEventSourceRef().getDest() == "BSW-ASYNCHRONOUS-SERVER-CALL-RESULT-POINT"

    def test_round_trip_asynchronous_server_call_returns_event_empty(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.createBswAsynchronousServerCallReturnsEvent("ascr")

        out_file = tmp_path / "ascr_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        raw = out_file.read_text()
        assert "EVENT-SOURCE-REF" not in raw
        assert "STARTS-ON-EVENT-REF" not in raw
        assert "ACTIVATION-REASON-REPRESENTATION-REF" not in raw

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        event_2 = behavior_2.getBswAsynchronousServerCallReturnsEvents()[0]
        assert isinstance(event_2, BswAsynchronousServerCallReturnsEvent)
        assert event_2.getEventSourceRef() is None


class TestWriterBswDataReceivedEventRoundTrip:
    def test_round_trip_data_received_event(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        event = behavior.createBswDataReceivedEvent("dre")
        event.setDataRef(_ref("/d", "VARIABLE-DATA-PROTOTYPE"))

        out_file = tmp_path / "dre_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        event_2 = behavior_2.getBswDataReceivedEvents()[0]
        assert isinstance(event_2, BswDataReceivedEvent)
        assert event_2.getShortName() == "dre"
        assert event_2.getDataRef().getValue() == "/d"
        assert event_2.getDataRef().getDest() == "VARIABLE-DATA-PROTOTYPE"

    def test_round_trip_data_received_event_empty(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.createBswDataReceivedEvent("dre")

        out_file = tmp_path / "dre_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        raw = out_file.read_text()
        assert "DATA-REF" not in raw
        assert "STARTS-ON-EVENT-REF" not in raw
        assert "ACTIVATION-REASON-REPRESENTATION-REF" not in raw

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        event_2 = behavior_2.getBswDataReceivedEvents()[0]
        assert isinstance(event_2, BswDataReceivedEvent)
        assert event_2.getDataRef() is None


class TestWriterBswInternalTriggerOccurredEventRoundTrip:
    def test_round_trip_internal_trigger_occurred_event(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        event = behavior.createBswInternalTriggerOccurredEvent("ito")
        event.setEventSourceRef(_ref("/s", "BSW-INTERNAL-TRIGGERING-POINT"))

        out_file = tmp_path / "ito_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        event_2 = behavior_2.getBswInternalTriggerOccurredEvents()[0]
        assert isinstance(event_2, BswInternalTriggerOccurredEvent)
        assert event_2.getShortName() == "ito"
        assert event_2.getEventSourceRef().getValue() == "/s"
        assert event_2.getEventSourceRef().getDest() == "BSW-INTERNAL-TRIGGERING-POINT"

    def test_round_trip_internal_trigger_occurred_event_empty(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.createBswInternalTriggerOccurredEvent("ito")

        out_file = tmp_path / "ito_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        raw = out_file.read_text()
        assert "EVENT-SOURCE-REF" not in raw
        assert "STARTS-ON-EVENT-REF" not in raw
        assert "ACTIVATION-REASON-REPRESENTATION-REF" not in raw

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        event_2 = behavior_2.getBswInternalTriggerOccurredEvents()[0]
        assert isinstance(event_2, BswInternalTriggerOccurredEvent)
        assert event_2.getEventSourceRef() is None


class TestWriterBswModeManagerErrorEventRoundTrip:
    def test_round_trip_mode_manager_error_event(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        event = behavior.createBswModeManagerErrorEvent("mme")
        event.setModeGroupRef(_ref("/mg", "MODE-DECLARATION-GROUP-PROTOTYPE"))

        out_file = tmp_path / "mme_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        event_2 = behavior_2.getBswModeManagerErrorEvents()[0]
        assert isinstance(event_2, BswModeManagerErrorEvent)
        assert event_2.getShortName() == "mme"
        assert event_2.getModeGroupRef().getValue() == "/mg"
        assert event_2.getModeGroupRef().getDest() == "MODE-DECLARATION-GROUP-PROTOTYPE"

    def test_round_trip_mode_manager_error_event_empty(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.createBswModeManagerErrorEvent("mme")

        out_file = tmp_path / "mme_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        raw = out_file.read_text()
        assert "MODE-GROUP-REF" not in raw
        assert "STARTS-ON-EVENT-REF" not in raw
        assert "ACTIVATION-REASON-REPRESENTATION-REF" not in raw

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        event_2 = behavior_2.getBswModeManagerErrorEvents()[0]
        assert isinstance(event_2, BswModeManagerErrorEvent)
        assert event_2.getModeGroupRef() is None


class TestWriterBswModeSwitchedAckEventRoundTrip:
    def test_round_trip_mode_switched_ack_event(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        event = behavior.createBswModeSwitchedAckEvent("msa")
        event.setModeGroupRef(_ref("/mg", "MODE-DECLARATION-GROUP-PROTOTYPE"))

        out_file = tmp_path / "msa_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        event_2 = behavior_2.getBswModeSwitchedAckEvents()[0]
        assert isinstance(event_2, BswModeSwitchedAckEvent)
        assert event_2.getShortName() == "msa"
        assert event_2.getModeGroupRef().getValue() == "/mg"
        assert event_2.getModeGroupRef().getDest() == "MODE-DECLARATION-GROUP-PROTOTYPE"

    def test_round_trip_mode_switched_ack_event_empty(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.createBswModeSwitchedAckEvent("msa")

        out_file = tmp_path / "msa_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        raw = out_file.read_text()
        assert "MODE-GROUP-REF" not in raw

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        event_2 = behavior_2.getBswModeSwitchedAckEvents()[0]
        assert isinstance(event_2, BswModeSwitchedAckEvent)
        assert event_2.getModeGroupRef() is None


class TestWriterBswTimingEventRoundTrip:
    def test_round_trip_timing_event(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        event = behavior.createBswTimingEvent("te")
        event.setPeriod(_time(0.5))

        out_file = tmp_path / "te_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        event_2 = behavior_2.getBswTimingEvents()[0]
        assert isinstance(event_2, BswTimingEvent)
        assert event_2.getShortName() == "te"
        assert event_2.getPeriod().getValue() == 0.5

    def test_round_trip_timing_event_empty(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.createBswTimingEvent("te")

        out_file = tmp_path / "te_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        raw = out_file.read_text()
        assert "<PERIOD>" not in raw

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        event_2 = behavior_2.getBswTimingEvents()[0]
        assert isinstance(event_2, BswTimingEvent)
        assert event_2.getPeriod() is None


class TestWriterBswEvents:
    def test_timing_event(self, writer):
        behavior = _make_behavior()
        event = behavior.createBswTimingEvent("te")
        event.setPeriod(_time(0.1))
        parent = _parent()
        writer.writeBswTimingEvent(parent, event)
        assert parent[0].tag == "BSW-TIMING-EVENT"
        assert parent[0].find("PERIOD").text == "0.1"

    def test_timing_event_activation_reason_representation(self, writer):
        behavior = _make_behavior()
        event = behavior.createBswTimingEvent("te")
        event.setActivationReasonRepresentationRef(_ref("/ar", "EXECUTABLE-ENTITY-ACTIVATION-REASON"))
        parent = _parent()
        writer.writeBswTimingEvent(parent, event)
        assert parent[0].tag == "BSW-TIMING-EVENT"
        assert parent[0].find("ACTIVATION-REASON-REPRESENTATION-REF") is not None

    def test_background_event(self, writer):
        behavior = _make_behavior()
        event = behavior.createBswBackgroundEvent("be")
        parent = _parent()
        writer.writeBswBackgroundEvent(parent, event)
        assert parent[0].tag == "BSW-BACKGROUND-EVENT"

    def test_internal_trigger_occurred_event(self, writer):
        behavior = _make_behavior()
        event = behavior.createBswInternalTriggerOccurredEvent("ito")
        event.setEventSourceRef(_ref("/src", "BSW-INTERNAL-TRIGGERING-POINT"))
        parent = _parent()
        writer.writeBswInternalTriggerOccurredEvent(parent, event)
        assert parent[0].tag == "BSW-INTERNAL-TRIGGER-OCCURRED-EVENT"
        assert parent[0].find("EVENT-SOURCE-REF") is not None

    def test_external_trigger_occurred_event(self, writer):
        behavior = _make_behavior()
        event = behavior.createBswExternalTriggerOccurredEvent("eto")
        event.setTriggerRef(_ref("/t", "TRIGGER"))
        parent = _parent()
        writer.writeBswExternalTriggerOccurredEvent(parent, event)
        assert parent[0].tag == "BSW-EXTERNAL-TRIGGER-OCCURRED-EVENT"
        assert parent[0].find("TRIGGER-REF") is not None

    def test_data_received_event(self, writer):
        behavior = _make_behavior()
        event = behavior.createBswDataReceivedEvent("dre")
        event.setDataRef(_ref("/d", "VARIABLE-DATA-PROTOTYPE"))
        parent = _parent()
        writer.writeBswDataReceivedEvent(parent, event)
        assert parent[0].tag == "BSW-DATA-RECEIVED-EVENT"
        assert parent[0].find("DATA-REF") is not None

    def test_operation_invoked_event(self, writer):
        behavior = _make_behavior()
        event = behavior.createBswOperationInvokedEvent("oie")
        event.setEntryRef(_ref("/e", "BSW-MODULE-ENTRY"))
        parent = _parent()
        writer.writeBswOperationInvokedEvent(parent, event)
        assert parent[0].tag == "BSW-OPERATION-INVOKED-EVENT"
        assert parent[0].find("ENTRY-REF") is not None

    def test_mode_switch_event(self, writer):
        behavior = _make_behavior()
        event = behavior.createBswModeSwitchEvent("mse")
        activation = ARLiteral()
        activation.setValue("ON-TRANSITION")
        event.setActivation(activation)
        parent = _parent()
        writer.writeBswModeSwitchEvent(parent, event)
        assert parent[0].tag == "BSW-MODE-SWITCH-EVENT"
        assert parent[0].find("ACTIVATION").text == "ON-TRANSITION"

    def test_mode_manager_error_event(self, writer):
        behavior = _make_behavior()
        event = behavior.createBswModeManagerErrorEvent("mmee")
        event.setModeGroupRef(_ref("/mg", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        parent = _parent()
        writer.writeBswModeManagerErrorEvent(parent, event)
        assert parent[0].tag == "BSW-MODE-MANAGER-ERROR-EVENT"
        assert parent[0].find("MODE-GROUP-REF") is not None

    def test_mode_switched_ack_event(self, writer):
        behavior = _make_behavior()
        event = behavior.createBswModeSwitchedAckEvent("msae")
        event.setModeGroupRef(_ref("/mg", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        parent = _parent()
        writer.writeBswModeSwitchedAckEvent(parent, event)
        assert parent[0].tag == "BSW-MODE-SWITCHED-ACK-EVENT"
        assert parent[0].find("MODE-GROUP-REF") is not None

    def test_asynchronous_server_call_returns_event(self, writer):
        behavior = _make_behavior()
        event = behavior.createBswAsynchronousServerCallReturnsEvent("ascr")
        event.setEventSourceRef(_ref("/cp", "BSW-ASYNCHRONOUS-SERVER-CALL-RESULT-POINT"))
        parent = _parent()
        writer.writeBswAsynchronousServerCallReturnsEvent(parent, event)
        assert parent[0].tag == "BSW-ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT"
        assert parent[0].find("EVENT-SOURCE-REF") is not None

    def test_dispatches_all_event_types(self, writer):
        behavior = _make_behavior()
        behavior.createBswTimingEvent("te").setPeriod(_time(0.1))
        behavior.createBswBackgroundEvent("be")
        behavior.createBswInternalTriggerOccurredEvent("ito")
        behavior.createBswExternalTriggerOccurredEvent("eto")
        behavior.createBswDataReceivedEvent("dre")
        behavior.createBswOperationInvokedEvent("oie")
        behavior.createBswModeSwitchEvent("mse")
        behavior.createBswModeManagerErrorEvent("mmee")
        behavior.createBswModeSwitchedAckEvent("msae")
        behavior.createBswAsynchronousServerCallReturnsEvent("ascr")
        parent = _parent()
        writer.writeBswInternalBehaviorEvents(parent, behavior)
        assert parent[0].tag == "EVENTS"
        tags = {c.tag for c in parent[0]}
        assert "BSW-TIMING-EVENT" in tags
        assert "BSW-BACKGROUND-EVENT" in tags
        assert "BSW-INTERNAL-TRIGGER-OCCURRED-EVENT" in tags
        assert "BSW-EXTERNAL-TRIGGER-OCCURRED-EVENT" in tags
        assert "BSW-DATA-RECEIVED-EVENT" in tags
        assert "BSW-OPERATION-INVOKED-EVENT" in tags
        assert "BSW-MODE-SWITCH-EVENT" in tags
        assert "BSW-MODE-MANAGER-ERROR-EVENT" in tags
        assert "BSW-MODE-SWITCHED-ACK-EVENT" in tags
        assert "BSW-ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT" in tags

    def test_events_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorEvents(parent, behavior)
        assert len(parent) == 0


class TestWriterBswModeSenderPolicy:
    def test_set_bsw_mode_sender_policy(self, writer):
        policy = BswModeSenderPolicy()
        policy.setProvidedModeGroupRef(_ref("/mg", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        policy.setQueueLength(_posint(5))
        policy.setEnhancedModeApi(_bool(True))
        ack = BswModeSwitchAckRequest()
        ack.setTimeout(_time(5.0))
        policy.setAckRequest(ack)
        parent = _parent()
        writer.writeBswModeSenderPolicy(parent, policy)
        assert parent[0].tag == "BSW-MODE-SENDER-POLICY"
        assert parent[0].find("PROVIDED-MODE-GROUP-REF") is not None
        assert parent[0].find("QUEUE-LENGTH") is not None
        assert parent[0].find("ENHANCED-MODE-API") is not None
        assert parent[0].find("ACK-REQUEST") is not None

    def test_behavior_mode_sender_policy(self, writer):
        behavior = _make_behavior()
        policy = BswModeSenderPolicy()
        policy.setProvidedModeGroupRef(_ref("/mg", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        behavior.addModeSenderPolicy(policy)
        parent = _parent()
        writer.writeBswInternalBehaviorModeSenderPolicy(parent, behavior)
        assert parent[0].tag == "MODE-SENDER-POLICYS"
        assert parent[0].find("BSW-MODE-SENDER-POLICY") is not None

    def test_behavior_mode_sender_policy_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorModeSenderPolicy(parent, behavior)
        assert len(parent) == 0

    def test_included_mode_declaration_group_sets(self, writer):
        behavior = _make_behavior()
        group_set = IncludedModeDeclarationGroupSet()
        group_set.addModeDeclarationGroupRef(_ref("/g", "MODE-DECLARATION-GROUP"))
        group_set.setPrefix(_literal("px"))
        behavior.addIncludedModeDeclarationGroupSet(group_set)
        parent = _parent()
        writer.writeBswInternalBehaviorIncludedModeDeclarationGroupSets(parent, behavior)
        assert parent[0].tag == "INCLUDED-MODE-DECLARATION-GROUP-SETS"
        gs = parent[0].find("INCLUDED-MODE-DECLARATION-GROUP-SET")
        assert gs is not None
        assert gs.find("PREFIX").text == "px"

    def test_included_mode_declaration_group_sets_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorIncludedModeDeclarationGroupSets(parent, behavior)
        assert len(parent) == 0

    def test_set_bsw_mode_switch_ack_request_timeout_value(self, writer):
        ack = BswModeSwitchAckRequest()
        ack.setTimeout(_time(5.0))
        parent = _parent()
        writer.writeBswModeSwitchAckRequest(parent, ack)
        assert parent[0].tag == "ACK-REQUEST"
        timeout_el = parent[0].find("TIMEOUT")
        assert timeout_el is not None
        assert timeout_el.text == "5.0"

    def test_set_bsw_mode_switch_ack_request_none_emits_nothing(self, writer):
        parent = _parent()
        writer.writeBswModeSwitchAckRequest(parent, None)
        assert len(parent) == 0


class TestWriterBswModeSwitchAckRequestRoundTrip:
    def test_round_trip_mode_switch_ack_request(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        policy = BswModeSenderPolicy()
        policy.setEnhancedModeApi(_bool(True))
        policy.setQueueLength(_posint(3))
        ack = BswModeSwitchAckRequest()
        ack.setTimeout(_time(5.0))
        policy.setAckRequest(ack)
        behavior.addModeSenderPolicy(policy)

        out_file = tmp_path / "ack_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policy_2 = behavior_2.getModeSenderPolicies()[0]
        ack_2 = policy_2.getAckRequest()
        assert isinstance(ack_2, BswModeSwitchAckRequest)
        assert isinstance(ack_2.getTimeout(), TimeValue)
        assert ack_2.getTimeout().getValue() == 5.0
        assert policy_2.getEnhancedModeApi().value is True
        assert policy_2.getQueueLength().getValue() == 3

    def test_round_trip_mode_switch_ack_request_empty(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.addModeSenderPolicy(BswModeSenderPolicy())

        out_file = tmp_path / "ack_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        raw = out_file.read_text()
        assert "ACK-REQUEST" not in raw

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policy_2 = behavior_2.getModeSenderPolicies()[0]
        assert policy_2.getAckRequest() is None


class TestWriterBswApiOptions:
    def test_write_bsw_api_options_serializes_value(self, writer):
        policy = BswQueuedDataReceptionPolicy()
        policy.setEnableTakeAddress(_bool(True))
        parent = _parent()
        writer.writeBswDataReceptionPolicy(parent, policy)
        element = parent.find("ENABLE-TAKE-ADDRESS")
        assert element is not None
        assert element.text == "true"

    def test_write_bsw_api_options_unset_omits_element(self, writer):
        policy = BswQueuedDataReceptionPolicy()
        parent = _parent()
        writer.writeBswDataReceptionPolicy(parent, policy)
        assert parent.find("ENABLE-TAKE-ADDRESS") is None

    def test_bsw_api_options_round_trip(self, writer):
        policy = BswQueuedDataReceptionPolicy()
        policy.setEnableTakeAddress(_bool(True))
        parent = _parent()
        writer.writeBswDataReceptionPolicy(parent, policy)
        xml_text = "".join(ET.tostring(child, encoding="unicode") for child in parent)
        reloaded = ET.fromstring("<ROOT xmlns='http://autosar.org/schema/r4.0'>%s</ROOT>" % xml_text)
        parsed = BswQueuedDataReceptionPolicy()
        ARXMLParser().readBswApiOptions(reloaded, parsed)
        assert parsed.getEnableTakeAddress() is not None
        assert parsed.getEnableTakeAddress().getValue() is True

    def test_bsw_api_options_round_trip_unset(self, writer):
        policy = BswQueuedDataReceptionPolicy()
        parent = _parent()
        writer.writeBswDataReceptionPolicy(parent, policy)
        xml_text = "".join(ET.tostring(child, encoding="unicode") for child in parent)
        reloaded = ET.fromstring("<ROOT xmlns='http://autosar.org/schema/r4.0'>%s</ROOT>" % xml_text)
        parsed = BswQueuedDataReceptionPolicy()
        ARXMLParser().readBswApiOptions(reloaded, parsed)
        assert parsed.getEnableTakeAddress() is None


class TestWriterBswReceptionPolicies:
    def test_queued_data_reception_policy(self, writer):
        policy = BswQueuedDataReceptionPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setReceivedDataRef(_ref("/d", "VARIABLE-DATA-PROTOTYPE"))
        policy.setQueueLength(_posint(3))
        parent = _parent()
        writer.writeBswQueuedDataReceptionPolicy(parent, policy)
        assert parent[0].tag == "BSW-QUEUED-DATA-RECEPTION-POLICY"
        assert parent[0].find("ENABLE-TAKE-ADDRESS") is not None
        assert parent[0].find("ENABLE-TAKE-ADDRESS").text == "true"
        received_ref = parent[0].find("RECEIVED-DATA-REF")
        assert received_ref is not None
        assert received_ref.text == "/d"
        assert received_ref.attrib["DEST"] == "VARIABLE-DATA-PROTOTYPE"
        assert parent[0].find("QUEUE-LENGTH") is not None
        assert parent[0].find("QUEUE-LENGTH").text == "3"

    def test_queued_data_reception_policy_unset_omits_elements(self, writer):
        policy = BswQueuedDataReceptionPolicy()
        parent = _parent()
        writer.writeBswQueuedDataReceptionPolicy(parent, policy)
        assert parent[0].tag == "BSW-QUEUED-DATA-RECEPTION-POLICY"
        assert parent[0].find("ENABLE-TAKE-ADDRESS") is None
        assert parent[0].find("RECEIVED-DATA-REF") is None
        assert parent[0].find("QUEUE-LENGTH") is None
        assert parent[0].find("VARIATION-POINT") is None

    def test_queued_data_reception_policy_variation_point_round_trip(self, writer):
        policy = BswQueuedDataReceptionPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setReceivedDataRef(_ref("/d", "VARIABLE-DATA-PROTOTYPE"))
        policy.setQueueLength(_posint(3))
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        policy.setVariationPoint(variation_point)
        parent = _parent()
        writer.writeBswQueuedDataReceptionPolicy(parent, policy)
        xml_text = "".join(ET.tostring(child, encoding="unicode") for child in parent)
        reloaded = ET.fromstring("<ROOT xmlns='http://autosar.org/schema/r4.0'>%s</ROOT>" % xml_text)
        parsed = BswQueuedDataReceptionPolicy()
        ARXMLParser().readBswQueuedDataReceptionPolicy(reloaded[0], parsed)
        assert parsed.getEnableTakeAddress().getValue() is True
        assert parsed.getReceivedDataRef().getValue() == "/d"
        assert parsed.getQueueLength().getValue() == 3
        assert parsed.getVariationPoint() is not None
        assert parsed.getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_behavior_reception_policies(self, writer):
        behavior = _make_behavior()
        policy = BswQueuedDataReceptionPolicy()
        policy.setReceivedDataRef(_ref("/d", "VARIABLE-DATA-PROTOTYPE"))
        behavior.addReceptionPolicy(policy)
        parent = _parent()
        writer.writeBswInternalBehaviorReceptionPolicies(parent, behavior)
        assert parent[0].tag == "RECEPTION-POLICYS"
        assert parent[0].find("BSW-QUEUED-DATA-RECEPTION-POLICY") is not None

    def test_behavior_reception_policies_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorReceptionPolicies(parent, behavior)
        assert len(parent) == 0


class TestWriterBswQueuedDataReceptionPolicyRoundTrip:
    def test_round_trip_queued_data_reception_policy(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        policy = BswQueuedDataReceptionPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setReceivedDataRef(_ref("/d", "VARIABLE-DATA-PROTOTYPE"))
        policy.setQueueLength(_posint(3))
        behavior.addReceptionPolicy(policy)

        out_file = tmp_path / "reception_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policy_2 = behavior_2.getReceptionPolicies()[0]
        assert isinstance(policy_2, BswQueuedDataReceptionPolicy)
        assert policy_2.getEnableTakeAddress().value is True
        assert policy_2.getReceivedDataRef().getValue() == "/d"
        assert policy_2.getReceivedDataRef().getDest() == "VARIABLE-DATA-PROTOTYPE"
        assert policy_2.getQueueLength().getValue() == 3

    def test_round_trip_queued_data_reception_policy_unset(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.addReceptionPolicy(BswQueuedDataReceptionPolicy())

        out_file = tmp_path / "reception_unset_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        raw = out_file.read_text()
        assert "ENABLE-TAKE-ADDRESS" not in raw
        assert "RECEIVED-DATA-REF" not in raw
        assert "QUEUE-LENGTH" not in raw

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policy_2 = behavior_2.getReceptionPolicies()[0]
        assert isinstance(policy_2, BswQueuedDataReceptionPolicy)
        assert policy_2.getEnableTakeAddress() is None
        assert policy_2.getReceivedDataRef() is None
        assert policy_2.getQueueLength() is None

    def test_writeBswDataReceptionPolicy_direct(self, writer):
        policy = BswQueuedDataReceptionPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setReceivedDataRef(_ref("/d", "VARIABLE-DATA-PROTOTYPE"))
        parent = _parent()
        writer.writeBswDataReceptionPolicy(parent, policy)
        assert parent.find("ENABLE-TAKE-ADDRESS") is not None
        assert parent.find("RECEIVED-DATA-REF") is not None


class TestWriterBswPerInstanceMemoryPolicies:
    def test_per_instance_memory_policy(self, writer):
        policy = BswPerInstanceMemoryPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setArTypedPerInstanceMemoryRef(_ref("/d", "VARIABLE-DATA-PROTOTYPE"))
        parent = _parent()
        writer.writeBswPerInstanceMemoryPolicy(parent, policy)
        assert parent[0].tag == "BSW-PER-INSTANCE-MEMORY-POLICY"
        assert parent[0].find("ENABLE-TAKE-ADDRESS") is not None
        ref_element = parent[0].find("AR-TYPED-PER-INSTANCE-MEMORY-REF")
        assert ref_element is not None
        assert ref_element.text == "/d"
        assert ref_element.attrib["DEST"] == "VARIABLE-DATA-PROTOTYPE"

    def test_per_instance_memory_policy_variation_point(self, writer):
        policy = BswPerInstanceMemoryPolicy()
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        policy.setVariationPoint(variation_point)
        parent = _parent()
        writer.writeBswPerInstanceMemoryPolicy(parent, policy)
        assert parent[0].find("VARIATION-POINT") is not None

    def test_behavior_bsw_per_instance_memory_policies(self, writer):
        behavior = _make_behavior()
        policy = BswPerInstanceMemoryPolicy()
        policy.setArTypedPerInstanceMemoryRef(_ref("/d", "VARIABLE-DATA-PROTOTYPE"))
        behavior.addBswPerInstanceMemoryPolicy(policy)
        parent = _parent()
        writer.writeBswInternalBehaviorBswPerInstanceMemoryPolicies(parent, behavior)
        assert parent[0].tag == "BSW-PER-INSTANCE-MEMORY-POLICYS"
        assert parent[0].find("BSW-PER-INSTANCE-MEMORY-POLICY") is not None

    def test_behavior_bsw_per_instance_memory_policies_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorBswPerInstanceMemoryPolicies(parent, behavior)
        assert len(parent) == 0

    def test_writeBswInternalBehavior_emits_policies(self, writer):
        behavior = _make_behavior()
        behavior.addBswPerInstanceMemoryPolicy(BswPerInstanceMemoryPolicy())
        parent = _parent()
        writer.writeBswInternalBehavior(parent, behavior)
        assert parent[0].find("BSW-PER-INSTANCE-MEMORY-POLICYS") is not None


class TestWriterBswPerInstanceMemoryPolicyRoundTrip:
    def test_round_trip_per_instance_memory_policies(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        policy = BswPerInstanceMemoryPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setArTypedPerInstanceMemoryRef(_ref("/mod/Mem", "VARIABLE-DATA-PROTOTYPE"))
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        policy.setVariationPoint(variation_point)
        behavior.addBswPerInstanceMemoryPolicy(policy)

        out_file = tmp_path / "pimp_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policies = behavior_2.getBswPerInstanceMemoryPolicies()
        assert len(policies) == 1
        assert policies[0].getEnableTakeAddress().value is True
        assert policies[0].getArTypedPerInstanceMemoryRef().getValue() == "/mod/Mem"
        assert policies[0].getArTypedPerInstanceMemoryRef().getDest() == "VARIABLE-DATA-PROTOTYPE"
        assert policies[0].getVariationPoint() is not None
        assert policies[0].getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_round_trip_empty_per_instance_memory_policies(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.addBswPerInstanceMemoryPolicy(BswPerInstanceMemoryPolicy())

        out_file = tmp_path / "pimp_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policies = behavior_2.getBswPerInstanceMemoryPolicies()
        assert len(policies) == 1
        assert policies[0].getArTypedPerInstanceMemoryRef() is None
        assert policies[0].getEnableTakeAddress() is None


class TestWriterBswClientPolicies:
    def test_client_policy(self, writer):
        policy = BswClientPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setRequiredClientServerEntryRef(_ref("/d", "BSW-MODULE-CLIENT-SERVER-ENTRY"))
        parent = _parent()
        writer.writeBswClientPolicy(parent, policy)
        assert parent[0].tag == "BSW-CLIENT-POLICY"
        assert parent[0].find("ENABLE-TAKE-ADDRESS") is not None
        ref_element = parent[0].find("REQUIRED-CLIENT-SERVER-ENTRY-REF")
        assert ref_element is not None
        assert ref_element.text == "/d"
        assert ref_element.attrib["DEST"] == "BSW-MODULE-CLIENT-SERVER-ENTRY"

    def test_client_policy_variation_point(self, writer):
        policy = BswClientPolicy()
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        policy.setVariationPoint(variation_point)
        parent = _parent()
        writer.writeBswClientPolicy(parent, policy)
        assert parent[0].find("VARIATION-POINT") is not None

    def test_behavior_client_policies(self, writer):
        behavior = _make_behavior()
        policy = BswClientPolicy()
        policy.setRequiredClientServerEntryRef(_ref("/d", "BSW-MODULE-CLIENT-SERVER-ENTRY"))
        behavior.addClientPolicy(policy)
        parent = _parent()
        writer.writeBswInternalBehaviorClientPolicies(parent, behavior)
        assert parent[0].tag == "CLIENT-POLICYS"
        assert parent[0].find("BSW-CLIENT-POLICY") is not None

    def test_behavior_client_policies_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorClientPolicies(parent, behavior)
        assert len(parent) == 0

    def test_writeBswInternalBehavior_emits_client_policies(self, writer):
        behavior = _make_behavior()
        behavior.addClientPolicy(BswClientPolicy())
        parent = _parent()
        writer.writeBswInternalBehavior(parent, behavior)
        assert parent[0].find("CLIENT-POLICYS") is not None


class TestWriterBswClientPolicyRoundTrip:
    def test_round_trip_client_policies(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        policy = BswClientPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setRequiredClientServerEntryRef(_ref("/mod/Entry", "BSW-MODULE-CLIENT-SERVER-ENTRY"))
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        policy.setVariationPoint(variation_point)
        behavior.addClientPolicy(policy)

        out_file = tmp_path / "cp_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policies = behavior_2.getClientPolicies()
        assert len(policies) == 1
        assert policies[0].getEnableTakeAddress().value is True
        assert policies[0].getRequiredClientServerEntryRef().getValue() == "/mod/Entry"
        assert policies[0].getRequiredClientServerEntryRef().getDest() == "BSW-MODULE-CLIENT-SERVER-ENTRY"
        assert policies[0].getVariationPoint() is not None
        assert policies[0].getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_round_trip_empty_client_policies(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.addClientPolicy(BswClientPolicy())

        out_file = tmp_path / "cp_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policies = behavior_2.getClientPolicies()
        assert len(policies) == 1
        assert policies[0].getRequiredClientServerEntryRef() is None
        assert policies[0].getEnableTakeAddress() is None


class TestWriterBswInternalTriggeringPointPolicies:
    def test_internal_triggering_point_policy(self, writer):
        policy = BswInternalTriggeringPointPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setBswInternalTriggeringPointRef(_ref("/d", "BSW-INTERNAL-TRIGGERING-POINT"))
        parent = _parent()
        writer.writeBswInternalTriggeringPointPolicy(parent, policy)
        assert parent[0].tag == "BSW-INTERNAL-TRIGGERING-POINT-POLICY"
        assert parent[0].find("ENABLE-TAKE-ADDRESS") is not None
        ref_element = parent[0].find("BSW-INTERNAL-TRIGGERING-POINT-REF")
        assert ref_element is not None
        assert ref_element.text == "/d"
        assert ref_element.attrib["DEST"] == "BSW-INTERNAL-TRIGGERING-POINT"

    def test_internal_triggering_point_policy_variation_point(self, writer):
        policy = BswInternalTriggeringPointPolicy()
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        policy.setVariationPoint(variation_point)
        parent = _parent()
        writer.writeBswInternalTriggeringPointPolicy(parent, policy)
        assert parent[0].find("VARIATION-POINT") is not None

    def test_behavior_internal_triggering_point_policies(self, writer):
        behavior = _make_behavior()
        policy = BswInternalTriggeringPointPolicy()
        policy.setBswInternalTriggeringPointRef(_ref("/d", "BSW-INTERNAL-TRIGGERING-POINT"))
        behavior.addInternalTriggeringPointPolicy(policy)
        parent = _parent()
        writer.writeBswInternalBehaviorInternalTriggeringPointPolicies(parent, behavior)
        assert parent[0].tag == "INTERNAL-TRIGGERING-POINT-POLICYS"
        assert parent[0].find("BSW-INTERNAL-TRIGGERING-POINT-POLICY") is not None

    def test_behavior_internal_triggering_point_policies_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorInternalTriggeringPointPolicies(parent, behavior)
        assert len(parent) == 0

    def test_writeBswInternalBehavior_emits_internal_triggering_point_policies(self, writer):
        behavior = _make_behavior()
        behavior.addInternalTriggeringPointPolicy(BswInternalTriggeringPointPolicy())
        parent = _parent()
        writer.writeBswInternalBehavior(parent, behavior)
        assert parent[0].find("INTERNAL-TRIGGERING-POINT-POLICYS") is not None


class TestWriterBswInternalTriggeringPointPolicyRoundTrip:
    def test_round_trip_internal_triggering_point_policies(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        policy = BswInternalTriggeringPointPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setBswInternalTriggeringPointRef(_ref("/mod/Itp", "BSW-INTERNAL-TRIGGERING-POINT"))
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        policy.setVariationPoint(variation_point)
        behavior.addInternalTriggeringPointPolicy(policy)

        out_file = tmp_path / "itpp_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policies = behavior_2.getInternalTriggeringPointPolicies()
        assert len(policies) == 1
        assert policies[0].getEnableTakeAddress().value is True
        assert policies[0].getBswInternalTriggeringPointRef().getValue() == "/mod/Itp"
        assert policies[0].getBswInternalTriggeringPointRef().getDest() == "BSW-INTERNAL-TRIGGERING-POINT"
        assert policies[0].getVariationPoint() is not None
        assert policies[0].getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_round_trip_empty_internal_triggering_point_policies(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.addInternalTriggeringPointPolicy(BswInternalTriggeringPointPolicy())

        out_file = tmp_path / "itpp_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policies = behavior_2.getInternalTriggeringPointPolicies()
        assert len(policies) == 1
        assert policies[0].getBswInternalTriggeringPointRef() is None
        assert policies[0].getEnableTakeAddress() is None


class TestWriterBswInternalTriggeringPointRoundTrip:
    def test_round_trip_internal_triggering_point(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        point = behavior.createBswInternalTriggeringPoint("tp")
        point.setSwImplPolicy(SwImplPolicyEnum().setValue(SwImplPolicyEnum.QUEUED))
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        point.setVariationPoint(variation_point)

        out_file = tmp_path / "itp_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        points = behavior_2.getInternalTriggeringPoints()
        assert len(points) == 1
        point_2 = points[0]
        assert point_2.getShortName() == "tp"
        assert point_2.getSwImplPolicy() is not None
        assert point_2.getSwImplPolicy().getValue() == "QUEUED"
        assert point_2.getVariationPoint() is not None
        assert point_2.getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_round_trip_internal_triggering_point_empty(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.createBswInternalTriggeringPoint("tp")

        out_file = tmp_path / "itp_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        points = behavior_2.getInternalTriggeringPoints()
        assert len(points) == 1
        point_2 = points[0]
        assert point_2.getSwImplPolicy() is None
        assert point_2.getVariationPoint() is None


class TestWriterBswParameterPolicies:
    def test_parameter_policy(self, writer):
        policy = BswParameterPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setPerInstanceParameterRef(_ref("/d", "PARAMETER-DATA-PROTOTYPE"))
        parent = _parent()
        writer.writeBswParameterPolicy(parent, policy)
        assert parent[0].tag == "BSW-PARAMETER-POLICY"
        assert parent[0].find("ENABLE-TAKE-ADDRESS") is not None
        ref_element = parent[0].find("PER-INSTANCE-PARAMETER-REF")
        assert ref_element is not None
        assert ref_element.text == "/d"
        assert ref_element.attrib["DEST"] == "PARAMETER-DATA-PROTOTYPE"

    def test_parameter_policy_variation_point(self, writer):
        policy = BswParameterPolicy()
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        policy.setVariationPoint(variation_point)
        parent = _parent()
        writer.writeBswParameterPolicy(parent, policy)
        assert parent[0].find("VARIATION-POINT") is not None

    def test_behavior_parameter_policies(self, writer):
        behavior = _make_behavior()
        policy = BswParameterPolicy()
        policy.setPerInstanceParameterRef(_ref("/d", "PARAMETER-DATA-PROTOTYPE"))
        behavior.addParameterPolicy(policy)
        parent = _parent()
        writer.writeBswInternalBehaviorParameterPolicies(parent, behavior)
        assert parent[0].tag == "PARAMETER-POLICYS"
        assert parent[0].find("BSW-PARAMETER-POLICY") is not None

    def test_behavior_parameter_policies_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorParameterPolicies(parent, behavior)
        assert len(parent) == 0

    def test_writeBswInternalBehavior_emits_parameter_policies(self, writer):
        behavior = _make_behavior()
        behavior.addParameterPolicy(BswParameterPolicy())
        parent = _parent()
        writer.writeBswInternalBehavior(parent, behavior)
        assert parent[0].find("PARAMETER-POLICYS") is not None


class TestWriterBswParameterPolicyRoundTrip:
    def test_round_trip_parameter_policies(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        policy = BswParameterPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setPerInstanceParameterRef(_ref("/mod/Pip", "PARAMETER-DATA-PROTOTYPE"))
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        policy.setVariationPoint(variation_point)
        behavior.addParameterPolicy(policy)

        out_file = tmp_path / "pp_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policies = behavior_2.getParameterPolicies()
        assert len(policies) == 1
        assert policies[0].getEnableTakeAddress().value is True
        assert policies[0].getPerInstanceParameterRef().getValue() == "/mod/Pip"
        assert policies[0].getPerInstanceParameterRef().getDest() == "PARAMETER-DATA-PROTOTYPE"
        assert policies[0].getVariationPoint() is not None
        assert policies[0].getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_round_trip_empty_parameter_policies(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.addParameterPolicy(BswParameterPolicy())

        out_file = tmp_path / "pp_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policies = behavior_2.getParameterPolicies()
        assert len(policies) == 1
        assert policies[0].getPerInstanceParameterRef() is None
        assert policies[0].getEnableTakeAddress() is None


class TestWriterBswReleasedTriggerPolicies:
    def test_released_trigger_policy(self, writer):
        policy = BswReleasedTriggerPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setReleasedTriggerRef(_ref("/d", "TRIGGER"))
        parent = _parent()
        writer.writeBswReleasedTriggerPolicy(parent, policy)
        assert parent[0].tag == "BSW-RELEASED-TRIGGER-POLICY"
        assert parent[0].find("ENABLE-TAKE-ADDRESS") is not None
        ref_element = parent[0].find("RELEASED-TRIGGER-REF")
        assert ref_element is not None
        assert ref_element.text == "/d"
        assert ref_element.attrib["DEST"] == "TRIGGER"

    def test_released_trigger_policy_variation_point(self, writer):
        policy = BswReleasedTriggerPolicy()
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        policy.setVariationPoint(variation_point)
        parent = _parent()
        writer.writeBswReleasedTriggerPolicy(parent, policy)
        assert parent[0].find("VARIATION-POINT") is not None

    def test_behavior_released_trigger_policies(self, writer):
        behavior = _make_behavior()
        policy = BswReleasedTriggerPolicy()
        policy.setReleasedTriggerRef(_ref("/d", "TRIGGER"))
        behavior.addReleasedTriggerPolicy(policy)
        parent = _parent()
        writer.writeBswInternalBehaviorReleasedTriggerPolicies(parent, behavior)
        assert parent[0].tag == "RELEASED-TRIGGER-POLICYS"
        assert parent[0].find("BSW-RELEASED-TRIGGER-POLICY") is not None

    def test_behavior_released_trigger_policies_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorReleasedTriggerPolicies(parent, behavior)
        assert len(parent) == 0

    def test_writeBswInternalBehavior_emits_released_trigger_policies(self, writer):
        behavior = _make_behavior()
        behavior.addReleasedTriggerPolicy(BswReleasedTriggerPolicy())
        parent = _parent()
        writer.writeBswInternalBehavior(parent, behavior)
        assert parent[0].find("RELEASED-TRIGGER-POLICYS") is not None


class TestWriterBswReleasedTriggerPolicyRoundTrip:
    def test_round_trip_released_trigger_policies(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        policy = BswReleasedTriggerPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setReleasedTriggerRef(_ref("/mod/Trig", "TRIGGER"))
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        policy.setVariationPoint(variation_point)
        behavior.addReleasedTriggerPolicy(policy)

        out_file = tmp_path / "rtp_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policies = behavior_2.getReleasedTriggerPolicies()
        assert len(policies) == 1
        assert policies[0].getEnableTakeAddress().value is True
        assert policies[0].getReleasedTriggerRef().getValue() == "/mod/Trig"
        assert policies[0].getReleasedTriggerRef().getDest() == "TRIGGER"
        assert policies[0].getVariationPoint() is not None
        assert policies[0].getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_round_trip_empty_released_trigger_policies(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.addReleasedTriggerPolicy(BswReleasedTriggerPolicy())

        out_file = tmp_path / "rtp_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policies = behavior_2.getReleasedTriggerPolicies()
        assert len(policies) == 1
        assert policies[0].getReleasedTriggerRef() is None
        assert policies[0].getEnableTakeAddress() is None


class TestWriterBswDataSendPolicies:
    def test_data_send_policy(self, writer):
        policy = BswDataSendPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setProvidedDataRef(_ref("/d", "VARIABLE-DATA-PROTOTYPE"))
        policy.setProviedeDataRef(_ref("/old", "VARIABLE-DATA-PROTOTYPE"))
        parent = _parent()
        writer.writeBswDataSendPolicy(parent, policy)
        assert parent[0].tag == "BSW-DATA-SEND-POLICY"
        assert parent[0].find("ENABLE-TAKE-ADDRESS") is not None
        ref_element = parent[0].find("PROVIDED-DATA-REF")
        assert ref_element is not None
        assert ref_element.text == "/d"
        assert ref_element.attrib["DEST"] == "VARIABLE-DATA-PROTOTYPE"
        obsolete_element = parent[0].find("PROVIEDE-DATA-REF")
        assert obsolete_element is not None
        assert obsolete_element.text == "/old"

    def test_data_send_policy_variation_point(self, writer):
        policy = BswDataSendPolicy()
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        policy.setVariationPoint(variation_point)
        parent = _parent()
        writer.writeBswDataSendPolicy(parent, policy)
        assert parent[0].find("VARIATION-POINT") is not None

    def test_behavior_data_send_policies(self, writer):
        behavior = _make_behavior()
        policy = BswDataSendPolicy()
        policy.setProvidedDataRef(_ref("/d", "VARIABLE-DATA-PROTOTYPE"))
        behavior.addSendPolicy(policy)
        parent = _parent()
        writer.writeBswInternalBehaviorDataSendPolicies(parent, behavior)
        assert parent[0].tag == "SEND-POLICYS"
        assert parent[0].find("BSW-DATA-SEND-POLICY") is not None

    def test_behavior_data_send_policies_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorDataSendPolicies(parent, behavior)
        assert len(parent) == 0

    def test_writeBswInternalBehavior_emits_data_send_policies(self, writer):
        behavior = _make_behavior()
        behavior.addSendPolicy(BswDataSendPolicy())
        parent = _parent()
        writer.writeBswInternalBehavior(parent, behavior)
        assert parent[0].find("SEND-POLICYS") is not None


class TestWriterBswDataSendPolicyRoundTrip:
    def test_round_trip_data_send_policies(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        policy = BswDataSendPolicy()
        policy.setEnableTakeAddress(_bool(True))
        policy.setProvidedDataRef(_ref("/mod/Data", "VARIABLE-DATA-PROTOTYPE"))
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        policy.setVariationPoint(variation_point)
        behavior.addSendPolicy(policy)

        out_file = tmp_path / "dsp_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policies = behavior_2.getSendPolicies()
        assert len(policies) == 1
        assert policies[0].getEnableTakeAddress().value is True
        assert policies[0].getProvidedDataRef().getValue() == "/mod/Data"
        assert policies[0].getProvidedDataRef().getDest() == "VARIABLE-DATA-PROTOTYPE"
        assert policies[0].getVariationPoint() is not None
        assert policies[0].getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_round_trip_empty_data_send_policies(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.addSendPolicy(BswDataSendPolicy())

        out_file = tmp_path / "dsp_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]
        policies = behavior_2.getSendPolicies()
        assert len(policies) == 1
        assert policies[0].getProvidedDataRef() is None
        assert policies[0].getProviedeDataRef() is None
        assert policies[0].getEnableTakeAddress() is None


class TestWriterBswInternalBehaviorVariationPoint:
    """VARIATION-POINT on BswSchedulerNamePrefix / BswDistinguishedPartition must survive a round-trip.

    Both classes carry VARIATION-POINT in the XSD (BSW-SCHEDULER-NAME-PREFIX
    group line 12503, BSW-DISTINGUISHED-PARTITION group line 9965) and both are
    aggregated by BswInternalBehavior with the atpVariation stereotype.
    """

    def test_scheduler_name_prefix_variation_point_written(self, writer):
        behavior = _make_behavior()
        prefix = behavior.createSchedulerNamePrefix("pfx1")
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        prefix.setVariationPoint(variation_point)
        parent = _parent()
        writer.writeBswInternalBehaviorSchedulerNamePrefixes(parent, behavior)
        child = parent.find("SCHEDULER-NAME-PREFIXS/BSW-SCHEDULER-NAME-PREFIX")
        assert child is not None
        vp = child.find("VARIATION-POINT")
        assert vp is not None
        assert vp.find("SHORT-LABEL").text == "lbl"

    def test_distinguished_partition_variation_point_written(self, writer):
        behavior = _make_behavior()
        partition = behavior.createDistinguishedPartition("part1")
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        partition.setVariationPoint(variation_point)
        parent = _parent()
        writer.writeBswInternalBehaviorDistinguishedPartitions(parent, behavior)
        child = parent.find("DISTINGUISHED-PARTITIONS/BSW-DISTINGUISHED-PARTITION")
        assert child is not None
        vp = child.find("VARIATION-POINT")
        assert vp is not None
        assert vp.find("SHORT-LABEL").text == "lbl"

    def test_variation_points_round_trip(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        prefix = behavior.createSchedulerNamePrefix("pfx1")
        vp1 = VariationPoint()
        vp1.setShortLabel(_literal("lbl1"))
        prefix.setVariationPoint(vp1)
        partition = behavior.createDistinguishedPartition("part1")
        vp2 = VariationPoint()
        vp2.setShortLabel(_literal("lbl2"))
        partition.setVariationPoint(vp2)

        out_file = tmp_path / "bsw_vp_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)
        document.clear()
        ARXMLParser().load(str(out_file), document)
        behavior_2 = document.getARPackages()[0].getReferrableElements()[0].getInternalBehaviors()[0]
        prefix_2 = behavior_2.getSchedulerNamePrefixes()[0]
        partition_2 = behavior_2.getDistinguishedPartitions()[0]
        assert prefix_2.getVariationPoint() is not None
        assert prefix_2.getVariationPoint().getShortLabel().getValue() == "lbl1"
        assert partition_2.getVariationPoint() is not None
        assert partition_2.getVariationPoint().getShortLabel().getValue() == "lbl2"


class TestWriterBswInternalBehaviorFullSync:
    """Writer + round-trip coverage for the BswInternalBehavior wrappers added in the 2026-09-17 full sync."""

    def test_ar_typed_per_instance_memories(self, writer):
        behavior = _make_behavior()
        behavior.createArTypedPerInstanceMemory("mem")
        parent = _parent()
        writer.writeBswInternalBehaviorArTypedPerInstanceMemories(parent, behavior)
        assert parent[0].tag == "AR-TYPED-PER-INSTANCE-MEMORYS"
        assert parent[0].find("VARIABLE-DATA-PROTOTYPE") is not None

    def test_ar_typed_per_instance_memories_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorArTypedPerInstanceMemories(parent, behavior)
        assert len(parent) == 0

    def test_exclusive_area_policies(self, writer):
        behavior = _make_behavior()
        policy = BswExclusiveAreaPolicy()
        policy.setExclusiveAreaRef(_ref("/ea", "EXCLUSIVE-AREA"))
        behavior.addExclusiveAreaPolicy(policy)
        parent = _parent()
        writer.writeBswInternalBehaviorExclusiveAreaPolicies(parent, behavior)
        assert parent[0].tag == "EXCLUSIVE-AREA-POLICYS"
        child = parent[0].find("BSW-EXCLUSIVE-AREA-POLICY")
        assert child is not None
        assert child.find("EXCLUSIVE-AREA-REF") is not None

    def test_included_data_type_sets(self, writer):
        behavior = _make_behavior()
        type_set = IncludedDataTypeSet()
        behavior.addIncludedDataTypeSet(type_set)
        parent = _parent()
        writer.writeBswInternalBehaviorIncludedDataTypeSets(parent, behavior)
        assert parent[0].tag == "INCLUDED-DATA-TYPE-SETS"
        assert parent[0].find("INCLUDED-DATA-TYPE-SET") is not None

    def test_mode_receiver_policies(self, writer):
        behavior = _make_behavior()
        policy = BswModeReceiverPolicy()
        policy.setEnhancedModeApi(_bool(True))
        policy.setRequiredModeGroupRef(_ref("/mg", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        behavior.addModeReceiverPolicy(policy)
        parent = _parent()
        writer.writeBswInternalBehaviorModeReceiverPolicies(parent, behavior)
        assert parent[0].tag == "MODE-RECEIVER-POLICYS"
        child = parent[0].find("BSW-MODE-RECEIVER-POLICY")
        assert child is not None
        assert child.find("ENHANCED-MODE-API") is not None
        assert child.find("REQUIRED-MODE-GROUP-REF") is not None

    def test_per_instance_parameters(self, writer):
        behavior = _make_behavior()
        behavior.createPerInstanceParameter("pip")
        parent = _parent()
        writer.writeBswInternalBehaviorPerInstanceParameters(parent, behavior)
        assert parent[0].tag == "PER-INSTANCE-PARAMETERS"
        assert parent[0].find("PARAMETER-DATA-PROTOTYPE") is not None

    def test_trigger_direct_implementations(self, writer):
        behavior = _make_behavior()
        implementation = BswTriggerDirectImplementation()
        cat2_isr = Identifier()
        cat2_isr.setValue("isr1")
        implementation.setCat2Isr(cat2_isr)
        implementation.setMasteredTriggerRef(_ref("/trig", "TRIGGER"))
        behavior.addTriggerDirectImplementation(implementation)
        parent = _parent()
        writer.writeBswInternalBehaviorTriggerDirectImplementations(parent, behavior)
        assert parent[0].tag == "TRIGGER-DIRECT-IMPLEMENTATIONS"
        child = parent[0].find("BSW-TRIGGER-DIRECT-IMPLEMENTATION")
        assert child is not None
        assert child.find("CAT-2-ISR") is not None
        assert child.find("MASTERED-TRIGGER-REF") is not None

    def test_variation_point_proxies(self, writer):
        behavior = _make_behavior()
        behavior.createVariationPointProxy("vpx")
        parent = _parent()
        writer.writeBswInternalBehaviorVariationPointProxies(parent, behavior)
        assert parent[0].tag == "VARIATION-POINT-PROXYS"
        assert parent[0].find("VARIATION-POINT-PROXY") is not None

    def test_round_trip_full_sync_wrappers(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")

        behavior.createArTypedPerInstanceMemory("mem")
        exclusive_policy = BswExclusiveAreaPolicy()
        exclusive_policy.setExclusiveAreaRef(_ref("/mod/Ea", "EXCLUSIVE-AREA"))
        behavior.addExclusiveAreaPolicy(exclusive_policy)
        behavior.addIncludedDataTypeSet(IncludedDataTypeSet())
        receiver_policy = BswModeReceiverPolicy()
        receiver_policy.setEnhancedModeApi(_bool(True))
        receiver_policy.setRequiredModeGroupRef(_ref("/mod/Mg", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        behavior.addModeReceiverPolicy(receiver_policy)
        behavior.createPerInstanceParameter("pip")
        implementation = BswTriggerDirectImplementation()
        cat2_isr = Identifier()
        cat2_isr.setValue("isr1")
        implementation.setCat2Isr(cat2_isr)
        implementation.setMasteredTriggerRef(_ref("/mod/Trig", "TRIGGER"))
        behavior.addTriggerDirectImplementation(implementation)
        behavior.createVariationPointProxy("vpx")

        out_file = tmp_path / "bib_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        behavior_2 = desc_2.getInternalBehaviors()[0]

        memories = behavior_2.getArTypedPerInstanceMemories()
        assert len(memories) == 1
        assert memories[0].getShortName() == "mem"

        exclusive_policies = behavior_2.getExclusiveAreaPolicies()
        assert len(exclusive_policies) == 1
        assert exclusive_policies[0].getExclusiveAreaRef().getValue() == "/mod/Ea"
        assert exclusive_policies[0].getExclusiveAreaRef().getDest() == "EXCLUSIVE-AREA"

        assert len(behavior_2.getIncludedDataTypeSets()) == 1

        receiver_policies = behavior_2.getModeReceiverPolicies()
        assert len(receiver_policies) == 1
        assert receiver_policies[0].getEnhancedModeApi().value is True
        assert receiver_policies[0].getRequiredModeGroupRef().getValue() == "/mod/Mg"

        parameters = behavior_2.getPerInstanceParameters()
        assert len(parameters) == 1
        assert parameters[0].getShortName() == "pip"

        implementations = behavior_2.getTriggerDirectImplementations()
        assert len(implementations) == 1
        assert implementations[0].getCat2Isr().getValue() == "isr1"
        assert implementations[0].getMasteredTriggerRef().getValue() == "/mod/Trig"
        assert implementations[0].getTask() is None

        proxies = behavior_2.getVariationPointProxies()
        assert len(proxies) == 1
        assert proxies[0].getShortName() == "vpx"


class TestWriterBswInternalTriggeringPoints:
    def test_internal_triggering_point(self, writer):
        behavior = _make_behavior()
        point = behavior.createBswInternalTriggeringPoint("itp")
        point.setSwImplPolicy(SwImplPolicyEnum().setValue(SwImplPolicyEnum.QUEUED))
        parent = _parent()
        writer.writeBswInternalTriggeringPoint(parent, point)
        assert parent[0].tag == "BSW-INTERNAL-TRIGGERING-POINT"
        policy_element = parent[0].find("SW-IMPL-POLICY")
        assert policy_element is not None
        assert policy_element.text == "QUEUED"
        vp = parent[0].find("VARIATION-POINT")
        assert vp is None

    def test_internal_triggering_point_variation_point(self, writer):
        behavior = _make_behavior()
        point = behavior.createBswInternalTriggeringPoint("itp")
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        point.setVariationPoint(variation_point)
        parent = _parent()
        writer.writeBswInternalTriggeringPoint(parent, point)
        assert parent[0].find("VARIATION-POINT") is not None

    def test_internal_triggering_point_element_order(self, writer):
        behavior = _make_behavior()
        point = behavior.createBswInternalTriggeringPoint("itp")
        point.setSwImplPolicy(SwImplPolicyEnum().setValue(SwImplPolicyEnum.STANDARD))
        variation_point = VariationPoint()
        variation_point.setShortLabel(_literal("lbl"))
        point.setVariationPoint(variation_point)
        parent = _parent()
        writer.writeBswInternalTriggeringPoint(parent, point)
        tags = [c.tag for c in parent[0]]
        assert tags.index("SW-IMPL-POLICY") < tags.index("VARIATION-POINT")

    def test_internal_triggering_point_empty(self, writer):
        behavior = _make_behavior()
        behavior.createBswInternalTriggeringPoint("itp")
        parent = _parent()
        writer.writeBswInternalTriggeringPoint(parent, behavior.getInternalTriggeringPoints()[0])
        assert parent[0].tag == "BSW-INTERNAL-TRIGGERING-POINT"
        assert parent[0].find("SW-IMPL-POLICY") is None
        assert parent[0].find("VARIATION-POINT") is None

    def test_behavior_internal_triggering_points(self, writer):
        behavior = _make_behavior()
        behavior.createBswInternalTriggeringPoint("itp1")
        behavior.createBswInternalTriggeringPoint("itp2")
        parent = _parent()
        writer.writeBswInternalBehaviorInternalTriggeringPoints(parent, behavior)
        assert parent[0].tag == "INTERNAL-TRIGGERING-POINTS"
        points = parent[0].findall("BSW-INTERNAL-TRIGGERING-POINT")
        assert len(points) == 2

    def test_behavior_internal_triggering_points_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorInternalTriggeringPoints(parent, behavior)
        assert len(parent) == 0

    def test_writeBswInternalBehavior(self, writer):
        behavior = _make_behavior()
        behavior.createBswInternalTriggeringPoint("itp")
        behavior.createBswSchedulableEntity("se")
        behavior.createBswTimingEvent("te").setPeriod(_time(0.1))
        parent = _parent()
        writer.writeBswInternalBehavior(parent, behavior)
        assert parent[0].tag == "BSW-INTERNAL-BEHAVIOR"
        bh = parent[0]
        assert bh.find("INTERNAL-TRIGGERING-POINTS") is not None
        assert bh.find("ENTITYS") is not None
        assert bh.find("EVENTS") is not None

    def test_writeBswModuleDescriptionInternalBehaviors(self, writer):
        desc = _make_desc()
        desc.createBswInternalBehavior("beh")
        parent = _parent()
        writer.writeBswModuleDescriptionInternalBehaviors(parent, desc)
        assert parent[0].tag == "INTERNAL-BEHAVIORS"
        assert parent[0].find("BSW-INTERNAL-BEHAVIOR") is not None

    def test_writeBswModuleDescriptionInternalBehaviors_empty(self, writer):
        desc = _make_desc()
        parent = _parent()
        writer.writeBswModuleDescriptionInternalBehaviors(parent, desc)
        assert len(parent) == 0


class TestWriterBswServiceDependency:
    def test_writeBswServiceDependency_full(self, writer):
        dependency = BswServiceDependency()
        dependency.createIdent("ident")
        data = RoleBasedDataAssignment()
        data.setRole(Identifier().setValue("theRole"))
        dependency.addAssignedData(data)
        entry = RoleBasedBswModuleEntryAssignment()
        entry.setRole(ARLiteral().setValue("errorNotification"))
        dependency.addAssignedEntryRole(entry)
        needs = BswMgrNeeds(dependency, "needs")
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        assert dep_element.find("IDENT/SHORT-NAME").text == "ident"
        assert dep_element.find("ASSIGNED-DATAS/ROLE-BASED-DATA-ASSIGNMENT/ROLE").text == "theRole"
        assert dep_element.find("ASSIGNED-ENTRY-ROLES/ROLE-BASED-BSW-MODULE-ENTRY-ASSIGNMENT/ROLE").text == "errorNotification"
        assert dep_element.find("SERVICE-NEEDS/BSW-MGR-NEEDS/SHORT-NAME").text == "needs"

    def test_writeBswServiceDependency_com_mgr_needs(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import ComMgrUserNeeds, MaxCommModeEnum

        dependency = BswServiceDependency()
        needs = ComMgrUserNeeds(dependency, "needs")
        needs.setMaxCommMode(MaxCommModeEnum().setValue(MaxCommModeEnum.SILENT))
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        assert dep_element.find("SERVICE-NEEDS/COM-MGR-USER-NEEDS/SHORT-NAME").text == "needs"
        assert dep_element.find("SERVICE-NEEDS/COM-MGR-USER-NEEDS/MAX-COMM-MODE").text == "SILENT"

    def test_writeBswServiceDependency_io_control_needs(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticIoControlNeeds

        dependency = BswServiceDependency()
        needs = DiagnosticIoControlNeeds(dependency, "needs")
        needs.setFreezeCurrentStateSupported(Boolean().setValue(True))
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        assert dep_element.find("SERVICE-NEEDS/DIAGNOSTIC-IO-CONTROL-NEEDS/SHORT-NAME").text == "needs"
        assert dep_element.find("SERVICE-NEEDS/DIAGNOSTIC-IO-CONTROL-NEEDS/FREEZE-CURRENT-STATE-SUPPORTED").text == "true"

    def test_writeBswServiceDependency_diagnostic_enable_condition_needs(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticEnableConditionNeeds, EventAcceptanceStatusEnum

        dependency = BswServiceDependency()
        needs = DiagnosticEnableConditionNeeds(dependency, "needs")
        needs.setInitialStatus(EventAcceptanceStatusEnum().setValue(EventAcceptanceStatusEnum.EVENT_ACCEPTANCE_DISABLED))
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        assert dep_element.find("SERVICE-NEEDS/DIAGNOSTIC-ENABLE-CONDITION-NEEDS/SHORT-NAME").text == "needs"
        assert dep_element.find("SERVICE-NEEDS/DIAGNOSTIC-ENABLE-CONDITION-NEEDS/INITIAL-STATUS").text == "EVENT-ACCEPTANCE-DISABLED"

    def test_writeBswServiceDependency_diagnostic_operation_cycle_needs(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticOperationCycleNeeds, OperationCycleTypeEnum

        dependency = BswServiceDependency()
        needs = DiagnosticOperationCycleNeeds(dependency, "needs")
        needs.setOperationCycle(OperationCycleTypeEnum().setValue(OperationCycleTypeEnum.WARMUP))
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        assert dep_element.find("SERVICE-NEEDS/DIAGNOSTIC-OPERATION-CYCLE-NEEDS/SHORT-NAME").text == "needs"
        assert dep_element.find("SERVICE-NEEDS/DIAGNOSTIC-OPERATION-CYCLE-NEEDS/OPERATION-CYCLE").text == "WARMUP"

    def test_writeBswServiceDependency_diagnostic_storage_condition_needs(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticStorageConditionNeeds, StorageConditionStatusEnum

        dependency = BswServiceDependency()
        needs = DiagnosticStorageConditionNeeds(dependency, "needs")
        needs.setInitialStatus(StorageConditionStatusEnum().setValue(StorageConditionStatusEnum.EVENT_STORAGE_ENABLE))
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        assert dep_element.find("SERVICE-NEEDS/DIAGNOSTIC-STORAGE-CONDITION-NEEDS/SHORT-NAME").text == "needs"
        assert dep_element.find("SERVICE-NEEDS/DIAGNOSTIC-STORAGE-CONDITION-NEEDS/INITIAL-STATUS").text == "EVENT-STORAGE-ENABLED"

    def test_writeBswServiceDependency_indicator_status_needs(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticIndicatorTypeEnum, IndicatorStatusNeeds

        dependency = BswServiceDependency()
        needs = IndicatorStatusNeeds(dependency, "needs")
        needs.setType(DiagnosticIndicatorTypeEnum().setValue(DiagnosticIndicatorTypeEnum.MALFUNCTION))
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        assert dep_element.find("SERVICE-NEEDS/INDICATOR-STATUS-NEEDS/SHORT-NAME").text == "needs"
        assert dep_element.find("SERVICE-NEEDS/INDICATOR-STATUS-NEEDS/TYPE").text == "MALFUNCTION"

    def test_writeBswServiceDependency_function_inhibition_availability_needs(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import FunctionInhibitionAvailabilityNeeds
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

        dependency = BswServiceDependency()
        needs = FunctionInhibitionAvailabilityNeeds(dependency, "needs")
        ref = RefType()
        ref.setValue("/Fim/Controlled")
        ref.setDest("FUNCTION-INHIBITION-NEEDS")
        needs.setControlledFidRef(ref)
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        assert dep_element.find("SERVICE-NEEDS/FUNCTION-INHIBITION-AVAILABILITY-NEEDS/SHORT-NAME").text == "needs"
        ref_element = dep_element.find("SERVICE-NEEDS/FUNCTION-INHIBITION-AVAILABILITY-NEEDS/CONTROLLED-FID-REF")
        assert ref_element is not None
        assert ref_element.text == "/Fim/Controlled"
        assert ref_element.get("DEST") == "FUNCTION-INHIBITION-NEEDS"

    def test_writeBswServiceDependency_obd_ratio_service_needs(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import ObdRatioConnectionKindEnum, ObdRatioServiceNeeds
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

        dependency = BswServiceDependency()
        needs = ObdRatioServiceNeeds(dependency, "needs")
        needs.setConnectionType(ObdRatioConnectionKindEnum().setValue(ObdRatioConnectionKindEnum.OBSERVER))
        event_ref = RefType()
        event_ref.setValue("/Ratio/MonitoredEvent")
        event_ref.setDest("DIAGNOSTIC-EVENT-NEEDS")
        needs.setRateBasedMonitoredEventRef(event_ref)
        fid_ref = RefType()
        fid_ref.setValue("/Ratio/UsedFid")
        fid_ref.setDest("FUNCTION-INHIBITION-NEEDS")
        needs.setUsedFidRef(fid_ref)
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        ratio_element = dep_element.find("SERVICE-NEEDS/OBD-RATIO-SERVICE-NEEDS")
        assert ratio_element is not None
        assert ratio_element.find("SHORT-NAME").text == "needs"
        assert ratio_element.find("CONNECTION-TYPE").text == "OBSERVER"
        event_ref_element = ratio_element.find("RATE-BASED-MONITORED-EVENT-REF")
        assert event_ref_element is not None
        assert event_ref_element.text == "/Ratio/MonitoredEvent"
        assert event_ref_element.get("DEST") == "DIAGNOSTIC-EVENT-NEEDS"
        fid_ref_element = ratio_element.find("USED-FID-REF")
        assert fid_ref_element is not None
        assert fid_ref_element.text == "/Ratio/UsedFid"
        assert fid_ref_element.get("DEST") == "FUNCTION-INHIBITION-NEEDS"

    def test_writeBswServiceDependency_obd_ratio_denominator_needs(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticDenominatorConditionEnum, ObdRatioDenominatorNeeds
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DiagRequirementIdString, PositiveInteger

        dependency = BswServiceDependency()
        needs = ObdRatioDenominatorNeeds(dependency, "needs")
        needs.setDenominatorCondition(DiagnosticDenominatorConditionEnum().setValue(DiagnosticDenominatorConditionEnum.CSERS))
        needs.setDiagRequirement(DiagRequirementIdString().setValue("REQ-042"))
        needs.setSecurityAccessLevel(PositiveInteger().setValue("3"))
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        denom_element = dep_element.find("SERVICE-NEEDS/OBD-RATIO-DENOMINATOR-NEEDS")
        assert denom_element is not None
        assert denom_element.find("SHORT-NAME").text == "needs"
        assert denom_element.find("DENOMINATOR-CONDITION").text == "CSERS"
        assert denom_element.find("DIAG-REQUIREMENT").text == "REQ-042"
        assert denom_element.find("SECURITY-ACCESS-LEVEL").text == "3"

    def test_writeBswServiceDependency_obd_ratio_denominator_needs_empty_wrapper(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import ObdRatioDenominatorNeeds

        dependency = BswServiceDependency()
        needs = ObdRatioDenominatorNeeds(dependency, "needs")
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        denom_element = dep_element.find("SERVICE-NEEDS/OBD-RATIO-DENOMINATOR-NEEDS")
        assert denom_element is not None
        assert denom_element.find("SHORT-NAME").text == "needs"
        assert denom_element.find("DENOMINATOR-CONDITION") is None
        assert denom_element.find("DIAG-REQUIREMENT") is None
        assert denom_element.find("SECURITY-ACCESS-LEVEL") is None

    def test_writeBswServiceDependency_do_ip_routing_activation_authentication_needs(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DoIpRoutingActivationAuthenticationNeeds
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import NameToken, PositiveInteger

        dependency = BswServiceDependency()
        needs = DoIpRoutingActivationAuthenticationNeeds(dependency, "needs")
        needs.setDataLengthRequest(PositiveInteger().setValue("4"))
        needs.setDataLengthResponse(PositiveInteger().setValue("8"))
        needs.setRoutingActivationType(NameToken().setValue("RA_0xE1"))
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        auth_element = dep_element.find("SERVICE-NEEDS/DO-IP-ROUTING-ACTIVATION-AUTHENTICATION-NEEDS")
        assert auth_element is not None
        assert auth_element.find("SHORT-NAME").text == "needs"
        assert auth_element.find("DATA-LENGTH-REQUEST").text == "4"
        assert auth_element.find("DATA-LENGTH-RESPONSE").text == "8"
        assert auth_element.find("ROUTING-ACTIVATION-TYPE").text == "RA_0xE1"

    def test_writeBswServiceDependency_do_ip_routing_activation_authentication_needs_empty_wrapper(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DoIpRoutingActivationAuthenticationNeeds

        dependency = BswServiceDependency()
        needs = DoIpRoutingActivationAuthenticationNeeds(dependency, "needs")
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        auth_element = dep_element.find("SERVICE-NEEDS/DO-IP-ROUTING-ACTIVATION-AUTHENTICATION-NEEDS")
        assert auth_element is not None
        assert auth_element.find("SHORT-NAME").text == "needs"
        assert auth_element.find("DATA-LENGTH-REQUEST") is None
        assert auth_element.find("DATA-LENGTH-RESPONSE") is None
        assert auth_element.find("ROUTING-ACTIVATION-TYPE") is None

    def test_writeBswServiceDependency_do_ip_routing_activation_confirmation_needs(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DoIpRoutingActivationConfirmationNeeds
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import NameToken, PositiveInteger

        dependency = BswServiceDependency()
        needs = DoIpRoutingActivationConfirmationNeeds(dependency, "needs")
        needs.setDataLengthRequest(PositiveInteger().setValue("4"))
        needs.setDataLengthResponse(PositiveInteger().setValue("8"))
        needs.setRoutingActivationType(NameToken().setValue("RA_0xE1"))
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        conf_element = dep_element.find("SERVICE-NEEDS/DO-IP-ROUTING-ACTIVATION-CONFIRMATION-NEEDS")
        assert conf_element is not None
        assert conf_element.find("SHORT-NAME").text == "needs"
        assert conf_element.find("DATA-LENGTH-REQUEST").text == "4"
        assert conf_element.find("DATA-LENGTH-RESPONSE").text == "8"
        assert conf_element.find("ROUTING-ACTIVATION-TYPE").text == "RA_0xE1"

    def test_writeBswServiceDependency_do_ip_routing_activation_confirmation_needs_empty_wrapper(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DoIpRoutingActivationConfirmationNeeds

        dependency = BswServiceDependency()
        needs = DoIpRoutingActivationConfirmationNeeds(dependency, "needs")
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        conf_element = dep_element.find("SERVICE-NEEDS/DO-IP-ROUTING-ACTIVATION-CONFIRMATION-NEEDS")
        assert conf_element is not None
        assert conf_element.find("SHORT-NAME").text == "needs"
        assert conf_element.find("DATA-LENGTH-REQUEST") is None
        assert conf_element.find("DATA-LENGTH-RESPONSE") is None
        assert conf_element.find("ROUTING-ACTIVATION-TYPE") is None

    def test_writeBswServiceDependency_secure_on_board_communication_needs(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import SecureOnBoardCommunicationNeeds, VerificationStatusIndicationModeEnum

        dependency = BswServiceDependency()
        needs = SecureOnBoardCommunicationNeeds(dependency, "needs")
        needs.setVerificationStatusIndicationMode(VerificationStatusIndicationModeEnum().setValue(VerificationStatusIndicationModeEnum.FAILURE_ONLY))
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        secoc_element = dep_element.find("SERVICE-NEEDS/SECURE-ON-BOARD-COMMUNICATION-NEEDS")
        assert secoc_element is not None
        assert secoc_element.find("SHORT-NAME").text == "needs"
        assert secoc_element.find("VERIFICATION-STATUS-INDICATION-MODE").text == "FAILURE-ONLY"

    def test_writeBswServiceDependency_secure_on_board_communication_needs_empty_wrapper(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import SecureOnBoardCommunicationNeeds

        dependency = BswServiceDependency()
        needs = SecureOnBoardCommunicationNeeds(dependency, "needs")
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        secoc_element = dep_element.find("SERVICE-NEEDS/SECURE-ON-BOARD-COMMUNICATION-NEEDS")
        assert secoc_element is not None
        assert secoc_element.find("SHORT-NAME").text == "needs"
        assert secoc_element.find("VERIFICATION-STATUS-INDICATION-MODE") is None

    def test_writeBswServiceDependency_ids_mgr_needs(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import IdsMgrNeeds
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean

        dependency = BswServiceDependency()
        needs = IdsMgrNeeds(dependency, "needs")
        needs.setUseSmartSensorApi(Boolean().setValue(True))
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        ids_element = dep_element.find("SERVICE-NEEDS/IDS-MGR-NEEDS")
        assert ids_element is not None
        assert ids_element.find("SHORT-NAME").text == "needs"
        assert ids_element.find("USE-SMART-SENSOR-API").text == "true"

    def test_writeBswServiceDependency_ids_mgr_needs_empty_wrapper(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import IdsMgrNeeds

        dependency = BswServiceDependency()
        needs = IdsMgrNeeds(dependency, "needs")
        dependency.setServiceNeeds(needs)

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        ids_element = dep_element.find("SERVICE-NEEDS/IDS-MGR-NEEDS")
        assert ids_element is not None
        assert ids_element.find("SHORT-NAME").text == "needs"
        assert ids_element.find("USE-SMART-SENSOR-API") is None

    def test_writeBswServiceDependency_minimal(self, writer):
        dependency = BswServiceDependency()
        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        dep_element = parent.find("BSW-SERVICE-DEPENDENCY")
        assert dep_element is not None
        assert dep_element.find("IDENT") is None
        assert dep_element.find("ASSIGNED-DATAS") is None
        assert dep_element.find("ASSIGNED-ENTRY-ROLES") is None
        assert dep_element.find("SERVICE-NEEDS") is None

    def test_writeBswServiceDependency_symbolic_name_props(self, writer):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import CIdentifier

        dependency = BswServiceDependency()
        props = dependency.createSymbolicNameProps("symProps")
        props.setSymbol(CIdentifier().setValue("mySymbol"))

        parent = _parent()
        writer.writeBswServiceDependency(parent, dependency)

        props_element = parent.find("BSW-SERVICE-DEPENDENCY/SYMBOLIC-NAME-PROPS")
        assert props_element is not None
        assert props_element.find("SHORT-NAME").text == "symProps"
        symbol_element = props_element.find("SYMBOL")
        assert symbol_element is not None
        assert symbol_element.text == "mySymbol"

    def test_writeBswInternalBehaviorServiceDependencies(self, writer):
        behavior = _make_behavior()
        dependency = BswServiceDependency()
        behavior.addServiceDependency(dependency)
        parent = _parent()
        writer.writeBswInternalBehaviorServiceDependencies(parent, behavior)
        assert parent[0].tag == "SERVICE-DEPENDENCYS"
        assert parent[0].find("BSW-SERVICE-DEPENDENCY") is not None

    def test_writeBswInternalBehaviorServiceDependencies_empty(self, writer):
        behavior = _make_behavior()
        parent = _parent()
        writer.writeBswInternalBehaviorServiceDependencies(parent, behavior)
        assert len(parent) == 0

    def test_writeBswInternalBehavior_includes_service_dependencies(self, writer):
        behavior = _make_behavior()
        behavior.addServiceDependency(BswServiceDependency())
        parent = _parent()
        writer.writeBswInternalBehavior(parent, behavior)
        bh = parent[0]
        assert bh.find("SERVICE-DEPENDENCYS") is not None


class TestWriterBswModuleDescriptionTriggersAndDatas:
    def test_writeTrigger(self, writer):
        desc = _make_desc()
        trigger = desc.createReleasedTrigger("trig")
        parent = _parent()
        writer.writeTrigger(parent, trigger)
        assert parent[0].tag == "TRIGGER"

    def test_released_triggers(self, writer):
        desc = _make_desc()
        desc.createReleasedTrigger("rt1")
        parent = _parent()
        writer.writeBswModuleDescriptionReleasedTriggers(parent, desc)
        assert parent[0].tag == "RELEASED-TRIGGERS"
        assert parent[0].find("TRIGGER") is not None

    def test_released_triggers_empty(self, writer):
        desc = _make_desc()
        parent = _parent()
        writer.writeBswModuleDescriptionReleasedTriggers(parent, desc)
        assert len(parent) == 0

    def test_required_triggers(self, writer):
        desc = _make_desc()
        desc.createRequiredTrigger("rt1")
        parent = _parent()
        writer.writeBswModuleDescriptionRequiredTriggers(parent, desc)
        assert parent[0].tag == "REQUIRED-TRIGGERS"
        assert parent[0].find("TRIGGER") is not None

    def test_required_triggers_empty(self, writer):
        desc = _make_desc()
        parent = _parent()
        writer.writeBswModuleDescriptionRequiredTriggers(parent, desc)
        assert len(parent) == 0

    def test_provided_datas(self, writer):
        desc = _make_desc()
        desc.createProvidedData("pd")
        parent = _parent()
        writer.writeBswModuleDescriptionProvidedDatas(parent, desc)
        assert parent[0].tag == "PROVIDED-DATAS"
        assert parent[0].find("VARIABLE-DATA-PROTOTYPE") is not None

    def test_provided_datas_empty(self, writer):
        desc = _make_desc()
        parent = _parent()
        writer.writeBswModuleDescriptionProvidedDatas(parent, desc)
        assert len(parent) == 0

    def test_required_datas(self, writer):
        desc = _make_desc()
        desc.createRequiredData("rd")
        parent = _parent()
        writer.writeBswModuleDescriptionRequiredDatas(parent, desc)
        assert parent[0].tag == "REQUIRED-DATAS"
        assert parent[0].find("VARIABLE-DATA-PROTOTYPE") is not None

    def test_required_datas_empty(self, writer):
        desc = _make_desc()
        parent = _parent()
        writer.writeBswModuleDescriptionRequiredDatas(parent, desc)
        assert len(parent) == 0


class TestWriterBswModuleClientServerEntries:
    def test_entry_full(self, writer):
        desc = _make_desc()
        entry = desc.createProvidedClientServerEntry("cs")
        entry.setEncapsulatedEntryRef(_ref("/e", "BSW-MODULE-ENTRY"))
        entry.setIsReentrant(_bool(True))
        entry.setIsSynchronous(_bool(False))
        parent = _parent()
        writer.writeBswModuleClientServerEntry(parent, entry)
        assert parent[0].tag == "BSW-MODULE-CLIENT-SERVER-ENTRY"
        assert parent[0].find("ENCAPSULATED-ENTRY-REF") is not None
        assert parent[0].find("IS-REENTRANT") is not None
        assert parent[0].find("IS-SYNCHRONOUS") is not None

    def test_entry_none(self, writer):
        parent = _parent()
        writer.writeBswModuleClientServerEntry(parent, None)
        assert len(parent) == 0

    def test_provided_client_server_entries(self, writer):
        desc = _make_desc()
        desc.createProvidedClientServerEntry("cs1")
        parent = _parent()
        writer.writeBswModuleDescriptionProvidedClientServerEntries(parent, desc)
        assert parent[0].tag == "PROVIDED-CLIENT-SERVER-ENTRYS"
        assert parent[0].find("BSW-MODULE-CLIENT-SERVER-ENTRY") is not None

    def test_provided_client_server_entries_empty(self, writer):
        desc = _make_desc()
        parent = _parent()
        writer.writeBswModuleDescriptionProvidedClientServerEntries(parent, desc)
        assert len(parent) == 0

    def test_required_client_server_entries(self, writer):
        desc = _make_desc()
        desc.createRequiredClientServerEntry("cs1")
        parent = _parent()
        writer.writeBswModuleDescriptionRequiredClientServerEntries(parent, desc)
        assert parent[0].tag == "REQUIRED-CLIENT-SERVER-ENTRYS"
        assert parent[0].find("BSW-MODULE-CLIENT-SERVER-ENTRY") is not None

    def test_required_client_server_entries_empty(self, writer):
        desc = _make_desc()
        parent = _parent()
        writer.writeBswModuleDescriptionRequiredClientServerEntries(parent, desc)
        assert len(parent) == 0

    def test_writeBswModuleDescription_full(self, writer):
        desc = _make_desc()
        desc.setModuleId(_posint(1))
        desc.addImplementedEntryRef(_ref("/e", "BSW-MODULE-ENTRY"))
        desc.createProvidedModeGroup("pmg")
        desc.createRequiredModeGroup("rmg")
        desc.createProvidedClientServerEntry("pcs")
        desc.createRequiredClientServerEntry("rcs")
        desc.createProvidedData("pd")
        desc.createRequiredData("rd")
        desc.createBswInternalBehavior("beh")
        desc.createReleasedTrigger("rt")
        parent = _parent()
        writer.writeBswModuleDescription(parent, desc)
        bmd = parent[0]
        assert bmd.tag == "BSW-MODULE-DESCRIPTION"
        assert bmd.find("MODULE-ID") is not None
        assert bmd.find("PROVIDED-ENTRYS") is not None
        assert bmd.find("PROVIDED-MODE-GROUPS") is not None
        assert bmd.find("REQUIRED-MODE-GROUPS") is not None
        assert bmd.find("PROVIDED-CLIENT-SERVER-ENTRYS") is not None
        assert bmd.find("REQUIRED-CLIENT-SERVER-ENTRYS") is not None
        assert bmd.find("PROVIDED-DATAS") is not None
        assert bmd.find("REQUIRED-DATAS") is not None
        assert bmd.find("INTERNAL-BEHAVIORS") is not None
        assert bmd.find("RELEASED-TRIGGERS") is not None


class TestWriterBswModuleEntry:
    def test_set_sw_service_arg(self, writer):
        entry = _make_entry()
        arg = entry.createArgument("arg")
        arg.setDirection(_literal("IN"))
        parent = _parent()
        writer.setSwServiceArg(parent, "SW-SERVICE-ARG", arg)
        assert parent[0].tag == "SW-SERVICE-ARG"
        assert parent[0].find("DIRECTION") is not None

    def test_arguments(self, writer):
        entry = _make_entry()
        entry.createArgument("arg1")
        entry.createArgument("arg2")
        parent = _parent()
        writer.writeBswModuleEntryArguments(parent, entry)
        assert parent[0].tag == "ARGUMENTS"
        args = parent[0].findall("SW-SERVICE-ARG")
        assert len(args) == 2

    def test_arguments_empty(self, writer):
        entry = _make_entry()
        parent = _parent()
        writer.writeBswModuleEntryArguments(parent, entry)
        assert len(parent) == 0

    def test_return_type_with_return(self, writer):
        entry = _make_entry()
        entry.createReturnType("ret")
        parent = _parent()
        writer.writeBswModuleEntryReturnType(parent, entry)
        assert parent[0].tag == "RETURN-TYPE"

    def test_return_type_none(self, writer):
        entry = _make_entry()
        parent = _parent()
        writer.writeBswModuleEntryReturnType(parent, entry)
        assert len(parent) == 0

    def test_writeBswModuleEntry_full(self, writer):
        entry = _make_entry()
        entry.setServiceId(_posint(42))
        entry.setIsReentrant(_bool(True))
        entry.setIsSynchronous(_bool(False))
        entry.setCallType(_literal("SCHEDULED"))
        entry.setExecutionContext(_literal("TASK"))
        entry.setSwServiceImplPolicy(_literal("INLINE"))
        entry.setBswEntryKind(_literal("CONCRETE"))
        entry.setRole(_literal("theRole"))
        entry.setFunctionPrototypeEmitter(_literal("RTE"))
        entry.createReturnType("ret")
        entry.createArgument("arg")
        parent = _parent()
        writer.writeBswModuleEntry(parent, entry)
        e = parent[0]
        assert e.tag == "BSW-MODULE-ENTRY"
        assert e.find("SERVICE-ID") is not None
        assert e.find("IS-REENTRANT") is not None
        assert e.find("IS-SYNCHRONOUS") is not None
        assert e.find("CALL-TYPE") is not None
        assert e.find("EXECUTION-CONTEXT") is not None
        assert e.find("SW-SERVICE-IMPL-POLICY") is not None
        assert e.find("BSW-ENTRY-KIND") is not None
        assert e.find("ROLE").text == "theRole"
        assert e.find("FUNCTION-PROTOTYPE-EMITTER").text == "RTE"
        assert e.find("RETURN-TYPE") is not None
        assert e.find("ARGUMENTS") is not None


class TestWriterModeInBswModuleDescriptionInstanceRefRoundTrip:
    def test_round_trip_mode_irefs(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        event = behavior.createBswModeSwitchEvent("Ev")
        iref = ModeInBswModuleDescriptionInstanceRef()
        iref.setContextModeDeclarationGroupRef(_ref("/g", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        iref.setTargetModeRef(_ref("/m", "MODE-DECLARATION"))
        event.addModeIRef(iref)

        out_file = tmp_path / "mode_iref_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        event_2 = desc_2.getInternalBehaviors()[0].getBswEvents()[0]
        assert isinstance(event_2, BswModeSwitchEvent)
        mode_irefs = event_2.getModeIRefs()
        assert len(mode_irefs) == 1
        assert mode_irefs[0].getContextModeDeclarationGroupRef().getValue() == "/g"
        assert mode_irefs[0].getTargetModeRef().getValue() == "/m"

    def test_round_trip_empty_mode_irefs(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        desc = pkg.createBswModuleDescription("BswMd")
        behavior = desc.createBswInternalBehavior("Beh")
        behavior.createBswModeSwitchEvent("Ev")

        out_file = tmp_path / "mode_iref_empty_out.arxml"
        ARXMLWriterR4_0_3().save(str(out_file), document)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser().load(str(out_file), reloaded)

        desc_2 = reloaded.getARPackages()[0].getBswModuleDescriptions()[0]
        event_2 = desc_2.getInternalBehaviors()[0].getBswEvents()[0]
        assert event_2.getModeIRefs() == []


class TestSwServiceArgRoundTrip:
    def _build(self, document):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ArgumentDirectionEnum
        from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps, SwImplPolicyEnum, ValueList

        pkg = document.createARPackage("AUTOSAR")
        entry = pkg.createBswModuleEntry("entry1")

        argument = entry.createArgument("arg1")
        argument.setDirection(ArgumentDirectionEnum().setValue(ArgumentDirectionEnum.IN))
        array_size = ValueList()
        array_size.setV(Numerical().setValue("4"))
        argument.setSwArraysize(array_size)
        props = SwDataDefProps()
        props.setSwImplPolicy(SwImplPolicyEnum().setValue(SwImplPolicyEnum.STANDARD))
        argument.setSwDataDefProps(props)

        return_type = entry.createReturnType("ret1")
        return_type.setDirection(ArgumentDirectionEnum().setValue(ArgumentDirectionEnum.OUT))
        return entry

    def test_round_trip_sw_service_arg(self):
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR as _AUTOSAR
        from armodel.parser.arxml_parser import ARXMLParser
        from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

        _AUTOSAR.getInstance().setARRelease("R23-11")
        document = _AUTOSAR.getInstance()
        document.clear()
        self._build(document)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = _AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            entry_2 = document_2.getARPackages()[0].getBswModuleEntries()[0]
            arguments = entry_2.getArguments()
            assert len(arguments) == 1
            argument_2 = arguments[0]
            assert argument_2.getShortName() == "arg1"
            assert argument_2.getDirection().getValue() == "IN"
            assert argument_2.getSwArraysize().getV().getValue() == 4.0
            assert argument_2.getSwDataDefProps().getSwImplPolicy().getValue() == "STANDARD"
            return_type_2 = entry_2.getReturnType()
            assert return_type_2 is not None
            assert return_type_2.getShortName() == "ret1"
            assert return_type_2.getDirection().getValue() == "OUT"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
