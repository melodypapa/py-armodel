"""Writer round-trip tests for the timing constraints (AGE-CONSTRAINT, LATENCY-TIMING-CONSTRAINT, OFFSET-TIMING-CONSTRAINT, SYNCHRONIZATION-TIMING-CONSTRAINT, EXECUTION-ORDER/TIME and SYNCHRONIZATION-POINT constraints, event triggering constraints)."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingClock import TDLETZoneClock
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.AgeConstraint import AgeConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.EventTriggeringConstraint import (
    ArbitraryEventTriggering,
    BurstPatternEventTriggering,
    ConcretePatternEventTriggering,
    ConfidenceInterval,
    PeriodicEventTriggering,
    SporadicEventTriggering,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.ExecutionOrderConstraint import (
    ExecutionOrderConstraint,
    ExecutionOrderConstraintTypeEnum,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.ExecutionTimeConstraint import (
    ExecutionTimeConstraint,
    ExecutionTimeTypeEnum,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.LatencyTimingConstraint import (
    LatencyConstraintTypeEnum,
    LatencyTimingConstraint,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.OffsetConstraint import (
    OffsetTimingConstraint,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.SynchronizationPointConstraint import (
    SynchronizationPointConstraint,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.SynchronizationTimingConstraint import (
    EventOccurrenceKindEnum,
    SynchronizationTimingConstraint,
    SynchronizationTypeEnum,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription import TimingDescriptionEventChain
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingExtensions import SwcTiming
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.MultidimensionalTime import (
    MultidimensionalTime,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    Boolean,
    CseCodeType,
    Float,
    Integer,
    PositiveInteger,
    RefType,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition.InstanceRefs import ComponentInCompositionInstanceRef
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def _round_trip(element: ET.Element) -> ET.Element:
    xml_str = ET.tostring(element).decode()
    if xml_str.rstrip().endswith("/>"):
        xml_str = xml_str.rstrip()[:-2].rstrip() + ' xmlns="http://autosar.org/schema/r4.0"/>'
    else:
        idx = xml_str.find(">")
        xml_str = xml_str[:idx] + ' xmlns="http://autosar.org/schema/r4.0"' + xml_str[idx:]
    return ET.fromstring(xml_str)


def _mdt(cse_code: str = "0", factor: str = "50") -> MultidimensionalTime:
    mdt = MultidimensionalTime()
    mdt.setCseCode(CseCodeType().setValue(cse_code))
    mdt.setCseCodeFactor(Integer().setValue(factor))
    return mdt


class TestWriteAgeConstraint:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_round_trip_age_constraint(self):
        parent = self._parent()
        constraint = AgeConstraint(parent, "Age1")
        constraint.setMaximum(_mdt("0", "100"))
        constraint.setMinimum(_mdt("0", "20"))
        constraint.setScopeRef(RefType().setValue("/AUTOSAR/TdEvent").setDest("TIMING-DESCRIPTION-EVENT"))

        element = ET.Element("AGE-CONSTRAINT")
        ARXMLWriterR4_0_3().writeAgeConstraint(element, constraint)
        maximum_idx = list(element).index(element.find("MAXIMUM"))
        minimum_idx = list(element).index(element.find("MINIMUM"))
        assert maximum_idx < minimum_idx
        assert element.find("MAXIMUM/CSE-CODE").text == "0"
        assert element.find("MAXIMUM/CSE-CODE-FACTOR").text == "100"
        assert element.find("MINIMUM/CSE-CODE-FACTOR").text == "20"
        assert element.find("SCOPE-REF").text == "/AUTOSAR/TdEvent"
        assert element.find("SCOPE-REF").attrib["DEST"] == "TIMING-DESCRIPTION-EVENT"

        reloaded = AgeConstraint(parent, "Age1")
        ARXMLParser().readAgeConstraint(_round_trip(element), reloaded)
        assert reloaded.getShortName() == "Age1"
        assert reloaded.getMaximum().getCseCode().getValue() == "0"
        assert reloaded.getMaximum().getCseCodeFactor().getValue() == 100
        assert reloaded.getMinimum().getCseCodeFactor().getValue() == 20
        assert reloaded.getScopeRef().getValue() == "/AUTOSAR/TdEvent"
        assert reloaded.getScopeRef().getDest() == "TIMING-DESCRIPTION-EVENT"

    def test_write_age_constraint_empty(self):
        parent = self._parent()
        constraint = AgeConstraint(parent, "Age1")

        element = ET.Element("AGE-CONSTRAINT")
        ARXMLWriterR4_0_3().writeAgeConstraint(element, constraint)
        assert element.find("MAXIMUM") is None
        assert element.find("MINIMUM") is None
        assert element.find("SCOPE-REF") is None
        assert element.find("TIMING-CONDITION-REF") is None

        reloaded = AgeConstraint(parent, "Age1")
        ARXMLParser().readAgeConstraint(_round_trip(element), reloaded)
        assert reloaded.getMaximum() is None
        assert reloaded.getMinimum() is None
        assert reloaded.getScopeRef() is None

    def test_round_trip_age_constraint_inherits_timing_condition_ref(self):
        parent = self._parent()
        constraint = AgeConstraint(parent, "Age1")
        constraint.setTimingConditionRef(RefType().setValue("/AUTOSAR/Cond1").setDest("TIMING-CONDITION"))

        element = ET.Element("AGE-CONSTRAINT")
        ARXMLWriterR4_0_3().writeAgeConstraint(element, constraint)

        reloaded = AgeConstraint(parent, "Age1")
        ARXMLParser().readAgeConstraint(_round_trip(element), reloaded)
        assert reloaded.getTimingConditionRef().getValue() == "/AUTOSAR/Cond1"
        assert reloaded.getTimingConditionRef().getDest() == "TIMING-CONDITION"


class TestWriteLatencyTimingConstraint:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_round_trip_latency_timing_constraint(self):
        parent = self._parent()
        constraint = LatencyTimingConstraint(parent, "Latency1")
        constraint.setLatencyConstraintType(LatencyConstraintTypeEnum().setValue(LatencyConstraintTypeEnum.REACTION))
        constraint.setMinimum(_mdt("0", "10"))
        constraint.setMaximum(_mdt("0", "20"))
        constraint.setNominal(_mdt("0", "15"))
        constraint.setScopeRef(RefType().setValue("/AUTOSAR/Chain").setDest("TIMING-DESCRIPTION-EVENT-CHAIN"))

        element = ET.Element("LATENCY-TIMING-CONSTRAINT")
        ARXMLWriterR4_0_3().writeLatencyTimingConstraint(element, constraint)
        type_idx = list(element).index(element.find("LATENCY-CONSTRAINT-TYPE"))
        scope_idx = list(element).index(element.find("SCOPE-REF"))
        min_idx = list(element).index(element.find("MINIMUM"))
        max_idx = list(element).index(element.find("MAXIMUM"))
        nom_idx = list(element).index(element.find("NOMINAL"))
        assert type_idx < scope_idx < min_idx < max_idx < nom_idx
        assert element.find("LATENCY-CONSTRAINT-TYPE").text == "REACTION"

        reloaded = LatencyTimingConstraint(parent, "Latency1")
        ARXMLParser().readLatencyTimingConstraint(_round_trip(element), reloaded)
        assert reloaded.getShortName() == "Latency1"
        assert reloaded.getLatencyConstraintType() is not None
        assert reloaded.getLatencyConstraintType().getValue() == LatencyConstraintTypeEnum.REACTION
        assert reloaded.getMinimum().getCseCodeFactor().getValue() == 10
        assert reloaded.getMaximum().getCseCodeFactor().getValue() == 20
        assert reloaded.getNominal().getCseCodeFactor().getValue() == 15
        assert reloaded.getScopeRef().getValue() == "/AUTOSAR/Chain"
        assert reloaded.getScopeRef().getDest() == "TIMING-DESCRIPTION-EVENT-CHAIN"

    def test_write_latency_timing_constraint_empty(self):
        parent = self._parent()
        constraint = LatencyTimingConstraint(parent, "Latency1")

        element = ET.Element("LATENCY-TIMING-CONSTRAINT")
        ARXMLWriterR4_0_3().writeLatencyTimingConstraint(element, constraint)
        assert element.find("LATENCY-CONSTRAINT-TYPE") is None
        assert element.find("SCOPE-REF") is None
        assert element.find("MINIMUM") is None
        assert element.find("MAXIMUM") is None
        assert element.find("NOMINAL") is None

        reloaded = LatencyTimingConstraint(parent, "Latency1")
        ARXMLParser().readLatencyTimingConstraint(_round_trip(element), reloaded)
        assert reloaded.getLatencyConstraintType() is None
        assert reloaded.getScopeRef() is None
        assert reloaded.getMinimum() is None
        assert reloaded.getMaximum() is None
        assert reloaded.getNominal() is None


class TestWriteOffsetTimingConstraint:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_round_trip_offset_timing_constraint(self):
        parent = self._parent()
        constraint = OffsetTimingConstraint(parent, "Offset1")
        constraint.setMinimum(_mdt("0", "10"))
        constraint.setMaximum(_mdt("0", "20"))
        constraint.setSourceRef(RefType().setValue("/AUTOSAR/SrcEvent").setDest("TIMING-DESCRIPTION-EVENT"))
        constraint.setTargetRef(RefType().setValue("/AUTOSAR/TgtEvent").setDest("TIMING-DESCRIPTION-EVENT"))

        element = ET.Element("OFFSET-TIMING-CONSTRAINT")
        ARXMLWriterR4_0_3().writeOffsetTimingConstraint(element, constraint)
        source_idx = list(element).index(element.find("SOURCE-REF"))
        target_idx = list(element).index(element.find("TARGET-REF"))
        min_idx = list(element).index(element.find("MINIMUM"))
        max_idx = list(element).index(element.find("MAXIMUM"))
        assert source_idx < target_idx < min_idx < max_idx

        reloaded = OffsetTimingConstraint(parent, "Offset1")
        ARXMLParser().readOffsetTimingConstraint(_round_trip(element), reloaded)
        assert reloaded.getShortName() == "Offset1"
        assert reloaded.getMinimum().getCseCodeFactor().getValue() == 10
        assert reloaded.getMaximum().getCseCodeFactor().getValue() == 20
        assert reloaded.getSourceRef().getValue() == "/AUTOSAR/SrcEvent"
        assert reloaded.getSourceRef().getDest() == "TIMING-DESCRIPTION-EVENT"
        assert reloaded.getTargetRef().getValue() == "/AUTOSAR/TgtEvent"
        assert reloaded.getTargetRef().getDest() == "TIMING-DESCRIPTION-EVENT"

    def test_write_offset_timing_constraint_empty(self):
        parent = self._parent()
        constraint = OffsetTimingConstraint(parent, "Offset1")

        element = ET.Element("OFFSET-TIMING-CONSTRAINT")
        ARXMLWriterR4_0_3().writeOffsetTimingConstraint(element, constraint)
        assert element.find("SOURCE-REF") is None
        assert element.find("TARGET-REF") is None
        assert element.find("MINIMUM") is None
        assert element.find("MAXIMUM") is None

        reloaded = OffsetTimingConstraint(parent, "Offset1")
        ARXMLParser().readOffsetTimingConstraint(_round_trip(element), reloaded)
        assert reloaded.getSourceRef() is None
        assert reloaded.getTargetRef() is None
        assert reloaded.getMinimum() is None
        assert reloaded.getMaximum() is None

    def test_round_trip_offset_timing_constraint_via_timing_extension(self):
        parent = self._parent()
        extension = SwcTiming(parent, "Timing")
        guarantee = OffsetTimingConstraint(extension, "OffsetGuarantee")
        guarantee.setMinimum(_mdt("0", "10"))
        guarantee.setMaximum(_mdt("0", "20"))
        guarantee.setSourceRef(RefType().setValue("/AUTOSAR/SrcEvent").setDest("TIMING-DESCRIPTION-EVENT"))
        guarantee.setTargetRef(RefType().setValue("/AUTOSAR/TgtEvent").setDest("TIMING-DESCRIPTION-EVENT"))
        extension.addReferrableElement(guarantee)
        extension.addTimingGuarantee(guarantee)
        requirement = OffsetTimingConstraint(extension, "OffsetRequirement")
        requirement.setMinimum(_mdt("0", "15"))
        extension.addReferrableElement(requirement)
        extension.addTimingRequirement(requirement)

        element = ET.Element("SWC-TIMING")
        ARXMLWriterR4_0_3().writeTimingExtension(element, extension)
        guarantees_tag = element.find("TIMING-GUARANTEES")
        assert guarantees_tag is not None
        assert guarantees_tag.find("OFFSET-TIMING-CONSTRAINT") is not None
        requirements_tag = element.find("TIMING-REQUIREMENTS")
        assert requirements_tag is not None
        assert requirements_tag.find("OFFSET-TIMING-CONSTRAINT") is not None

        reloaded = SwcTiming(parent, "Timing")
        ARXMLParser().readTimingExtension(_round_trip(element), reloaded)
        reloaded_guarantees = reloaded.getTimingGuarantees()
        assert len(reloaded_guarantees) == 1
        reloaded_guarantee = reloaded_guarantees[0]
        assert isinstance(reloaded_guarantee, OffsetTimingConstraint)
        assert reloaded_guarantee.getShortName() == "OffsetGuarantee"
        assert reloaded_guarantee.getMinimum().getCseCodeFactor().getValue() == 10
        assert reloaded_guarantee.getMaximum().getCseCodeFactor().getValue() == 20
        assert reloaded_guarantee.getSourceRef().getValue() == "/AUTOSAR/SrcEvent"
        assert reloaded_guarantee.getSourceRef().getDest() == "TIMING-DESCRIPTION-EVENT"
        assert reloaded_guarantee.getTargetRef().getValue() == "/AUTOSAR/TgtEvent"
        reloaded_requirements = reloaded.getTimingRequirements()
        assert len(reloaded_requirements) == 1
        assert reloaded_requirements[0].getMinimum().getCseCodeFactor().getValue() == 15


class TestWriteSynchronizationTimingConstraint:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_round_trip_synchronization_timing_constraint_full(self):
        parent = self._parent()
        constraint = SynchronizationTimingConstraint(parent, "Sync1")
        constraint.setEventOccurrenceKind(EventOccurrenceKindEnum().setValue(EventOccurrenceKindEnum.SINGLE_OCCURRENCE))
        constraint.addScope(RefType().setValue("/AUTOSAR/Chain1").setDest("TIMING-DESCRIPTION-EVENT-CHAIN"))
        constraint.addScope(RefType().setValue("/AUTOSAR/Chain2").setDest("TIMING-DESCRIPTION-EVENT-CHAIN"))
        constraint.addScopeEvent(RefType().setValue("/AUTOSAR/Evt1").setDest("TIMING-DESCRIPTION-EVENT"))
        constraint.addScopeEvent(RefType().setValue("/AUTOSAR/Evt2").setDest("TIMING-DESCRIPTION-EVENT"))
        constraint.addScopeEvent(RefType().setValue("/AUTOSAR/Evt3").setDest("TIMING-DESCRIPTION-EVENT"))
        constraint.setSynchronizationConstraintType(SynchronizationTypeEnum().setValue(SynchronizationTypeEnum.RESPONSE_SYNCHRONIZATION))
        constraint.setTolerance(_mdt("0", "500"))

        element = ET.Element("SYNCHRONIZATION-TIMING-CONSTRAINT")
        ARXMLWriterR4_0_3().writeSynchronizationTimingConstraint(element, constraint)
        kind_idx = list(element).index(element.find("EVENT-OCCURRENCE-KIND"))
        scope_events_idx = list(element).index(element.find("SCOPE-EVENT-REFS"))
        scopes_idx = list(element).index(element.find("SCOPE-REFS"))
        sync_type_idx = list(element).index(element.find("SYNCHRONIZATION-CONSTRAINT-TYPE"))
        tolerance_idx = list(element).index(element.find("TOLERANCE"))
        assert kind_idx < scope_events_idx < scopes_idx < sync_type_idx < tolerance_idx
        assert element.find("EVENT-OCCURRENCE-KIND").text == "SINGLE-OCCURRENCE"
        assert element.find("SYNCHRONIZATION-CONSTRAINT-TYPE").text == "RESPONSE-SYNCHRONIZATION"
        scope_event_refs = element.findall("SCOPE-EVENT-REFS/SCOPE-EVENT-REF")
        assert len(scope_event_refs) == 3
        assert scope_event_refs[0].text == "/AUTOSAR/Evt1"
        assert scope_event_refs[0].attrib["DEST"] == "TIMING-DESCRIPTION-EVENT"
        scope_refs = element.findall("SCOPE-REFS/SCOPE-REF")
        assert len(scope_refs) == 2
        assert scope_refs[1].text == "/AUTOSAR/Chain2"
        assert scope_refs[1].attrib["DEST"] == "TIMING-DESCRIPTION-EVENT-CHAIN"

        reloaded = SynchronizationTimingConstraint(parent, "Sync1")
        ARXMLParser().readSynchronizationTimingConstraint(_round_trip(element), reloaded)
        assert reloaded.getShortName() == "Sync1"
        assert reloaded.getEventOccurrenceKind() is not None
        assert reloaded.getEventOccurrenceKind().getValue() == EventOccurrenceKindEnum.SINGLE_OCCURRENCE
        assert reloaded.getSynchronizationConstraintType() is not None
        assert reloaded.getSynchronizationConstraintType().getValue() == SynchronizationTypeEnum.RESPONSE_SYNCHRONIZATION
        events = reloaded.getScopeEvents()
        assert len(events) == 3
        assert events[0].getValue() == "/AUTOSAR/Evt1"
        assert events[0].getDest() == "TIMING-DESCRIPTION-EVENT"
        assert events[2].getValue() == "/AUTOSAR/Evt3"
        chains = reloaded.getScopes()
        assert len(chains) == 2
        assert chains[0].getValue() == "/AUTOSAR/Chain1"
        assert chains[1].getDest() == "TIMING-DESCRIPTION-EVENT-CHAIN"
        assert reloaded.getTolerance() is not None
        assert reloaded.getTolerance().getCseCodeFactor().getValue() == 500

    def test_write_synchronization_timing_constraint_empty_wrapper_lists(self):
        parent = self._parent()
        constraint = SynchronizationTimingConstraint(parent, "Sync1")

        element = ET.Element("SYNCHRONIZATION-TIMING-CONSTRAINT")
        ARXMLWriterR4_0_3().writeSynchronizationTimingConstraint(element, constraint)
        assert element.find("EVENT-OCCURRENCE-KIND") is None
        assert element.find("SCOPE-EVENT-REFS") is None
        assert element.find("SCOPE-REFS") is None
        assert element.find("SYNCHRONIZATION-CONSTRAINT-TYPE") is None
        assert element.find("TOLERANCE") is None

        reloaded = SynchronizationTimingConstraint(parent, "Sync1")
        ARXMLParser().readSynchronizationTimingConstraint(_round_trip(element), reloaded)
        assert reloaded.getEventOccurrenceKind() is None
        assert reloaded.getScopeEvents() == []
        assert reloaded.getScopes() == []
        assert reloaded.getSynchronizationConstraintType() is None
        assert reloaded.getTolerance() is None

    def test_round_trip_synchronization_timing_constraint_via_timing_extension(self):
        parent = self._parent()
        extension = SwcTiming(parent, "Timing")
        guarantee = SynchronizationTimingConstraint(extension, "SyncGuarantee")
        guarantee.setEventOccurrenceKind(EventOccurrenceKindEnum().setValue(EventOccurrenceKindEnum.MULTIPLE_OCCURRENCES))
        guarantee.setSynchronizationConstraintType(SynchronizationTypeEnum().setValue(SynchronizationTypeEnum.STIMULUS_SYNCHRONIZATION))
        guarantee.addScopeEvent(RefType().setValue("/AUTOSAR/Evt1").setDest("TIMING-DESCRIPTION-EVENT"))
        guarantee.addScope(RefType().setValue("/AUTOSAR/Chain1").setDest("TIMING-DESCRIPTION-EVENT-CHAIN"))
        guarantee.setTolerance(_mdt("0", "200"))
        extension.addReferrableElement(guarantee)
        extension.addTimingGuarantee(guarantee)
        requirement = SynchronizationTimingConstraint(extension, "SyncRequirement")
        requirement.addScope(RefType().setValue("/AUTOSAR/Chain2").setDest("TIMING-DESCRIPTION-EVENT-CHAIN"))
        extension.addReferrableElement(requirement)
        extension.addTimingRequirement(requirement)

        element = ET.Element("SWC-TIMING")
        ARXMLWriterR4_0_3().writeTimingExtension(element, extension)
        guarantees_tag = element.find("TIMING-GUARANTEES")
        assert guarantees_tag is not None
        assert guarantees_tag.find("SYNCHRONIZATION-TIMING-CONSTRAINT") is not None
        requirements_tag = element.find("TIMING-REQUIREMENTS")
        assert requirements_tag is not None
        assert requirements_tag.find("SYNCHRONIZATION-TIMING-CONSTRAINT") is not None

        reloaded = SwcTiming(parent, "Timing")
        ARXMLParser().readTimingExtension(_round_trip(element), reloaded)
        reloaded_guarantees = reloaded.getTimingGuarantees()
        assert len(reloaded_guarantees) == 1
        reloaded_guarantee = reloaded_guarantees[0]
        assert isinstance(reloaded_guarantee, SynchronizationTimingConstraint)
        assert reloaded_guarantee.getShortName() == "SyncGuarantee"
        assert reloaded_guarantee.getEventOccurrenceKind().getValue() == EventOccurrenceKindEnum.MULTIPLE_OCCURRENCES
        assert reloaded_guarantee.getSynchronizationConstraintType().getValue() == SynchronizationTypeEnum.STIMULUS_SYNCHRONIZATION
        assert reloaded_guarantee.getScopeEvents()[0].getValue() == "/AUTOSAR/Evt1"
        assert reloaded_guarantee.getScopeEvents()[0].getDest() == "TIMING-DESCRIPTION-EVENT"
        assert reloaded_guarantee.getScopes()[0].getValue() == "/AUTOSAR/Chain1"
        assert reloaded_guarantee.getScopes()[0].getDest() == "TIMING-DESCRIPTION-EVENT-CHAIN"
        assert reloaded_guarantee.getTolerance().getCseCodeFactor().getValue() == 200
        reloaded_requirements = reloaded.getTimingRequirements()
        assert len(reloaded_requirements) == 1
        reloaded_requirement = reloaded_requirements[0]
        assert reloaded_requirement.getScopes()[0].getValue() == "/AUTOSAR/Chain2"
        assert reloaded_requirement.getScopeEvents() == []
        assert reloaded_requirement.getEventOccurrenceKind() is None


class TestWritePeriodicEventTriggering:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_round_trip_periodic_event_triggering(self):
        parent = self._parent()
        constraint = PeriodicEventTriggering(parent, "Periodic1")
        constraint.setMinimumInterArrivalTime(_mdt("0", "10"))
        constraint.setJitter(_mdt("0", "20"))
        constraint.setPeriod(_mdt("0", "30"))
        constraint.setEventRef(RefType().setValue("/AUTOSAR/TdEvent").setDest("TIMING-DESCRIPTION-EVENT"))

        element = ET.Element("PERIODIC-EVENT-TRIGGERING")
        ARXMLWriterR4_0_3().writePeriodicEventTriggering(element, constraint)
        event_ref_idx = list(element).index(element.find("EVENT-REF"))
        min_iat_idx = list(element).index(element.find("MINIMUM-INTER-ARRIVAL-TIME"))
        jitter_idx = list(element).index(element.find("JITTER"))
        period_idx = list(element).index(element.find("PERIOD"))
        assert event_ref_idx < min_iat_idx < jitter_idx < period_idx
        assert element.find("EVENT-REF").text == "/AUTOSAR/TdEvent"
        assert element.find("EVENT-REF").attrib["DEST"] == "TIMING-DESCRIPTION-EVENT"
        assert element.find("MINIMUM-INTER-ARRIVAL-TIME/CSE-CODE-FACTOR").text == "10"
        assert element.find("JITTER/CSE-CODE-FACTOR").text == "20"
        assert element.find("PERIOD/CSE-CODE-FACTOR").text == "30"

        reloaded = PeriodicEventTriggering(parent, "Periodic1")
        ARXMLParser().readPeriodicEventTriggering(_round_trip(element), reloaded)
        assert reloaded.getShortName() == "Periodic1"
        assert reloaded.getMinimumInterArrivalTime().getCseCodeFactor().getValue() == 10
        assert reloaded.getJitter().getCseCodeFactor().getValue() == 20
        assert reloaded.getPeriod().getCseCodeFactor().getValue() == 30
        assert reloaded.getEventRef().getValue() == "/AUTOSAR/TdEvent"
        assert reloaded.getEventRef().getDest() == "TIMING-DESCRIPTION-EVENT"

    def test_write_periodic_event_triggering_empty(self):
        parent = self._parent()
        constraint = PeriodicEventTriggering(parent, "Periodic1")

        element = ET.Element("PERIODIC-EVENT-TRIGGERING")
        ARXMLWriterR4_0_3().writePeriodicEventTriggering(element, constraint)
        assert element.find("EVENT-REF") is None
        assert element.find("MINIMUM-INTER-ARRIVAL-TIME") is None
        assert element.find("JITTER") is None
        assert element.find("PERIOD") is None

        reloaded = PeriodicEventTriggering(parent, "Periodic1")
        ARXMLParser().readPeriodicEventTriggering(_round_trip(element), reloaded)
        assert reloaded.getMinimumInterArrivalTime() is None
        assert reloaded.getJitter() is None
        assert reloaded.getPeriod() is None
        assert reloaded.getEventRef() is None


class TestWriteSporadicEventTriggering:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_round_trip_sporadic_event_triggering(self):
        parent = self._parent()
        constraint = SporadicEventTriggering(parent, "Sporadic1")
        constraint.setJitter(_mdt("0", "30"))
        constraint.setMaximumInterArrivalTime(_mdt("0", "20"))
        constraint.setMinimumInterArrivalTime(_mdt("0", "10"))
        constraint.setPeriod(_mdt("0", "40"))

        element = ET.Element("SPORADIC-EVENT-TRIGGERING")
        ARXMLWriterR4_0_3().writeSporadicEventTriggering(element, constraint)
        min_iat_idx = list(element).index(element.find("MINIMUM-INTER-ARRIVAL-TIME"))
        max_iat_idx = list(element).index(element.find("MAXIMUM-INTER-ARRIVAL-TIME"))
        jitter_idx = list(element).index(element.find("JITTER"))
        period_idx = list(element).index(element.find("PERIOD"))
        assert min_iat_idx < max_iat_idx < jitter_idx < period_idx
        assert element.find("MAXIMUM-INTER-ARRIVAL-TIME/CSE-CODE-FACTOR").text == "20"

        reloaded = SporadicEventTriggering(parent, "Sporadic1")
        ARXMLParser().readSporadicEventTriggering(_round_trip(element), reloaded)
        assert reloaded.getShortName() == "Sporadic1"
        assert reloaded.getMinimumInterArrivalTime().getCseCodeFactor().getValue() == 10
        assert reloaded.getMaximumInterArrivalTime().getCseCodeFactor().getValue() == 20
        assert reloaded.getJitter().getCseCodeFactor().getValue() == 30
        assert reloaded.getPeriod().getCseCodeFactor().getValue() == 40

    def test_write_sporadic_event_triggering_empty(self):
        parent = self._parent()
        constraint = SporadicEventTriggering(parent, "Sporadic1")

        element = ET.Element("SPORADIC-EVENT-TRIGGERING")
        ARXMLWriterR4_0_3().writeSporadicEventTriggering(element, constraint)
        assert element.find("MINIMUM-INTER-ARRIVAL-TIME") is None
        assert element.find("MAXIMUM-INTER-ARRIVAL-TIME") is None
        assert element.find("JITTER") is None
        assert element.find("PERIOD") is None

        reloaded = SporadicEventTriggering(parent, "Sporadic1")
        ARXMLParser().readSporadicEventTriggering(_round_trip(element), reloaded)
        assert reloaded.getMinimumInterArrivalTime() is None
        assert reloaded.getMaximumInterArrivalTime() is None
        assert reloaded.getJitter() is None
        assert reloaded.getPeriod() is None


class TestWriteConcretePatternEventTriggering:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_round_trip_concrete_pattern_event_triggering(self):
        parent = self._parent()
        constraint = ConcretePatternEventTriggering(parent, "Concrete1")
        constraint.addOffset(_mdt("0", "5"))
        constraint.addOffset(_mdt("0", "15"))
        constraint.setPatternJitter(_mdt("0", "2"))
        constraint.setPatternLength(_mdt("0", "100"))
        constraint.setPatternPeriod(_mdt("0", "200"))

        element = ET.Element("CONCRETE-PATTERN-EVENT-TRIGGERING")
        ARXMLWriterR4_0_3().writeConcretePatternEventTriggering(element, constraint)
        pattern_jitter_idx = list(element).index(element.find("PATTERN-JITTER"))
        pattern_period_idx = list(element).index(element.find("PATTERN-PERIOD"))
        offsets_idx = list(element).index(element.find("OFFSETS"))
        pattern_length_idx = list(element).index(element.find("PATTERN-LENGTH"))
        assert pattern_jitter_idx < pattern_period_idx < offsets_idx < pattern_length_idx
        time_values = element.findall("OFFSETS/TIME-VALUE")
        assert len(time_values) == 2
        assert time_values[0].find("CSE-CODE-FACTOR").text == "5"
        assert time_values[1].find("CSE-CODE-FACTOR").text == "15"
        assert element.find("PATTERN-JITTER/CSE-CODE-FACTOR").text == "2"

        reloaded = ConcretePatternEventTriggering(parent, "Concrete1")
        ARXMLParser().readConcretePatternEventTriggering(_round_trip(element), reloaded)
        assert reloaded.getShortName() == "Concrete1"
        offsets = reloaded.getOffsets()
        assert len(offsets) == 2
        assert offsets[0].getCseCodeFactor().getValue() == 5
        assert offsets[1].getCseCodeFactor().getValue() == 15
        assert reloaded.getPatternJitter().getCseCodeFactor().getValue() == 2
        assert reloaded.getPatternLength().getCseCodeFactor().getValue() == 100
        assert reloaded.getPatternPeriod().getCseCodeFactor().getValue() == 200

    def test_write_concrete_pattern_event_triggering_empty_wrapper_list(self):
        parent = self._parent()
        constraint = ConcretePatternEventTriggering(parent, "Concrete1")

        element = ET.Element("CONCRETE-PATTERN-EVENT-TRIGGERING")
        ARXMLWriterR4_0_3().writeConcretePatternEventTriggering(element, constraint)
        assert element.find("OFFSETS") is None
        assert element.find("PATTERN-JITTER") is None
        assert element.find("PATTERN-LENGTH") is None
        assert element.find("PATTERN-PERIOD") is None

        reloaded = ConcretePatternEventTriggering(parent, "Concrete1")
        ARXMLParser().readConcretePatternEventTriggering(_round_trip(element), reloaded)
        assert reloaded.getOffsets() == []
        assert reloaded.getPatternJitter() is None
        assert reloaded.getPatternLength() is None
        assert reloaded.getPatternPeriod() is None


class TestWriteBurstPatternEventTriggering:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_round_trip_burst_pattern_event_triggering(self):
        parent = self._parent()
        constraint = BurstPatternEventTriggering(parent, "Burst1")
        constraint.setMaxNumberOfOccurrences(PositiveInteger().setValue("10"))
        constraint.setMinimumInterArrivalTime(_mdt("0", "5"))
        constraint.setMinNumberOfOccurrences(PositiveInteger().setValue("3"))
        constraint.setPatternJitter(_mdt("0", "1"))
        constraint.setPatternLength(_mdt("0", "50"))
        constraint.setPatternPeriod(_mdt("0", "80"))

        element = ET.Element("BURST-PATTERN-EVENT-TRIGGERING")
        ARXMLWriterR4_0_3().writeBurstPatternEventTriggering(element, constraint)
        max_occ_idx = list(element).index(element.find("MAX-NUMBER-OF-OCCURRENCES"))
        min_iat_idx = list(element).index(element.find("MINIMUM-INTER-ARRIVAL-TIME"))
        pattern_jitter_idx = list(element).index(element.find("PATTERN-JITTER"))
        pattern_length_idx = list(element).index(element.find("PATTERN-LENGTH"))
        pattern_period_idx = list(element).index(element.find("PATTERN-PERIOD"))
        min_occ_idx = list(element).index(element.find("MIN-NUMBER-OF-OCCURRENCES"))
        assert max_occ_idx < min_iat_idx < pattern_jitter_idx < pattern_length_idx < pattern_period_idx < min_occ_idx
        assert element.find("MAX-NUMBER-OF-OCCURRENCES").text == "10"
        assert element.find("MIN-NUMBER-OF-OCCURRENCES").text == "3"

        reloaded = BurstPatternEventTriggering(parent, "Burst1")
        ARXMLParser().readBurstPatternEventTriggering(_round_trip(element), reloaded)
        assert reloaded.getShortName() == "Burst1"
        assert reloaded.getMaxNumberOfOccurrences().getValue() == 10
        assert reloaded.getMinimumInterArrivalTime().getCseCodeFactor().getValue() == 5
        assert reloaded.getMinNumberOfOccurrences().getValue() == 3
        assert reloaded.getPatternJitter().getCseCodeFactor().getValue() == 1
        assert reloaded.getPatternLength().getCseCodeFactor().getValue() == 50
        assert reloaded.getPatternPeriod().getCseCodeFactor().getValue() == 80

    def test_write_burst_pattern_event_triggering_empty(self):
        parent = self._parent()
        constraint = BurstPatternEventTriggering(parent, "Burst1")

        element = ET.Element("BURST-PATTERN-EVENT-TRIGGERING")
        ARXMLWriterR4_0_3().writeBurstPatternEventTriggering(element, constraint)
        assert element.find("MAX-NUMBER-OF-OCCURRENCES") is None
        assert element.find("MINIMUM-INTER-ARRIVAL-TIME") is None
        assert element.find("MIN-NUMBER-OF-OCCURRENCES") is None
        assert element.find("PATTERN-JITTER") is None
        assert element.find("PATTERN-LENGTH") is None
        assert element.find("PATTERN-PERIOD") is None

        reloaded = BurstPatternEventTriggering(parent, "Burst1")
        ARXMLParser().readBurstPatternEventTriggering(_round_trip(element), reloaded)
        assert reloaded.getMaxNumberOfOccurrences() is None
        assert reloaded.getMinimumInterArrivalTime() is None
        assert reloaded.getMinNumberOfOccurrences() is None
        assert reloaded.getPatternJitter() is None
        assert reloaded.getPatternLength() is None
        assert reloaded.getPatternPeriod() is None


class TestWriteArbitraryEventTriggering:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def _interval(self, factor: str) -> ConfidenceInterval:
        interval = ConfidenceInterval()
        interval.setLowerBound(_mdt("0", "10"))
        interval.setPropability(Float().setValue("0.95"))
        interval.setUpperBound(_mdt("0", factor))
        return interval

    def test_round_trip_arbitrary_event_triggering(self):
        parent = self._parent()
        constraint = ArbitraryEventTriggering(parent, "Arbitrary1")
        constraint.addMinimumDistance(_mdt("0", "10"))
        constraint.addMinimumDistance(_mdt("0", "12"))
        constraint.addMaximumDistance(_mdt("0", "20"))
        constraint.addMaximumDistance(_mdt("0", "22"))
        constraint.addConfidenceInterval(self._interval("100"))
        constraint.addConfidenceInterval(self._interval("200"))
        constraint.setEventRef(RefType().setValue("/AUTOSAR/TdEvent").setDest("TIMING-DESCRIPTION-EVENT"))

        element = ET.Element("ARBITRARY-EVENT-TRIGGERING")
        ARXMLWriterR4_0_3().writeArbitraryEventTriggering(element, constraint)
        minimum_distances_idx = list(element).index(element.find("MINIMUM-DISTANCES"))
        maximum_distances_idx = list(element).index(element.find("MAXIMUM-DISTANCES"))
        confidence_intervals_idx = list(element).index(element.find("CONFIDENCE-INTERVALS"))
        assert minimum_distances_idx < maximum_distances_idx < confidence_intervals_idx
        min_time_values = element.findall("MINIMUM-DISTANCES/TIME-VALUE")
        assert len(min_time_values) == 2
        assert min_time_values[0].find("CSE-CODE-FACTOR").text == "10"
        assert min_time_values[1].find("CSE-CODE-FACTOR").text == "12"
        max_time_values = element.findall("MAXIMUM-DISTANCES/TIME-VALUE")
        assert len(max_time_values) == 2
        assert max_time_values[0].find("CSE-CODE-FACTOR").text == "20"
        intervals = element.findall("CONFIDENCE-INTERVALS/CONFIDENCE-INTERVAL")
        assert len(intervals) == 2
        assert intervals[0].find("UPPER-BOUND/CSE-CODE-FACTOR").text == "100"
        assert intervals[0].find("PROPABILITY").text == "0.95"
        assert intervals[1].find("UPPER-BOUND/CSE-CODE-FACTOR").text == "200"
        assert element.find("EVENT-REF").text == "/AUTOSAR/TdEvent"

        reloaded = ArbitraryEventTriggering(parent, "Arbitrary1")
        ARXMLParser().readArbitraryEventTriggering(_round_trip(element), reloaded)
        assert reloaded.getShortName() == "Arbitrary1"
        min_distances = reloaded.getMinimumDistances()
        assert len(min_distances) == 2
        assert min_distances[0].getCseCodeFactor().getValue() == 10
        assert min_distances[1].getCseCodeFactor().getValue() == 12
        max_distances = reloaded.getMaximumDistances()
        assert len(max_distances) == 2
        assert max_distances[0].getCseCodeFactor().getValue() == 20
        assert max_distances[1].getCseCodeFactor().getValue() == 22
        intervals_reloaded = reloaded.getConfidenceIntervals()
        assert len(intervals_reloaded) == 2
        assert isinstance(intervals_reloaded[0], ConfidenceInterval)
        assert intervals_reloaded[0].getLowerBound().getCseCodeFactor().getValue() == 10
        assert intervals_reloaded[0].getPropability().getValue() == 0.95
        assert intervals_reloaded[0].getUpperBound().getCseCodeFactor().getValue() == 100
        assert intervals_reloaded[1].getUpperBound().getCseCodeFactor().getValue() == 200
        assert reloaded.getEventRef().getValue() == "/AUTOSAR/TdEvent"
        assert reloaded.getEventRef().getDest() == "TIMING-DESCRIPTION-EVENT"

    def test_write_arbitrary_event_triggering_empty_wrapper_lists(self):
        parent = self._parent()
        constraint = ArbitraryEventTriggering(parent, "Arbitrary1")

        element = ET.Element("ARBITRARY-EVENT-TRIGGERING")
        ARXMLWriterR4_0_3().writeArbitraryEventTriggering(element, constraint)
        assert element.find("MINIMUM-DISTANCES") is None
        assert element.find("MAXIMUM-DISTANCES") is None
        assert element.find("CONFIDENCE-INTERVALS") is None
        assert element.find("EVENT-REF") is None

        reloaded = ArbitraryEventTriggering(parent, "Arbitrary1")
        ARXMLParser().readArbitraryEventTriggering(_round_trip(element), reloaded)
        assert reloaded.getMinimumDistances() == []
        assert reloaded.getMaximumDistances() == []
        assert reloaded.getConfidenceIntervals() == []
        assert reloaded.getEventRef() is None


class TestWriteExecutionOrderConstraint:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_round_trip_execution_order_constraint_full(self):
        parent = self._parent()
        constraint = ExecutionOrderConstraint(parent, "Eoc1")
        constraint.setBaseCompositionRef(RefType().setValue("/AUTOSAR/Composition").setDest("COMPOSITION-SW-COMPONENT-TYPE"))
        constraint.setExecutionOrderConstraintType(ExecutionOrderConstraintTypeEnum().setValue(ExecutionOrderConstraintTypeEnum.HIERARCHICAL_EOC))
        constraint.setIgnoreOrderAllowed(Boolean().setValue("false"))
        constraint.setIsEvent(Boolean().setValue("true"))
        entity_ref = constraint.createEOCExecutableEntityRef("Ref1")
        entity_ref.setExecutableRef(RefType().setValue("/AUTOSAR/Runnable1").setDest("RUNNABLE-ENTITY"))
        event_ref = constraint.createEOCEventRef("EventRef1")
        event_ref.setEventRef(RefType().setValue("/AUTOSAR/TdEvent1").setDest("TIMING-DESCRIPTION-EVENT"))
        group = constraint.createEOCExecutableEntityRefGroup("Group1")
        group.setMaxSlotsPerCycle(PositiveInteger().setValue("4"))
        constraint.setPermitMultipleReferencesToEE(Boolean().setValue("true"))

        root = ET.Element("TIMING-REQUIREMENTS")
        ARXMLWriterR4_0_3().writeExecutionOrderConstraint(root, constraint)
        element = root.find("EXECUTION-ORDER-CONSTRAINT")
        base_idx = list(element).index(element.find("BASE-COMPOSITION-REF"))
        type_idx = list(element).index(element.find("EXECUTION-ORDER-CONSTRAINT-TYPE"))
        ignore_idx = list(element).index(element.find("IGNORE-ORDER-ALLOWED"))
        is_event_idx = list(element).index(element.find("IS-EVENT"))
        ordered_idx = list(element).index(element.find("ORDERED-ELEMENTS"))
        permit_idx = list(element).index(element.find("PERMIT-MULTIPLE-REFERENCES-TO-EE"))
        assert base_idx < type_idx < ignore_idx < is_event_idx < ordered_idx < permit_idx
        assert element.find("BASE-COMPOSITION-REF").text == "/AUTOSAR/Composition"
        assert element.find("EXECUTION-ORDER-CONSTRAINT-TYPE").text == "HIERARCHICAL-EOC"
        assert element.find("IGNORE-ORDER-ALLOWED").text == "false"
        assert element.find("IS-EVENT").text == "true"
        ordered_children = list(element.find("ORDERED-ELEMENTS"))
        assert [child.tag for child in ordered_children] == ["EOC-EXECUTABLE-ENTITY-REF", "EOC-EVENT-REF", "EOC-EXECUTABLE-ENTITY-REF-GROUP"]
        assert element.find("PERMIT-MULTIPLE-REFERENCES-TO-EE").text == "true"

        reloaded = ExecutionOrderConstraint(self._parent(), "Eoc1")
        ARXMLParser().readExecutionOrderConstraint(_round_trip(element), reloaded)
        assert reloaded.getShortName() == "Eoc1"
        assert reloaded.getBaseCompositionRef().getValue() == "/AUTOSAR/Composition"
        assert reloaded.getBaseCompositionRef().getDest() == "COMPOSITION-SW-COMPONENT-TYPE"
        assert reloaded.getExecutionOrderConstraintType().getValue() == ExecutionOrderConstraintTypeEnum.HIERARCHICAL_EOC
        assert reloaded.getIgnoreOrderAllowed().getText() == "false"
        assert reloaded.getIsEvent().getText() == "true"
        elements = reloaded.getOrderedElements()
        assert len(elements) == 3
        assert elements[0].getShortName() == "Ref1"
        assert elements[0].getExecutableRef().getValue() == "/AUTOSAR/Runnable1"
        assert elements[0].getExecutableRef().getDest() == "RUNNABLE-ENTITY"
        assert elements[1].getShortName() == "EventRef1"
        assert elements[1].getEventRef().getValue() == "/AUTOSAR/TdEvent1"
        assert elements[1].getEventRef().getDest() == "TIMING-DESCRIPTION-EVENT"
        assert elements[2].getShortName() == "Group1"
        assert elements[2].getMaxSlotsPerCycle().getValue() == 4
        assert reloaded.getPermitMultipleReferencesToEE().getText() == "true"

    def test_round_trip_execution_order_constraint_scalar_fields(self):
        parent = self._parent()
        constraint = ExecutionOrderConstraint(parent, "Eoc1")
        constraint.setBaseCompositionRef(RefType().setValue("/AUTOSAR/Composition").setDest("COMPOSITION-SW-COMPONENT-TYPE"))
        constraint.setExecutionOrderConstraintType(ExecutionOrderConstraintTypeEnum().setValue(ExecutionOrderConstraintTypeEnum.REPETITIVE_EOC))
        constraint.setIgnoreOrderAllowed(Boolean().setValue("false"))
        constraint.setIsEvent(Boolean().setValue("false"))
        constraint.setPermitMultipleReferencesToEE(Boolean().setValue("true"))

        root = ET.Element("TIMING-REQUIREMENTS")
        ARXMLWriterR4_0_3().writeExecutionOrderConstraint(root, constraint)
        element = root.find("EXECUTION-ORDER-CONSTRAINT")

        reloaded_element = _round_trip(element)
        reloaded = ExecutionOrderConstraint(self._parent(), "Eoc1")
        ARXMLParser().readExecutionOrderConstraint(reloaded_element, reloaded)
        assert reloaded.getShortName() == "Eoc1"
        assert reloaded.getBaseCompositionRef().getValue() == "/AUTOSAR/Composition"
        assert reloaded.getBaseCompositionRef().getDest() == "COMPOSITION-SW-COMPONENT-TYPE"
        assert reloaded.getExecutionOrderConstraintType().getValue() == ExecutionOrderConstraintTypeEnum.REPETITIVE_EOC
        assert reloaded.getIgnoreOrderAllowed().getText() == "false"
        assert reloaded.getIsEvent().getText() == "false"
        assert reloaded.getPermitMultipleReferencesToEE().getText() == "true"

    def test_write_execution_order_constraint_empty(self):
        parent = self._parent()
        constraint = ExecutionOrderConstraint(parent, "Eoc1")

        root = ET.Element("TIMING-REQUIREMENTS")
        ARXMLWriterR4_0_3().writeExecutionOrderConstraint(root, constraint)
        element = root.find("EXECUTION-ORDER-CONSTRAINT")
        assert element.find("BASE-COMPOSITION-REF") is None
        assert element.find("EXECUTION-ORDER-CONSTRAINT-TYPE") is None
        assert element.find("IGNORE-ORDER-ALLOWED") is None
        assert element.find("IS-EVENT") is None
        assert element.find("ORDERED-ELEMENTS") is None
        assert element.find("PERMIT-MULTIPLE-REFERENCES-TO-EE") is None

        reloaded = ExecutionOrderConstraint(self._parent(), "Eoc1")
        ARXMLParser().readExecutionOrderConstraint(_round_trip(element), reloaded)
        assert reloaded.getBaseCompositionRef() is None
        assert reloaded.getExecutionOrderConstraintType() is None
        assert reloaded.getIgnoreOrderAllowed() is None
        assert reloaded.getIsEvent() is None
        assert reloaded.getOrderedElements() == []
        assert reloaded.getPermitMultipleReferencesToEE() is None


class TestWriteExecutionTimeConstraint:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_round_trip_execution_time_constraint(self):
        parent = self._parent()
        constraint = ExecutionTimeConstraint(parent, "ExecTime1")
        component_iref = ComponentInCompositionInstanceRef()
        component_iref.addContextComponentRef(RefType().setValue("/AUTOSAR/Comp/Ctx").setDest("SW-COMPONENT-PROTOTYPE"))
        component_iref.setTargetComponentRef(RefType().setValue("/AUTOSAR/Comp/SwComp").setDest("SW-COMPONENT-PROTOTYPE"))
        constraint.setComponentIRef(component_iref)
        constraint.setExecutableRef(RefType().setValue("/AUTOSAR/Runnable1").setDest("RUNNABLE-ENTITY"))
        constraint.setExecutionTimeType(ExecutionTimeTypeEnum().setValue(ExecutionTimeTypeEnum.NET))
        constraint.setMaximum(_mdt("0", "100"))
        constraint.setMinimum(_mdt("0", "20"))

        element = ET.Element("EXECUTION-TIME-CONSTRAINT")
        ARXMLWriterR4_0_3().writeExecutionTimeConstraint(element, constraint)
        iref_idx = list(element).index(element.find("COMPONENT-IREF"))
        exec_idx = list(element).index(element.find("EXECUTABLE-REF"))
        type_idx = list(element).index(element.find("EXECUTION-TIME-TYPE"))
        max_idx = list(element).index(element.find("MAXIMUM"))
        min_idx = list(element).index(element.find("MINIMUM"))
        assert iref_idx < exec_idx < type_idx < max_idx < min_idx
        assert element.find("COMPONENT-IREF/CONTEXT-COMPONENT-REF").text == "/AUTOSAR/Comp/Ctx"
        assert element.find("COMPONENT-IREF/TARGET-COMPONENT-REF").text == "/AUTOSAR/Comp/SwComp"
        assert element.find("COMPONENT-IREF/TARGET-COMPONENT-REF").attrib["DEST"] == "SW-COMPONENT-PROTOTYPE"
        assert element.find("EXECUTION-TIME-TYPE").text == "NET"

        reloaded = ExecutionTimeConstraint(parent, "ExecTime1")
        ARXMLParser().readExecutionTimeConstraint(_round_trip(element), reloaded)
        assert reloaded.getShortName() == "ExecTime1"
        assert reloaded.getComponentIRef().getContextComponentRefs()[0].getValue() == "/AUTOSAR/Comp/Ctx"
        assert reloaded.getComponentIRef().getTargetComponentRef().getValue() == "/AUTOSAR/Comp/SwComp"
        assert reloaded.getComponentIRef().getTargetComponentRef().getDest() == "SW-COMPONENT-PROTOTYPE"
        assert reloaded.getExecutableRef().getValue() == "/AUTOSAR/Runnable1"
        assert reloaded.getExecutableRef().getDest() == "RUNNABLE-ENTITY"
        assert reloaded.getExecutionTimeType() is not None
        assert reloaded.getExecutionTimeType().getValue() == ExecutionTimeTypeEnum.NET
        assert reloaded.getMaximum().getCseCodeFactor().getValue() == 100
        assert reloaded.getMinimum().getCseCodeFactor().getValue() == 20

    def test_write_execution_time_constraint_empty(self):
        parent = self._parent()
        constraint = ExecutionTimeConstraint(parent, "ExecTime1")

        element = ET.Element("EXECUTION-TIME-CONSTRAINT")
        ARXMLWriterR4_0_3().writeExecutionTimeConstraint(element, constraint)
        assert element.find("COMPONENT-IREF") is None
        assert element.find("EXECUTABLE-REF") is None
        assert element.find("EXECUTION-TIME-TYPE") is None
        assert element.find("MAXIMUM") is None
        assert element.find("MINIMUM") is None

        reloaded = ExecutionTimeConstraint(parent, "ExecTime1")
        ARXMLParser().readExecutionTimeConstraint(_round_trip(element), reloaded)
        assert reloaded.getComponentIRef() is None
        assert reloaded.getExecutableRef() is None
        assert reloaded.getExecutionTimeType() is None
        assert reloaded.getMaximum() is None
        assert reloaded.getMinimum() is None


class TestWriteSynchronizationPointConstraint:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_round_trip_synchronization_point_constraint(self):
        parent = self._parent()
        constraint = SynchronizationPointConstraint(parent, "SyncPoint1")
        constraint.addSourceEecRef(RefType().setValue("/AUTOSAR/Group1").setDest("EOC-EXECUTABLE-ENTITY-REF-GROUP"))
        constraint.addSourceEecRef(RefType().setValue("/AUTOSAR/Group2").setDest("EOC-EXECUTABLE-ENTITY-REF-GROUP"))
        constraint.addSourceEventRef(RefType().setValue("/AUTOSAR/Evt1").setDest("TIMING-DESCRIPTION-EVENT"))
        constraint.addTargetEecRef(RefType().setValue("/AUTOSAR/Group3").setDest("EOC-EXECUTABLE-ENTITY-REF-GROUP"))
        constraint.addTargetEventRef(RefType().setValue("/AUTOSAR/Evt2").setDest("TIMING-DESCRIPTION-EVENT"))
        constraint.addTargetEventRef(RefType().setValue("/AUTOSAR/Evt3").setDest("TIMING-DESCRIPTION-EVENT"))

        element = ET.Element("SYNCHRONIZATION-POINT-CONSTRAINT")
        ARXMLWriterR4_0_3().writeSynchronizationPointConstraint(element, constraint)
        source_eec_idx = list(element).index(element.find("SOURCE-EEC-REFS"))
        source_event_idx = list(element).index(element.find("SOURCE-EVENT-REFS"))
        target_eec_idx = list(element).index(element.find("TARGET-EEC-REFS"))
        target_event_idx = list(element).index(element.find("TARGET-EVENT-REFS"))
        assert source_eec_idx < source_event_idx < target_eec_idx < target_event_idx
        source_eec_refs = element.findall("SOURCE-EEC-REFS/SOURCE-EEC-REF")
        assert len(source_eec_refs) == 2
        assert source_eec_refs[0].text == "/AUTOSAR/Group1"
        assert source_eec_refs[0].attrib["DEST"] == "EOC-EXECUTABLE-ENTITY-REF-GROUP"
        source_event_refs = element.findall("SOURCE-EVENT-REFS/SOURCE-EVENT-REF")
        assert len(source_event_refs) == 1
        assert source_event_refs[0].text == "/AUTOSAR/Evt1"
        target_eec_refs = element.findall("TARGET-EEC-REFS/TARGET-EEC-REF")
        assert len(target_eec_refs) == 1
        target_event_refs = element.findall("TARGET-EVENT-REFS/TARGET-EVENT-REF")
        assert len(target_event_refs) == 2
        assert target_event_refs[1].text == "/AUTOSAR/Evt3"

        reloaded = SynchronizationPointConstraint(parent, "SyncPoint1")
        ARXMLParser().readSynchronizationPointConstraint(_round_trip(element), reloaded)
        assert reloaded.getShortName() == "SyncPoint1"
        assert len(reloaded.getSourceEecRefs()) == 2
        assert reloaded.getSourceEecRefs()[0].getValue() == "/AUTOSAR/Group1"
        assert reloaded.getSourceEecRefs()[0].getDest() == "EOC-EXECUTABLE-ENTITY-REF-GROUP"
        assert reloaded.getSourceEecRefs()[1].getValue() == "/AUTOSAR/Group2"
        assert len(reloaded.getSourceEventRefs()) == 1
        assert reloaded.getSourceEventRefs()[0].getValue() == "/AUTOSAR/Evt1"
        assert len(reloaded.getTargetEecRefs()) == 1
        assert reloaded.getTargetEecRefs()[0].getValue() == "/AUTOSAR/Group3"
        assert len(reloaded.getTargetEventRefs()) == 2
        assert reloaded.getTargetEventRefs()[0].getValue() == "/AUTOSAR/Evt2"
        assert reloaded.getTargetEventRefs()[1].getValue() == "/AUTOSAR/Evt3"

    def test_write_synchronization_point_constraint_empty_wrapper_lists(self):
        parent = self._parent()
        constraint = SynchronizationPointConstraint(parent, "SyncPoint1")

        element = ET.Element("SYNCHRONIZATION-POINT-CONSTRAINT")
        ARXMLWriterR4_0_3().writeSynchronizationPointConstraint(element, constraint)
        assert element.find("SOURCE-EEC-REFS") is None
        assert element.find("SOURCE-EVENT-REFS") is None
        assert element.find("TARGET-EEC-REFS") is None
        assert element.find("TARGET-EVENT-REFS") is None

        reloaded = SynchronizationPointConstraint(parent, "SyncPoint1")
        ARXMLParser().readSynchronizationPointConstraint(_round_trip(element), reloaded)
        assert reloaded.getSourceEecRefs() == []
        assert reloaded.getSourceEventRefs() == []
        assert reloaded.getTargetEecRefs() == []
        assert reloaded.getTargetEventRefs() == []


class TestWriteSwcTiming:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_round_trip_swc_timing_full(self):
        parent = self._parent()
        timing = SwcTiming(parent, "Timing1")
        timing.createTDLETZoneClock("Clock1")
        accuracy = timing.createTimingClockSyncAccuracy("Accuracy1")
        accuracy.setAccuracy(_mdt())
        condition = timing.createTimingCondition("Cond1")
        condition.setTimingConditionFormula(None)
        guarantee = ExecutionTimeConstraint(timing, "Guarantee1")
        timing.addReferrableElement(guarantee)
        timing.addTimingGuarantee(guarantee)
        requirement = timing.createExecutionOrderConstraint("Req1")
        requirement.setExecutionOrderConstraintType(ExecutionOrderConstraintTypeEnum().setValue(ExecutionOrderConstraintTypeEnum.REPETITIVE_EOC))
        resource = timing.createTimingResource("Res1")
        resource.createTimingMode("Mode1")
        timing.setBehaviorRef(RefType().setValue("/AUTOSAR/Swc/IB").setDest("SWC-INTERNAL-BEHAVIOR"))

        wrapper = ET.Element("ROOT")
        ARXMLWriterR4_0_3().writeSwcTiming(wrapper, timing)
        element = wrapper[0]
        assert element.tag == "SWC-TIMING"
        assert element.find("SHORT-NAME").text == "Timing1"
        clocks_tag = element.find("TIMING-CLOCKS")
        assert clocks_tag is not None
        assert clocks_tag.find("TDLET-ZONE-CLOCK/SHORT-NAME").text == "Clock1"
        accuracies_tag = element.find("TIMING-CLOCK-SYNC-ACCURACYS")
        assert accuracies_tag is not None
        assert accuracies_tag.find("TIMING-CLOCK-SYNC-ACCURACY/SHORT-NAME").text == "Accuracy1"
        conditions_tag = element.find("TIMING-CONDITIONS")
        assert conditions_tag is not None
        assert conditions_tag.find("TIMING-CONDITION/SHORT-NAME").text == "Cond1"
        guarantees_tag = element.find("TIMING-GUARANTEES")
        assert guarantees_tag is not None
        assert guarantees_tag.find("EXECUTION-TIME-CONSTRAINT/SHORT-NAME").text == "Guarantee1"
        requirements_tag = element.find("TIMING-REQUIREMENTS")
        assert requirements_tag is not None
        assert requirements_tag.find("EXECUTION-ORDER-CONSTRAINT/SHORT-NAME").text == "Req1"
        resource_tag = element.find("TIMING-RESOURCE")
        assert resource_tag is not None
        assert resource_tag.find("SHORT-NAME").text == "Res1"
        behavior_ref = element.find("BEHAVIOR-REF")
        assert behavior_ref.text == "/AUTOSAR/Swc/IB"
        assert behavior_ref.attrib["DEST"] == "SWC-INTERNAL-BEHAVIOR"

        reloaded = SwcTiming(parent, "Timing1")
        ARXMLParser().readSwcTiming(_round_trip(element), reloaded)
        reloaded_clocks = reloaded.getTimingClocks()
        assert len(reloaded_clocks) == 1
        assert isinstance(reloaded_clocks[0], TDLETZoneClock)
        assert reloaded_clocks[0].getShortName() == "Clock1"
        reloaded_accuracies = reloaded.getTimingClockSyncAccuracies()
        assert len(reloaded_accuracies) == 1
        assert reloaded_accuracies[0].getShortName() == "Accuracy1"
        reloaded_conditions = reloaded.getTimingConditions()
        assert len(reloaded_conditions) == 1
        assert reloaded_conditions[0].getShortName() == "Cond1"
        reloaded_guarantees = reloaded.getTimingGuarantees()
        assert len(reloaded_guarantees) == 1
        assert isinstance(reloaded_guarantees[0], ExecutionTimeConstraint)
        reloaded_requirements = reloaded.getTimingRequirements()
        assert len(reloaded_requirements) == 1
        assert isinstance(reloaded_requirements[0], ExecutionOrderConstraint)
        assert reloaded_requirements[0].getExecutionOrderConstraintType().getValue() == ExecutionOrderConstraintTypeEnum.REPETITIVE_EOC
        reloaded_resource = reloaded.getTimingResource()
        assert reloaded_resource is not None
        assert len(reloaded_resource.getTimingModes()) == 1
        assert reloaded.getBehaviorRef().getValue() == "/AUTOSAR/Swc/IB"

    def test_write_swc_timing_empty(self):
        parent = self._parent()
        timing = SwcTiming(parent, "Timing1")

        element = ET.Element("SWC-TIMING")
        ARXMLWriterR4_0_3().writeSwcTiming(element, timing)
        assert element.find("TIMING-CLOCKS") is None
        assert element.find("TIMING-CLOCK-SYNC-ACCURACYS") is None
        assert element.find("TIMING-CONDITIONS") is None
        assert element.find("TIMING-GUARANTEES") is None
        assert element.find("TIMING-REQUIREMENTS") is None
        assert element.find("TIMING-RESOURCE") is None
        assert element.find("BEHAVIOR-REF") is None

        reloaded = SwcTiming(parent, "Timing1")
        ARXMLParser().readSwcTiming(_round_trip(element), reloaded)
        assert reloaded.getTimingConditions() == []
        assert reloaded.getBehaviorRef() is None


class TestWriteTimingDescriptionEventChain:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def _chain(self, parent) -> TimingDescriptionEventChain:
        chain = TimingDescriptionEventChain(parent, "Chain1")
        chain.setIsPipeliningPermitted(Boolean().setValue(True))
        chain.setStimulusRef(RefType().setValue("/AUTOSAR/Stimulus").setDest("TIMING-DESCRIPTION-EVENT"))
        chain.setResponseRef(RefType().setValue("/AUTOSAR/Response").setDest("TIMING-DESCRIPTION-EVENT"))
        chain.addSegmentRef(RefType().setValue("/AUTOSAR/Seg1").setDest("TIMING-DESCRIPTION-EVENT-CHAIN"))
        chain.addSegmentRef(RefType().setValue("/AUTOSAR/Seg2").setDest("TIMING-DESCRIPTION-EVENT-CHAIN"))
        return chain

    def test_round_trip_timing_description_event_chain_full(self):
        parent = self._parent()
        chain = self._chain(parent)

        parent_2 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTimingDescriptionEventChain(parent_2, chain)
        element = parent_2.find("TIMING-DESCRIPTION-EVENT-CHAIN")
        assert element is not None
        children = [child.tag for child in element if child.tag != "SHORT-NAME"]
        assert children.index("IS-PIPELINING-PERMITTED") < children.index("STIMULUS-REF")
        assert children.index("STIMULUS-REF") < children.index("RESPONSE-REF")
        assert children.index("RESPONSE-REF") < children.index("SEGMENT-REFS")
        assert element.find("IS-PIPELINING-PERMITTED").text == "true"
        assert element.find("STIMULUS-REF").attrib["DEST"] == "TIMING-DESCRIPTION-EVENT"
        assert element.find("STIMULUS-REF").text == "/AUTOSAR/Stimulus"
        assert element.find("RESPONSE-REF").attrib["DEST"] == "TIMING-DESCRIPTION-EVENT"
        assert element.find("RESPONSE-REF").text == "/AUTOSAR/Response"
        segments = element.find("SEGMENT-REFS").findall("SEGMENT-REF")
        assert len(segments) == 2
        assert segments[0].attrib["DEST"] == "TIMING-DESCRIPTION-EVENT-CHAIN"
        assert segments[1].text == "/AUTOSAR/Seg2"

        reloaded = TimingDescriptionEventChain(parent, "Chain1")
        ARXMLParser().readTimingDescriptionEventChain(_round_trip(element), reloaded)
        assert reloaded.getIsPipeliningPermitted().getValue() is True
        assert reloaded.getStimulusRef().getValue() == "/AUTOSAR/Stimulus"
        assert reloaded.getStimulusRef().getDest() == "TIMING-DESCRIPTION-EVENT"
        assert reloaded.getResponseRef().getValue() == "/AUTOSAR/Response"
        assert reloaded.getResponseRef().getDest() == "TIMING-DESCRIPTION-EVENT"
        reloaded_segments = reloaded.getSegmentRefs()
        assert len(reloaded_segments) == 2
        assert reloaded_segments[0].getValue() == "/AUTOSAR/Seg1"
        assert reloaded_segments[1].getDest() == "TIMING-DESCRIPTION-EVENT-CHAIN"

    def test_write_timing_description_event_chain_empty(self):
        parent = self._parent()
        chain = TimingDescriptionEventChain(parent, "Chain1")

        parent_3 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTimingDescriptionEventChain(parent_3, chain)
        element = parent_3.find("TIMING-DESCRIPTION-EVENT-CHAIN")
        assert element is not None
        assert element.find("IS-PIPELINING-PERMITTED") is None
        assert element.find("STIMULUS-REF") is None
        assert element.find("RESPONSE-REF") is None
        assert element.find("SEGMENT-REFS") is None

        reloaded = TimingDescriptionEventChain(parent, "Chain1")
        ARXMLParser().readTimingDescriptionEventChain(_round_trip(element), reloaded)
        assert reloaded.getIsPipeliningPermitted() is None
        assert reloaded.getStimulusRef() is None
        assert reloaded.getResponseRef() is None
        assert reloaded.getSegmentRefs() == []

    def test_round_trip_timing_description_event_chain_via_timing_extension(self):
        parent = self._parent()
        extension = SwcTiming(parent, "Timing")
        chain = self._chain(extension)
        extension.addReferrableElement(chain)
        extension.addTimingDescription(chain)

        element = ET.Element("SWC-TIMING")
        ARXMLWriterR4_0_3().writeTimingExtension(element, extension)
        descriptions_tag = element.find("TIMING-DESCRIPTIONS")
        assert descriptions_tag is not None
        chain_tag = descriptions_tag.find("TIMING-DESCRIPTION-EVENT-CHAIN")
        assert chain_tag is not None

        reloaded = SwcTiming(parent, "Timing")
        ARXMLParser().readTimingExtension(_round_trip(element), reloaded)
        descriptions = reloaded.getTimingDescriptions()
        assert len(descriptions) == 1
        reloaded_chain = descriptions[0]
        assert isinstance(reloaded_chain, TimingDescriptionEventChain)
        assert reloaded_chain.getShortName() == "Chain1"
        assert reloaded_chain.getIsPipeliningPermitted().getValue() is True
        assert reloaded_chain.getStimulusRef().getValue() == "/AUTOSAR/Stimulus"
        assert reloaded_chain.getStimulusRef().getDest() == "TIMING-DESCRIPTION-EVENT"
        assert reloaded_chain.getResponseRef().getValue() == "/AUTOSAR/Response"
        assert reloaded_chain.getResponseRef().getDest() == "TIMING-DESCRIPTION-EVENT"
        reloaded_segments = reloaded_chain.getSegmentRefs()
        assert len(reloaded_segments) == 2
        assert reloaded_segments[0].getValue() == "/AUTOSAR/Seg1"
        assert reloaded_segments[1].getDest() == "TIMING-DESCRIPTION-EVENT-CHAIN"
