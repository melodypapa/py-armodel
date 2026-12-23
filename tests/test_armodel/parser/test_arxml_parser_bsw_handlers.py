"""Phase F: targeted tests for uncovered BSW handler methods in ARXMLParser.

Each test directly invokes a single BSW-related handler method on `ARXMLParser`
with a minimal XML snippet, lifting coverage on the BSW module description,
module entry, internal behavior, entities, events, call points and reception
policies (parser/arxml_parser.py lines 461-1148).

The dispatch tests in test_arxml_parser_dispatch.py only route these elements
to their handlers; Group E in test_arxml_parser_handlers.py covers a small
subset (readBswVariableAccess and the data send/receive points). This file
covers the remaining BSW surface.
"""

import logging
import xml.etree.ElementTree as ET
from unittest.mock import MagicMock

import pytest

from armodel.models import AUTOSAR, BswModeSenderPolicy, BswModeSwitchAckRequest
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def parser():
    AUTOSAR.getInstance().new()
    return ARXMLParser()


@pytest.fixture
def warning_parser():
    AUTOSAR.getInstance().new()
    return ARXMLParser(options={"warning": True})


def _snip(inner: str, root_tag: str = "ROOT") -> ET.Element:
    return ET.fromstring(f"<{root_tag} xmlns='{NS}'>{inner}</{root_tag}>")


def _autosar_root():
    return AUTOSAR.getInstance()


# ==================== BswModuleDescription building blocks ====================


class TestBswModuleDescriptionHandlers:
    """Exercise the readBswModuleDescription orchestrator and its sub-readers."""

    def test_readBswModuleDescriptionImplementedEntryRefs_adds_ref(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<PROVIDED-ENTRYS>"
            "<BSW-MODULE-ENTRY-REF-CONDITIONAL>"
            "<BSW-MODULE-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/e1</BSW-MODULE-ENTRY-REF>"
            "</BSW-MODULE-ENTRY-REF-CONDITIONAL>"
            "</PROVIDED-ENTRYS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        parser.readBswModuleDescriptionImplementedEntryRefs(element, desc)
        assert len(desc.getImplementedEntryRefs()) == 1

    def test_readBswModuleDescriptionImplementedEntryRefs_empty_ref_skipped(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<PROVIDED-ENTRYS>" "<BSW-MODULE-ENTRY-REF-CONDITIONAL></BSW-MODULE-ENTRY-REF-CONDITIONAL>" "</PROVIDED-ENTRYS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        parser.readBswModuleDescriptionImplementedEntryRefs(element, desc)
        assert len(desc.getImplementedEntryRefs()) == 0

    def test_readModeDeclarationGroupPrototype_sets_type_tref(self, parser):
        from armodel.models import ModeDeclarationGroupPrototype

        proto = ModeDeclarationGroupPrototype(parent=_autosar_root(), short_name="mg")
        element = _snip(
            "<SHORT-NAME>mg</SHORT-NAME>" "<TYPE-TREF DEST='MODE-DECLARATION-GROUP'>/tg</TYPE-TREF>" "<SW-CALIBRATION-ACCESS>READ-ONLY</SW-CALIBRATION-ACCESS>",
            root_tag="MODE-DECLARATION-GROUP-PROTOTYPE",
        )
        parser.readModeDeclarationGroupPrototype(element, proto)
        assert proto.getTypeTRef().getValue() == "/tg"
        assert proto.getSwCalibrationAccess().getValue() == "READ-ONLY"

    def test_readBswModuleDescriptionProvidedModeGroups_creates_group(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<PROVIDED-MODE-GROUPS>" "<MODE-DECLARATION-GROUP-PROTOTYPE><SHORT-NAME>pmg</SHORT-NAME></MODE-DECLARATION-GROUP-PROTOTYPE>" "</PROVIDED-MODE-GROUPS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        parser.readBswModuleDescriptionProvidedModeGroups(element, desc)
        assert len(desc.getProvidedModeGroups()) == 1

    def test_readBswModuleDescriptionProvidedModeGroups_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<PROVIDED-MODE-GROUPS><BAD/></PROVIDED-MODE-GROUPS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswModuleDescriptionProvidedModeGroups(element, desc)
        assert any("Unsupported ProvidedModeGroup" in r.getMessage() for r in caplog.records)

    def test_readBswModuleDescriptionRequiredModeGroups_creates_group(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<REQUIRED-MODE-GROUPS>" "<MODE-DECLARATION-GROUP-PROTOTYPE><SHORT-NAME>rmg</SHORT-NAME></MODE-DECLARATION-GROUP-PROTOTYPE>" "</REQUIRED-MODE-GROUPS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        parser.readBswModuleDescriptionRequiredModeGroups(element, desc)
        assert len(desc.getRequiredModeGroups()) == 1

    def test_readBswModuleDescriptionRequiredModeGroups_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<REQUIRED-MODE-GROUPS><BAD/></REQUIRED-MODE-GROUPS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswModuleDescriptionRequiredModeGroups(element, desc)
        assert any("Unsupported RequiredModeGroup" in r.getMessage() for r in caplog.records)

    def test_readBswModuleDescriptionReleasedTriggers_creates(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<RELEASED-TRIGGERS>" "<TRIGGER><SHORT-NAME>rt</SHORT-NAME></TRIGGER>" "</RELEASED-TRIGGERS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        parser.readBswModuleDescriptionReleasedTriggers(element, desc)
        assert len(desc.getReleasedTriggers()) == 1

    def test_readBswModuleDescriptionReleasedTriggers_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<RELEASED-TRIGGERS><BAD/></RELEASED-TRIGGERS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswModuleDescriptionReleasedTriggers(element, desc)
        assert any("Unsupported Released Trigger" in r.getMessage() for r in caplog.records)

    def test_readBswModuleDescriptionRequiredTriggers_creates(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<REQUIRED-TRIGGERS>" "<TRIGGER><SHORT-NAME>qt</SHORT-NAME></TRIGGER>" "</REQUIRED-TRIGGERS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        parser.readBswModuleDescriptionRequiredTriggers(element, desc)
        assert len(desc.getRequiredTriggers()) == 1

    def test_readBswModuleDescriptionRequiredTriggers_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<REQUIRED-TRIGGERS><BAD/></REQUIRED-TRIGGERS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswModuleDescriptionRequiredTriggers(element, desc)
        assert any("Unsupported Required Trigger" in r.getMessage() for r in caplog.records)

    def test_readBswModuleDescriptionProvidedDatas_creates(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<PROVIDED-DATAS>" "<VARIABLE-DATA-PROTOTYPE><SHORT-NAME>pd</SHORT-NAME></VARIABLE-DATA-PROTOTYPE>" "</PROVIDED-DATAS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        parser.readBswModuleDescriptionProvidedDatas(element, desc)
        assert len(desc.getProvidedDatas()) == 1

    def test_readBswModuleDescriptionProvidedDatas_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<PROVIDED-DATAS><BAD/></PROVIDED-DATAS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswModuleDescriptionProvidedDatas(element, desc)
        assert any("Unsupported Provided Data" in r.getMessage() for r in caplog.records)

    def test_readBswModuleDescriptionRequiredDatas_creates(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<REQUIRED-DATAS>" "<VARIABLE-DATA-PROTOTYPE><SHORT-NAME>rd</SHORT-NAME></VARIABLE-DATA-PROTOTYPE>" "</REQUIRED-DATAS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        parser.readBswModuleDescriptionRequiredDatas(element, desc)
        assert len(desc.getRequiredDatas()) == 1

    def test_readBswModuleDescriptionRequiredDatas_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<REQUIRED-DATAS><BAD/></REQUIRED-DATAS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswModuleDescriptionRequiredDatas(element, desc)
        assert any("Unsupported Required Data" in r.getMessage() for r in caplog.records)

    def test_readBswModuleDescriptionProvidedClientServerEntries_creates(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<PROVIDED-CLIENT-SERVER-ENTRYS>" "<BSW-MODULE-CLIENT-SERVER-ENTRY><SHORT-NAME>pce</SHORT-NAME></BSW-MODULE-CLIENT-SERVER-ENTRY>" "</PROVIDED-CLIENT-SERVER-ENTRYS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        parser.readBswModuleDescriptionProvidedClientServerEntries(element, desc)
        assert len(desc.getProvidedClientServerEntries()) == 1

    def test_readBswModuleDescriptionProvidedClientServerEntries_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<PROVIDED-CLIENT-SERVER-ENTRYS><BAD/></PROVIDED-CLIENT-SERVER-ENTRYS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswModuleDescriptionProvidedClientServerEntries(element, desc)
        assert any("Unsupported Provided Client Server Entry" in r.getMessage() for r in caplog.records)

    def test_readBswModuleDescriptionRequiredClientServerEntries_creates(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<REQUIRED-CLIENT-SERVER-ENTRYS>" "<BSW-MODULE-CLIENT-SERVER-ENTRY><SHORT-NAME>rce</SHORT-NAME></BSW-MODULE-CLIENT-SERVER-ENTRY>" "</REQUIRED-CLIENT-SERVER-ENTRYS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        parser.readBswModuleDescriptionRequiredClientServerEntries(element, desc)
        assert len(desc.getRequiredClientServerEntries()) == 1

    def test_readBswModuleDescriptionRequiredClientServerEntries_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<REQUIRED-CLIENT-SERVER-ENTRYS><BAD/></REQUIRED-CLIENT-SERVER-ENTRYS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswModuleDescriptionRequiredClientServerEntries(element, desc)
        assert any("Unsupported Required Client Server Entry" in r.getMessage() for r in caplog.records)

    def test_readBswModuleClientServerEntry_sets_attrs(self, parser):
        from armodel.models import BswModuleClientServerEntry

        entry = BswModuleClientServerEntry(parent=_autosar_root(), short_name="ce")
        element = _snip(
            "<SHORT-NAME>ce</SHORT-NAME>" "<ENCAPSULATED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/ee</ENCAPSULATED-ENTRY-REF>" "<IS-REENTRANT>true</IS-REENTRANT>" "<IS-SYNCHRONOUS>false</IS-SYNCHRONOUS>",
            root_tag="BSW-MODULE-CLIENT-SERVER-ENTRY",
        )
        parser.readBswModuleClientServerEntry(element, entry)
        assert entry.getEncapsulatedEntryRef().getValue() == "/ee"
        assert entry.getIsReentrant().getValue() is True
        assert entry.getIsSynchronous().getValue() is False

    def test_readBswModuleDescription_minimal(self, warning_parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<SHORT-NAME>bswm</SHORT-NAME>" "<MODULE-ID>1</MODULE-ID>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        warning_parser.readBswModuleDescription(element, desc)
        assert desc.getModuleId().getValue() == 1

    def test_readBswModuleDescription_full_orchestration(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<SHORT-NAME>bswm</SHORT-NAME>"
            "<MODULE-ID>42</MODULE-ID>"
            "<PROVIDED-ENTRYS>"
            "<BSW-MODULE-ENTRY-REF-CONDITIONAL>"
            "<BSW-MODULE-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/e1</BSW-MODULE-ENTRY-REF>"
            "</BSW-MODULE-ENTRY-REF-CONDITIONAL>"
            "</PROVIDED-ENTRYS>"
            "<PROVIDED-MODE-GROUPS>"
            "<MODE-DECLARATION-GROUP-PROTOTYPE><SHORT-NAME>pmg</SHORT-NAME></MODE-DECLARATION-GROUP-PROTOTYPE>"
            "</PROVIDED-MODE-GROUPS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        parser.readBswModuleDescription(element, desc)
        assert desc.getModuleId().getValue() == 42
        assert len(desc.getImplementedEntryRefs()) == 1
        assert len(desc.getProvidedModeGroups()) == 1

    def test_readBswModuleDescriptionBswInternalBehaviors_creates(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<INTERNAL-BEHAVIORS>" "<BSW-INTERNAL-BEHAVIOR>" "<SHORT-NAME>BH</SHORT-NAME>" "</BSW-INTERNAL-BEHAVIOR>" "</INTERNAL-BEHAVIORS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        parser.readBswModuleDescriptionInternalBehaviors(element, desc)
        assert len(desc.getInternalBehaviors()) == 1

    def test_readBswModuleDescriptionBswInternalBehaviors_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<INTERNAL-BEHAVIORS><BAD/></INTERNAL-BEHAVIORS>",
            root_tag="BSW-MODULE-DESCRIPTION",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswModuleDescriptionInternalBehaviors(element, desc)
        assert any("Unsupported Internal Behavior" in r.getMessage() for r in caplog.records)


# ==================== BswModuleEntry and SwServiceArg ====================


class TestBswModuleEntryHandlers:
    """Exercise readBswModuleEntry, readSwServiceArg, and the entry helpers."""

    def test_readSwServiceArg_minimal(self, parser):
        from armodel.models import SwServiceArg

        arg = SwServiceArg(parent=_autosar_root(), short_name="arg")
        element = _snip(
            "<SHORT-NAME>arg</SHORT-NAME>" "<DIRECTION>IN</DIRECTION>",
            root_tag="SW-SERVICE-ARG",
        )
        parser.readSwServiceArgContent(element, arg)
        assert arg.getDirection().getValue() == "IN"

    def test_readBswModuleEntryArguments_creates_arg(self, parser):
        from armodel.models import BswModuleEntry

        entry = BswModuleEntry(parent=_autosar_root(), short_name="ent")
        element = _snip(
            "<ARGUMENTS>" "<SW-SERVICE-ARG><SHORT-NAME>a1</SHORT-NAME></SW-SERVICE-ARG>" "</ARGUMENTS>",
            root_tag="BSW-MODULE-ENTRY",
        )
        parser.readBswModuleEntryArguments(element, entry)
        assert len(entry.getArguments()) == 1

    def test_readBswModuleEntryArguments_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswModuleEntry

        entry = BswModuleEntry(parent=_autosar_root(), short_name="ent")
        element = _snip(
            "<ARGUMENTS><BAD/></ARGUMENTS>",
            root_tag="BSW-MODULE-ENTRY",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswModuleEntryArguments(element, entry)
        assert any("Unsupported Argument" in r.getMessage() for r in caplog.records)

    def test_readBswModuleEntryReturnType_present(self, parser):
        from armodel.models import BswModuleEntry

        entry = BswModuleEntry(parent=_autosar_root(), short_name="ent")
        element = _snip(
            "<RETURN-TYPE><SHORT-NAME>ret</SHORT-NAME></RETURN-TYPE>",
            root_tag="BSW-MODULE-ENTRY",
        )
        parser.readBswModuleEntryReturnType(element, entry)
        assert entry.getReturnType() is not None
        assert entry.getReturnType().getShortName() == "ret"

    def test_readBswModuleEntryReturnType_absent_no_op(self, parser):
        from armodel.models import BswModuleEntry

        entry = BswModuleEntry(parent=_autosar_root(), short_name="ent")
        element = _snip("", root_tag="BSW-MODULE-ENTRY")
        parser.readBswModuleEntryReturnType(element, entry)
        assert entry.getReturnType() is None

    def test_readBswModuleEntry_full(self, parser):
        from armodel.models import BswModuleEntry

        entry = BswModuleEntry(parent=_autosar_root(), short_name="ent")
        element = _snip(
            "<SHORT-NAME>ent</SHORT-NAME>"
            "<IS-REENTRANT>true</IS-REENTRANT>"
            "<IS-SYNCHRONOUS>true</IS-SYNCHRONOUS>"
            "<SERVICE-ID>10</SERVICE-ID>"
            "<CALL-TYPE>SHARED</CALL-TYPE>"
            "<EXECUTION-CONTEXT>UNSPECIFIED</EXECUTION-CONTEXT>"
            "<SW-SERVICE-IMPL-POLICY>STANDARD</SW-SERVICE-IMPL-POLICY>"
            "<BSW-ENTRY-KIND>FUNCTION</BSW-ENTRY-KIND>"
            "<ARGUMENTS>"
            "<SW-SERVICE-ARG><SHORT-NAME>a1</SHORT-NAME></SW-SERVICE-ARG>"
            "</ARGUMENTS>"
            "<RETURN-TYPE><SHORT-NAME>r</SHORT-NAME></RETURN-TYPE>",
            root_tag="BSW-MODULE-ENTRY",
        )
        parser.readBswModuleEntry(element, entry)
        assert entry.getIsReentrant().getValue() is True
        assert entry.getServiceId().getValue() == 10
        assert entry.getCallType().getValue() == "SHARED"
        assert entry.getExecutionContext().getValue() == "UNSPECIFIED"
        assert entry.getSwServiceImplPolicy().getValue() == "STANDARD"
        assert entry.getBswEntryKind().getValue() == "FUNCTION"
        assert len(entry.getArguments()) == 1
        assert entry.getReturnType() is not None


# ==================== ExecutableEntity / InternalBehavior helpers ====================


class TestExecutableEntityAndInternalBehaviorHandlers:
    """Exercise readCanEnterRefs, readExecutableEntity,
    readInternalBehavior*, and readDataTypeMappingRefs."""

    def test_readCanEnterRefs_adds_refs(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        behavior = desc.createBswInternalBehavior("bh")
        entity = behavior.createBswCalledEntity("e")
        element = _snip(
            "<CAN-ENTER-EXCLUSIVE-AREA-REFS>" "<CAN-ENTER-EXCLUSIVE-AREA-REF DEST='EXCLUSIVE-AREA'>/a1</CAN-ENTER-EXCLUSIVE-AREA-REF>" "</CAN-ENTER-EXCLUSIVE-AREA-REFS>",
            root_tag="ENTITY",
        )
        parser.readCanEnterRefs(element, entity)
        assert len(entity.getCanEnterRefs()) == 1

    def test_readExecutableEntity_sets_attrs(self, parser):
        from armodel.models import BswCalledEntity

        entity = BswCalledEntity(parent=_autosar_root(), short_name="e")
        element = _snip(
            "<SHORT-NAME>e</SHORT-NAME>" "<MINIMUM-START-INTERVAL>0.5</MINIMUM-START-INTERVAL>" "<SW-ADDR-METHOD-REF DEST='SW-ADDR-METHOD'>/m</SW-ADDR-METHOD-REF>",
            root_tag="ENTITY",
        )
        parser.readExecutableEntity(element, entity)
        assert entity.getMinimumStartInterval().getValue() == 0.5
        assert entity.getSwAddrMethodRef().getValue() == "/m"

    def test_readExecutableEntity_exclusive_area_nesting_order_refs(self, parser):
        from armodel.models import BswCalledEntity

        entity = BswCalledEntity(parent=_autosar_root(), short_name="e")
        element = _snip(
            "<EXCLUSIVE-AREA-NESTING-ORDER-REFS>" "<EXCLUSIVE-AREA-NESTING-ORDER-REF DEST='EXCLUSIVE-AREA-NESTING-ORDER'>/o1</EXCLUSIVE-AREA-NESTING-ORDER-REF>" "</EXCLUSIVE-AREA-NESTING-ORDER-REFS>",
            root_tag="ENTITY",
        )
        parser.readExecutableEntity(element, entity)
        refs = entity.getExclusiveAreaNestingOrderRefs()
        assert len(refs) == 1
        assert refs[0].getValue() == "/o1"

    def test_readExecutableEntity_runs_inside_refs(self, parser):
        from armodel.models import BswCalledEntity

        entity = BswCalledEntity(parent=_autosar_root(), short_name="e")
        element = _snip(
            "<RUNS-INSIDE-EXCLUSIVE-AREA-REFS>" "<RUNS-INSIDE-EXCLUSIVE-AREA-REF DEST='EXCLUSIVE-AREA'>/ea1</RUNS-INSIDE-EXCLUSIVE-AREA-REF>" "</RUNS-INSIDE-EXCLUSIVE-AREA-REFS>",
            root_tag="ENTITY",
        )
        parser.readExecutableEntity(element, entity)
        refs = entity.getRunsInsideRefs()
        assert len(refs) == 1
        assert refs[0].getValue() == "/ea1"

    def test_readExecutableEntity_reentrancy_level(self, parser):
        from armodel.models import BswCalledEntity

        entity = BswCalledEntity(parent=_autosar_root(), short_name="e")
        element = _snip(
            "<REENTRANCY-LEVEL>MULTICORE-REENTRANT</REENTRANCY-LEVEL>",
            root_tag="ENTITY",
        )
        parser.readExecutableEntity(element, entity)
        assert entity.getReentrancyLevel() is not None
        assert entity.getReentrancyLevel().getValue() == "MULTICORE-REENTRANT"

    def test_readDataTypeMappingRefs_adds_refs(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<DATA-TYPE-MAPPING-REFS>" "<DATA-TYPE-MAPPING-REF DEST='DATA-TYPE-MAPPING-SET'>/m1</DATA-TYPE-MAPPING-REF>" "</DATA-TYPE-MAPPING-REFS>",
            root_tag="BH",
        )
        parser.readDataTypeMappingRefs(element, behavior)
        assert len(behavior.getDataTypeMappingRefs()) == 1

    def test_readDataTypeMappingRefs_missing_no_op(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip("", root_tag="BH")
        parser.readDataTypeMappingRefs(element, behavior)
        assert len(behavior.getDataTypeMappingRefs()) == 0

    def test_readInternalBehaviorConstantMemories_creates(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<CONSTANT-MEMORYS>" "<PARAMETER-DATA-PROTOTYPE><SHORT-NAME>cm</SHORT-NAME></PARAMETER-DATA-PROTOTYPE>" "</CONSTANT-MEMORYS>",
            root_tag="BH",
        )
        parser.readInternalBehaviorConstantMemories(element, behavior)
        assert len(behavior.getConstantMemories()) == 1

    def test_readInternalBehaviorConstantMemories_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<CONSTANT-MEMORYS><BAD/></CONSTANT-MEMORYS>",
            root_tag="BH",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readInternalBehaviorConstantMemories(element, behavior)
        assert any("Unsupported constant memories" in r.getMessage() for r in caplog.records)

    def test_readInternalBehaviorStaticMemories_creates(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<STATIC-MEMORYS>" "<VARIABLE-DATA-PROTOTYPE><SHORT-NAME>sm</SHORT-NAME></VARIABLE-DATA-PROTOTYPE>" "</STATIC-MEMORYS>",
            root_tag="BH",
        )
        parser.readInternalBehaviorStaticMemories(element, behavior)
        assert len(behavior.getStaticMemories()) == 1

    def test_readInternalBehaviorStaticMemories_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<STATIC-MEMORYS><BAD/></STATIC-MEMORYS>",
            root_tag="BH",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readInternalBehaviorStaticMemories(element, behavior)
        assert any("Unsupported static memories" in r.getMessage() for r in caplog.records)

    def test_readInternalBehavior_full(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>"
            "<EXCLUSIVE-AREAS>"
            "<EXCLUSIVE-AREA><SHORT-NAME>ea1</SHORT-NAME></EXCLUSIVE-AREA>"
            "</EXCLUSIVE-AREAS>"
            "<CONSTANT-VALUE-MAPPING-REFS>"
            "<CONSTANT-VALUE-MAPPING-REF DEST='CONSTANT-SPECIFICATION-MAPPING-SET'>/cvm</CONSTANT-VALUE-MAPPING-REF>"
            "</CONSTANT-VALUE-MAPPING-REFS>"
            "<DATA-TYPE-MAPPING-REFS>"
            "<DATA-TYPE-MAPPING-REF DEST='DATA-TYPE-MAPPING-SET'>/m</DATA-TYPE-MAPPING-REF>"
            "</DATA-TYPE-MAPPING-REFS>",
            root_tag="BH",
        )
        parser.readInternalBehavior(element, behavior)
        areas = behavior.getExclusiveAreas()
        assert len(areas) == 1
        assert areas[0].getShortName() == "ea1"
        assert areas[0].getParent() is behavior
        cvm_refs = behavior.getConstantValueMappingRefs()
        assert len(cvm_refs) == 1
        assert cvm_refs[0].getValue() == "/cvm"
        assert cvm_refs[0].getDest() == "CONSTANT-SPECIFICATION-MAPPING-SET"
        dtm_refs = behavior.getDataTypeMappingRefs()
        assert len(dtm_refs) == 1
        assert dtm_refs[0].getValue() == "/m"

    def test_readInternalBehavior_exclusive_area_reads_identifiable_attrs(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>"
            "<EXCLUSIVE-AREAS>"
            "<EXCLUSIVE-AREA UUID='exclusive-area-uuid-1' S='12345' T='2024-01-01T00:00:00Z'>"
            "<SHORT-NAME>ea1</SHORT-NAME>"
            "<CATEGORY>STANDARD</CATEGORY>"
            "</EXCLUSIVE-AREA>"
            "</EXCLUSIVE-AREAS>",
            root_tag="BH",
        )
        parser.readInternalBehavior(element, behavior)
        area = behavior.getExclusiveAreas()[0]
        assert area.getShortName() == "ea1"
        assert area.getUuid().getValue() == "exclusive-area-uuid-1"
        assert area.getChecksum().getValue() == "12345"
        assert area.getTimestamp() is not None
        assert area.getCategory().getValue() == "STANDARD"

    def test_readInternalBehavior_exclusive_areas_empty_wrapper(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>" "<EXCLUSIVE-AREAS>" "</EXCLUSIVE-AREAS>",
            root_tag="BH",
        )
        parser.readInternalBehavior(element, behavior)
        assert behavior.getExclusiveAreas() == []

    def test_readInternalBehavior_constant_value_mapping_refs_empty_wrapper(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>" "<CONSTANT-VALUE-MAPPING-REFS>" "</CONSTANT-VALUE-MAPPING-REFS>",
            root_tag="BH",
        )
        parser.readInternalBehavior(element, behavior)
        assert behavior.getConstantValueMappingRefs() == []

    def test_readInternalBehavior_exclusive_area_nesting_orders(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<EXCLUSIVE-AREA-NESTING-ORDERS>"
            "<EXCLUSIVE-AREA-NESTING-ORDER>"
            "<SHORT-NAME>o1</SHORT-NAME>"
            "<EXCLUSIVE-AREA-REFS>"
            "<EXCLUSIVE-AREA-REF DEST='EXCLUSIVE-AREA'>/ea1</EXCLUSIVE-AREA-REF>"
            "<EXCLUSIVE-AREA-REF DEST='EXCLUSIVE-AREA'>/ea2</EXCLUSIVE-AREA-REF>"
            "</EXCLUSIVE-AREA-REFS>"
            "</EXCLUSIVE-AREA-NESTING-ORDER>"
            "</EXCLUSIVE-AREA-NESTING-ORDERS>",
            root_tag="BH",
        )
        parser.readInternalBehavior(element, behavior)
        orders = behavior.getExclusiveAreaNestingOrders()
        assert len(orders) == 1
        assert orders[0].getShortName() == "o1"
        refs = orders[0].getExclusiveAreaRefs()
        assert len(refs) == 2
        assert refs[0].getValue() == "/ea1"
        assert refs[1].getValue() == "/ea2"

    def test_readInternalBehavior_exclusive_area_nesting_order_reads_referrable_attrs(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<EXCLUSIVE-AREA-NESTING-ORDERS>"
            "<EXCLUSIVE-AREA-NESTING-ORDER S='12345' T='2024-01-01T00:00:00Z'>"
            "<SHORT-NAME>o1</SHORT-NAME>"
            "<SHORT-NAME-FRAGMENTS>"
            "<SHORT-NAME-FRAGMENT>"
            "<ROLE>prefix</ROLE>"
            "<FRAGMENT>PFX</FRAGMENT>"
            "</SHORT-NAME-FRAGMENT>"
            "</SHORT-NAME-FRAGMENTS>"
            "<EXCLUSIVE-AREA-REFS>"
            "<EXCLUSIVE-AREA-REF DEST='EXCLUSIVE-AREA'>/ea1</EXCLUSIVE-AREA-REF>"
            "</EXCLUSIVE-AREA-REFS>"
            "</EXCLUSIVE-AREA-NESTING-ORDER>"
            "</EXCLUSIVE-AREA-NESTING-ORDERS>",
            root_tag="BH",
        )
        parser.readInternalBehavior(element, behavior)
        order = behavior.getExclusiveAreaNestingOrders()[0]
        assert order.getShortName() == "o1"
        assert order.getChecksum().getValue() == "12345"
        assert order.getTimestamp().getValue() == "2024-01-01T00:00:00Z"
        fragments = order.getShortNameFragments()
        assert len(fragments) == 1
        assert fragments[0].getRole().getValue() == "prefix"
        assert fragments[0].getFragment().getValue() == "PFX"


# ==================== BswModuleEntity call points and trigger refs ====================


class TestBswModuleEntityHandlers:
    """Exercise readBswModuleEntity orchestrator + sub-readers for call points,
    trigger refs, activation points, and managed mode groups."""

    def test_readBswModuleEntityManagedModeGroups_adds_refs(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        entity = behavior.createBswSchedulableEntity("e")
        element = _snip(
            "<MANAGED-MODE-GROUPS>"
            "<MODE-DECLARATION-GROUP-PROTOTYPE-REF-CONDITIONAL>"
            "<MODE-DECLARATION-GROUP-PROTOTYPE-REF DEST='MODE-DECLARATION-GROUP-PROTOTYPE'>/mg</MODE-DECLARATION-GROUP-PROTOTYPE-REF>"
            "</MODE-DECLARATION-GROUP-PROTOTYPE-REF-CONDITIONAL>"
            "</MANAGED-MODE-GROUPS>",
            root_tag="ENTITY",
        )
        parser.readBswModuleEntityManagedModeGroups(element, entity)
        assert len(entity.getManagedModeGroupRefs()) == 1

    def test_readBswModuleEntityManagedModeGroups_empty_no_op(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        entity = behavior.createBswSchedulableEntity("e")
        element = _snip(
            "<MANAGED-MODE-GROUPS>" "<MODE-DECLARATION-GROUP-PROTOTYPE-REF-CONDITIONAL></MODE-DECLARATION-GROUP-PROTOTYPE-REF-CONDITIONAL>" "</MANAGED-MODE-GROUPS>",
            root_tag="ENTITY",
        )
        parser.readBswModuleEntityManagedModeGroups(element, entity)
        assert len(entity.getManagedModeGroupRefs()) == 0

    def test_readBswModuleEntityAccessedModeGroups_adds_refs(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        entity = behavior.createBswSchedulableEntity("e")
        element = _snip(
            "<ACCESSED-MODE-GROUPS>"
            "<MODE-DECLARATION-GROUP-PROTOTYPE-REF-CONDITIONAL>"
            "<MODE-DECLARATION-GROUP-PROTOTYPE-REF DEST='MODE-DECLARATION-GROUP-PROTOTYPE'>/amg</MODE-DECLARATION-GROUP-PROTOTYPE-REF>"
            "</MODE-DECLARATION-GROUP-PROTOTYPE-REF-CONDITIONAL>"
            "</ACCESSED-MODE-GROUPS>",
            root_tag="ENTITY",
        )
        parser.readBswModuleEntityAccessedModeGroups(element, entity)
        assert len(entity.getAccessedModeGroupRefs()) == 1

    def test_readBswModuleEntityIssuedTriggerRefs_adds(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        entity = behavior.createBswSchedulableEntity("e")
        element = _snip(
            "<ISSUED-TRIGGERS>" "<TRIGGER-REF-CONDITIONAL>" "<TRIGGER-REF DEST='TRIGGER'>/t1</TRIGGER-REF>" "</TRIGGER-REF-CONDITIONAL>" "</ISSUED-TRIGGERS>",
            root_tag="ENTITY",
        )
        parser.readBswModuleEntityIssuedTriggerRefs(element, entity)
        assert len(entity.getIssuedTriggerRefs()) == 1

    def test_readBswModuleEntityActivationPointRefs_adds(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        entity = behavior.createBswSchedulableEntity("e")
        element = _snip(
            "<ACTIVATION-POINTS>"
            "<BSW-INTERNAL-TRIGGERING-POINT-REF-CONDITIONAL>"
            "<BSW-INTERNAL-TRIGGERING-POINT-REF DEST='BSW-INTERNAL-TRIGGERING-POINT'>/itp</BSW-INTERNAL-TRIGGERING-POINT-REF>"
            "</BSW-INTERNAL-TRIGGERING-POINT-REF-CONDITIONAL>"
            "</ACTIVATION-POINTS>",
            root_tag="ENTITY",
        )
        parser.readBswModuleEntityActivationPointRefs(element, entity)
        assert len(entity.getActivationPointRefs()) == 1

    def test_readBswModuleCallPoint_minimal(self, parser):
        from armodel.models import BswAsynchronousServerCallPoint

        point = BswAsynchronousServerCallPoint(parent=_autosar_root(), short_name="cp")
        element = _snip(
            "<SHORT-NAME>cp</SHORT-NAME>",
            root_tag="BSW-ASYNCHRONOUS-SERVER-CALL-POINT",
        )
        parser.readBswModuleCallPoint(element, point)
        assert point.getShortName() == "cp"

    def test_readBswAsynchronousServerCallPoint_sets_ref(self, parser):
        from armodel.models import BswAsynchronousServerCallPoint

        point = BswAsynchronousServerCallPoint(parent=_autosar_root(), short_name="cp")
        element = _snip(
            "<SHORT-NAME>cp</SHORT-NAME>" "<CALLED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/ent</CALLED-ENTRY-REF>",
            root_tag="BSW-ASYNCHRONOUS-SERVER-CALL-POINT",
        )
        parser.readBswAsynchronousServerCallPoint(element, point)
        assert point.getCalledEntryRef().getValue() == "/ent"

    def test_readBswSynchronousServerCallPoint_sets_ref(self, parser):
        from armodel.models import BswSynchronousServerCallPoint

        point = BswSynchronousServerCallPoint(parent=_autosar_root(), short_name="cp")
        element = _snip(
            "<SHORT-NAME>cp</SHORT-NAME>" "<CALLED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/ent</CALLED-ENTRY-REF>",
            root_tag="BSW-SYNCHRONOUS-SERVER-CALL-POINT",
        )
        parser.readBswSynchronousServerCallPoint(element, point)
        assert point.getCalledEntryRef().getValue() == "/ent"

    def test_readBswModuleEntityCallPoints_async(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        entity = behavior.createBswSchedulableEntity("e")
        element = _snip(
            "<CALL-POINTS>" "<BSW-ASYNCHRONOUS-SERVER-CALL-POINT><SHORT-NAME>acp</SHORT-NAME></BSW-ASYNCHRONOUS-SERVER-CALL-POINT>" "</CALL-POINTS>",
            root_tag="ENTITY",
        )
        parser.readBswModuleEntityCallPoints(element, entity)
        assert len(entity.getCallPoints()) == 1

    def test_readBswAsynchronousServerCallResultPoint_sets_ref(self, parser):
        from armodel.models import BswAsynchronousServerCallResultPoint

        point = BswAsynchronousServerCallResultPoint(parent=_autosar_root(), short_name="rp")
        element = _snip(
            "<SHORT-NAME>rp</SHORT-NAME>" "<ASYNCHRONOUS-SERVER-CALL-POINT-REF DEST='BSW-ASYNCHRONOUS-SERVER-CALL-POINT'>/acp</ASYNCHRONOUS-SERVER-CALL-POINT-REF>",
            root_tag="BSW-ASYNCHRONOUS-SERVER-CALL-RESULT-POINT",
        )
        parser.readBswAsynchronousServerCallResultPoint(element, point)
        assert point.getAsynchronousServerCallPointRef().getValue() == "/acp"
        assert point.getAsynchronousServerCallPointRef().getDest() == "BSW-ASYNCHRONOUS-SERVER-CALL-POINT"

    def test_readBswModuleEntityCallPoints_result_point(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        entity = behavior.createBswSchedulableEntity("e")
        element = _snip(
            "<CALL-POINTS>"
            "<BSW-ASYNCHRONOUS-SERVER-CALL-RESULT-POINT>"
            "<SHORT-NAME>rp</SHORT-NAME>"
            "<ASYNCHRONOUS-SERVER-CALL-POINT-REF DEST='BSW-ASYNCHRONOUS-SERVER-CALL-POINT'>/acp</ASYNCHRONOUS-SERVER-CALL-POINT-REF>"
            "</BSW-ASYNCHRONOUS-SERVER-CALL-RESULT-POINT>"
            "</CALL-POINTS>",
            root_tag="ENTITY",
        )
        parser.readBswModuleEntityCallPoints(element, entity)
        points = entity.getCallPoints()
        assert len(points) == 1
        assert points[0].getShortName() == "rp"
        assert points[0].getAsynchronousServerCallPointRef().getValue() == "/acp"

    def test_readBswModuleEntityCallPoints_sync(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        entity = behavior.createBswSchedulableEntity("e")
        element = _snip(
            "<CALL-POINTS>" "<BSW-SYNCHRONOUS-SERVER-CALL-POINT><SHORT-NAME>scp</SHORT-NAME></BSW-SYNCHRONOUS-SERVER-CALL-POINT>" "</CALL-POINTS>",
            root_tag="ENTITY",
        )
        parser.readBswModuleEntityCallPoints(element, entity)
        assert len(entity.getCallPoints()) == 1

    def test_readBswModuleEntityCallPoints_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        entity = behavior.createBswSchedulableEntity("e")
        element = _snip(
            "<CALL-POINTS><BAD/></CALL-POINTS>",
            root_tag="ENTITY",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswModuleEntityCallPoints(element, entity)
        assert any("Unsupported Call Point" in r.getMessage() for r in caplog.records)

    def test_readBswModuleEntity_full(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        # Build a BswInternalBehavior + entity via the model API so the entity
        # has a fully-resolved short-name path for IMPLEMENTED-ENTRY-REF.
        behavior = desc.createBswInternalBehavior("bh")
        entity = behavior.createBswSchedulableEntity("e")
        element = _snip(
            "<SHORT-NAME>e</SHORT-NAME>"
            "<IMPLEMENTED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/ent</IMPLEMENTED-ENTRY-REF>"
            "<CALL-POINTS>"
            "<BSW-SYNCHRONOUS-SERVER-CALL-POINT><SHORT-NAME>scp</SHORT-NAME></BSW-SYNCHRONOUS-SERVER-CALL-POINT>"
            "</CALL-POINTS>"
            "<DATA-RECEIVE-POINTS>"
            "<BSW-VARIABLE-ACCESS><SHORT-NAME>rp</SHORT-NAME></BSW-VARIABLE-ACCESS>"
            "</DATA-RECEIVE-POINTS>"
            "<DATA-SEND-POINTS>"
            "<BSW-VARIABLE-ACCESS><SHORT-NAME>sp</SHORT-NAME></BSW-VARIABLE-ACCESS>"
            "</DATA-SEND-POINTS>",
            root_tag="ENTITY",
        )
        parser.readBswModuleEntity(element, entity)
        assert entity.getImplementedEntryRef().getValue() == "/ent"
        assert len(entity.getCallPoints()) == 1
        assert len(entity.getDataReceivePoints()) == 1
        assert len(entity.getDataSendPoints()) == 1


# ==================== BswModuleCallPoint base helper (context limitation refs) ====================


class TestBswModuleCallPointHandlers:
    """Exercise the shared readBswModuleCallPoint helper that the concrete
    call point subclasses call for the BSW-MODULE-CALL-POINT element group."""

    def test_readBswModuleCallPoint_context_limitation_refs(self, parser):
        from armodel.models import BswDirectCallPoint

        point = BswDirectCallPoint(parent=_autosar_root(), short_name="cp")
        element = _snip(
            "<SHORT-NAME>cp</SHORT-NAME>"
            "<CONTEXT-LIMITATION-REFS>"
            "<CONTEXT-LIMITATION-REF DEST='BSW-DISTINGUISHED-PARTITION'>/pkg/part1</CONTEXT-LIMITATION-REF>"
            "<CONTEXT-LIMITATION-REF DEST='BSW-DISTINGUISHED-PARTITION'>/pkg/part2</CONTEXT-LIMITATION-REF>"
            "</CONTEXT-LIMITATION-REFS>",
            root_tag="BSW-DIRECT-CALL-POINT",
        )
        parser.readBswModuleCallPoint(element, point)
        refs = point.getContextLimitationRefs()
        assert len(refs) == 2
        assert refs[0].getValue() == "/pkg/part1"
        assert refs[0].getDest() == "BSW-DISTINGUISHED-PARTITION"
        assert refs[1].getValue() == "/pkg/part2"
        assert refs[1].getDest() == "BSW-DISTINGUISHED-PARTITION"

    def test_readBswModuleCallPoint_context_limitation_refs_empty_wrapper(self, parser):
        from armodel.models import BswDirectCallPoint

        point = BswDirectCallPoint(parent=_autosar_root(), short_name="cp")
        element = _snip(
            "<SHORT-NAME>cp</SHORT-NAME>" "<CONTEXT-LIMITATION-REFS/>",
            root_tag="BSW-DIRECT-CALL-POINT",
        )
        parser.readBswModuleCallPoint(element, point)
        assert point.getContextLimitationRefs() == []

    def test_readBswModuleCallPoint_variation_point(self, parser):
        from armodel.models import BswDirectCallPoint

        point = BswDirectCallPoint(parent=_autosar_root(), short_name="cp")
        element = _snip(
            "<SHORT-NAME>cp</SHORT-NAME>" "<VARIATION-POINT><SHORT-LABEL>vp1</SHORT-LABEL></VARIATION-POINT>",
            root_tag="BSW-DIRECT-CALL-POINT",
        )
        parser.readBswModuleCallPoint(element, point)
        assert point.getVariationPoint() is not None
        assert point.getVariationPoint().getShortLabel().getValue() == "vp1"


# ==================== BswDirectCallPoint (R23-11 Table 5.11) ====================


class TestBswDirectCallPointHandlers:
    """Exercise readBswDirectCallPoint and the BSW-DIRECT-CALL-POINT
    branch of the call point dispatch."""

    def test_readBswDirectCallPoint_sets_refs(self, parser):
        from armodel.models import BswDirectCallPoint

        point = BswDirectCallPoint(parent=_autosar_root(), short_name="cp")
        element = _snip(
            "<SHORT-NAME>cp</SHORT-NAME>"
            "<CALLED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/mod/Entry</CALLED-ENTRY-REF>"
            "<CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF DEST='EXCLUSIVE-AREA-NESTING-ORDER'>/mod/Nesting</CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF>",
            root_tag="BSW-DIRECT-CALL-POINT",
        )
        parser.readBswDirectCallPoint(element, point)
        assert point.getCalledEntryRef().getValue() == "/mod/Entry"
        assert point.getCalledEntryRef().getDest() == "BSW-MODULE-ENTRY"
        assert point.getCalledFromWithinExclusiveAreaRef().getValue() == "/mod/Nesting"
        assert point.getCalledFromWithinExclusiveAreaRef().getDest() == "EXCLUSIVE-AREA-NESTING-ORDER"

    def test_readBswDirectCallPoint_empty(self, parser):
        from armodel.models import BswDirectCallPoint

        point = BswDirectCallPoint(parent=_autosar_root(), short_name="cp")
        element = _snip("<SHORT-NAME>cp</SHORT-NAME>", root_tag="BSW-DIRECT-CALL-POINT")
        parser.readBswDirectCallPoint(element, point)
        assert point.getCalledEntryRef() is None
        assert point.getCalledFromWithinExclusiveAreaRef() is None

    def test_readBswModuleEntityCallPoints_direct_call_point_dispatch(self, parser):
        from armodel.models import BswDirectCallPoint, BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        entity = behavior.createBswSchedulableEntity("e")
        element = _snip(
            "<CALL-POINTS>" "<BSW-DIRECT-CALL-POINT>" "<SHORT-NAME>dcp</SHORT-NAME>" "<CALLED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/ent</CALLED-ENTRY-REF>" "</BSW-DIRECT-CALL-POINT>" "</CALL-POINTS>",
            root_tag="ENTITY",
        )
        parser.readBswModuleEntityCallPoints(element, entity)
        points = entity.getCallPoints()
        assert len(points) == 1
        assert isinstance(points[0], BswDirectCallPoint)
        assert points[0].getShortName() == "dcp"
        assert points[0].getCalledEntryRef().getValue() == "/ent"


# ==================== BswSynchronousServerCallPoint (R23-11 Table 5.12) ====================


class TestBswSynchronousServerCallPointHandlers:
    """Exercise readBswSynchronousServerCallPoint and the BSW-SYNCHRONOUS-SERVER-CALL-POINT
    branch of the call point dispatch."""

    def test_readBswSynchronousServerCallPoint_sets_refs(self, parser):
        from armodel.models import BswSynchronousServerCallPoint

        point = BswSynchronousServerCallPoint(parent=_autosar_root(), short_name="cp")
        element = _snip(
            "<SHORT-NAME>cp</SHORT-NAME>"
            "<CALLED-ENTRY-REF DEST='BSW-MODULE-CLIENT-SERVER-ENTRY'>/mod/Entry</CALLED-ENTRY-REF>"
            "<CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF DEST='EXCLUSIVE-AREA-NESTING-ORDER'>/mod/Nesting</CALLED-FROM-WITHIN-EXCLUSIVE-AREA-REF>",
            root_tag="BSW-SYNCHRONOUS-SERVER-CALL-POINT",
        )
        parser.readBswSynchronousServerCallPoint(element, point)
        assert point.getCalledEntryRef().getValue() == "/mod/Entry"
        assert point.getCalledEntryRef().getDest() == "BSW-MODULE-CLIENT-SERVER-ENTRY"
        assert point.getCalledFromWithinExclusiveAreaRef().getValue() == "/mod/Nesting"
        assert point.getCalledFromWithinExclusiveAreaRef().getDest() == "EXCLUSIVE-AREA-NESTING-ORDER"

    def test_readBswSynchronousServerCallPoint_empty(self, parser):
        from armodel.models import BswSynchronousServerCallPoint

        point = BswSynchronousServerCallPoint(parent=_autosar_root(), short_name="cp")
        element = _snip("<SHORT-NAME>cp</SHORT-NAME>", root_tag="BSW-SYNCHRONOUS-SERVER-CALL-POINT")
        parser.readBswSynchronousServerCallPoint(element, point)
        assert point.getCalledEntryRef() is None
        assert point.getCalledFromWithinExclusiveAreaRef() is None

    def test_readBswModuleEntityCallPoints_sync_server_call_point_dispatch(self, parser):
        from armodel.models import BswInternalBehavior, BswSynchronousServerCallPoint

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        entity = behavior.createBswSchedulableEntity("e")
        element = _snip(
            "<CALL-POINTS>"
            "<BSW-SYNCHRONOUS-SERVER-CALL-POINT>"
            "<SHORT-NAME>scp</SHORT-NAME>"
            "<CALLED-ENTRY-REF DEST='BSW-MODULE-CLIENT-SERVER-ENTRY'>/ent</CALLED-ENTRY-REF>"
            "</BSW-SYNCHRONOUS-SERVER-CALL-POINT>"
            "</CALL-POINTS>",
            root_tag="ENTITY",
        )
        parser.readBswModuleEntityCallPoints(element, entity)
        points = entity.getCallPoints()
        assert len(points) == 1
        assert isinstance(points[0], BswSynchronousServerCallPoint)
        assert points[0].getShortName() == "scp"
        assert points[0].getCalledEntryRef().getValue() == "/ent"


class TestBswInternalTriggeringPointHandlers:
    """Exercise readBswInternalTriggeringPoint SW-IMPL-POLICY and VARIATION-POINT coverage."""

    def test_readBswInternalTriggeringPoint_sets_policy(self, parser):
        from armodel.models import BswInternalTriggeringPoint

        point = BswInternalTriggeringPoint(parent=_autosar_root(), short_name="tp")
        element = _snip(
            "<SHORT-NAME>tp</SHORT-NAME>" "<SW-IMPL-POLICY>QUEUED</SW-IMPL-POLICY>",
            root_tag="BSW-INTERNAL-TRIGGERING-POINT",
        )
        parser.readBswInternalTriggeringPoint(element, point)
        assert point.getSwImplPolicy() is not None
        assert point.getSwImplPolicy().getValue() == "QUEUED"

    def test_readBswInternalTriggeringPoint_reads_variation_point(self, parser):
        from armodel.models import BswInternalTriggeringPoint

        point = BswInternalTriggeringPoint(parent=_autosar_root(), short_name="tp")
        element = _snip(
            "<SHORT-NAME>tp</SHORT-NAME>" "<VARIATION-POINT><SHORT-LABEL>lbl</SHORT-LABEL></VARIATION-POINT>",
            root_tag="BSW-INTERNAL-TRIGGERING-POINT",
        )
        parser.readBswInternalTriggeringPoint(element, point)
        assert point.getVariationPoint() is not None
        assert point.getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_readBswInternalTriggeringPoint_empty(self, parser):
        from armodel.models import BswInternalTriggeringPoint

        point = BswInternalTriggeringPoint(parent=_autosar_root(), short_name="tp")
        element = _snip("<SHORT-NAME>tp</SHORT-NAME>", root_tag="BSW-INTERNAL-TRIGGERING-POINT")
        parser.readBswInternalTriggeringPoint(element, point)
        assert point.getSwImplPolicy() is None
        assert point.getVariationPoint() is None


# ==================== BSW entities dispatch (Called/Schedulable/Interrupt) ====================


class TestBswEntityDispatch:
    """Exercise readBswCalledEntity, readBswSchedulableEntity,
    readBswInterruptEntity, and readBswInternalBehaviorEntities dispatch."""

    def test_readBswCalledEntity_minimal(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        behavior = desc.createBswInternalBehavior("bh")
        entity = behavior.createBswCalledEntity("ce")
        element = _snip(
            "<SHORT-NAME>ce</SHORT-NAME>" "<IMPLEMENTED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/ent</IMPLEMENTED-ENTRY-REF>",
            root_tag="BSW-CALLED-ENTITY",
        )
        parser.readBswCalledEntity(element, entity)
        assert entity.getImplementedEntryRef().getValue() == "/ent"

    def test_readBswSchedulableEntity_minimal(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        behavior = desc.createBswInternalBehavior("bh")
        entity = behavior.createBswSchedulableEntity("se")
        element = _snip(
            "<SHORT-NAME>se</SHORT-NAME>" "<IMPLEMENTED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/ent</IMPLEMENTED-ENTRY-REF>",
            root_tag="BSW-SCHEDULABLE-ENTITY",
        )
        parser.readBswSchedulableEntity(element, entity)
        assert entity.getImplementedEntryRef().getValue() == "/ent"

    def test_readBswInterruptEntity_sets_attrs(self, parser):
        from armodel.models import BswModuleDescription
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswInterruptCategory
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import String

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        behavior = desc.createBswInternalBehavior("bh")
        entity = behavior.createBswInterruptEntity("ie")
        element = _snip(
            "<SHORT-NAME>ie</SHORT-NAME>"
            "<IMPLEMENTED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/ent</IMPLEMENTED-ENTRY-REF>"
            "<INTERRUPT-CATEGORY>CAT-1</INTERRUPT-CATEGORY>"
            "<INTERRUPT-SOURCE>EXT</INTERRUPT-SOURCE>",
            root_tag="BSW-INTERRUPT-ENTITY",
        )
        parser.readBswInterruptEntity(element, entity)
        assert isinstance(entity.getInterruptCategory(), BswInterruptCategory)
        assert entity.getInterruptCategory().getValue() == BswInterruptCategory.CAT1
        assert isinstance(entity.getInterruptSource(), String)
        assert entity.getInterruptSource().getValue() == "EXT"

    def test_readBswInterruptEntity_category_cat2(self, parser):
        from armodel.models import BswModuleDescription
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswInterruptCategory

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        behavior = desc.createBswInternalBehavior("bh")
        entity = behavior.createBswInterruptEntity("ie")
        element = _snip(
            "<SHORT-NAME>ie</SHORT-NAME>" "<IMPLEMENTED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/ent</IMPLEMENTED-ENTRY-REF>" "<INTERRUPT-CATEGORY>CAT-2</INTERRUPT-CATEGORY>",
            root_tag="BSW-INTERRUPT-ENTITY",
        )
        parser.readBswInterruptEntity(element, entity)
        assert isinstance(entity.getInterruptCategory(), BswInterruptCategory)
        assert entity.getInterruptCategory().getValue() == BswInterruptCategory.CAT2

    def test_readBswInterruptEntity_empty(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        behavior = desc.createBswInternalBehavior("bh")
        entity = behavior.createBswInterruptEntity("ie")
        element = _snip(
            "<SHORT-NAME>ie</SHORT-NAME>" "<IMPLEMENTED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/ent</IMPLEMENTED-ENTRY-REF>",
            root_tag="BSW-INTERRUPT-ENTITY",
        )
        parser.readBswInterruptEntity(element, entity)
        assert entity.getInterruptCategory() is None
        assert entity.getInterruptSource() is None

    def test_readBswInterruptEntity_unsupported_category_warns(self, warning_parser, caplog):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        behavior = desc.createBswInternalBehavior("bh")
        entity = behavior.createBswInterruptEntity("ie")
        element = _snip(
            "<SHORT-NAME>ie</SHORT-NAME>" "<INTERRUPT-CATEGORY>BOGUS</INTERRUPT-CATEGORY>",
            root_tag="BSW-INTERRUPT-ENTITY",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswInterruptEntity(element, entity)
        assert any("Unsupported INTERRUPT-CATEGORY" in r.getMessage() for r in caplog.records)

    def test_readBswInternalBehaviorEntities_dispatches_all(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        behavior = desc.createBswInternalBehavior("bh")
        element = _snip(
            "<ENTITYS>"
            "<BSW-CALLED-ENTITY><SHORT-NAME>ce</SHORT-NAME>"
            "<IMPLEMENTED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/e1</IMPLEMENTED-ENTRY-REF>"
            "</BSW-CALLED-ENTITY>"
            "<BSW-SCHEDULABLE-ENTITY><SHORT-NAME>se</SHORT-NAME>"
            "<IMPLEMENTED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/e2</IMPLEMENTED-ENTRY-REF>"
            "</BSW-SCHEDULABLE-ENTITY>"
            "<BSW-INTERRUPT-ENTITY><SHORT-NAME>ie</SHORT-NAME>"
            "<IMPLEMENTED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/e3</IMPLEMENTED-ENTRY-REF>"
            "</BSW-INTERRUPT-ENTITY>"
            "</ENTITYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorEntities(element, behavior)
        assert len(behavior.getBswCalledEntities()) == 1
        assert len(behavior.getBswSchedulableEntities()) == 1
        assert len(behavior.getBswInterruptEntities()) == 1

    def test_readBswInternalBehaviorEntities_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<ENTITYS><BAD/></ENTITYS>",
            root_tag="BH",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswInternalBehaviorEntities(element, behavior)
        assert any("Unsupported BswModuleEntity" in r.getMessage() for r in caplog.records)

    def test_readBswInternalBehavior_scheduler_name_prefixes(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<SCHEDULER-NAME-PREFIXS>"
            "<BSW-SCHEDULER-NAME-PREFIX><SHORT-NAME>p1</SHORT-NAME><SYMBOL>SchM_pre_</SYMBOL></BSW-SCHEDULER-NAME-PREFIX>"
            "<BSW-SCHEDULER-NAME-PREFIX><SHORT-NAME>p2</SHORT-NAME></BSW-SCHEDULER-NAME-PREFIX>"
            "</SCHEDULER-NAME-PREFIXS>",
            root_tag="BH",
        )
        parser.readBswInternalBehavior(element, behavior)
        prefixes = behavior.getSchedulerNamePrefixes()
        assert len(prefixes) == 2
        assert prefixes[0].getShortName() == "p1"
        assert prefixes[0].getSymbol().getValue() == "SchM_pre_"
        assert prefixes[1].getSymbol() is None

    def test_readBswInternalBehavior_scheduler_name_prefixes_empty_wrapper(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<SCHEDULER-NAME-PREFIXS>" "</SCHEDULER-NAME-PREFIXS>",
            root_tag="BH",
        )
        parser.readBswInternalBehavior(element, behavior)
        assert behavior.getSchedulerNamePrefixes() == []

    def test_readBswInternalBehavior_distinguished_partitions(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<DISTINGUISHED-PARTITIONS>"
            "<BSW-DISTINGUISHED-PARTITION><SHORT-NAME>MASTER</SHORT-NAME></BSW-DISTINGUISHED-PARTITION>"
            "<BSW-DISTINGUISHED-PARTITION><SHORT-NAME>satellite</SHORT-NAME></BSW-DISTINGUISHED-PARTITION>"
            "</DISTINGUISHED-PARTITIONS>",
            root_tag="BH",
        )
        parser.readBswInternalBehavior(element, behavior)
        partitions = behavior.getDistinguishedPartitions()
        assert len(partitions) == 2
        assert partitions[0].getShortName() == "MASTER"
        assert partitions[1].getShortName() == "satellite"
        assert partitions[0].getParent() is behavior

    def test_readBswInternalBehavior_distinguished_partitions_empty_wrapper(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<DISTINGUISHED-PARTITIONS>" "</DISTINGUISHED-PARTITIONS>",
            root_tag="BH",
        )
        parser.readBswInternalBehavior(element, behavior)
        assert behavior.getDistinguishedPartitions() == []

    def test_readBswInternalBehaviorEvents_interrupt_event(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<EVENTS>" "<BSW-INTERRUPT-EVENT><SHORT-NAME>ie1</SHORT-NAME></BSW-INTERRUPT-EVENT>" "</EVENTS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorEvents(element, behavior)
        events = behavior.getBswEvents()
        assert len(events) == 1
        assert events[0].getShortName() == "ie1"

    def test_readBswInternalBehaviorEvents_os_task_execution_event(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<EVENTS>" "<BSW-OS-TASK-EXECUTION-EVENT><SHORT-NAME>ote1</SHORT-NAME></BSW-OS-TASK-EXECUTION-EVENT>" "</EVENTS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorEvents(element, behavior)
        events = behavior.getBswEvents()
        assert len(events) == 1
        assert events[0].getShortName() == "ote1"


# ==================== BSW Events ====================


class TestBswInternalBehaviorEventsDetailed:
    """Exercise readBswEvent, readBswScheduleEvent, all the BSW event types,
    and the readBswInternalBehaviorEvents dispatch."""

    def test_readBswEvent_sets_startsOnEventRef(self, parser):
        from armodel.models import BswModeSwitchEvent

        event = BswModeSwitchEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<STARTS-ON-EVENT-REF DEST='BSW-MODE-SENDER-POLICY'>/p</STARTS-ON-EVENT-REF>",
            root_tag="EV",
        )
        parser.readBswEvent(element, event)
        assert event.startsOnEventRef.getValue() == "/p"

    def test_readBswEvent_activation_reason_representation(self, parser):
        from armodel.models import BswModeSwitchEvent

        event = BswModeSwitchEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<ACTIVATION-REASON-REPRESENTATION-REF DEST='EXECUTABLE-ENTITY-ACTIVATION-REASON'>/ar</ACTIVATION-REASON-REPRESENTATION-REF>",
            root_tag="BSW-MODE-SWITCH-EVENT",
        )
        parser.readBswModeSwitchEvent(element, event)
        assert event.activationReasonRepresentationRef is not None
        assert event.activationReasonRepresentationRef.getValue() == "/ar"

    def test_readBswModeSwitchEvent_minimal(self, parser):
        from armodel.models import BswModeSwitchEvent

        event = BswModeSwitchEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<STARTS-ON-EVENT-REF DEST='X'>/p</STARTS-ON-EVENT-REF>",
            root_tag="BSW-MODE-SWITCH-EVENT",
        )
        parser.readBswModeSwitchEvent(element, event)
        assert event.startsOnEventRef.getValue() == "/p"

    def test_readBswModeSwitchEvent_activation_and_modes(self, parser):
        from armodel.models import BswModeSwitchEvent

        event = BswModeSwitchEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>"
            "<ACTIVATION>ON-TRANSITION</ACTIVATION>"
            "<MODE-IREFS>"
            "<MODE-IREF>"
            "<CONTEXT-MODE-DECLARATION-GROUP-REF DEST='MODE-DECLARATION-GROUP-PROTOTYPE'>/a</CONTEXT-MODE-DECLARATION-GROUP-REF>"
            "<TARGET-MODE-REF DEST='MODE-DECLARATION'>/b</TARGET-MODE-REF>"
            "</MODE-IREF>"
            "</MODE-IREFS>",
            root_tag="BSW-MODE-SWITCH-EVENT",
        )
        parser.readBswModeSwitchEvent(element, event)
        assert event.getActivation().getText() == "ON-TRANSITION"
        assert len(event.getModeIRefs()) == 1
        assert event.getModeIRefs()[0].getTargetModeRef().getValue() == "/b"

    def test_readBswTimingEvent_sets_period(self, parser):
        from armodel.models import BswTimingEvent

        event = BswTimingEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<PERIOD>0.1</PERIOD>",
            root_tag="BSW-TIMING-EVENT",
        )
        parser.readBswTimingEvent(element, event)
        assert event.getPeriod().getValue() == 0.1

    def test_readBswTimingEvent_missing_period_logs_warning(self, parser, caplog):
        from armodel.models import BswTimingEvent

        event = BswTimingEvent(parent=_autosar_root(), short_name="ev")
        element = _snip("<SHORT-NAME>ev</SHORT-NAME>", root_tag="BSW-TIMING-EVENT")
        with caplog.at_level(logging.WARNING):
            parser.readBswTimingEvent(element, event)
        assert event.getPeriod() is None
        assert any("invalid" in r.getMessage() for r in caplog.records)

    def test_readBswDataReceivedEvent_sets_dataRef(self, parser):
        from armodel.models import BswDataReceivedEvent

        event = BswDataReceivedEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<DATA-REF DEST='VARIABLE-DATA-PROTOTYPE'>/d</DATA-REF>",
            root_tag="BSW-DATA-RECEIVED-EVENT",
        )
        parser.readBswDataReceivedEvent(element, event)
        assert event.getDataRef().getValue() == "/d"

    def test_readBswDataReceivedEvent_data_ref_dest(self, parser):
        from armodel.models import BswDataReceivedEvent

        event = BswDataReceivedEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<DATA-REF DEST='VARIABLE-DATA-PROTOTYPE'>/d</DATA-REF>",
            root_tag="BSW-DATA-RECEIVED-EVENT",
        )
        parser.readBswDataReceivedEvent(element, event)
        assert event.getDataRef().getDest() == "VARIABLE-DATA-PROTOTYPE"

    def test_readBswDataReceivedEvent_absent_data_ref(self, parser):
        from armodel.models import BswDataReceivedEvent

        event = BswDataReceivedEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>",
            root_tag="BSW-DATA-RECEIVED-EVENT",
        )
        parser.readBswDataReceivedEvent(element, event)
        assert event.getDataRef() is None

    def test_readBswInternalTriggerOccurredEvent_sets_source_ref(self, parser):
        from armodel.models import BswInternalTriggerOccurredEvent

        event = BswInternalTriggerOccurredEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<EVENT-SOURCE-REF DEST='BSW-INTERNAL-TRIGGERING-POINT'>/s</EVENT-SOURCE-REF>",
            root_tag="BSW-INTERNAL-TRIGGER-OCCURRED-EVENT",
        )
        parser.readBswInternalTriggerOccurredEvent(element, event)
        assert event.getEventSourceRef().getValue() == "/s"

    def test_readBswInternalTriggerOccurredEvent_event_source_ref_dest(self, parser):
        from armodel.models import BswInternalTriggerOccurredEvent

        event = BswInternalTriggerOccurredEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<EVENT-SOURCE-REF DEST='BSW-INTERNAL-TRIGGERING-POINT'>/s</EVENT-SOURCE-REF>",
            root_tag="BSW-INTERNAL-TRIGGER-OCCURRED-EVENT",
        )
        parser.readBswInternalTriggerOccurredEvent(element, event)
        assert event.getEventSourceRef().getDest() == "BSW-INTERNAL-TRIGGERING-POINT"

    def test_readBswInternalTriggerOccurredEvent_absent_source_ref(self, parser):
        from armodel.models import BswInternalTriggerOccurredEvent

        event = BswInternalTriggerOccurredEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>",
            root_tag="BSW-INTERNAL-TRIGGER-OCCURRED-EVENT",
        )
        parser.readBswInternalTriggerOccurredEvent(element, event)
        assert event.getEventSourceRef() is None

    def test_readBswBackgroundEvent_minimal(self, parser):
        from armodel.models import BswBackgroundEvent

        event = BswBackgroundEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<STARTS-ON-EVENT-REF DEST='X'>/p</STARTS-ON-EVENT-REF>",
            root_tag="BSW-BACKGROUND-EVENT",
        )
        parser.readBswBackgroundEvent(element, event)
        assert event.startsOnEventRef.getValue() == "/p"

    def test_readBswExternalTriggerOccurredEvent_sets_trigger_ref(self, parser):
        from armodel.models import BswExternalTriggerOccurredEvent

        event = BswExternalTriggerOccurredEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<TRIGGER-REF DEST='TRIGGER'>/t</TRIGGER-REF>",
            root_tag="BSW-EXTERNAL-TRIGGER-OCCURRED-EVENT",
        )
        parser.readBswExternalTriggerOccurredEvent(element, event)
        assert event.getTriggerRef().getValue() == "/t"

    def test_readBswOperationInvokedEvent_sets_entry_ref(self, parser):
        from armodel.models import BswOperationInvokedEvent

        event = BswOperationInvokedEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<ENTRY-REF DEST='BSW-MODULE-CLIENT-SERVER-ENTRY'>/e</ENTRY-REF>",
            root_tag="BSW-OPERATION-INVOKED-EVENT",
        )
        parser.readBswOperationInvokedEvent(element, event)
        assert event.getEntryRef().getValue() == "/e"

    def test_readBswModeManagerErrorEvent_sets_mode_group_ref(self, parser):
        from armodel.models import BswModeManagerErrorEvent

        event = BswModeManagerErrorEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<MODE-GROUP-REF DEST='MODE-DECLARATION-GROUP-PROTOTYPE'>/mg</MODE-GROUP-REF>",
            root_tag="BSW-MODE-MANAGER-ERROR-EVENT",
        )
        parser.readBswModeManagerErrorEvent(element, event)
        assert event.getModeGroupRef().getValue() == "/mg"

    def test_readBswModeManagerErrorEvent_mode_group_ref_dest(self, parser):
        from armodel.models import BswModeManagerErrorEvent

        event = BswModeManagerErrorEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<MODE-GROUP-REF DEST='MODE-DECLARATION-GROUP-PROTOTYPE'>/mg</MODE-GROUP-REF>",
            root_tag="BSW-MODE-MANAGER-ERROR-EVENT",
        )
        parser.readBswModeManagerErrorEvent(element, event)
        assert event.getModeGroupRef().getDest() == "MODE-DECLARATION-GROUP-PROTOTYPE"

    def test_readBswModeManagerErrorEvent_absent_mode_group_ref(self, parser):
        from armodel.models import BswModeManagerErrorEvent

        event = BswModeManagerErrorEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>",
            root_tag="BSW-MODE-MANAGER-ERROR-EVENT",
        )
        parser.readBswModeManagerErrorEvent(element, event)
        assert event.getModeGroupRef() is None

    def test_readBswModeSwitchedAckEvent_sets_mode_group_ref(self, parser):
        from armodel.models import BswModeSwitchedAckEvent

        event = BswModeSwitchedAckEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<MODE-GROUP-REF DEST='MODE-DECLARATION-GROUP-PROTOTYPE'>/mg</MODE-GROUP-REF>",
            root_tag="BSW-MODE-SWITCHED-ACK-EVENT",
        )
        parser.readBswModeSwitchedAckEvent(element, event)
        assert event.getModeGroupRef().getValue() == "/mg"

    def test_readBswAsynchronousServerCallReturnsEvent_sets_event_source_ref(self, parser):
        from armodel.models import BswAsynchronousServerCallReturnsEvent

        event = BswAsynchronousServerCallReturnsEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<EVENT-SOURCE-REF DEST='BSW-ASYNCHRONOUS-SERVER-CALL-RESULT-POINT'>/cp</EVENT-SOURCE-REF>",
            root_tag="BSW-ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT",
        )
        parser.readBswAsynchronousServerCallReturnsEvent(element, event)
        assert event.getEventSourceRef().getValue() == "/cp"

    def test_readBswAsynchronousServerCallReturnsEvent_event_source_ref_dest(self, parser):
        from armodel.models import BswAsynchronousServerCallReturnsEvent

        event = BswAsynchronousServerCallReturnsEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>" "<EVENT-SOURCE-REF DEST='BSW-ASYNCHRONOUS-SERVER-CALL-RESULT-POINT'>/cp</EVENT-SOURCE-REF>",
            root_tag="BSW-ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT",
        )
        parser.readBswAsynchronousServerCallReturnsEvent(element, event)
        assert event.getEventSourceRef().getDest() == "BSW-ASYNCHRONOUS-SERVER-CALL-RESULT-POINT"

    def test_readBswAsynchronousServerCallReturnsEvent_absent_event_source_ref(self, parser):
        from armodel.models import BswAsynchronousServerCallReturnsEvent

        event = BswAsynchronousServerCallReturnsEvent(parent=_autosar_root(), short_name="ev")
        element = _snip(
            "<SHORT-NAME>ev</SHORT-NAME>",
            root_tag="BSW-ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT",
        )
        parser.readBswAsynchronousServerCallReturnsEvent(element, event)
        assert event.getEventSourceRef() is None

    def test_readBswInternalBehaviorEvents_dispatches_all_types(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        behavior = desc.createBswInternalBehavior("bh")
        element = _snip(
            "<EVENTS>"
            "<BSW-MODE-SWITCH-EVENT><SHORT-NAME>e1</SHORT-NAME></BSW-MODE-SWITCH-EVENT>"
            "<BSW-TIMING-EVENT><SHORT-NAME>e2</SHORT-NAME></BSW-TIMING-EVENT>"
            "<BSW-DATA-RECEIVED-EVENT><SHORT-NAME>e3</SHORT-NAME></BSW-DATA-RECEIVED-EVENT>"
            "<BSW-INTERNAL-TRIGGER-OCCURRED-EVENT><SHORT-NAME>e4</SHORT-NAME></BSW-INTERNAL-TRIGGER-OCCURRED-EVENT>"
            "<BSW-BACKGROUND-EVENT><SHORT-NAME>e5</SHORT-NAME></BSW-BACKGROUND-EVENT>"
            "<BSW-EXTERNAL-TRIGGER-OCCURRED-EVENT><SHORT-NAME>e6</SHORT-NAME></BSW-EXTERNAL-TRIGGER-OCCURRED-EVENT>"
            "<BSW-OPERATION-INVOKED-EVENT><SHORT-NAME>e7</SHORT-NAME></BSW-OPERATION-INVOKED-EVENT>"
            "<BSW-MODE-MANAGER-ERROR-EVENT><SHORT-NAME>e8</SHORT-NAME></BSW-MODE-MANAGER-ERROR-EVENT>"
            "<BSW-MODE-SWITCHED-ACK-EVENT><SHORT-NAME>e9</SHORT-NAME></BSW-MODE-SWITCHED-ACK-EVENT>"
            "<BSW-ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT><SHORT-NAME>e10</SHORT-NAME></BSW-ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT>"
            "</EVENTS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorEvents(element, behavior)
        assert len(behavior.getBswModeSwitchEvents()) == 1
        assert len(behavior.getBswTimingEvents()) == 1
        assert len(behavior.getBswDataReceivedEvents()) == 1
        assert len(behavior.getBswInternalTriggerOccurredEvents()) == 1
        assert len(behavior.getBswBackgroundEvents()) == 1
        assert len(behavior.getBswExternalTriggerOccurredEvents()) == 1
        assert len(behavior.getBswOperationInvokedEvents()) == 1
        assert len(behavior.getBswModeManagerErrorEvents()) == 1
        assert len(behavior.getBswModeSwitchedAckEvents()) == 1
        assert len(behavior.getBswAsynchronousServerCallReturnsEvents()) == 1

    def test_readBswInternalBehaviorEvents_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<EVENTS><BAD/></EVENTS>",
            root_tag="BH",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswInternalBehaviorEvents(element, behavior)
        assert any("Unsupported BswModuleEntity" in r.getMessage() for r in caplog.records)


# ==================== BSW Mode Sender Policy & Reception Policies ====================


class TestBswReceptionAndApiOptions:
    """Exercise readBswApiOptions, reception policies, internal triggering
    points, getBswModeSenderPolicy, and readBswInternalBehaviorModeSenderPolicy."""

    def test_getBswModeSenderPolicy_full(self, parser):

        element = _snip(
            "<ACK-REQUEST><TIMEOUT>2.5</TIMEOUT></ACK-REQUEST>"
            "<ENHANCED-MODE-API>true</ENHANCED-MODE-API>"
            "<PROVIDED-MODE-GROUP-REF DEST='MODE-DECLARATION-GROUP-PROTOTYPE'>/mg</PROVIDED-MODE-GROUP-REF>"
            "<QUEUE-LENGTH>3</QUEUE-LENGTH>",
            root_tag="BSW-MODE-SENDER-POLICY",
        )
        bsw_mode_sender_policy_obj = BswModeSenderPolicy()
        parser.readBswModeSenderPolicy(element, bsw_mode_sender_policy_obj)
        policy = bsw_mode_sender_policy_obj
        assert isinstance(policy, BswModeSenderPolicy)
        assert policy.getAckRequest() is not None
        assert policy.getAckRequest().getTimeout().getValue() == 2.5
        assert policy.getEnhancedModeApi().value is True
        assert policy.getProvidedModeGroupRef().getValue() == "/mg"
        assert policy.getQueueLength().getValue() == 3

    def test_getBswModeSwitchAckRequest_timeout_value(self, parser):
        from armodel.models import BswModeSwitchAckRequest
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import TimeValue

        element = _snip(
            "<ACK-REQUEST><TIMEOUT>2.5</TIMEOUT></ACK-REQUEST>",
            root_tag="BSW-MODE-SWITCH-ACK-REQUEST",
        )
        request = parser.readBswModeSwitchAckRequest(element, BswModeSwitchAckRequest())
        assert isinstance(request, BswModeSwitchAckRequest)
        assert isinstance(request.getTimeout(), TimeValue)
        assert request.getTimeout().getValue() == 2.5

    def test_getBswModeSwitchAckRequest_absent_returns_none(self, parser):
        element = _snip("", root_tag="BSW-MODE-SENDER-POLICY")
        assert parser.readBswModeSwitchAckRequest(element, BswModeSwitchAckRequest()) is None

    def test_readBswInternalBehaviorModeSenderPolicy_adds_policy(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<MODE-SENDER-POLICYS>"
            "<BSW-MODE-SENDER-POLICY>"
            "<PROVIDED-MODE-GROUP-REF DEST='X'>/mg</PROVIDED-MODE-GROUP-REF>"
            "<QUEUE-LENGTH>3</QUEUE-LENGTH>"
            "</BSW-MODE-SENDER-POLICY>"
            "</MODE-SENDER-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorModeSenderPolicy(element, behavior)
        assert len(behavior.getModeSenderPolicies()) == 1

    def test_readBswInternalBehaviorModeSenderPolicy_unsupported_raises(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<MODE-SENDER-POLICYS><BAD/></MODE-SENDER-POLICYS>",
            root_tag="BH",
        )
        with pytest.raises(Exception):
            parser.readBswInternalBehaviorModeSenderPolicy(element, behavior)

    def test_readBswInternalBehaviorModeSenderPolicy_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<MODE-SENDER-POLICYS><BAD/></MODE-SENDER-POLICYS>",
            root_tag="BH",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswInternalBehaviorModeSenderPolicy(element, behavior)
        assert any("Unsupported ModeSenderPolicy" in r.getMessage() for r in caplog.records)

    def test_readBswApiOptions_sets_enable_take_address(self, parser):
        from armodel.models import BswQueuedDataReceptionPolicy

        # Use concrete subclass (BswQueuedDataReceptionPolicy) since BswApiOptions is abstract.
        options = BswQueuedDataReceptionPolicy()
        element = _snip(
            "<ENABLE-TAKE-ADDRESS>true</ENABLE-TAKE-ADDRESS>",
            root_tag="OPTS",
        )
        parser.readBswApiOptions(element, options)
        assert options.getEnableTakeAddress().getValue() is True

    def test_readBswApiOptions_absent_element_leaves_none(self, parser):
        from armodel.models import BswQueuedDataReceptionPolicy

        options = BswQueuedDataReceptionPolicy()
        element = _snip("", root_tag="OPTS")
        parser.readBswApiOptions(element, options)
        assert options.getEnableTakeAddress() is None

    def test_readBswDataReceptionPolicy_sets_ref(self, parser):
        from armodel.models import BswQueuedDataReceptionPolicy

        # Use concrete subclass since BswDataReceptionPolicy is abstract.
        policy = BswQueuedDataReceptionPolicy()
        element = _snip(
            "<RECEIVED-DATA-REF DEST='VARIABLE-DATA-PROTOTYPE'>/d</RECEIVED-DATA-REF>",
            root_tag="P",
        )
        parser.readBswDataReceptionPolicy(element, policy)
        assert policy.getReceivedDataRef().getValue() == "/d"

    def test_readBswDataReceptionPolicy_sets_variation_point(self, parser):
        from armodel.models import BswQueuedDataReceptionPolicy

        policy = BswQueuedDataReceptionPolicy()
        element = _snip(
            "<RECEIVED-DATA-REF DEST='VARIABLE-DATA-PROTOTYPE'>/d</RECEIVED-DATA-REF>" "<VARIATION-POINT><SHORT-LABEL>lbl</SHORT-LABEL></VARIATION-POINT>",
            root_tag="P",
        )
        parser.readBswDataReceptionPolicy(element, policy)
        assert policy.getVariationPoint() is not None
        assert policy.getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_readBswDataReceptionPolicy_absent_variation_point_leaves_none(self, parser):
        from armodel.models import BswQueuedDataReceptionPolicy

        policy = BswQueuedDataReceptionPolicy()
        element = _snip(
            "<RECEIVED-DATA-REF DEST='VARIABLE-DATA-PROTOTYPE'>/d</RECEIVED-DATA-REF>",
            root_tag="P",
        )
        parser.readBswDataReceptionPolicy(element, policy)
        assert policy.getVariationPoint() is None

    def test_readBswQueuedDataReceptionPolicy_sets_queue_length(self, parser):
        from armodel.models import BswQueuedDataReceptionPolicy

        policy = BswQueuedDataReceptionPolicy()
        element = _snip(
            "<RECEIVED-DATA-REF DEST='VARIABLE-DATA-PROTOTYPE'>/d</RECEIVED-DATA-REF>" "<QUEUE-LENGTH>5</QUEUE-LENGTH>",
            root_tag="P",
        )
        parser.readBswQueuedDataReceptionPolicy(element, policy)
        assert policy.getQueueLength().getValue() == 5
        assert policy.getReceivedDataRef().getValue() == "/d"

    def test_readBswQueuedDataReceptionPolicy_absent_element_leaves_none(self, parser):
        from armodel.models import BswQueuedDataReceptionPolicy

        policy = BswQueuedDataReceptionPolicy()
        element = _snip("", root_tag="P")
        parser.readBswQueuedDataReceptionPolicy(element, policy)
        assert policy.getQueueLength() is None

    def test_readBswInternalBehaviorReceptionPolicies_adds(self, parser):
        from armodel.models import BswInternalBehavior, BswQueuedDataReceptionPolicy

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<RECEPTION-POLICYS>" "<BSW-QUEUED-DATA-RECEPTION-POLICY>" "<QUEUE-LENGTH>1</QUEUE-LENGTH>" "</BSW-QUEUED-DATA-RECEPTION-POLICY>" "</RECEPTION-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorReceptionPolicies(element, behavior)
        policies = behavior.getReceptionPolicies()
        assert len(policies) == 1
        assert isinstance(policies[0], BswQueuedDataReceptionPolicy)
        assert policies[0].getQueueLength().getValue() == 1

    def test_readBswInternalBehaviorReceptionPolicies_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<RECEPTION-POLICYS><BAD/></RECEPTION-POLICYS>",
            root_tag="BH",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswInternalBehaviorReceptionPolicies(element, behavior)
        assert any("Unsupported Reception Policies" in r.getMessage() for r in caplog.records)


class TestBswEntryRelationshipHandlers:
    """Exercise readBswEntryRelationship (FROM-REF / TO-REF / BSW-ENTRY-RELATIONSHIP-TYPE)."""

    def test_readBswEntryRelationship_sets_refs_and_type(self, parser):
        from armodel.models import BswEntryRelationship

        relationship = BswEntryRelationship()
        element = _snip(
            "<FROM-REF DEST='BSW-MODULE-ENTRY'>/mod/abstract</FROM-REF>"
            "<TO-REF DEST='BSW-MODULE-ENTRY'>/mod/concrete</TO-REF>"
            "<BSW-ENTRY-RELATIONSHIP-TYPE>DERIVED-FROM</BSW-ENTRY-RELATIONSHIP-TYPE>",
            root_tag="REL",
        )
        parser.readBswEntryRelationship(element, relationship)
        assert relationship.getFromRef().getValue() == "/mod/abstract"
        assert relationship.getToRef().getValue() == "/mod/concrete"
        assert relationship.getBswEntryRelationshipType() is not None
        assert relationship.getBswEntryRelationshipType().getValue() == "DERIVED-FROM"

    def test_readBswEntryRelationship_absent_leaves_none(self, parser):
        from armodel.models import BswEntryRelationship

        relationship = BswEntryRelationship()
        element = _snip("", root_tag="REL")
        parser.readBswEntryRelationship(element, relationship)
        assert relationship.getFromRef() is None
        assert relationship.getToRef() is None
        assert relationship.getBswEntryRelationshipType() is None


class TestBswModuleDependencyHandlers:
    """Exercise the BswModuleDependency wire format (TARGET-MODULE-REFS wrapper)."""

    def test_readBswModuleDescriptionBswModuleDependencies_wrapper_ref(self, parser):
        from armodel.models import BswModuleDependency, BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        element = _snip(
            "<BSW-MODULE-DEPENDENCYS>"
            "<BSW-MODULE-DEPENDENCY>"
            "<SHORT-NAME>dep</SHORT-NAME>"
            "<TARGET-MODULE-ID>7</TARGET-MODULE-ID>"
            "<TARGET-MODULE-REFS>"
            "<BSW-MODULE-DESCRIPTION-REF-CONDITIONAL>"
            "<BSW-MODULE-DESCRIPTION-REF DEST='BSW-MODULE-DESCRIPTION'>/mod/target</BSW-MODULE-DESCRIPTION-REF>"
            "</BSW-MODULE-DESCRIPTION-REF-CONDITIONAL>"
            "</TARGET-MODULE-REFS>"
            "</BSW-MODULE-DEPENDENCY>"
            "</BSW-MODULE-DEPENDENCYS>",
            root_tag="BSWM",
        )
        parser.readBswModuleDescriptionBswModuleDependencies(element, desc)
        dependencies = desc.getBswModuleDependencies()
        assert len(dependencies) == 1
        dependency = dependencies[0]
        assert isinstance(dependency, BswModuleDependency)
        assert dependency.getTargetModuleId().getValue() == 7
        assert dependency.getTargetModuleRef().getValue() == "/mod/target"
        assert dependency.getTargetModuleRef().getDest() == "BSW-MODULE-DESCRIPTION"


class TestBswEntryRelationshipSetHandlers:
    """Exercise readBswEntryRelationshipSet (wrapper + relationship items)."""

    def test_readBswEntryRelationshipSet_adds_relationships(self, parser):
        from armodel.models import BswEntryRelationshipSet

        entry_set = BswEntryRelationshipSet(parent=_autosar_root(), short_name="set")
        element = _snip(
            "<BSW-ENTRY-RELATIONSHIPS>"
            "<BSW-ENTRY-RELATIONSHIP>"
            "<FROM-REF DEST='BSW-MODULE-ENTRY'>/mod/abstract</FROM-REF>"
            "<TO-REF DEST='BSW-MODULE-ENTRY'>/mod/concrete</TO-REF>"
            "<BSW-ENTRY-RELATIONSHIP-TYPE>DERIVED-FROM</BSW-ENTRY-RELATIONSHIP-TYPE>"
            "</BSW-ENTRY-RELATIONSHIP>"
            "</BSW-ENTRY-RELATIONSHIPS>",
            root_tag="SET",
        )
        parser.readBswEntryRelationshipSet(element, entry_set)
        relationships = entry_set.getBswEntryRelationships()
        assert len(relationships) == 1
        assert relationships[0].getFromRef().getValue() == "/mod/abstract"
        assert relationships[0].getToRef().getValue() == "/mod/concrete"
        assert relationships[0].getBswEntryRelationshipType().getValue() == "DERIVED-FROM"

    def test_readBswEntryRelationshipSet_absent_wrapper_leaves_empty(self, parser):
        from armodel.models import BswEntryRelationshipSet

        entry_set = BswEntryRelationshipSet(parent=_autosar_root(), short_name="set")
        element = _snip("", root_tag="SET")
        parser.readBswEntryRelationshipSet(element, entry_set)
        assert entry_set.getBswEntryRelationships() == []


class TestBswPerInstanceMemoryPolicyHandlers:
    """Exercise readBswPerInstanceMemoryPolicy and the BswInternalBehavior
    BSW-PER-INSTANCE-MEMORY-POLICYS wrapper."""

    def test_readBswPerInstanceMemoryPolicy_sets_ref(self, parser):
        from armodel.models import BswPerInstanceMemoryPolicy

        policy = BswPerInstanceMemoryPolicy()
        element = _snip(
            "<ENABLE-TAKE-ADDRESS>true</ENABLE-TAKE-ADDRESS>" "<AR-TYPED-PER-INSTANCE-MEMORY-REF DEST='VARIABLE-DATA-PROTOTYPE'>/d</AR-TYPED-PER-INSTANCE-MEMORY-REF>",
            root_tag="P",
        )
        parser.readBswPerInstanceMemoryPolicy(element, policy)
        assert policy.getEnableTakeAddress().value is True
        assert policy.getArTypedPerInstanceMemoryRef().getValue() == "/d"
        assert policy.getArTypedPerInstanceMemoryRef().getDest() == "VARIABLE-DATA-PROTOTYPE"

    def test_readBswInternalBehaviorBswPerInstanceMemoryPolicies_adds(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<BSW-PER-INSTANCE-MEMORY-POLICYS>"
            "<BSW-PER-INSTANCE-MEMORY-POLICY>"
            "<AR-TYPED-PER-INSTANCE-MEMORY-REF DEST='VARIABLE-DATA-PROTOTYPE'>/mem</AR-TYPED-PER-INSTANCE-MEMORY-REF>"
            "</BSW-PER-INSTANCE-MEMORY-POLICY>"
            "</BSW-PER-INSTANCE-MEMORY-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorBswPerInstanceMemoryPolicies(element, behavior)
        policies = behavior.getBswPerInstanceMemoryPolicies()
        assert len(policies) == 1
        assert policies[0].getArTypedPerInstanceMemoryRef().getValue() == "/mem"

    def test_readBswInternalBehaviorBswPerInstanceMemoryPolicies_reads_variation_point(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<BSW-PER-INSTANCE-MEMORY-POLICYS>"
            "<BSW-PER-INSTANCE-MEMORY-POLICY>"
            "<AR-TYPED-PER-INSTANCE-MEMORY-REF DEST='VARIABLE-DATA-PROTOTYPE'>/mem</AR-TYPED-PER-INSTANCE-MEMORY-REF>"
            "<VARIATION-POINT><SHORT-LABEL>lbl</SHORT-LABEL></VARIATION-POINT>"
            "</BSW-PER-INSTANCE-MEMORY-POLICY>"
            "</BSW-PER-INSTANCE-MEMORY-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorBswPerInstanceMemoryPolicies(element, behavior)
        policy = behavior.getBswPerInstanceMemoryPolicies()[0]
        assert policy.getVariationPoint() is not None
        assert policy.getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_readBswInternalBehaviorBswPerInstanceMemoryPolicies_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<BSW-PER-INSTANCE-MEMORY-POLICYS><BAD/></BSW-PER-INSTANCE-MEMORY-POLICYS>",
            root_tag="BH",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswInternalBehaviorBswPerInstanceMemoryPolicies(element, behavior)
        assert any("Unsupported Per Instance Memory Policies" in r.getMessage() for r in caplog.records)


class TestBswClientPolicyHandlers:
    """Exercise readBswClientPolicy and the BswInternalBehavior CLIENT-POLICYS wrapper."""

    def test_readBswClientPolicy_sets_ref(self, parser):
        from armodel.models import BswClientPolicy

        policy = BswClientPolicy()
        element = _snip(
            "<ENABLE-TAKE-ADDRESS>true</ENABLE-TAKE-ADDRESS>" "<REQUIRED-CLIENT-SERVER-ENTRY-REF DEST='BSW-MODULE-CLIENT-SERVER-ENTRY'>/d</REQUIRED-CLIENT-SERVER-ENTRY-REF>",
            root_tag="P",
        )
        parser.readBswClientPolicy(element, policy)
        assert policy.getEnableTakeAddress().value is True
        assert policy.getRequiredClientServerEntryRef().getValue() == "/d"
        assert policy.getRequiredClientServerEntryRef().getDest() == "BSW-MODULE-CLIENT-SERVER-ENTRY"

    def test_readBswInternalBehaviorClientPolicies_adds(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<CLIENT-POLICYS>"
            "<BSW-CLIENT-POLICY>"
            "<REQUIRED-CLIENT-SERVER-ENTRY-REF DEST='BSW-MODULE-CLIENT-SERVER-ENTRY'>/cs</REQUIRED-CLIENT-SERVER-ENTRY-REF>"
            "</BSW-CLIENT-POLICY>"
            "</CLIENT-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorClientPolicies(element, behavior)
        policies = behavior.getClientPolicies()
        assert len(policies) == 1
        assert policies[0].getRequiredClientServerEntryRef().getValue() == "/cs"

    def test_readBswInternalBehaviorClientPolicies_reads_variation_point(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<CLIENT-POLICYS>"
            "<BSW-CLIENT-POLICY>"
            "<REQUIRED-CLIENT-SERVER-ENTRY-REF DEST='BSW-MODULE-CLIENT-SERVER-ENTRY'>/cs</REQUIRED-CLIENT-SERVER-ENTRY-REF>"
            "<VARIATION-POINT><SHORT-LABEL>lbl</SHORT-LABEL></VARIATION-POINT>"
            "</BSW-CLIENT-POLICY>"
            "</CLIENT-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorClientPolicies(element, behavior)
        policy = behavior.getClientPolicies()[0]
        assert policy.getVariationPoint() is not None
        assert policy.getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_readBswInternalBehaviorClientPolicies_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<CLIENT-POLICYS><BAD/></CLIENT-POLICYS>",
            root_tag="BH",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswInternalBehaviorClientPolicies(element, behavior)
        assert any("Unsupported Client Policies" in r.getMessage() for r in caplog.records)


class TestBswInternalTriggeringPointPolicyHandlers:
    """Exercise readBswInternalTriggeringPointPolicy and the BswInternalBehavior
    INTERNAL-TRIGGERING-POINT-POLICYS wrapper."""

    def test_readBswInternalTriggeringPointPolicy_sets_ref(self, parser):
        from armodel.models import BswInternalTriggeringPointPolicy

        policy = BswInternalTriggeringPointPolicy()
        element = _snip(
            "<ENABLE-TAKE-ADDRESS>true</ENABLE-TAKE-ADDRESS>" "<BSW-INTERNAL-TRIGGERING-POINT-REF DEST='BSW-INTERNAL-TRIGGERING-POINT'>/d</BSW-INTERNAL-TRIGGERING-POINT-REF>",
            root_tag="P",
        )
        parser.readBswInternalTriggeringPointPolicy(element, policy)
        assert policy.getEnableTakeAddress().value is True
        assert policy.getBswInternalTriggeringPointRef().getValue() == "/d"
        assert policy.getBswInternalTriggeringPointRef().getDest() == "BSW-INTERNAL-TRIGGERING-POINT"

    def test_readBswInternalBehaviorInternalTriggeringPointPolicies_adds(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<INTERNAL-TRIGGERING-POINT-POLICYS>"
            "<BSW-INTERNAL-TRIGGERING-POINT-POLICY>"
            "<BSW-INTERNAL-TRIGGERING-POINT-REF DEST='BSW-INTERNAL-TRIGGERING-POINT'>/itp</BSW-INTERNAL-TRIGGERING-POINT-REF>"
            "</BSW-INTERNAL-TRIGGERING-POINT-POLICY>"
            "</INTERNAL-TRIGGERING-POINT-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorInternalTriggeringPointPolicies(element, behavior)
        policies = behavior.getInternalTriggeringPointPolicies()
        assert len(policies) == 1
        assert policies[0].getBswInternalTriggeringPointRef().getValue() == "/itp"

    def test_readBswInternalBehaviorInternalTriggeringPointPolicies_reads_variation_point(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<INTERNAL-TRIGGERING-POINT-POLICYS>"
            "<BSW-INTERNAL-TRIGGERING-POINT-POLICY>"
            "<BSW-INTERNAL-TRIGGERING-POINT-REF DEST='BSW-INTERNAL-TRIGGERING-POINT'>/itp</BSW-INTERNAL-TRIGGERING-POINT-REF>"
            "<VARIATION-POINT><SHORT-LABEL>lbl</SHORT-LABEL></VARIATION-POINT>"
            "</BSW-INTERNAL-TRIGGERING-POINT-POLICY>"
            "</INTERNAL-TRIGGERING-POINT-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorInternalTriggeringPointPolicies(element, behavior)
        policy = behavior.getInternalTriggeringPointPolicies()[0]
        assert policy.getVariationPoint() is not None
        assert policy.getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_readBswInternalBehaviorInternalTriggeringPointPolicies_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<INTERNAL-TRIGGERING-POINT-POLICYS><BAD/></INTERNAL-TRIGGERING-POINT-POLICYS>",
            root_tag="BH",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswInternalBehaviorInternalTriggeringPointPolicies(element, behavior)
        assert any("Unsupported Internal Triggering Point Policies" in r.getMessage() for r in caplog.records)


class TestBswParameterPolicyHandlers:
    """Exercise readBswParameterPolicy and the BswInternalBehavior PARAMETER-POLICYS wrapper."""

    def test_readBswParameterPolicy_sets_ref(self, parser):
        from armodel.models import BswParameterPolicy

        policy = BswParameterPolicy()
        element = _snip(
            "<ENABLE-TAKE-ADDRESS>true</ENABLE-TAKE-ADDRESS>" "<PER-INSTANCE-PARAMETER-REF DEST='PARAMETER-DATA-PROTOTYPE'>/d</PER-INSTANCE-PARAMETER-REF>",
            root_tag="P",
        )
        parser.readBswParameterPolicy(element, policy)
        assert policy.getEnableTakeAddress().value is True
        assert policy.getPerInstanceParameterRef().getValue() == "/d"
        assert policy.getPerInstanceParameterRef().getDest() == "PARAMETER-DATA-PROTOTYPE"

    def test_readBswInternalBehaviorParameterPolicies_adds(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<PARAMETER-POLICYS>"
            "<BSW-PARAMETER-POLICY>"
            "<PER-INSTANCE-PARAMETER-REF DEST='PARAMETER-DATA-PROTOTYPE'>/pip</PER-INSTANCE-PARAMETER-REF>"
            "</BSW-PARAMETER-POLICY>"
            "</PARAMETER-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorParameterPolicies(element, behavior)
        policies = behavior.getParameterPolicies()
        assert len(policies) == 1
        assert policies[0].getPerInstanceParameterRef().getValue() == "/pip"

    def test_readBswInternalBehaviorParameterPolicies_reads_variation_point(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<PARAMETER-POLICYS>"
            "<BSW-PARAMETER-POLICY>"
            "<PER-INSTANCE-PARAMETER-REF DEST='PARAMETER-DATA-PROTOTYPE'>/pip</PER-INSTANCE-PARAMETER-REF>"
            "<VARIATION-POINT><SHORT-LABEL>lbl</SHORT-LABEL></VARIATION-POINT>"
            "</BSW-PARAMETER-POLICY>"
            "</PARAMETER-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorParameterPolicies(element, behavior)
        policy = behavior.getParameterPolicies()[0]
        assert policy.getVariationPoint() is not None
        assert policy.getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_readBswInternalBehaviorParameterPolicies_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<PARAMETER-POLICYS><BAD/></PARAMETER-POLICYS>",
            root_tag="BH",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswInternalBehaviorParameterPolicies(element, behavior)
        assert any("Unsupported Parameter Policies" in r.getMessage() for r in caplog.records)


class TestBswReleasedTriggerPolicyHandlers:
    """Exercise readBswReleasedTriggerPolicy and the BswInternalBehavior
    RELEASED-TRIGGER-POLICYS wrapper."""

    def test_readBswReleasedTriggerPolicy_sets_ref(self, parser):
        from armodel.models import BswReleasedTriggerPolicy

        policy = BswReleasedTriggerPolicy()
        element = _snip(
            "<ENABLE-TAKE-ADDRESS>true</ENABLE-TAKE-ADDRESS>" "<RELEASED-TRIGGER-REF DEST='TRIGGER'>/d</RELEASED-TRIGGER-REF>",
            root_tag="P",
        )
        parser.readBswReleasedTriggerPolicy(element, policy)
        assert policy.getEnableTakeAddress().value is True
        assert policy.getReleasedTriggerRef().getValue() == "/d"
        assert policy.getReleasedTriggerRef().getDest() == "TRIGGER"

    def test_readBswInternalBehaviorReleasedTriggerPolicies_adds(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<RELEASED-TRIGGER-POLICYS>"
            "<BSW-RELEASED-TRIGGER-POLICY>"
            "<RELEASED-TRIGGER-REF DEST='TRIGGER'>/trig</RELEASED-TRIGGER-REF>"
            "</BSW-RELEASED-TRIGGER-POLICY>"
            "</RELEASED-TRIGGER-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorReleasedTriggerPolicies(element, behavior)
        policies = behavior.getReleasedTriggerPolicies()
        assert len(policies) == 1
        assert policies[0].getReleasedTriggerRef().getValue() == "/trig"

    def test_readBswInternalBehaviorReleasedTriggerPolicies_reads_variation_point(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<RELEASED-TRIGGER-POLICYS>"
            "<BSW-RELEASED-TRIGGER-POLICY>"
            "<RELEASED-TRIGGER-REF DEST='TRIGGER'>/trig</RELEASED-TRIGGER-REF>"
            "<VARIATION-POINT><SHORT-LABEL>lbl</SHORT-LABEL></VARIATION-POINT>"
            "</BSW-RELEASED-TRIGGER-POLICY>"
            "</RELEASED-TRIGGER-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorReleasedTriggerPolicies(element, behavior)
        policy = behavior.getReleasedTriggerPolicies()[0]
        assert policy.getVariationPoint() is not None
        assert policy.getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_readBswInternalBehaviorReleasedTriggerPolicies_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<RELEASED-TRIGGER-POLICYS><BAD/></RELEASED-TRIGGER-POLICYS>",
            root_tag="BH",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswInternalBehaviorReleasedTriggerPolicies(element, behavior)
        assert any("Unsupported Released Trigger Policies" in r.getMessage() for r in caplog.records)


class TestBswDataSendPolicyHandlers:
    """Exercise readBswDataSendPolicy and the BswInternalBehavior SEND-POLICYS wrapper."""

    def test_readBswDataSendPolicy_sets_refs(self, parser):
        from armodel.models import BswDataSendPolicy

        policy = BswDataSendPolicy()
        element = _snip(
            "<ENABLE-TAKE-ADDRESS>true</ENABLE-TAKE-ADDRESS>"
            "<PROVIDED-DATA-REF DEST='VARIABLE-DATA-PROTOTYPE'>/d</PROVIDED-DATA-REF>"
            "<PROVIEDE-DATA-REF DEST='VARIABLE-DATA-PROTOTYPE'>/old</PROVIEDE-DATA-REF>",
            root_tag="P",
        )
        parser.readBswDataSendPolicy(element, policy)
        assert policy.getEnableTakeAddress().value is True
        assert policy.getProvidedDataRef().getValue() == "/d"
        assert policy.getProvidedDataRef().getDest() == "VARIABLE-DATA-PROTOTYPE"
        assert policy.getProviedeDataRef().getValue() == "/old"

    def test_readBswInternalBehaviorDataSendPolicies_adds(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<SEND-POLICYS>" "<BSW-DATA-SEND-POLICY>" "<PROVIDED-DATA-REF DEST='VARIABLE-DATA-PROTOTYPE'>/data</PROVIDED-DATA-REF>" "</BSW-DATA-SEND-POLICY>" "</SEND-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorDataSendPolicies(element, behavior)
        policies = behavior.getSendPolicies()
        assert len(policies) == 1
        assert policies[0].getProvidedDataRef().getValue() == "/data"

    def test_readBswInternalBehaviorDataSendPolicies_reads_variation_point(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<SEND-POLICYS>"
            "<BSW-DATA-SEND-POLICY>"
            "<PROVIDED-DATA-REF DEST='VARIABLE-DATA-PROTOTYPE'>/data</PROVIDED-DATA-REF>"
            "<VARIATION-POINT><SHORT-LABEL>lbl</SHORT-LABEL></VARIATION-POINT>"
            "</BSW-DATA-SEND-POLICY>"
            "</SEND-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorDataSendPolicies(element, behavior)
        policy = behavior.getSendPolicies()[0]
        assert policy.getVariationPoint() is not None
        assert policy.getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_readBswInternalBehaviorDataSendPolicies_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<SEND-POLICYS><BAD/></SEND-POLICYS>",
            root_tag="BH",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswInternalBehaviorDataSendPolicies(element, behavior)
        assert any("Unsupported Data Send Policies" in r.getMessage() for r in caplog.records)


class TestBswInternalBehaviorFullSyncHandlers:
    """Reader coverage for the BswInternalBehavior wrappers added in the 2026-09-17 full sync."""

    def test_readBswInternalBehaviorArTypedPerInstanceMemories(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<AR-TYPED-PER-INSTANCE-MEMORYS>" "<VARIABLE-DATA-PROTOTYPE><SHORT-NAME>mem</SHORT-NAME></VARIABLE-DATA-PROTOTYPE>" "</AR-TYPED-PER-INSTANCE-MEMORYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorArTypedPerInstanceMemories(element, behavior)
        memories = behavior.getArTypedPerInstanceMemories()
        assert len(memories) == 1
        assert memories[0].getShortName() == "mem"

    def test_readBswInternalBehaviorExclusiveAreaPolicies(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<EXCLUSIVE-AREA-POLICYS>"
            "<BSW-EXCLUSIVE-AREA-POLICY>"
            "<API-PRINCIPLE>perEntity</API-PRINCIPLE>"
            "<EXCLUSIVE-AREA-REF DEST='EXCLUSIVE-AREA'>/ea</EXCLUSIVE-AREA-REF>"
            "</BSW-EXCLUSIVE-AREA-POLICY>"
            "</EXCLUSIVE-AREA-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorExclusiveAreaPolicies(element, behavior)
        policies = behavior.getExclusiveAreaPolicies()
        assert len(policies) == 1
        assert policies[0].getApiPrinciple() is not None
        assert policies[0].getExclusiveAreaRef().getValue() == "/ea"

    def test_readBswInternalBehaviorIncludedDataTypeSets(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<INCLUDED-DATA-TYPE-SETS>" "<INCLUDED-DATA-TYPE-SET><LITERAL-PREFIX>pfx</LITERAL-PREFIX></INCLUDED-DATA-TYPE-SET>" "</INCLUDED-DATA-TYPE-SETS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorIncludedDataTypeSets(element, behavior)
        sets = behavior.getIncludedDataTypeSets()
        assert len(sets) == 1
        assert sets[0].getLiteralPrefix() is not None

    def test_readBswInternalBehaviorModeReceiverPolicies(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<MODE-RECEIVER-POLICYS>"
            "<BSW-MODE-RECEIVER-POLICY>"
            "<ENHANCED-MODE-API>true</ENHANCED-MODE-API>"
            "<REQUIRED-MODE-GROUP-REF DEST='MODE-DECLARATION-GROUP-PROTOTYPE'>/mg</REQUIRED-MODE-GROUP-REF>"
            "<SUPPORTS-ASYNCHRONOUS-MODE-SWITCH>false</SUPPORTS-ASYNCHRONOUS-MODE-SWITCH>"
            "</BSW-MODE-RECEIVER-POLICY>"
            "</MODE-RECEIVER-POLICYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorModeReceiverPolicies(element, behavior)
        policies = behavior.getModeReceiverPolicies()
        assert len(policies) == 1
        assert policies[0].getEnhancedModeApi().value is True
        assert policies[0].getRequiredModeGroupRef().getValue() == "/mg"
        assert policies[0].getSupportsAsynchronousModeSwitch().value is False

    def test_readBswInternalBehaviorPerInstanceParameters(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<PER-INSTANCE-PARAMETERS>" "<PARAMETER-DATA-PROTOTYPE><SHORT-NAME>pip</SHORT-NAME></PARAMETER-DATA-PROTOTYPE>" "</PER-INSTANCE-PARAMETERS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorPerInstanceParameters(element, behavior)
        parameters = behavior.getPerInstanceParameters()
        assert len(parameters) == 1
        assert parameters[0].getShortName() == "pip"

    def test_readBswInternalBehaviorTriggerDirectImplementations(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<TRIGGER-DIRECT-IMPLEMENTATIONS>"
            "<BSW-TRIGGER-DIRECT-IMPLEMENTATION>"
            "<CAT-2-ISR>isr1</CAT-2-ISR>"
            "<MASTERED-TRIGGER-REF DEST='TRIGGER'>/trig</MASTERED-TRIGGER-REF>"
            "<TASK>task1</TASK>"
            "</BSW-TRIGGER-DIRECT-IMPLEMENTATION>"
            "</TRIGGER-DIRECT-IMPLEMENTATIONS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorTriggerDirectImplementations(element, behavior)
        implementations = behavior.getTriggerDirectImplementations()
        assert len(implementations) == 1
        assert implementations[0].getCat2Isr().getValue() == "isr1"
        assert implementations[0].getMasteredTriggerRef().getValue() == "/trig"
        assert implementations[0].getTask().getValue() == "task1"

    def test_readBswInternalBehaviorVariationPointProxies(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<VARIATION-POINT-PROXYS>" "<VARIATION-POINT-PROXY><SHORT-NAME>vpx</SHORT-NAME></VARIATION-POINT-PROXY>" "</VARIATION-POINT-PROXYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorVariationPointProxies(element, behavior)
        proxies = behavior.getVariationPointProxies()
        assert len(proxies) == 1
        assert proxies[0].getShortName() == "vpx"


# ==================== BswInternalTriggeringPoint & BswInternalBehavior orchestrator ====================


class TestBswInternalBehaviorOrchestrator:
    """Exercise readBswInternalTriggeringPoint, internal triggering points
    collection, and the full readBswInternalBehavior orchestrator."""

    def test_readBswInternalTriggeringPoint_minimal(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        behavior = desc.createBswInternalBehavior("bh")
        point = behavior.createBswInternalTriggeringPoint("tp")
        element = _snip(
            "<SHORT-NAME>tp</SHORT-NAME>",
            root_tag="BSW-INTERNAL-TRIGGERING-POINT",
        )
        parser.readBswInternalTriggeringPoint(element, point)
        assert point.getShortName() == "tp"

    def test_readBswInternalBehaviorInternalTriggeringPoints_creates(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        behavior = desc.createBswInternalBehavior("bh")
        element = _snip(
            "<INTERNAL-TRIGGERING-POINTS>" "<BSW-INTERNAL-TRIGGERING-POINT><SHORT-NAME>tp</SHORT-NAME></BSW-INTERNAL-TRIGGERING-POINT>" "</INTERNAL-TRIGGERING-POINTS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorInternalTriggeringPoints(element, behavior)
        assert len(behavior.getInternalTriggeringPoints()) == 1

    def test_readBswInternalBehaviorInternalTriggeringPoints_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<INTERNAL-TRIGGERING-POINTS><BAD/></INTERNAL-TRIGGERING-POINTS>",
            root_tag="BH",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswInternalBehaviorInternalTriggeringPoints(element, behavior)
        assert any("Unsupported Internal Triggering Points" in r.getMessage() for r in caplog.records)

    def test_readBswInternalBehavior_full(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="bswm")
        behavior = desc.createBswInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>"
            "<ENTITYS>"
            "<BSW-SCHEDULABLE-ENTITY><SHORT-NAME>se</SHORT-NAME>"
            "<IMPLEMENTED-ENTRY-REF DEST='BSW-MODULE-ENTRY'>/e</IMPLEMENTED-ENTRY-REF>"
            "</BSW-SCHEDULABLE-ENTITY>"
            "</ENTITYS>"
            "<EVENTS>"
            "<BSW-TIMING-EVENT><SHORT-NAME>te</SHORT-NAME><PERIOD>0.5</PERIOD></BSW-TIMING-EVENT>"
            "</EVENTS>"
            "<MODE-SENDER-POLICYS>"
            "<BSW-MODE-SENDER-POLICY>"
            "<PROVIDED-MODE-GROUP-REF DEST='X'>/mg</PROVIDED-MODE-GROUP-REF>"
            "<QUEUE-LENGTH>3</QUEUE-LENGTH>"
            "</BSW-MODE-SENDER-POLICY>"
            "</MODE-SENDER-POLICYS>",
            root_tag="BSW-INTERNAL-BEHAVIOR",
        )
        parser.readBswInternalBehavior(element, behavior)
        assert len(behavior.getBswSchedulableEntities()) == 1
        assert len(behavior.getBswTimingEvents()) == 1
        assert len(behavior.getModeSenderPolicies()) == 1


# ==================== BswServiceDependency ====================


class TestBswServiceDependencyHandlers:
    """Exercise readBswServiceDependency and readBswInternalBehaviorServiceDependencies."""

    def test_readBswServiceDependency_full(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency

        dependency = BswServiceDependency()
        element = _snip(
            "<IDENT><SHORT-NAME>ident</SHORT-NAME></IDENT>"
            "<ASSIGNED-DATAS>"
            "<ROLE-BASED-DATA-ASSIGNMENT><ROLE>theRole</ROLE></ROLE-BASED-DATA-ASSIGNMENT>"
            "</ASSIGNED-DATAS>"
            "<ASSIGNED-ENTRY-ROLES>"
            "<ROLE-BASED-BSW-MODULE-ENTRY-ASSIGNMENT><ROLE>errorNotification</ROLE></ROLE-BASED-BSW-MODULE-ENTRY-ASSIGNMENT>"
            "</ASSIGNED-ENTRY-ROLES>"
            "<SERVICE-NEEDS>"
            "<BSW-MGR-NEEDS><SHORT-NAME>needs</SHORT-NAME></BSW-MGR-NEEDS>"
            "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        assert dependency.getIdent().getShortName() == "ident"
        assert dependency.getAssignedData()[0].getRole().getValue() == "theRole"
        assert dependency.getAssignedEntryRoles()[0].getRole().getValue() == "errorNotification"
        assert dependency.getServiceNeeds().getShortName() == "needs"

    def test_readBswServiceDependency_com_mgr_needs(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>" "<COM-MGR-USER-NEEDS><SHORT-NAME>needs</SHORT-NAME><MAX-COMM-MODE>FULL</MAX-COMM-MODE></COM-MGR-USER-NEEDS>" "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert needs.getShortName() == "needs"
        assert needs.getMaxCommMode().getValue() == "FULL"

    def test_readBswServiceDependency_io_control_needs(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>"
            "<DIAGNOSTIC-IO-CONTROL-NEEDS><SHORT-NAME>needs</SHORT-NAME><FREEZE-CURRENT-STATE-SUPPORTED>true</FREEZE-CURRENT-STATE-SUPPORTED></DIAGNOSTIC-IO-CONTROL-NEEDS>"
            "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert needs.getShortName() == "needs"
        assert needs.getFreezeCurrentStateSupported().getValue() is True

    def test_readBswServiceDependency_no_ident(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency

        dependency = BswServiceDependency()
        element = _snip("", root_tag="BSW-SERVICE-DEPENDENCY")

        parser.readBswServiceDependency(element, dependency)

        assert dependency.getIdent() is None
        assert dependency.getAssignedData() == []
        assert dependency.getAssignedEntryRoles() == []
        assert dependency.getServiceNeeds() is None

    def test_readBswServiceDependency_diagnostic_enable_condition_needs(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>"
            "<DIAGNOSTIC-ENABLE-CONDITION-NEEDS><SHORT-NAME>needs</SHORT-NAME><INITIAL-STATUS>EVENT-ACCEPTANCE-ENABLED</INITIAL-STATUS></DIAGNOSTIC-ENABLE-CONDITION-NEEDS>"
            "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert needs.getShortName() == "needs"
        assert needs.getInitialStatus().getValue() == "EVENT-ACCEPTANCE-ENABLED"

    def test_readBswServiceDependency_diagnostic_operation_cycle_needs(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>" "<DIAGNOSTIC-OPERATION-CYCLE-NEEDS><SHORT-NAME>needs</SHORT-NAME><OPERATION-CYCLE>POWER</OPERATION-CYCLE></DIAGNOSTIC-OPERATION-CYCLE-NEEDS>" "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert needs.getShortName() == "needs"
        assert needs.getOperationCycle().getValue() == "POWER"

    def test_readBswServiceDependency_diagnostic_storage_condition_needs(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>"
            "<DIAGNOSTIC-STORAGE-CONDITION-NEEDS><SHORT-NAME>needs</SHORT-NAME><INITIAL-STATUS>EVENT-STORAGE-DISABLED</INITIAL-STATUS></DIAGNOSTIC-STORAGE-CONDITION-NEEDS>"
            "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert needs.getShortName() == "needs"
        assert needs.getInitialStatus().getValue() == "EVENT-STORAGE-DISABLED"

    def test_readBswServiceDependency_indicator_status_needs(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>" "<INDICATOR-STATUS-NEEDS><SHORT-NAME>needs</SHORT-NAME><TYPE>AMBER-WARNING</TYPE></INDICATOR-STATUS-NEEDS>" "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert needs.getShortName() == "needs"
        assert needs.getType().getValue() == "AMBER-WARNING"

    def test_readBswServiceDependency_function_inhibition_availability_needs(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>"
            "<FUNCTION-INHIBITION-AVAILABILITY-NEEDS><SHORT-NAME>needs</SHORT-NAME>"
            "<CONTROLLED-FID-REF DEST='FUNCTION-INHIBITION-NEEDS'>/Fim/Controlled</CONTROLLED-FID-REF>"
            "</FUNCTION-INHIBITION-AVAILABILITY-NEEDS>"
            "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert needs.getShortName() == "needs"
        assert needs.getControlledFidRef().getValue() == "/Fim/Controlled"

    def test_readBswServiceDependency_obd_ratio_service_needs(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import ObdRatioServiceNeeds

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>"
            "<OBD-RATIO-SERVICE-NEEDS><SHORT-NAME>needs</SHORT-NAME>"
            "<CONNECTION-TYPE>observer</CONNECTION-TYPE>"
            "<RATE-BASED-MONITORED-EVENT-REF DEST='DIAGNOSTIC-EVENT-NEEDS'>/Ratio/MonitoredEvent</RATE-BASED-MONITORED-EVENT-REF>"
            "<USED-FID-REF DEST='FUNCTION-INHIBITION-NEEDS'>/Ratio/UsedFid</USED-FID-REF>"
            "</OBD-RATIO-SERVICE-NEEDS>"
            "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert isinstance(needs, ObdRatioServiceNeeds)
        assert needs.getShortName() == "needs"
        assert needs.getConnectionType().getValue() == "observer"
        assert needs.getRateBasedMonitoredEventRef().getValue() == "/Ratio/MonitoredEvent"
        assert needs.getRateBasedMonitoredEventRef().getDest() == "DIAGNOSTIC-EVENT-NEEDS"
        assert needs.getUsedFidRef().getValue() == "/Ratio/UsedFid"
        assert needs.getUsedFidRef().getDest() == "FUNCTION-INHIBITION-NEEDS"

    def test_readBswServiceDependency_obd_ratio_denominator_needs(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import ObdRatioDenominatorNeeds

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>"
            "<OBD-RATIO-DENOMINATOR-NEEDS><SHORT-NAME>needs</SHORT-NAME>"
            "<DIAG-REQUIREMENT>REQ-001</DIAG-REQUIREMENT>"
            "<SECURITY-ACCESS-LEVEL>2</SECURITY-ACCESS-LEVEL>"
            "<DENOMINATOR-CONDITION>evap</DENOMINATOR-CONDITION>"
            "</OBD-RATIO-DENOMINATOR-NEEDS>"
            "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert isinstance(needs, ObdRatioDenominatorNeeds)
        assert needs.getShortName() == "needs"
        assert needs.getDenominatorCondition().getValue() == "evap"
        assert needs.getDiagRequirement().getValue() == "REQ-001"
        assert needs.getSecurityAccessLevel().getValue() == 2

    def test_readBswServiceDependency_obd_ratio_denominator_needs_empty_wrapper(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import ObdRatioDenominatorNeeds

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>" "<OBD-RATIO-DENOMINATOR-NEEDS><SHORT-NAME>needs</SHORT-NAME>" "</OBD-RATIO-DENOMINATOR-NEEDS>" "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert isinstance(needs, ObdRatioDenominatorNeeds)
        assert needs.getShortName() == "needs"
        assert needs.getDenominatorCondition() is None
        assert needs.getDiagRequirement() is None
        assert needs.getSecurityAccessLevel() is None

    def test_readBswServiceDependency_do_ip_routing_activation_authentication_needs(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DoIpRoutingActivationAuthenticationNeeds

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>"
            "<DO-IP-ROUTING-ACTIVATION-AUTHENTICATION-NEEDS><SHORT-NAME>needs</SHORT-NAME>"
            "<DATA-LENGTH-REQUEST>4</DATA-LENGTH-REQUEST>"
            "<DATA-LENGTH-RESPONSE>8</DATA-LENGTH-RESPONSE>"
            "<ROUTING-ACTIVATION-TYPE>RA_0xE1</ROUTING-ACTIVATION-TYPE>"
            "</DO-IP-ROUTING-ACTIVATION-AUTHENTICATION-NEEDS>"
            "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert isinstance(needs, DoIpRoutingActivationAuthenticationNeeds)
        assert needs.getShortName() == "needs"
        assert needs.getDataLengthRequest().getValue() == 4
        assert needs.getDataLengthResponse().getValue() == 8
        assert needs.getRoutingActivationType().getValue() == "RA_0xE1"

    def test_readBswServiceDependency_do_ip_routing_activation_authentication_needs_empty_wrapper(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DoIpRoutingActivationAuthenticationNeeds

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>" "<DO-IP-ROUTING-ACTIVATION-AUTHENTICATION-NEEDS><SHORT-NAME>needs</SHORT-NAME>" "</DO-IP-ROUTING-ACTIVATION-AUTHENTICATION-NEEDS>" "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert isinstance(needs, DoIpRoutingActivationAuthenticationNeeds)
        assert needs.getShortName() == "needs"
        assert needs.getDataLengthRequest() is None
        assert needs.getDataLengthResponse() is None
        assert needs.getRoutingActivationType() is None

    def test_readBswServiceDependency_do_ip_routing_activation_confirmation_needs(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DoIpRoutingActivationConfirmationNeeds

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>"
            "<DO-IP-ROUTING-ACTIVATION-CONFIRMATION-NEEDS><SHORT-NAME>needs</SHORT-NAME>"
            "<DATA-LENGTH-REQUEST>4</DATA-LENGTH-REQUEST>"
            "<DATA-LENGTH-RESPONSE>8</DATA-LENGTH-RESPONSE>"
            "<ROUTING-ACTIVATION-TYPE>RA_0xE1</ROUTING-ACTIVATION-TYPE>"
            "</DO-IP-ROUTING-ACTIVATION-CONFIRMATION-NEEDS>"
            "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert isinstance(needs, DoIpRoutingActivationConfirmationNeeds)
        assert needs.getShortName() == "needs"
        assert needs.getDataLengthRequest().getValue() == 4
        assert needs.getDataLengthResponse().getValue() == 8
        assert needs.getRoutingActivationType().getValue() == "RA_0xE1"

    def test_readBswServiceDependency_do_ip_routing_activation_confirmation_needs_empty_wrapper(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DoIpRoutingActivationConfirmationNeeds

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>" "<DO-IP-ROUTING-ACTIVATION-CONFIRMATION-NEEDS><SHORT-NAME>needs</SHORT-NAME>" "</DO-IP-ROUTING-ACTIVATION-CONFIRMATION-NEEDS>" "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert isinstance(needs, DoIpRoutingActivationConfirmationNeeds)
        assert needs.getShortName() == "needs"
        assert needs.getDataLengthRequest() is None
        assert needs.getDataLengthResponse() is None
        assert needs.getRoutingActivationType() is None

    def test_readBswServiceDependency_secure_on_board_communication_needs(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import SecureOnBoardCommunicationNeeds

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>"
            "<SECURE-ON-BOARD-COMMUNICATION-NEEDS><SHORT-NAME>needs</SHORT-NAME>"
            "<VERIFICATION-STATUS-INDICATION-MODE>failureOnly</VERIFICATION-STATUS-INDICATION-MODE>"
            "</SECURE-ON-BOARD-COMMUNICATION-NEEDS>"
            "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert isinstance(needs, SecureOnBoardCommunicationNeeds)
        assert needs.getShortName() == "needs"
        assert needs.getVerificationStatusIndicationMode() is not None
        assert needs.getVerificationStatusIndicationMode().getValue() == "failureOnly"

    def test_readBswServiceDependency_secure_on_board_communication_needs_empty_wrapper(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import SecureOnBoardCommunicationNeeds

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>" "<SECURE-ON-BOARD-COMMUNICATION-NEEDS><SHORT-NAME>needs</SHORT-NAME>" "</SECURE-ON-BOARD-COMMUNICATION-NEEDS>" "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert isinstance(needs, SecureOnBoardCommunicationNeeds)
        assert needs.getShortName() == "needs"
        assert needs.getVerificationStatusIndicationMode() is None

    def test_readBswServiceDependency_ids_mgr_needs(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import IdsMgrNeeds

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>" "<IDS-MGR-NEEDS><SHORT-NAME>needs</SHORT-NAME>" "<USE-SMART-SENSOR-API>true</USE-SMART-SENSOR-API>" "</IDS-MGR-NEEDS>" "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert isinstance(needs, IdsMgrNeeds)
        assert needs.getShortName() == "needs"
        assert needs.getUseSmartSensorApi() is not None
        assert needs.getUseSmartSensorApi().getValue() is True

    def test_readBswServiceDependency_ids_mgr_needs_empty_wrapper(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import IdsMgrNeeds

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS>" "<IDS-MGR-NEEDS><SHORT-NAME>needs</SHORT-NAME>" "</IDS-MGR-NEEDS>" "</SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        needs = dependency.getServiceNeeds()
        assert isinstance(needs, IdsMgrNeeds)
        assert needs.getShortName() == "needs"
        assert needs.getUseSmartSensorApi() is None

    def test_readBswServiceDependency_symbolic_name_props(self, parser):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import SymbolicNameProps

        dependency = BswServiceDependency()
        element = _snip(
            "<SYMBOLIC-NAME-PROPS>" "<SHORT-NAME>symProps</SHORT-NAME>" "<SYMBOL>mySymbol</SYMBOL>" "</SYMBOLIC-NAME-PROPS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        parser.readBswServiceDependency(element, dependency)

        props = dependency.getSymbolicNameProps()
        assert isinstance(props, SymbolicNameProps)
        assert props.getShortName() == "symProps"
        assert props.getSymbol() is not None
        assert props.getSymbol().getValue() == "mySymbol"

    def test_readBswServiceDependency_unsupported_service_needs_warns(self, warning_parser, caplog):
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswServiceDependency

        dependency = BswServiceDependency()
        element = _snip(
            "<SERVICE-NEEDS><BAD/></SERVICE-NEEDS>",
            root_tag="BSW-SERVICE-DEPENDENCY",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswServiceDependency(element, dependency)
        assert any("Unsupported service needs" in r.getMessage() for r in caplog.records)

    def test_readBswInternalBehaviorServiceDependencies_creates(self, parser):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<SERVICE-DEPENDENCYS>" "<BSW-SERVICE-DEPENDENCY><IDENT><SHORT-NAME>ident</SHORT-NAME></IDENT></BSW-SERVICE-DEPENDENCY>" "</SERVICE-DEPENDENCYS>",
            root_tag="BH",
        )
        parser.readBswInternalBehaviorServiceDependencies(element, behavior)
        assert len(behavior.getServiceDependencies()) == 1
        assert behavior.getServiceDependencies()[0].getIdent().getShortName() == "ident"

    def test_readBswInternalBehaviorServiceDependencies_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import BswInternalBehavior

        behavior = BswInternalBehavior(parent=_autosar_root(), short_name="bh")
        element = _snip(
            "<SERVICE-DEPENDENCYS><BAD/></SERVICE-DEPENDENCYS>",
            root_tag="BH",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBswInternalBehaviorServiceDependencies(element, behavior)
        assert any("Unsupported Service Dependencies" in r.getMessage() for r in caplog.records)


# ==================== Trigger (released/required) ====================


class TestTriggerHandlers:
    """Exercise readTrigger via the released/required trigger paths."""

    def test_readTrigger_minimal(self, parser):
        from armodel.models import Trigger

        trigger = Trigger(parent=_autosar_root(), short_name="t")
        element = _snip(
            "<SHORT-NAME>t</SHORT-NAME>",
            root_tag="TRIGGER",
        )
        parser.readTrigger(element, trigger)
        assert trigger.getShortName() == "t"


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestBswInternalBehaviorIncludedModeDeclarationGroupSet:
    def test_readBswInternalBehavior_adds_group_set(self, parser):
        from armodel.models import BswModuleDescription

        desc = BswModuleDescription(parent=_autosar_root(), short_name="Bsw")
        behavior = desc.createBswInternalBehavior("Beh")
        element = _snip(
            "<INCLUDED-MODE-DECLARATION-GROUP-SETS>"
            "<INCLUDED-MODE-DECLARATION-GROUP-SET>"
            "<MODE-DECLARATION-GROUP-REFS>"
            '<MODE-DECLARATION-GROUP-REF DEST="MODE-DECLARATION-GROUP">/mdg</MODE-DECLARATION-GROUP-REF>'
            "</MODE-DECLARATION-GROUP-REFS>"
            "</INCLUDED-MODE-DECLARATION-GROUP-SET>"
            "</INCLUDED-MODE-DECLARATION-GROUP-SETS>"
        )
        parser.readBswInternalBehavior(element, behavior)
        assert len(behavior.getIncludedModeDeclarationGroupSets()) == 1


# ==================== ArtifactDescriptor / MemorySectionOptions / StackUsages (L1166, L1179-1180, L1209) ====================


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestEngineeringObjectHandler:
    def test_read_engineering_object(self, parser):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.EngineeringObject import AutosarEngineeringObject

        obj = AutosarEngineeringObject()
        element = _snip("<SHORT-LABEL>label</SHORT-LABEL>" "<CATEGORY>cat</CATEGORY>" "<DOMAIN>domain</DOMAIN>" "<REVISION-LABELS><REVISION-LABEL>1.0.0</REVISION-LABEL></REVISION-LABELS>")
        parser.readEngineeringObject(element, obj)
        assert obj.getShortLabel().getText() == "label"
        assert obj.getCategory().getText() == "cat"
        assert obj.getDomain().getText() == "domain"
        assert obj.getRevisionLabels()[0].getText() == "1.0.0"

    def test_read_engineering_object_optional_fields_missing(self, parser):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.EngineeringObject import AutosarEngineeringObject

        obj = AutosarEngineeringObject()
        parser.readEngineeringObject(_snip(""), obj)
        assert obj.getShortLabel() is None
        assert obj.getCategory() is None
        assert obj.getDomain() is None
        assert obj.getRevisionLabels() == []


class TestCodeAndResourceConsumption:
    def test_readArtifactDescriptor_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import Code

        code = Code(parent=_autosar_root(), short_name="Code")
        element = _snip("<ARTIFACT-DESCRIPTORS><BAD/></ARTIFACT-DESCRIPTORS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readArtifactDescriptors(element, code)
        assert any("Unsupported Artifact Descriptor" in r.getMessage() for r in caplog.records)

    def test_readMemorySectionOptions_adds_options(self, parser):
        from armodel.models import MemorySection

        section = MemorySection(parent=MagicMock(), short_name="Sec")
        element = _snip("<OPTIONS>" "<OPTION>OPT1</OPTION>" "<OPTION>OPT2</OPTION>" "</OPTIONS>")
        parser.readMemorySectionOptions(element, section)
        assert len(section.getOptions()) == 2

    def test_readStackUsages_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import SwcImplementation

        impl = SwcImplementation(parent=_autosar_root(), short_name="Impl")
        consumption = impl.createResourceConsumption("Rc")
        element = _snip("<STACK-USAGES><BAD/></STACK-USAGES>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readStackUsages(element, consumption)
        assert any("Unsupported Stack Usages" in r.getMessage() for r in caplog.records)


# ==================== RunnableEntity ModeSwitchPoints / Arguments (L1409, L1414-1416, L1429, L1437) ====================
