"""Tests for writer frame triggering and physical channel handlers."""

import xml.etree.cElementTree as ET
from unittest.mock import MagicMock

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (  # noqa: E501
    ARLiteral,
    Boolean,
    DateTime,
    Float,
    Identifier,
    Integer,
    PositiveInteger,
    RefType,
    String,
    TimeValue,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanCommunication import (  # noqa: E501
    CanFrameTriggering,
    CanXlFrameTriggeringProps,
    RxIdentifierRange,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanTopology import (  # noqa: E501
    CanClusterBusOffRecovery,
    CanPhysicalChannel,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetCommunication import (  # noqa: E501
    RuntimeAddressConfigurationEnum,
    SocketConnectionBundle,
    SocketConnectionIpduIdentifier,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import (  # noqa: E501  # noqa: E501
    DoIpEntity,
    EthernetPhysicalChannel,
    GenericTp,
    InfrastructureServices,
    Ipv6AddressSourceEnum,
    Ipv6Configuration,
    NetworkEndpoint,
    SdClientConfig,
    SdServerConfig,
    TcpTp,
    TpPort,
    UdpTp,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ObsoleteModel import (  # noqa: E501
    SocketConnection,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ServiceInstances import (  # noqa: E501
    ApplicationEndpoint,
    ConsumedEventGroup,
    ConsumedServiceInstance,
    EventHandler,
    InitialSdDelayConfig,
    ProvidedServiceInstance,
    RequestResponseDelay,
    SoAdConfig,
    SocketAddress,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Flexray.FlexrayCommunication import (  # noqa: E501
    FlexrayAbsolutelyScheduledTiming,
    FlexrayFrameTriggering,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Flexray.FlexrayTopology import (  # noqa: E501
    FlexrayCluster,
    FlexrayFifoConfiguration,
    FlexrayFifoRange,
    FlexrayPhysicalChannel,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinCommunication import (  # noqa: E501
    ApplicationEntry,
    LinEventTriggeredFrame,
    LinFrameTriggering,
    LinScheduleTable,
    LinSporadicFrame,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinTopology import LinCluster, LinPhysicalChannel
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ttcan.TtcanCommunication import TtcanAbsolutelyScheduledTiming
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (  # noqa: E501
    ByteOrderEnum,
    Frame,
    ISignalTriggering,
    PduTriggering,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreTopology import (  # noqa: E501
    CanCluster,
    CycleCounter,
    CycleRepetition,
)
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

_NS = "http://autosar.org/schema/r4.0"


def _snip(inner: str, root_tag: str = "ROOT") -> ET.Element:
    return ET.fromstring("<%s xmlns='%s'>%s</%s>" % (root_tag, _NS, inner, root_tag))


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


def _pkg():
    return AUTOSAR.getInstance().createARPackage("Pkg")


def _literal(text):
    lit = ARLiteral()
    lit.setValue(text)
    return lit


def _boolean(val):
    b = Boolean()
    b.setValue(val)
    return b


def _pos_int(text):
    val = PositiveInteger()
    val.setValue(text)
    return val


def _integer(text):
    val = Integer()
    val.setValue(text)
    return val


def _time(text):
    val = TimeValue()
    val.setValue(text)
    return val


def _float(text):
    val = Float()
    val.setValue(text)
    return val


def _ref(dest, value):
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _warning_writer():
    return ARXMLWriterR4_0_3(options={"warning": True})


class TestWriteFrameTriggering:
    def test_write_frame_triggering_empty(self, writer):
        pkg = _pkg()
        ft = CanFrameTriggering(pkg, "Ft")
        parent = _parent()
        writer.writeFrameTriggering(parent, ft)
        assert parent.find("SHORT-NAME") is not None

    def test_write_frame_triggering_empty_omits_wrappers(self, writer):
        pkg = _pkg()
        ft = CanFrameTriggering(pkg, "Ft")
        parent = _parent()
        writer.writeFrameTriggering(parent, ft)
        assert parent.find("FRAME-PORT-REFS") is None
        assert parent.find("PDU-TRIGGERINGS") is None

        NS = "http://autosar.org/schema/r4.0"
        xml_str = ET.tostring(parent).decode().replace("<PARENT>", '<PARENT xmlns="%s">' % NS, 1)
        namespaced = ET.fromstring(xml_str)
        reparsed = CanFrameTriggering(pkg, "Ft2")
        ARXMLParser().readFrameTriggering(namespaced, reparsed)
        assert reparsed.getFramePortRefs() == []
        assert reparsed.getPduTriggeringRefs() == []

    def test_write_frame_triggering_with_refs(self, writer):
        pkg = _pkg()
        ft = CanFrameTriggering(pkg, "Ft")
        ft.addFramePortRef(_ref("FRAME-PORT", "/fp1"))
        ft.addFramePortRef(_ref("FRAME-PORT", "/fp2"))
        ft.setFrameRef(_ref("FRAME", "/frame1"))
        ft.addPduTriggeringRef(_ref("PDU-TRIGGERING", "/pt1"))
        parent = _parent()
        writer.writeFrameTriggering(parent, ft)
        refs_tag = parent.find("FRAME-PORT-REFS")
        assert refs_tag is not None
        assert len(refs_tag.findall("FRAME-PORT-REF")) == 2
        assert parent.find("FRAME-REF") is not None
        trigs = parent.find("PDU-TRIGGERINGS")
        assert trigs is not None
        assert len(trigs.findall("PDU-TRIGGERING-REF-CONDITIONAL")) == 1

    def test_write_frame_triggering_roundtrip(self, writer):
        from armodel.parser.arxml_parser import ARXMLParser

        NS = "http://autosar.org/schema/r4.0"
        pkg = _pkg()
        ft = CanFrameTriggering(pkg, "Ft")
        ft.setFrameRef(_ref("FRAME", "/frame1"))
        ft.addFramePortRef(_ref("FRAME-PORT", "/fp1"))
        ft.addFramePortRef(_ref("FRAME-PORT", "/fp2"))
        ft.addPduTriggeringRef(_ref("PDU-TRIGGERING", "/pt1"))
        ft.addPduTriggeringRef(_ref("PDU-TRIGGERING", "/pt2"))

        parent = _parent()
        writer.writeCanFrameTriggering(parent, ft)
        xml_str = ET.tostring(parent).decode().replace("<PARENT>", '<PARENT xmlns="%s">' % NS, 1)
        namespaced = ET.fromstring(xml_str)

        reparsed = CanFrameTriggering(pkg, "Ft2")
        parser = ARXMLParser()
        ARXMLParser().readCanFrameTriggering(parser.find(namespaced, "CAN-FRAME-TRIGGERING"), reparsed)
        assert reparsed.getFrameRef().getValue() == "/frame1"
        ports = reparsed.getFramePortRefs()
        assert len(ports) == 2
        assert ports[0].getValue() == "/fp1"
        assert ports[1].getValue() == "/fp2"
        pts = reparsed.getPduTriggeringRefs()
        assert len(pts) == 2
        assert pts[0].getValue() == "/pt1"
        assert pts[1].getValue() == "/pt2"


class TestWriteCanFrameTriggering:
    def test_write_can_frame_triggering_full(self, writer):
        pkg = _pkg()
        ft = CanFrameTriggering(pkg, "CanFt")
        ft.setCanAddressingMode(_literal("STANDARD"))
        ft.setCanFrameRxBehavior(_literal("CAN-FD"))
        ft.setCanFrameTxBehavior(_literal("CAN-FD"))
        ft.setIdentifier(_pos_int("100"))
        rng = RxIdentifierRange()
        rng.setLowerCanId(_pos_int("10"))
        rng.setUpperCanId(_pos_int("20"))
        ft.setRxIdentifierRange(rng)
        parent = _parent()
        writer.writeCanFrameTriggering(parent, ft)
        cft = parent.find("CAN-FRAME-TRIGGERING")
        assert cft is not None
        assert cft.find("CAN-ADDRESSING-MODE").text == "STANDARD"
        assert cft.find("CAN-FD-FRAME-SUPPORT") is None
        assert cft.find("CAN-FRAME-RX-BEHAVIOR").text == "CAN-FD"
        assert cft.find("CAN-FRAME-TX-BEHAVIOR").text == "CAN-FD"
        assert cft.find("IDENTIFIER").text == "100"
        rng_tag = cft.find("RX-IDENTIFIER-RANGE")
        assert rng_tag is not None
        assert rng_tag.find("LOWER-CAN-ID").text == "10"
        assert rng_tag.find("UPPER-CAN-ID").text == "20"

    def test_roundtrip_can_frame_triggering_rx_identifier_range(self, writer):
        pkg = _pkg()
        ft = CanFrameTriggering(pkg, "CanFt")
        rng = RxIdentifierRange()
        rng.setLowerCanId(_pos_int("0x100"))
        rng.setUpperCanId(_pos_int("0x1FF"))
        ft.setRxIdentifierRange(rng)
        parent = _parent()
        writer.writeCanFrameTriggering(parent, ft)

        xml_str = ET.tostring(parent, encoding="unicode").replace("<PARENT>", "<PARENT xmlns='http://autosar.org/schema/r4.0'>", 1)
        parser = ARXMLParser()
        reloaded = CanFrameTriggering(pkg, "CanFt2")
        parser.readCanFrameTriggering(parser.find(ET.fromstring(xml_str), "CAN-FRAME-TRIGGERING"), reloaded)
        reloaded_rng = reloaded.getRxIdentifierRange()
        assert reloaded_rng is not None
        assert reloaded_rng.getLowerCanId().getValue() == 256
        assert reloaded_rng.getUpperCanId().getValue() == 511

    def test_roundtrip_rx_identifier_range_carries_arobject_st(self, writer):
        pkg = _pkg()
        ft = CanFrameTriggering(pkg, "CanFt")
        rng = RxIdentifierRange()
        checksum = String()
        checksum.setValue("511")
        rng.setChecksum(checksum)
        timestamp = DateTime()
        timestamp.setValue("2009-07-23T14:38:00+01:00")
        rng.setTimestamp(timestamp)
        ft.setRxIdentifierRange(rng)
        parent = _parent()
        writer.writeCanFrameTriggering(parent, ft)

        xml_str = ET.tostring(parent, encoding="unicode").replace("<PARENT>", "<PARENT xmlns='http://autosar.org/schema/r4.0'>", 1)
        parser = ARXMLParser()
        reloaded = CanFrameTriggering(pkg, "CanFt2")
        parser.readCanFrameTriggering(parser.find(ET.fromstring(xml_str), "CAN-FRAME-TRIGGERING"), reloaded)
        reloaded_rng = reloaded.getRxIdentifierRange()
        assert reloaded_rng is not None
        assert reloaded_rng.getChecksum().getValue() == "511"
        assert reloaded_rng.getTimestamp().getValue() == "2009-07-23T14:38:00+01:00"

    def test_roundtrip_rx_identifier_range_empty_wrapper(self, writer):
        pkg = _pkg()
        ft = CanFrameTriggering(pkg, "CanFt")
        ft.setRxIdentifierRange(RxIdentifierRange())
        parent = _parent()
        writer.writeCanFrameTriggering(parent, ft)
        cft = parent.find("CAN-FRAME-TRIGGERING")
        assert cft is not None
        rng_tag = cft.find("RX-IDENTIFIER-RANGE")
        assert rng_tag is not None

        xml_str = ET.tostring(parent, encoding="unicode").replace("<PARENT>", "<PARENT xmlns='http://autosar.org/schema/r4.0'>", 1)
        parser = ARXMLParser()
        reloaded = CanFrameTriggering(pkg, "CanFt2")
        parser.readCanFrameTriggering(parser.find(ET.fromstring(xml_str), "CAN-FRAME-TRIGGERING"), reloaded)
        reloaded_rng = reloaded.getRxIdentifierRange()
        assert reloaded_rng is not None
        assert reloaded_rng.getLowerCanId() is None
        assert reloaded_rng.getUpperCanId() is None

    def test_roundtrip_can_frame_triggering_full(self, writer):
        pkg = _pkg()
        ft = CanFrameTriggering(pkg, "CanFt")
        ft.setCanAddressingMode(_literal("STANDARD"))
        ft.setCanFrameRxBehavior(_literal("CAN-FD"))
        ft.setCanFrameTxBehavior(_literal("CAN-FD"))
        ft.setIdentifier(_pos_int("0x200"))
        ft.setJ1939requestable(_boolean("true"))
        ft.setRxMask(_pos_int("0x7FF"))
        ft.setTxMask(_pos_int("0x100"))
        timing = TtcanAbsolutelyScheduledTiming()
        ft.addAbsolutelyScheduledTiming(timing)
        props = CanXlFrameTriggeringProps()
        props.setPriorityId(_pos_int("5"))
        ft.setCanXlFrameTriggeringProps(props)
        parent = _parent()
        writer.writeCanFrameTriggering(parent, ft)

        xml_str = ET.tostring(parent, encoding="unicode").replace("<PARENT>", "<PARENT xmlns='http://autosar.org/schema/r4.0'>", 1)
        parser = ARXMLParser()
        reloaded = CanFrameTriggering(pkg, "CanFt2")
        parser.readCanFrameTriggering(parser.find(ET.fromstring(xml_str), "CAN-FRAME-TRIGGERING"), reloaded)
        assert reloaded.getCanAddressingMode().getValue() == "STANDARD"
        assert reloaded.getCanFrameRxBehavior().getValue() == "CAN-FD"
        assert reloaded.getCanFrameTxBehavior().getValue() == "CAN-FD"
        assert reloaded.getIdentifier().getValue() == 512
        assert reloaded.getJ1939requestable().getValue() is True
        assert reloaded.getRxMask().getValue() == 2047
        assert reloaded.getTxMask().getValue() == 256
        assert len(reloaded.getAbsolutelyScheduledTimings()) == 1
        assert reloaded.getCanXlFrameTriggeringProps() is not None
        assert reloaded.getCanXlFrameTriggeringProps().getPriorityId().getValue() == 5


class TestWriteLinFrameTriggering:
    def test_write_lin_frame_triggering_full(self, writer):
        pkg = _pkg()
        ft = LinFrameTriggering(pkg, "LinFt")
        ft.setIdentifier(_pos_int("5"))
        ft.setLinChecksum(_literal("CLASSIC"))
        parent = _parent()
        writer.writeLinFrameTriggering(parent, ft)
        lft = parent.find("LIN-FRAME-TRIGGERING")
        assert lft is not None
        assert lft.find("IDENTIFIER").text == "5"
        assert lft.find("LIN-CHECKSUM").text == "CLASSIC"


def _ref(dest, value):
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


class TestWriteLinSporadicFrame:
    def test_write_lin_sporadic_frame_refs(self, writer):
        pkg = _pkg()
        frame = LinSporadicFrame(pkg, "LinSf")
        frame.addSubstitutedFrame(_ref("LIN-UNCONDITIONAL-FRAME", "/Pkg/Uf1"))
        frame.addSubstitutedFrame(_ref("LIN-UNCONDITIONAL-FRAME", "/Pkg/Uf2"))
        parent = _parent()
        writer.writeLinSporadicFrame(parent, frame)
        lsf = parent.find("LIN-SPORADIC-FRAME")
        assert lsf is not None
        refs_element = lsf.find("SUBSTITUTED-FRAME-REFS")
        assert refs_element is not None
        refs = refs_element.findall("SUBSTITUTED-FRAME-REF")
        assert len(refs) == 2
        assert refs[0].text == "/Pkg/Uf1"
        assert refs[0].get("DEST") == "LIN-UNCONDITIONAL-FRAME"
        assert refs[1].text == "/Pkg/Uf2"

    def test_write_lin_sporadic_frame_empty_wrapper_list(self, writer):
        pkg = _pkg()
        frame = LinSporadicFrame(pkg, "LinSf")
        parent = _parent()
        writer.writeLinSporadicFrame(parent, frame)
        lsf = parent.find("LIN-SPORADIC-FRAME")
        assert lsf is not None
        assert lsf.find("SUBSTITUTED-FRAME-REFS") is None


class TestWriteLinEventTriggeredFrame:
    def test_write_lin_event_triggered_frame_refs(self, writer):
        pkg = _pkg()
        frame = LinEventTriggeredFrame(pkg, "LinEf")
        frame.setCollisionResolvingScheduleRef(_ref("LIN-SCHEDULE-TABLE", "/Pkg/St"))
        frame.addLinUnconditionalFrame(_ref("LIN-UNCONDITIONAL-FRAME", "/Pkg/Uf1"))
        parent = _parent()
        writer.writeLinEventTriggeredFrame(parent, frame)
        lef = parent.find("LIN-EVENT-TRIGGERED-FRAME")
        assert lef is not None
        assert lef.find("COLLISION-RESOLVING-SCHEDULE-REF").text == "/Pkg/St"
        assert lef.find("COLLISION-RESOLVING-SCHEDULE-REF").get("DEST") == "LIN-SCHEDULE-TABLE"
        refs_element = lef.find("LIN-UNCONDITIONAL-FRAME-REFS")
        assert refs_element is not None
        refs = refs_element.findall("LIN-UNCONDITIONAL-FRAME-REF")
        assert len(refs) == 1
        assert refs[0].text == "/Pkg/Uf1"

    def test_write_lin_event_triggered_frame_empty_wrapper_list(self, writer):
        pkg = _pkg()
        frame = LinEventTriggeredFrame(pkg, "LinEf")
        parent = _parent()
        writer.writeLinEventTriggeredFrame(parent, frame)
        lef = parent.find("LIN-EVENT-TRIGGERED-FRAME")
        assert lef is not None
        assert lef.find("LIN-UNCONDITIONAL-FRAME-REFS") is None


class TestWriteCommunicationCycle:
    def test_write_communication_cycle(self, writer):
        cycle = CycleRepetition()
        parent = _parent()
        writer.writeCommunicationCycle(parent, cycle)
        assert len(parent) == 0

    def test_write_cycle_repetition_none(self, writer):
        parent = _parent()
        writer.writeCycleRepetition(parent, None)
        assert len(parent) == 0

    def test_write_cycle_repetition_full(self, writer):
        cycle = CycleRepetition()
        cycle.setBaseCycle(_integer("2"))
        cycle.setCycleRepetition(_literal("C1"))
        parent = _parent()
        writer.writeCycleRepetition(parent, cycle)
        rep = parent.find("CYCLE-REPETITION")
        assert rep is not None
        assert rep.find("BASE-CYCLE").text == "2"
        assert rep.find("CYCLE-REPETITION").text == "C1"

    def test_write_cycle_counter_none(self, writer):
        parent = _parent()
        writer.writeCycleCounter(parent, None)
        assert len(parent) == 0

    def test_write_cycle_counter_full(self, writer):
        cycle = CycleCounter()
        cycle.setCycleCounter(_integer("5"))
        parent = _parent()
        writer.writeCycleCounter(parent, cycle)
        cc = parent.find("CYCLE-COUNTER")
        assert cc is not None
        assert cc.find("CYCLE-COUNTER").text == "5"

    def test_write_comm_cycle_with_counter(self, writer):
        timing = FlexrayAbsolutelyScheduledTiming()
        cycle = CycleCounter()
        cycle.setCycleCounter(_integer("6"))
        timing.setCommunicationCycle(cycle)
        parent = _parent()
        writer.writeFlexrayAbsolutelyScheduledTimingCommunicationCycle(parent, timing)
        cc = parent.find("COMMUNICATION-CYCLE")
        assert cc is not None
        assert cc.find("CYCLE-COUNTER") is not None
        assert cc.find("CYCLE-COUNTER/CYCLE-COUNTER").text == "6"

    def test_write_ttcan_comm_cycle_with_counter(self, writer):
        timing = TtcanAbsolutelyScheduledTiming()
        cycle = CycleCounter()
        cycle.setCycleCounter(_integer("2"))
        timing.setCommunicationCycle(cycle)
        parent = _parent()
        writer.writeTtcanAbsolutelyScheduledTimingCommunicationCycle(parent, timing)
        cc = parent.find("COMMUNICATION-CYCLE")
        assert cc is not None
        assert cc.find("CYCLE-COUNTER") is not None
        assert cc.find("CYCLE-COUNTER/CYCLE-COUNTER").text == "2"

    def test_write_read_ttcan_cycle_repetition_round_trip(self, writer):
        timing = TtcanAbsolutelyScheduledTiming()
        cycle = CycleRepetition()
        cycle.setBaseCycle(_integer("2"))
        cycle.setCycleRepetition(_literal("CYCLE-REPETITION-4"))
        timing.setCommunicationCycle(cycle)
        parent = _parent()
        writer.writeTtcanAbsolutelyScheduledTimingCommunicationCycle(parent, timing)
        xml_str = ET.tostring(parent).decode().replace("<PARENT>", '<PARENT xmlns="%s">' % _NS, 1)
        namespaced = ET.fromstring(xml_str)
        timing2 = TtcanAbsolutelyScheduledTiming()
        ARXMLParser().readTtcanAbsolutelyScheduledTimingCommunicationCycle(namespaced, timing2)
        assert isinstance(timing2.getCommunicationCycle(), CycleRepetition)
        assert timing2.getCommunicationCycle().getBaseCycle().getValue() == 2
        assert timing2.getCommunicationCycle().getCycleRepetition().getValue() == "CYCLE-REPETITION-4"

    def test_write_read_cycle_counter_round_trip(self, writer):
        timing = FlexrayAbsolutelyScheduledTiming()
        cycle = CycleCounter()
        cycle.setCycleCounter(_integer("9"))
        timing.setCommunicationCycle(cycle)
        parent = _parent()
        writer.writeFlexrayAbsolutelyScheduledTimingCommunicationCycle(parent, timing)
        xml_str = ET.tostring(parent).decode().replace("<PARENT>", '<PARENT xmlns="%s">' % _NS, 1)
        namespaced = ET.fromstring(xml_str)
        timing2 = FlexrayAbsolutelyScheduledTiming()
        ARXMLParser().readFlexrayAbsolutelyScheduledTimingCommunicationCycle(namespaced, timing2)
        assert isinstance(timing2.getCommunicationCycle(), CycleCounter)
        assert timing2.getCommunicationCycle().getCycleCounter().getValue() == 9


class TestWriteFlexrayAbsolutelyScheduledTiming:
    def test_write_comm_cycle_no_cycle(self, writer):
        timing = FlexrayAbsolutelyScheduledTiming()
        parent = _parent()
        writer.writeFlexrayAbsolutelyScheduledTimingCommunicationCycle(parent, timing)
        assert len(parent) == 0

    def test_write_comm_cycle_with_repetition(self, writer):
        timing = FlexrayAbsolutelyScheduledTiming()
        cycle = CycleRepetition()
        cycle.setBaseCycle(_integer("1"))
        timing.setCommunicationCycle(cycle)
        parent = _parent()
        writer.writeFlexrayAbsolutelyScheduledTimingCommunicationCycle(parent, timing)
        cc = parent.find("COMMUNICATION-CYCLE")
        assert cc is not None
        assert cc.find("CYCLE-REPETITION") is not None

    def test_write_comm_cycle_unsupported_warns(self):
        w = _warning_writer()
        timing = FlexrayAbsolutelyScheduledTiming()
        timing.setCommunicationCycle("not_a_cycle")
        parent = _parent()
        w.writeFlexrayAbsolutelyScheduledTimingCommunicationCycle(parent, timing)
        assert len(parent) == 1

    def test_write_flexray_abs_scheduled_timing_none(self, writer):
        parent = _parent()
        writer.writeFlexrayAbsolutelyScheduledTiming(parent, None)
        assert len(parent) == 0

    def test_write_flexray_abs_scheduled_timing_full(self, writer):
        timing = FlexrayAbsolutelyScheduledTiming()
        cycle = CycleRepetition()
        cycle.setBaseCycle(_integer("3"))
        timing.setCommunicationCycle(cycle)
        timing.setSlotID(_pos_int("7"))
        parent = _parent()
        writer.writeFlexrayAbsolutelyScheduledTiming(parent, timing)
        tag = parent.find("FLEXRAY-ABSOLUTELY-SCHEDULED-TIMING")
        assert tag is not None
        assert tag.find("COMMUNICATION-CYCLE") is not None
        assert tag.find("SLOT-ID").text == "7"


class TestWriteTtcanAbsolutelyScheduledTiming:
    def test_write_none(self, writer):
        parent = _parent()
        writer.writeTtcanAbsolutelyScheduledTiming(parent, None)
        assert len(parent) == 0

    def test_write_full(self, writer):
        from armodel.models import TtcanTriggerType

        timing = TtcanAbsolutelyScheduledTiming()
        cycle = CycleRepetition()
        cycle.setBaseCycle(_integer("2"))
        timing.setCommunicationCycle(cycle)
        timing.setTimeMark(_integer("16"))
        trigger = TtcanTriggerType()
        trigger.setValue(TtcanTriggerType.ENUM_RX_TRIGGER)
        timing.setTrigger(trigger)
        parent = _parent()
        writer.writeTtcanAbsolutelyScheduledTiming(parent, timing)
        tag = parent.find("TTCAN-ABSOLUTELY-SCHEDULED-TIMING")
        assert tag is not None
        cc = tag.find("COMMUNICATION-CYCLE")
        assert cc is not None
        assert cc.find("CYCLE-REPETITION") is not None
        assert cc.find("CYCLE-REPETITION/BASE-CYCLE").text == "2"
        assert tag.find("TIME-MARK").text == "16"
        assert tag.find("TRIGGER").text == "RX-TRIGGER"

    def test_write_empty(self, writer):
        timing = TtcanAbsolutelyScheduledTiming()
        parent = _parent()
        writer.writeTtcanAbsolutelyScheduledTiming(parent, timing)
        tag = parent.find("TTCAN-ABSOLUTELY-SCHEDULED-TIMING")
        assert tag is not None
        assert tag.find("COMMUNICATION-CYCLE") is None
        assert tag.find("TIME-MARK") is None
        assert tag.find("TRIGGER") is None


class TestWriteFlexrayFrameTriggering:
    def test_write_flexray_ft_no_timings(self, writer):
        pkg = _pkg()
        ft = FlexrayFrameTriggering(pkg, "FlFt")
        parent = _parent()
        writer.writeFlexrayFrameTriggering(parent, ft)
        fft = parent.find("FLEXRAY-FRAME-TRIGGERING")
        assert fft is not None

    def test_write_flexray_ft_abs_timings_empty(self, writer):
        pkg = _pkg()
        ft = FlexrayFrameTriggering(pkg, "FlFt")
        parent = _parent()
        writer.writeFlexrayFrameTriggeringAbsolutelyScheduledTimings(parent, ft)
        assert len(parent) == 0

    def test_write_flexray_ft_abs_timings_warns(self):
        w = _warning_writer()
        pkg = _pkg()
        ft = FlexrayFrameTriggering(pkg, "FlFt")
        ft.addAbsolutelyScheduledTiming("not_a_timing")
        parent = _parent()
        w.writeFlexrayFrameTriggeringAbsolutelyScheduledTimings(parent, ft)
        assert len(parent) == 1

    def test_write_flexray_ft_full(self, writer):
        pkg = _pkg()
        ft = FlexrayFrameTriggering(pkg, "FlFt")
        timing = FlexrayAbsolutelyScheduledTiming()
        timing.setSlotID(_pos_int("9"))
        ft.addAbsolutelyScheduledTiming(timing)
        ft.setAllowDynamicLSduLength(_boolean("true"))
        ft.setMessageId(_pos_int("42"))
        ft.setPayloadPreambleIndicator(_boolean("false"))
        parent = _parent()
        writer.writeFlexrayFrameTriggering(parent, ft)
        fft = parent.find("FLEXRAY-FRAME-TRIGGERING")
        assert fft is not None
        timings = fft.find("ABSOLUTELY-SCHEDULED-TIMINGS")
        assert timings is not None
        assert fft.find("ALLOW-DYNAMIC-L-SDU-LENGTH").text == "true"
        assert fft.find("MESSAGE-ID").text == "42"
        assert fft.find("PAYLOAD-PREAMBLE-INDICATOR").text == "false"


class TestWriteISignalTriggering:
    def test_write_isignal_triggering_empty(self, writer):
        pkg = _pkg()
        st = ISignalTriggering(pkg, "St")
        parent = _parent()
        writer.writeISignalTriggering(parent, st)
        ist = parent.find("I-SIGNAL-TRIGGERING")
        assert ist is not None

    def test_write_isignal_triggering_full(self, writer):
        pkg = _pkg()
        st = ISignalTriggering(pkg, "St")
        st.setISignalGroupRef(_ref("I-SIGNAL-GROUP", "/sg"))
        st.addISignalPortRef(_ref("I-SIGNAL-PORT", "/sp1"))
        st.setISignalRef(_ref("I-SIGNAL", "/sig"))
        parent = _parent()
        writer.writeISignalTriggering(parent, st)
        ist = parent.find("I-SIGNAL-TRIGGERING")
        assert ist is not None
        assert ist.find("I-SIGNAL-GROUP-REF") is not None
        refs = ist.find("I-SIGNAL-PORT-REFS")
        assert refs is not None
        assert len(refs.findall("I-SIGNAL-PORT-REF")) == 1
        assert ist.find("I-SIGNAL-REF") is not None

    def test_write_isignal_triggering_roundtrip(self, writer):
        from armodel.parser.arxml_parser import ARXMLParser

        NS = "http://autosar.org/schema/r4.0"
        pkg = _pkg()
        ch = CanPhysicalChannel(pkg, "Ch")
        st = ch.createISignalTriggering("St")
        st.setISignalRef(_ref("I-SIGNAL", "/sig"))
        st.setISignalGroupRef(_ref("I-SIGNAL-GROUP", "/sg"))
        st.addISignalPortRef(_ref("I-SIGNAL-PORT", "/sp1"))
        st.addISignalPortRef(_ref("I-SIGNAL-PORT", "/sp2"))

        parent = _parent()
        writer.writePhysicalChannelISignalTriggerings(parent, ch)
        assert parent.find("I-SIGNAL-TRIGGERINGS") is not None

        xml_str = ET.tostring(parent).decode().replace("<PARENT>", '<PARENT xmlns="%s">' % NS, 1)
        namespaced = ET.fromstring(xml_str)
        reparsed = CanPhysicalChannel(pkg, "Ch2")
        ARXMLParser().readPhysicalChannelISignalTriggerings(namespaced, reparsed)
        trigs = reparsed.getISignalTriggerings()
        assert len(trigs) == 1
        rt = trigs[0]
        assert rt.getISignalRef().getValue() == "/sig"
        assert rt.getISignalGroupRef().getValue() == "/sg"
        ports = rt.getISignalPortRefs()
        assert len(ports) == 2
        assert ports[0].getValue() == "/sp1"
        assert ports[1].getValue() == "/sp2"


class TestWritePduToFrameMapping:
    class ConcreteFrame(Frame):
        def __init__(self, parent, short_name):
            super().__init__(parent, short_name)

    def test_write_pdu_to_frame_mappings_empty(self, writer):
        pkg = _pkg()
        frame = self.ConcreteFrame(pkg, "F")
        parent = _parent()
        writer.writePduToFrameMappings(parent, frame)
        assert parent.find("PDU-TO-FRAME-MAPPINGS") is None

    def test_write_pdu_to_frame_mappings_full(self, writer):
        pkg = _pkg()
        frame = self.ConcreteFrame(pkg, "F")
        mapping = frame.createPduToFrameMapping("M")
        order = ByteOrderEnum()
        order.setValue(ByteOrderEnum.MOST_SIGNIFICANT_BYTE_FIRST)
        mapping.setPackingByteOrder(order)
        mapping.setPduRef(_ref("NM-PDU", "/NmPdu"))
        mapping.setStartPosition(_integer("8"))
        mapping.setUpdateIndicationBitPosition(_integer("15"))
        parent = _parent()
        writer.writePduToFrameMappings(parent, frame)
        mappings = parent.find("PDU-TO-FRAME-MAPPINGS")
        assert mappings is not None
        el = mappings.find("PDU-TO-FRAME-MAPPING")
        assert el is not None
        assert el.find("PACKING-BYTE-ORDER").text == "MOST-SIGNIFICANT-BYTE-FIRST"
        assert el.find("PDU-REF").text == "/NmPdu"
        assert el.find("START-POSITION").text == "8"
        assert el.find("UPDATE-INDICATION-BIT-POSITION").text == "15"

    def test_pdu_to_frame_mappings_roundtrip(self, writer):
        from armodel.parser.arxml_parser import ARXMLParser

        NS = "http://autosar.org/schema/r4.0"
        pkg = _pkg()
        frame = self.ConcreteFrame(pkg, "F")
        mapping = frame.createPduToFrameMapping("M")
        order = ByteOrderEnum()
        order.setValue(ByteOrderEnum.MOST_SIGNIFICANT_BYTE_LAST)
        mapping.setPackingByteOrder(order)
        mapping.setPduRef(_ref("I-PDU", "/Ipdu"))
        mapping.setStartPosition(_integer("0"))
        mapping.setUpdateIndicationBitPosition(_integer("7"))

        parent = _parent()
        writer.writePduToFrameMappings(parent, frame)
        xml_str = ET.tostring(parent).decode().replace("<PARENT>", '<PARENT xmlns="%s">' % NS, 1)
        namespaced = ET.fromstring(xml_str)

        reparsed = self.ConcreteFrame(pkg, "F2")
        ARXMLParser().readPduToFrameMappings(namespaced, reparsed)
        mappings = reparsed.getPduToFrameMappings()
        assert len(mappings) == 1
        rt = mappings[0]
        assert rt.getPackingByteOrder().getValue() == ByteOrderEnum.MOST_SIGNIFICANT_BYTE_LAST
        assert rt.getPduRef().getValue() == "/Ipdu"
        assert rt.getStartPosition().getValue() == 0
        assert rt.getUpdateIndicationBitPosition().getValue() == 7

    def test_write_frame_roundtrip(self, writer):
        from armodel.parser.arxml_parser import ARXMLParser

        NS = "http://autosar.org/schema/r4.0"
        pkg = _pkg()
        frame = self.ConcreteFrame(pkg, "F")
        frame.setFrameLength(_integer("64"))
        mapping = frame.createPduToFrameMapping("M")
        order = ByteOrderEnum()
        order.setValue(ByteOrderEnum.MOST_SIGNIFICANT_BYTE_FIRST)
        mapping.setPackingByteOrder(order)

        parent = _parent()
        writer.writeFrame(parent, frame)
        xml_str = ET.tostring(parent).decode().replace("<PARENT>", '<PARENT xmlns="%s">' % NS, 1)
        namespaced = ET.fromstring(xml_str)

        reparsed = self.ConcreteFrame(pkg, "F2")
        ARXMLParser().readFrame(namespaced, reparsed)
        assert reparsed.getFrameLength().getValue() == 64
        mappings = reparsed.getPduToFrameMappings()
        assert len(mappings) == 1
        assert mappings[0].getShortName() == "M"
        assert mappings[0].getPackingByteOrder().getValue() == ByteOrderEnum.MOST_SIGNIFICANT_BYTE_FIRST


class TestWritePduTriggering:
    def test_write_pdu_triggering_empty(self, writer):
        pkg = _pkg()
        pt = PduTriggering(pkg, "Pt")
        parent = _parent()
        writer.writePduTriggering(parent, pt)
        ptt = parent.find("PDU-TRIGGERING")
        assert ptt is not None

    def test_write_pdu_triggering_full(self, writer):
        pkg = _pkg()
        pt = PduTriggering(pkg, "Pt")
        pt.addIPduPortRef(_ref("I-PDU-PORT", "/pp1"))
        pt.setIPduRef(_ref("I-PDU", "/ipdu"))
        pt.addISignalTriggeringRef(_ref("I-SIGNAL-TRIGGERING", "/ist"))
        parent = _parent()
        writer.writePduTriggering(parent, pt)
        ptt = parent.find("PDU-TRIGGERING")
        assert ptt is not None
        refs = ptt.find("I-PDU-PORT-REFS")
        assert refs is not None
        assert len(refs.findall("I-PDU-PORT-REF")) == 1
        assert ptt.find("I-PDU-REF") is not None
        trigs = ptt.find("I-SIGNAL-TRIGGERINGS")
        assert trigs is not None
        assert len(trigs.findall("I-SIGNAL-TRIGGERING-REF-CONDITIONAL")) == 1

    def test_write_pdu_triggering_sec_oc(self, writer):
        pkg = _pkg()
        pt = PduTriggering(pkg, "Pt")
        pt.setIPduRef(_ref("SECURED-I-PDU", "/sp"))
        pt.setSecOcCryptoMappingRef(_ref("SEC-OC-CRYPTO-SERVICE-MAPPING", "/map"))
        parent = _parent()
        writer.writePduTriggering(parent, pt)
        ptt = parent.find("PDU-TRIGGERING")
        assert ptt is not None
        assert ptt.find("I-PDU-REF").text == "/sp"
        assert ptt.find("SEC-OC-CRYPTO-MAPPING-REF").text == "/map"

    def test_write_pdu_triggering_roundtrip(self, writer):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication.Timing import TriggerIPduSendCondition
        from armodel.parser.arxml_parser import ARXMLParser

        NS = "http://autosar.org/schema/r4.0"
        pkg = _pkg()
        pt = PduTriggering(pkg, "Pt")
        pt.setIPduRef(_ref("I-PDU", "/ipdu"))
        pt.addIPduPortRef(_ref("I-PDU-PORT", "/p1"))
        pt.addIPduPortRef(_ref("I-PDU-PORT", "/p2"))
        pt.addISignalTriggeringRef(_ref("I-SIGNAL-TRIGGERING", "/ist1"))
        pt.setSecOcCryptoMappingRef(_ref("SEC-OC-CRYPTO-SERVICE-MAPPING", "/map"))
        condition = TriggerIPduSendCondition()
        condition.addModeDeclarationRef(_ref("MODE-DECLARATION", "/md1"))
        condition.addModeDeclarationRef(_ref("MODE-DECLARATION", "/md2"))
        condition.setChecksum(String().setValue("1234"))
        condition.setTimestamp(DateTime().setValue("2024-01-01T00:00:00Z"))
        pt.addTriggerIPduSendCondition(condition)

        parent = _parent()
        writer.writePduTriggering(parent, pt)
        xml_str = ET.tostring(parent).decode().replace("<PARENT>", '<PARENT xmlns="%s">' % NS, 1)
        namespaced = ET.fromstring(xml_str)

        reparsed = PduTriggering(pkg, "Pt2")
        parser = ARXMLParser()
        ARXMLParser().readPduTriggering(parser.find(namespaced, "PDU-TRIGGERING"), reparsed)
        assert reparsed.getIPduRef().getValue() == "/ipdu"
        ports = reparsed.getIPduPortRefs()
        assert len(ports) == 2
        assert ports[0].getValue() == "/p1"
        assert ports[1].getValue() == "/p2"
        assert reparsed.getISignalTriggeringRefs()[0].getValue() == "/ist1"
        assert reparsed.getSecOcCryptoMappingRef().getValue() == "/map"
        conditions = reparsed.getTriggerIPduSendConditions()
        assert len(conditions) == 1
        md_refs = conditions[0].getModeDeclarationRefs()
        assert len(md_refs) == 2
        assert md_refs[0].getValue() == "/md1"
        assert md_refs[1].getValue() == "/md2"
        # AR:AR-OBJECT S/T round-trip on the condition (Rule 0025)
        assert conditions[0].getChecksum().getValue() == "1234"
        assert conditions[0].getTimestamp().getValue() == "2024-01-01T00:00:00Z"


class TestWritePhysicalChannelHelpers:
    def test_write_pc_comm_connector_refs_empty(self, writer):
        pkg = _pkg()
        ch = CanPhysicalChannel(pkg, "Ch")
        parent = _parent()
        writer.writePhysicalChannelCommConnectorRefs(parent, ch)
        assert len(parent) == 0

    def test_roundtrip_can_physical_channel(self, writer):
        pkg = _pkg()
        ch = CanPhysicalChannel(pkg, "Ch")
        ch.addCommConnectorRef(_ref("COMMUNICATION-CONNECTOR", "/cc"))
        parent = _parent()
        writer.writeCanPhysicalChannel(parent, ch)

        xml_str = ET.tostring(parent, encoding="unicode").replace("<PARENT>", "<PARENT xmlns='http://autosar.org/schema/r4.0'>", 1)
        parser = ARXMLParser()
        reloaded = CanPhysicalChannel(pkg, "Ch2")
        parser.readCanPhysicalChannel(parser.find(ET.fromstring(xml_str), "CAN-PHYSICAL-CHANNEL"), reloaded)
        assert reloaded.getCommConnectorRefs()[0].getValue() == "/cc"

    def test_write_pc_comm_connector_refs(self, writer):
        pkg = _pkg()
        ch = CanPhysicalChannel(pkg, "Ch")
        ch.addCommConnectorRef(_ref("COMMUNICATION-CONNECTOR", "/cc"))
        parent = _parent()
        writer.writePhysicalChannelCommConnectorRefs(parent, ch)
        conns = parent.find("COMM-CONNECTORS")
        assert conns is not None
        assert len(conns.findall("COMMUNICATION-CONNECTOR-REF-CONDITIONAL")) == 1

    def test_write_pc_frame_triggerings_warns(self):
        w = _warning_writer()
        ch = MagicMock()
        ch.getFrameTriggerings.return_value = ["not_a_triggering"]
        parent = _parent()
        w.writePhysicalChannelFrameTriggerings(parent, ch)
        assert parent.find("FRAME-TRIGGERINGS") is not None

    def test_write_pc_frame_triggerings_lin(self, writer):
        pkg = _pkg()
        ch = CanPhysicalChannel(pkg, "Ch")
        ch.createLinFrameTriggering("Lft")
        parent = _parent()
        writer.writePhysicalChannelFrameTriggerings(parent, ch)
        trig = parent.find("FRAME-TRIGGERINGS")
        assert trig is not None
        assert trig.find("LIN-FRAME-TRIGGERING") is not None

    def test_write_pc_frame_triggerings_flexray(self, writer):
        pkg = _pkg()
        ch = CanPhysicalChannel(pkg, "Ch")
        ch.createFlexrayFrameTriggering("Flft")
        parent = _parent()
        writer.writePhysicalChannelFrameTriggerings(parent, ch)
        trig = parent.find("FRAME-TRIGGERINGS")
        assert trig is not None
        assert trig.find("FLEXRAY-FRAME-TRIGGERING") is not None

    def test_write_pc_isignal_triggerings_warns_branch(self):
        w = _warning_writer()
        ch = MagicMock()
        ch.getISignalTriggerings.return_value = ["not_isignal_triggering"]
        parent = _parent()
        w.writePhysicalChannelISignalTriggerings(parent, ch)
        assert parent.find("I-SIGNAL-TRIGGERINGS") is not None

    def test_write_pc_pdu_triggerings_warns_branch(self):
        w = _warning_writer()
        ch = MagicMock()
        ch.getPduTriggerings.return_value = ["not_pdu_triggering"]
        parent = _parent()
        w.writePhysicalChannelPduTriggerings(parent, ch)
        assert parent.find("PDU-TRIGGERINGS") is not None

    def test_write_pc_isignal_triggerings_warns(self):
        w = _warning_writer()
        pkg = _pkg()
        ch = CanPhysicalChannel(pkg, "Ch")
        ch.addReferrableElement(MagicMock())
        parent = _parent()
        w.writePhysicalChannelISignalTriggerings(parent, ch)
        assert len(parent) == 0

    def test_write_pc_pdu_triggerings_warns(self):
        w = _warning_writer()
        pkg = _pkg()
        ch = CanPhysicalChannel(pkg, "Ch")
        ch.addReferrableElement(MagicMock())
        parent = _parent()
        w.writePhysicalChannelPduTriggerings(parent, ch)
        assert len(parent) == 0


class TestWritePhysicalChannel:
    def test_write_physical_channel_with_triggerings(self, writer):
        pkg = _pkg()
        ch = CanPhysicalChannel(pkg, "Ch")
        ch.addCommConnectorRef(_ref("COMMUNICATION-CONNECTOR", "/cc"))
        ch.createCanFrameTriggering("Cft")
        ch.createISignalTriggering("Ist")
        ch.createPduTriggering("Pt")
        parent = _parent()
        writer.writePhysicalChannel(parent, ch)
        assert parent.find("COMM-CONNECTORS") is not None
        assert parent.find("FRAME-TRIGGERINGS") is not None
        assert parent.find("I-SIGNAL-TRIGGERINGS") is not None
        assert parent.find("PDU-TRIGGERINGS") is not None


class TestWriteCanPhysicalChannel:
    def test_write_can_physical_channel(self, writer):
        pkg = _pkg()
        ch = CanPhysicalChannel(pkg, "CanCh")
        parent = _parent()
        writer.writeCanPhysicalChannel(parent, ch)
        cpc = parent.find("CAN-PHYSICAL-CHANNEL")
        assert cpc is not None


class TestPhysicalChannelRoundTrip:
    def test_reader_physical_channel(self):
        inner = (
            "<SHORT-NAME>Ch</SHORT-NAME>"
            "<COMM-CONNECTORS>"
            "<COMMUNICATION-CONNECTOR-REF-CONDITIONAL>"
            '<COMMUNICATION-CONNECTOR-REF DEST="COMMUNICATION-CONNECTOR">/cc1</COMMUNICATION-CONNECTOR-REF>'
            "</COMMUNICATION-CONNECTOR-REF-CONDITIONAL>"
            "</COMM-CONNECTORS>"
            "<MANAGED-PHYSICAL-CHANNEL-REFS>"
            '<MANAGED-PHYSICAL-CHANNEL-REF DEST="PHYSICAL-CHANNEL">/pc2</MANAGED-PHYSICAL-CHANNEL-REF>'
            "</MANAGED-PHYSICAL-CHANNEL-REFS>"
            "<FRAME-TRIGGERINGS>"
            "<CAN-FRAME-TRIGGERING><SHORT-NAME>Cft</SHORT-NAME></CAN-FRAME-TRIGGERING>"
            "</FRAME-TRIGGERINGS>"
            "<I-SIGNAL-TRIGGERINGS>"
            "<I-SIGNAL-TRIGGERING><SHORT-NAME>Ist</SHORT-NAME></I-SIGNAL-TRIGGERING>"
            "</I-SIGNAL-TRIGGERINGS>"
            "<PDU-TRIGGERINGS>"
            "<PDU-TRIGGERING><SHORT-NAME>Pt</SHORT-NAME></PDU-TRIGGERING>"
            "</PDU-TRIGGERINGS>"
        )
        el = _snip(inner, "CAN-PHYSICAL-CHANNEL")

        pkg = _pkg()
        channel = CanPhysicalChannel(pkg, "Ch2")
        ARXMLParser().readPhysicalChannel(el, channel)

        cc_refs = [r.getValue() for r in channel.getCommConnectorRefs()]
        assert "/cc1" in cc_refs
        mp_refs = [r.getValue() for r in channel.getManagedPhysicalChannelRefs()]
        assert "/pc2" in mp_refs
        assert [t.getShortName() for t in channel.getFrameTriggerings()] == ["Cft"]
        assert [t.getShortName() for t in channel.getISignalTriggerings()] == ["Ist"]
        assert [t.getShortName() for t in channel.getPduTriggerings()] == ["Pt"]

    def test_writer_physical_channel(self, writer):
        pkg = _pkg()
        ch = CanPhysicalChannel(pkg, "Ch")
        ch.addCommConnectorRef(_ref("COMMUNICATION-CONNECTOR", "/cc1"))
        ch.addManagedPhysicalChannelRef(_ref("PHYSICAL-CHANNEL", "/pc2"))
        ch.createCanFrameTriggering("Cft")
        ch.createISignalTriggering("Ist")
        ch.createPduTriggering("Pt")
        parent = _parent()
        writer.writeCanPhysicalChannel(parent, ch)

        el = parent.find("CAN-PHYSICAL-CHANNEL")
        assert el is not None

        conns = el.find("COMM-CONNECTORS")
        assert conns is not None
        cc_ref = conns.find("COMMUNICATION-CONNECTOR-REF-CONDITIONAL/COMMUNICATION-CONNECTOR-REF")
        assert cc_ref is not None
        assert cc_ref.text == "/cc1"

        mp_refs = el.find("MANAGED-PHYSICAL-CHANNEL-REFS")
        assert mp_refs is not None
        mp_ref = mp_refs.find("MANAGED-PHYSICAL-CHANNEL-REF")
        assert mp_ref is not None
        assert mp_ref.text == "/pc2"

        assert el.find("FRAME-TRIGGERINGS/CAN-FRAME-TRIGGERING/SHORT-NAME").text == "Cft"
        assert el.find("I-SIGNAL-TRIGGERINGS/I-SIGNAL-TRIGGERING/SHORT-NAME").text == "Ist"
        assert el.find("PDU-TRIGGERINGS/PDU-TRIGGERING/SHORT-NAME").text == "Pt"

    def test_writer_physical_channel_empty(self, writer):
        pkg = _pkg()
        ch = CanPhysicalChannel(pkg, "Ch")
        parent = _parent()
        writer.writeCanPhysicalChannel(parent, ch)
        assert parent.find("COMM-CONNECTORS") is None
        assert parent.find("MANAGED-PHYSICAL-CHANNEL-REFS") is None
        assert parent.find("FRAME-TRIGGERINGS") is None
        assert parent.find("I-SIGNAL-TRIGGERINGS") is None
        assert parent.find("PDU-TRIGGERINGS") is None


class TestWriteScheduleTableEntry:
    def test_write_schedule_table_entry(self, writer):
        entry = ApplicationEntry()
        entry.setDelay(_time("0.01"))
        entry.setPositionInTable(_integer("1"))
        parent = _parent()
        writer.writeScheduleTableEntry(parent, entry)
        assert parent.find("DELAY").text == "0.01"
        assert parent.find("POSITION-IN-TABLE").text == "1"

    def test_set_application_entry_none(self, writer):
        parent = _parent()
        writer.setApplicationEntry(parent, "APP-ENTRY", None)
        assert len(parent) == 0

    def test_set_application_entry_full(self, writer):
        entry = ApplicationEntry()
        entry.setDelay(_time("0.02"))
        entry.setFrameTriggeringRef(_ref("FRAME-TRIGGERING", "/ft"))
        parent = _parent()
        writer.setApplicationEntry(parent, "APPLICATION-ENTRY", entry)
        ae = parent.find("APPLICATION-ENTRY")
        assert ae is not None
        assert ae.find("DELAY").text == "0.02"
        assert ae.find("FRAME-TRIGGERING-REF") is not None


class TestWriteLinScheduleTable:
    def test_write_lin_schedule_table_empty_entries(self, writer):
        pkg = _pkg()
        table = LinScheduleTable(pkg, "Table")
        table.setResumePosition(_literal("START-FROM-BEGINNING"))
        table.setRunMode(_literal("RUN"))
        parent = _parent()
        writer.writeLinScheduleTable(parent, table)
        lst = parent.find("LIN-SCHEDULE-TABLE")
        assert lst is not None
        assert lst.find("RESUME-POSITION").text == "START-FROM-BEGINNING"
        assert lst.find("RUN-MODE").text == "RUN"

    def test_write_lin_schedule_table_table_entries_warns(self):
        w = _warning_writer()
        pkg = _pkg()
        table = LinScheduleTable(pkg, "Table")
        table.addTableEntry("not_an_entry")
        parent = _parent()
        w.writeLinScheduleTableTableEntries(parent, table)
        assert len(parent) == 1

    def test_write_lin_schedule_table_with_entries(self, writer):
        pkg = _pkg()
        table = LinScheduleTable(pkg, "Table")
        entry = ApplicationEntry()
        entry.setDelay(_time("0.05"))
        entry.setFrameTriggeringRef(_ref("FRAME-TRIGGERING", "/ft"))
        table.addTableEntry(entry)
        parent = _parent()
        writer.writeLinScheduleTable(parent, table)
        lst = parent.find("LIN-SCHEDULE-TABLE")
        entries = lst.find("TABLE-ENTRYS")
        assert entries is not None
        assert len(entries.findall("APPLICATION-ENTRY")) == 1


class TestWriteLinPhysicalChannel:
    def test_write_lin_physical_channel_no_tables(self, writer):
        pkg = _pkg()
        ch = LinPhysicalChannel(pkg, "LinCh")
        parent = _parent()
        writer.writeLinPhysicalChannel(parent, ch)
        lpc = parent.find("LIN-PHYSICAL-CHANNEL")
        assert lpc is not None

    def test_write_lin_physical_channel_schedule_tables_warns(self):
        w = _warning_writer()
        pkg = _pkg()
        ch = LinPhysicalChannel(pkg, "LinCh")
        ch.scheduleTables.append("not_a_table")
        parent = _parent()
        w.writeLinPhysicalChannelScheduleTables(parent, ch)
        assert len(parent) == 1

    def test_write_lin_physical_channel_with_table(self, writer):
        pkg = _pkg()
        ch = LinPhysicalChannel(pkg, "LinCh")
        ch.createLinScheduleTable("Table")
        parent = _parent()
        writer.writeLinPhysicalChannel(parent, ch)
        lpc = parent.find("LIN-PHYSICAL-CHANNEL")
        tables = lpc.find("SCHEDULE-TABLES")
        assert tables is not None
        assert len(tables.findall("LIN-SCHEDULE-TABLE")) == 1


class TestWriteNetworkEndPoint:
    def test_set_ipv6_configuration_none(self, writer):
        parent = _parent()
        writer.writeIpv6Configuration(parent, None)
        assert len(parent) == 0

    def test_set_ipv6_configuration_full(self, writer):
        cfg = Ipv6Configuration()
        cfg.setAssignmentPriority(_pos_int("1"))
        cfg.setDefaultRouter(_literal("router"))
        cfg.setEnableAnycast(_boolean("true"))
        cfg.setHopCount(_pos_int("64"))
        cfg.setIpAddressPrefixLength(_pos_int("48"))
        cfg.setIpv6Address(_literal("::1"))
        cfg.setIpv6AddressSource(Ipv6AddressSourceEnum().setValue(Ipv6AddressSourceEnum.FIXED))
        parent = _parent()
        writer.writeIpv6Configuration(parent, cfg)
        tag = parent.find("IPV-6-CONFIGURATION")
        assert tag is not None
        assert tag.find("ASSIGNMENT-PRIORITY").text == "1"
        assert tag.find("DEFAULT-ROUTER").text == "router"
        assert tag.find("ENABLE-ANYCAST").text == "true"
        assert tag.find("HOP-COUNT").text == "64"
        assert tag.find("IP-ADDRESS-PREFIX-LENGTH").text == "48"
        assert tag.find("IPV-6-ADDRESS").text == "::1"
        assert tag.find("IPV-6-ADDRESS-SOURCE").text == "FIXED"

    def test_write_network_end_point_addresses_empty(self, writer):
        parent = _parent()
        writer.writeNetworkEndPointNetworkEndPointAddresses(parent, [])
        assert len(parent) == 0

    def test_write_network_end_point_addresses_with_ipv6(self, writer):
        cfg = Ipv6Configuration()
        cfg.setIpv6Address(_literal("::2"))
        parent = _parent()
        writer.writeNetworkEndPointNetworkEndPointAddresses(parent, [cfg])
        addrs = parent.find("NETWORK-ENDPOINT-ADDRESSES")
        assert addrs is not None
        assert addrs.find("IPV-6-CONFIGURATION") is not None

    def test_write_network_end_point_addresses_warns(self):
        w = _warning_writer()
        parent = _parent()
        w.writeNetworkEndPointNetworkEndPointAddresses(parent, ["not_an_address"])
        assert len(parent) == 1

    def test_set_do_ip_entity_none(self, writer):
        parent = _parent()
        writer.setDoIpEntity(parent, "DO-IP-ENTITY", None)
        assert len(parent) == 0

    def test_set_do_ip_entity_full(self, writer):
        entity = DoIpEntity()
        entity.setDoIpEntityRole(_literal("GATEWAY"))
        parent = _parent()
        writer.setDoIpEntity(parent, "DO-IP-ENTITY", entity)
        tag = parent.find("DO-IP-ENTITY")
        assert tag is not None
        assert tag.find("DO-IP-ENTITY-ROLE").text == "GATEWAY"

    def test_set_infrastructure_services_none(self, writer):
        parent = _parent()
        writer.setInfrastructureServices(parent, "INFRASTRUCTURE-SERVICES", None)
        assert len(parent) == 0

    def test_set_infrastructure_services_full(self, writer):
        svc = InfrastructureServices()
        entity = DoIpEntity()
        entity.setDoIpEntityRole(_literal("NODE"))
        svc.setDoIpEntity(entity)
        parent = _parent()
        writer.setInfrastructureServices(parent, "INFRASTRUCTURE-SERVICES", svc)
        tag = parent.find("INFRASTRUCTURE-SERVICES")
        assert tag is not None
        assert tag.find("DO-IP-ENTITY") is not None

    def test_round_trip_infrastructure_services_preserves_values(self, writer):
        svc = InfrastructureServices()
        svc.setChecksum(String().setValue("77"))
        svc.setTimestamp(DateTime().setValue("2024-01-01T00:00:00Z"))
        entity = DoIpEntity()
        entity.setDoIpEntityRole(_literal("NODE"))
        svc.setDoIpEntity(entity)
        parent = _parent()
        writer.setInfrastructureServices(parent, "INFRASTRUCTURE-SERVICES", svc)
        inner = ET.tostring(parent).decode("utf-8")
        root = ET.fromstring("<ROOT xmlns='http://autosar.org/schema/r4.0'>%s</ROOT>" % inner)

        from armodel.parser.arxml_parser import ARXMLParser

        reloaded = ARXMLParser().getInfrastructureServices(root[0], "INFRASTRUCTURE-SERVICES")
        assert reloaded is not None
        assert reloaded.getChecksum().getValue() == "77"
        assert reloaded.getTimestamp().getValue() == "2024-01-01T00:00:00Z"
        assert reloaded.getDoIpEntity().getDoIpEntityRole().getValue() == "NODE"

    def test_write_network_end_point(self, writer):
        pkg = _pkg()
        ep = NetworkEndpoint(pkg, "Ep")
        svc = InfrastructureServices()
        ep.setInfrastructureServices(svc)
        ep.addNetworkEndpointAddress(Ipv6Configuration())
        ep.setPriority(_pos_int("5"))
        parent = _parent()
        writer.writeNetworkEndPoint(parent, ep)
        ne = parent.find("NETWORK-ENDPOINT")
        assert ne is not None
        assert ne.find("INFRASTRUCTURE-SERVICES") is not None
        assert ne.find("NETWORK-ENDPOINT-ADDRESSES") is not None
        assert ne.find("PRIORITY").text == "5"

    def test_write_ethernet_pc_network_end_points_empty(self, writer):
        parent = _parent()
        writer.writeEthernetPhysicalChannelNetworkEndPoints(parent, [])
        assert len(parent) == 0

    def test_write_ethernet_pc_network_end_points(self, writer):
        pkg = _pkg()
        ep = NetworkEndpoint(pkg, "Ep")
        parent = _parent()
        writer.writeEthernetPhysicalChannelNetworkEndPoints(parent, [ep])
        tag = parent.find("NETWORK-ENDPOINTS")
        assert tag is not None
        assert tag.find("NETWORK-ENDPOINT") is not None


class TestWriteSocketConnection:
    def test_set_socket_connection_ipdu_identifier_none(self, writer):
        parent = _parent()
        writer.writeSocketConnectionIpduIdentifier(parent, None)
        assert len(parent) == 0

    def test_set_socket_connection_ipdu_identifier_full(self, writer):
        ident = SocketConnectionIpduIdentifier()
        ident.setHeaderId(_pos_int("100"))
        ident.setPduCollectionSemantics(_literal("LAST"))
        ident.setPduCollectionTrigger(_literal("TRIGGER"))
        ident.setPduTriggeringRef(_ref("PDU-TRIGGERING", "/pt"))
        parent = _parent()
        writer.writeSocketConnectionIpduIdentifier(parent, ident)
        tag = parent.find("SOCKET-CONNECTION-IPDU-IDENTIFIER")
        assert tag is not None
        assert tag.find("HEADER-ID").text == "100"
        assert tag.find("PDU-COLLECTION-SEMANTICS").text == "LAST"
        assert tag.find("PDU-COLLECTION-TRIGGER").text == "TRIGGER"
        assert tag.find("PDU-TRIGGERING-REF") is not None

    def test_set_socket_connection_ipdu_identifier_routing_groups(self, writer):
        ident = SocketConnectionIpduIdentifier()
        ident.addRoutingGroupRef(_ref("SO-AD-ROUTING-GROUP", "/Pkg/Rg1"))
        ident.addRoutingGroupRef(_ref("SO-AD-ROUTING-GROUP", "/Pkg/Rg2"))
        parent = _parent()
        writer.writeSocketConnectionIpduIdentifier(parent, ident)
        tag = parent.find("SOCKET-CONNECTION-IPDU-IDENTIFIER")
        refs = tag.findall("ROUTING-GROUP-REFS/ROUTING-GROUP-REF")
        assert [ref.text for ref in refs] == ["/Pkg/Rg1", "/Pkg/Rg2"]

    def test_set_socket_connection_ipdu_identifier_no_routing_group_wrapper(self, writer):
        ident = SocketConnectionIpduIdentifier()
        ident.setHeaderId(_pos_int("100"))
        parent = _parent()
        writer.writeSocketConnectionIpduIdentifier(parent, ident)
        tag = parent.find("SOCKET-CONNECTION-IPDU-IDENTIFIER")
        assert tag.find("ROUTING-GROUP-REFS") is None

    def test_set_socket_connection_pdus_empty(self, writer):
        parent = _parent()
        writer.setSocketConnectionPdus(parent, "PDUS", [])
        assert len(parent) == 0

    def test_set_socket_connection_pdus_warns(self):
        w = _warning_writer()
        parent = _parent()
        w.setSocketConnectionPdus(parent, "PDUS", ["not_a_pdu"])
        assert len(parent) == 1

    def test_set_socket_connection_pdus(self, writer):
        ident = SocketConnectionIpduIdentifier()
        ident.setHeaderId(_pos_int("200"))
        parent = _parent()
        writer.setSocketConnectionPdus(parent, "PDUS", [ident])
        tag = parent.find("PDUS")
        assert tag is not None
        assert tag.find("SOCKET-CONNECTION-IPDU-IDENTIFIER") is not None

    def test_set_socket_connection_none(self, writer):
        parent = _parent()
        writer.writeSocketConnection(parent, None)
        assert len(parent) == 0

    def test_set_socket_connection_full(self, writer):
        conn = SocketConnection()
        conn.setRuntimePortConfiguration(RuntimeAddressConfigurationEnum().setValue(RuntimeAddressConfigurationEnum.SD))
        conn.setShortLabel(Identifier().setValue("lbl"))
        parent = _parent()
        writer.writeSocketConnection(parent, conn)
        sc = parent.find("SOCKET-CONNECTION")
        assert sc is not None
        assert sc.find("RUNTIME-PORT-CONFIGURATION").text == "SD"
        assert sc.find("SHORT-LABEL").text == "lbl"


class TestWriteSocketConnectionBundle:
    def test_write_bundle_connections_empty(self, writer):
        pkg = _pkg()
        bundle = SocketConnectionBundle(pkg, "Bundle")
        parent = _parent()
        writer.writeSocketConnectionBundleConnections(parent, bundle)
        assert len(parent) == 0

    def test_write_bundle_connections_warns(self):
        w = _warning_writer()
        pkg = _pkg()
        bundle = SocketConnectionBundle(pkg, "Bundle")
        bundle.addBundledConnection("not_a_conn")
        parent = _parent()
        w.writeSocketConnectionBundleConnections(parent, bundle)
        assert len(parent) == 1

    def test_write_bundle_connections(self, writer):
        pkg = _pkg()
        bundle = SocketConnectionBundle(pkg, "Bundle")
        conn = SocketConnection()
        conn.setShortLabel(_literal("c1"))
        bundle.addBundledConnection(conn)
        parent = _parent()
        writer.writeSocketConnectionBundleConnections(parent, bundle)
        bc = parent.find("BUNDLED-CONNECTIONS")
        assert bc is not None
        assert bc.find("SOCKET-CONNECTION") is not None

    def test_write_socket_connection_bundle_none(self, writer):
        parent = _parent()
        writer.writeSocketConnectionBundle(parent, None)
        assert len(parent) == 0

    def test_write_socket_connection_bundle_full(self, writer):
        pkg = _pkg()
        bundle = SocketConnectionBundle(pkg, "Bundle")
        conn = SocketConnection()
        conn.setShortLabel(_literal("c2"))
        bundle.addBundledConnection(conn)
        bundle.setServerPortRef(_ref("PORT", "/sport"))
        parent = _parent()
        writer.writeSocketConnectionBundle(parent, bundle)
        scb = parent.find("SOCKET-CONNECTION-BUNDLE")
        assert scb is not None
        assert scb.find("BUNDLED-CONNECTIONS") is not None
        assert scb.find("SERVER-PORT-REF") is not None

    def test_write_soad_config_connection_bundles_empty(self, writer):
        cfg = SoAdConfig()
        parent = _parent()
        writer.writeSoAdConfigConnectionBundles(parent, cfg)
        assert len(parent) == 0

    def test_write_soad_config_connection_bundles_warns(self):
        w = _warning_writer()
        cfg = SoAdConfig()
        cfg.connectionBundles.append("not_a_bundle")
        parent = _parent()
        w.writeSoAdConfigConnectionBundles(parent, cfg)
        assert len(parent) == 1

    def test_write_soad_config_connection_bundles(self, writer):
        pkg = _pkg()
        cfg = SoAdConfig()
        bundle = SocketConnectionBundle(pkg, "Bundle")
        cfg.connectionBundles.append(bundle)
        parent = _parent()
        writer.writeSoAdConfigConnectionBundles(parent, cfg)
        cb = parent.find("CONNECTION-BUNDLES")
        assert cb is not None
        assert cb.find("SOCKET-CONNECTION-BUNDLE") is not None


class TestWriteTransportProtocols:
    def test_set_tp_port_none(self, writer):
        parent = _parent()
        writer.setTpPort(parent, "UDP-TP-PORT", None)
        assert len(parent) == 0

    def test_set_tp_port_full(self, writer):
        port = TpPort()
        port.setDynamicallyAssigned(_boolean("true"))
        port.setPortNumber(_pos_int("8080"))
        parent = _parent()
        writer.setTpPort(parent, "UDP-TP-PORT", port)
        tag = parent.find("UDP-TP-PORT")
        assert tag is not None
        assert tag.find("DYNAMICALLY-ASSIGNED").text == "true"
        assert tag.find("PORT-NUMBER").text == "8080"

    def test_write_udp_tp(self, writer):
        tp = UdpTp()
        port = TpPort()
        port.setPortNumber(_pos_int("1234"))
        tp.setUdpTpPort(port)
        parent = _parent()
        writer.writeUdpTp(parent, tp)
        utp = parent.find("UDP-TP")
        assert utp is not None
        assert utp.find("UDP-TP-PORT") is not None

    def test_write_tcp_tp(self, writer):
        tp = TcpTp()
        tp.setKeepAliveInterval(_time("1.0"))
        tp.setKeepAliveProbesMax(_pos_int("3"))
        tp.setKeepAliveTime(_time("2.0"))
        tp.setKeepAlives(_boolean("true"))
        tp.setNaglesAlgorithm(_boolean("false"))
        port = TpPort()
        port.setPortNumber(_pos_int("5678"))
        tp.setTcpTpPort(port)
        parent = _parent()
        writer.writeTcpTp(parent, tp)
        ttp = parent.find("TCP-TP")
        assert ttp is not None
        assert ttp.find("KEEP-ALIVE-INTERVAL").text == "1.0"
        assert ttp.find("KEEP-ALIVE-PROBES-MAX").text == "3"
        assert ttp.find("KEEP-ALIVE-TIME").text == "2.0"
        assert ttp.find("KEEP-ALIVES").text == "true"
        assert ttp.find("NAGLES-ALGORITHM").text == "false"
        assert ttp.find("TCP-TP-PORT") is not None

    def test_write_generic_tp(self, writer):
        tp = GenericTp()
        tp.setTpAddress(_literal("addr"))
        tp.setTpTechnology(_literal("tech"))
        parent = _parent()
        writer.writeGenericTp(parent, tp)
        gtp = parent.find("GENERIC-TP")
        assert gtp is not None
        assert gtp.find("TP-ADDRESS").text == "addr"
        assert gtp.find("TP-TECHNOLOGY").text == "tech"

    def test_write_tp_configuration_none(self, writer):
        parent = _parent()
        writer.setTransportProtocolConfiguration(parent, "TP-CONFIGURATION", None)
        assert len(parent) == 0

    def test_write_tp_configuration_udp(self, writer):
        tp = UdpTp()
        parent = _parent()
        writer.setTransportProtocolConfiguration(parent, "TP-CONFIGURATION", tp)
        cfg = parent.find("TP-CONFIGURATION")
        assert cfg is not None
        assert cfg.find("UDP-TP") is not None

    def test_write_tp_configuration_tcp(self, writer):
        tp = TcpTp()
        parent = _parent()
        writer.setTransportProtocolConfiguration(parent, "TP-CONFIGURATION", tp)
        cfg = parent.find("TP-CONFIGURATION")
        assert cfg is not None
        assert cfg.find("TCP-TP") is not None

    def test_write_tp_configuration_generic(self, writer):
        tp = GenericTp()
        parent = _parent()
        writer.setTransportProtocolConfiguration(parent, "TP-CONFIGURATION", tp)
        cfg = parent.find("TP-CONFIGURATION")
        assert cfg is not None
        assert cfg.find("GENERIC-TP") is not None

    def test_write_tp_configuration_warns(self):
        w = _warning_writer()
        parent = _parent()
        w.setTransportProtocolConfiguration(parent, "TP-CONFIGURATION", "not_a_tp")
        assert len(parent) == 1


class TestWriteConsumedEventGroup:
    def test_write_ceg_routing_group_refs_empty(self, writer):
        pkg = _pkg()
        group = ConsumedEventGroup(pkg, "Group")
        parent = _parent()
        writer.writeConsumedEventGroupRoutingGroupRefs(parent, group)
        assert len(parent) == 0

    def test_write_ceg_routing_group_refs(self, writer):
        pkg = _pkg()
        group = ConsumedEventGroup(pkg, "Group")
        group.addRoutingGroupRef(_ref("ROUTING-GROUP", "/rg"))
        parent = _parent()
        writer.writeConsumedEventGroupRoutingGroupRefs(parent, group)
        refs = parent.find("ROUTING-GROUP-REFS")
        assert refs is not None
        assert len(refs.findall("ROUTING-GROUP-REF")) == 1

    def test_set_request_response_delay_none(self, writer):
        parent = _parent()
        writer.setRequestResponseDelay(parent, "RRD", None)
        assert len(parent) == 0

    def test_set_request_response_delay_full(self, writer):
        rrd = RequestResponseDelay()
        rrd.setMaxValue(_time("1.0"))
        rrd.setMinValue(_time("0.1"))
        parent = _parent()
        writer.setRequestResponseDelay(parent, "REQUEST-RESPONSE-DELAY", rrd)
        tag = parent.find("REQUEST-RESPONSE-DELAY")
        assert tag is not None
        assert tag.find("MAX-VALUE").text == "1.0"
        assert tag.find("MIN-VALUE").text == "0.1"

    def test_set_initial_sd_delay_config_none(self, writer):
        parent = _parent()
        writer.setInitialSdDelayConfig(parent, "INIT", None)
        assert len(parent) == 0

    def test_set_initial_sd_delay_config_full(self, writer):
        cfg = InitialSdDelayConfig()
        cfg.setInitialDelayMaxValue(_time("1.5"))
        cfg.setInitialDelayMinValue(_time("0.5"))
        cfg.setInitialRepetitionsBaseDelay(_time("0.2"))
        cfg.setInitialRepetitionsMax(_pos_int("3"))
        parent = _parent()
        writer.setInitialSdDelayConfig(parent, "INITIAL-FIND-BEHAVIOR", cfg)
        tag = parent.find("INITIAL-FIND-BEHAVIOR")
        assert tag is not None
        assert tag.find("INITIAL-DELAY-MAX-VALUE").text == "1.5"
        assert tag.find("INITIAL-DELAY-MIN-VALUE").text == "0.5"
        assert tag.find("INITIAL-REPETITIONS-BASE-DELAY").text == "0.2"
        assert tag.find("INITIAL-REPETITIONS-MAX").text == "3"

    def test_set_sd_client_config_none(self, writer):
        parent = _parent()
        writer.setSdClientConfig(parent, "SD-CLIENT-CONFIG", None)
        assert len(parent) == 0

    def test_set_sd_client_config_full(self, writer):
        cfg = SdClientConfig()
        cfg.setClientServiceMajorVersion(_pos_int("1"))
        cfg.setClientServiceMinorVersion(_pos_int("0"))
        init = InitialSdDelayConfig()
        init.setInitialRepetitionsMax(_pos_int("2"))
        cfg.setInitialFindBehavior(init)
        rrd = RequestResponseDelay()
        rrd.setMaxValue(_time("0.5"))
        cfg.setRequestResponseDelay(rrd)
        cfg.setTtl(_pos_int("100"))
        parent = _parent()
        writer.setSdClientConfig(parent, "SD-CLIENT-CONFIG", cfg)
        tag = parent.find("SD-CLIENT-CONFIG")
        assert tag is not None
        assert tag.find("CLIENT-SERVICE-MAJOR-VERSION").text == "1"
        assert tag.find("CLIENT-SERVICE-MINOR-VERSION").text == "0"
        assert tag.find("INITIAL-FIND-BEHAVIOR") is not None
        assert tag.find("REQUEST-RESPONSE-DELAY") is not None
        assert tag.find("TTL").text == "100"

    def test_write_consumed_event_group_none(self, writer):
        parent = _parent()
        writer.writeConsumedEventGroup(parent, None)
        assert len(parent) == 0

    def test_write_consumed_event_group_full(self, writer):
        pkg = _pkg()
        group = ConsumedEventGroup(pkg, "Group")
        group.setApplicationEndpointRef(_ref("APPLICATION-ENDPOINT", "/ae"))
        group.setEventGroupIdentifier(_pos_int("7"))
        group.addRoutingGroupRef(_ref("ROUTING-GROUP", "/rg"))
        cfg = SdClientConfig()
        cfg.setTtl(_pos_int("50"))
        group.setSdClientConfig(cfg)
        parent = _parent()
        writer.writeConsumedEventGroup(parent, group)
        ceg = parent.find("CONSUMED-EVENT-GROUP")
        assert ceg is not None
        assert ceg.find("APPLICATION-ENDPOINT-REF") is not None
        assert ceg.find("EVENT-GROUP-IDENTIFIER").text == "7"
        assert ceg.find("ROUTING-GROUP-REFS") is not None
        assert ceg.find("SD-CLIENT-CONFIG") is not None


class TestWriteConsumedServiceInstance:
    def test_write_csi_consumed_event_groups_empty(self, writer):
        pkg = _pkg()
        inst = ConsumedServiceInstance(pkg, "Csi")
        parent = _parent()
        writer.writeConsumedServiceInstanceConsumedEventGroups(parent, inst)
        assert len(parent) == 0

    def test_write_csi_consumed_event_groups_warns(self):
        w = _warning_writer()
        pkg = _pkg()
        inst = ConsumedServiceInstance(pkg, "Csi")
        inst.consumedEventGroups.append("not_a_group")
        parent = _parent()
        w.writeConsumedServiceInstanceConsumedEventGroups(parent, inst)
        assert len(parent) == 1

    def test_write_csi_consumed_event_groups(self, writer):
        pkg = _pkg()
        inst = ConsumedServiceInstance(pkg, "Csi")
        inst.createConsumedEventGroup("Group")
        parent = _parent()
        writer.writeConsumedServiceInstanceConsumedEventGroups(parent, inst)
        groups = parent.find("CONSUMED-EVENT-GROUPS")
        assert groups is not None
        assert groups.find("CONSUMED-EVENT-GROUP") is not None

    def test_write_consumed_service_instance_none(self, writer):
        parent = _parent()
        writer.writeConsumedServiceInstance(parent, None)
        assert len(parent) == 0

    def test_write_consumed_service_instance_full(self, writer):
        pkg = _pkg()
        inst = ConsumedServiceInstance(pkg, "Csi")
        inst.createConsumedEventGroup("Group")
        inst.setProvidedServiceInstanceRef(_ref("PROVIDED-SERVICE-INSTANCE", "/psi"))
        cfg = SdClientConfig()
        cfg.setTtl(_pos_int("30"))
        inst.setSdClientConfig(cfg)
        parent = _parent()
        writer.writeConsumedServiceInstance(parent, inst)
        csi = parent.find("CONSUMED-SERVICE-INSTANCE")
        assert csi is not None
        assert csi.find("CONSUMED-EVENT-GROUPS") is not None
        assert csi.find("PROVIDED-SERVICE-INSTANCE-REF") is not None
        assert csi.find("SD-CLIENT-CONFIG") is not None


class TestWriteSocketAddressAppEndpointConsumedServiceInstances:
    def test_write_empty(self, writer):
        pkg = _pkg()
        ep = ApplicationEndpoint(pkg, "Ep")
        parent = _parent()
        writer.writeSocketAddressApplicationEndpointConsumedServiceInstances(parent, ep)  # noqa: E501
        assert len(parent) == 0

    def test_write_warns(self):
        w = _warning_writer()
        pkg = _pkg()
        ep = ApplicationEndpoint(pkg, "Ep")
        ep.consumedServiceInstances.append("not_a_csi")
        parent = _parent()
        w.writeSocketAddressApplicationEndpointConsumedServiceInstances(parent, ep)  # noqa: E501
        assert len(parent) == 1

    def test_write_with_instance(self, writer):
        pkg = _pkg()
        ep = ApplicationEndpoint(pkg, "Ep")
        ep.createConsumedServiceInstance("Csi")
        parent = _parent()
        writer.writeSocketAddressApplicationEndpointConsumedServiceInstances(parent, ep)  # noqa: E501
        tag = parent.find("CONSUMED-SERVICE-INSTANCES")
        assert tag is not None
        assert tag.find("CONSUMED-SERVICE-INSTANCE") is not None


class TestWriteEventHandler:
    def test_set_sd_server_config_none(self, writer):
        parent = _parent()
        writer.setSdServerConfig(parent, "SD-SERVER-CONFIG", None)
        assert len(parent) == 0

    def test_set_sd_server_config_full(self, writer):
        cfg = SdServerConfig()
        init = InitialSdDelayConfig()
        init.setInitialRepetitionsMax(_pos_int("2"))
        cfg.setInitialOfferBehavior(init)
        cfg.setOfferCyclicDelay(_time("0.5"))
        rrd = RequestResponseDelay()
        rrd.setMaxValue(_time("1.0"))
        cfg.setRequestResponseDelay(rrd)
        cfg.setServerServiceMajorVersion(_pos_int("2"))
        cfg.setServerServiceMinorVersion(_pos_int("1"))
        cfg.setTtl(_pos_int("200"))
        parent = _parent()
        writer.setSdServerConfig(parent, "SD-SERVER-CONFIG", cfg)
        tag = parent.find("SD-SERVER-CONFIG")
        assert tag is not None
        assert tag.find("INITIAL-OFFER-BEHAVIOR") is not None
        assert tag.find("OFFER-CYCLIC-DELAY").text == "0.5"
        assert tag.find("REQUEST-RESPONSE-DELAY") is not None
        assert tag.find("SERVER-SERVICE-MAJOR-VERSION").text == "2"
        assert tag.find("SERVER-SERVICE-MINOR-VERSION").text == "1"
        assert tag.find("TTL").text == "200"

    def test_write_event_handler_none(self, writer):
        parent = _parent()
        writer.writeEventHandler(parent, None)
        assert len(parent) == 0

    def test_write_event_handler_full(self, writer):
        pkg = _pkg()
        handler = EventHandler(pkg, "Handler")
        handler.setEventGroupIdentifier(_pos_int("42"))
        handler.addConsumedEventGroupRef(_ref("CONSUMED-EVENT-GROUP", "/ceg"))
        handler.setMulticastThreshold(_pos_int("5"))
        handler.addRoutingGroupRef(_ref("ROUTING-GROUP", "/rg"))
        cfg = SdServerConfig()
        cfg.setTtl(_pos_int("100"))
        handler.setSdServerConfig(cfg)
        parent = _parent()
        writer.writeEventHandler(parent, handler)
        eh = parent.find("EVENT-HANDLER")
        assert eh is not None
        assert eh.find("EVENT-GROUP-IDENTIFIER").text == "42"
        refs = eh.find("CONSUMED-EVENT-GROUP-REFS")
        assert refs is not None
        assert len(refs.findall("CONSUMED-EVENT-GROUP-REF")) == 1
        assert eh.find("MULTICAST-THRESHOLD").text == "5"
        rrefs = eh.find("ROUTING-GROUP-REFS")
        assert rrefs is not None
        assert len(rrefs.findall("ROUTING-GROUP-REF")) == 1
        assert eh.find("SD-SERVER-CONFIG") is not None

    def test_write_psi_event_handlers_empty(self, writer):
        pkg = _pkg()
        inst = ProvidedServiceInstance(pkg, "Psi")
        parent = _parent()
        writer.writeProvidedServiceInstanceEventHandlers(parent, inst)
        assert len(parent) == 0

    def test_write_psi_event_handlers_warns(self):
        w = _warning_writer()
        pkg = _pkg()
        inst = ProvidedServiceInstance(pkg, "Psi")
        inst.eventHandlers.append("not_a_handler")
        parent = _parent()
        w.writeProvidedServiceInstanceEventHandlers(parent, inst)
        assert len(parent) == 1

    def test_write_psi_event_handlers(self, writer):
        pkg = _pkg()
        inst = ProvidedServiceInstance(pkg, "Psi")
        inst.createEventHandler("Handler")
        parent = _parent()
        writer.writeProvidedServiceInstanceEventHandlers(parent, inst)
        ehs = parent.find("EVENT-HANDLERS")
        assert ehs is not None
        assert ehs.find("EVENT-HANDLER") is not None

    def test_write_provided_service_instance_none(self, writer):
        parent = _parent()
        writer.writeProvidedServiceInstance(parent, None)
        assert len(parent) == 0

    def test_write_provided_service_instance_full(self, writer):
        pkg = _pkg()
        inst = ProvidedServiceInstance(pkg, "Psi")
        inst.createEventHandler("Handler")
        inst.setInstanceIdentifier(_pos_int("9"))
        cfg = SdServerConfig()
        cfg.setTtl(_pos_int("80"))
        inst.setSdServerConfig(cfg)
        inst.setServiceIdentifier(_pos_int("11"))
        parent = _parent()
        writer.writeProvidedServiceInstance(parent, inst)
        psi = parent.find("PROVIDED-SERVICE-INSTANCE")
        assert psi is not None
        assert psi.find("EVENT-HANDLERS") is not None
        assert psi.find("INSTANCE-IDENTIFIER").text == "9"
        assert psi.find("SD-SERVER-CONFIG") is not None
        assert psi.find("SERVICE-IDENTIFIER").text == "11"

    def test_write_sa_app_endpoint_psi_empty(self, writer):
        pkg = _pkg()
        ep = ApplicationEndpoint(pkg, "Ep")
        parent = _parent()
        writer.writeSocketAddressApplicationEndpointProvidedServiceInstance(parent, ep)  # noqa: E501
        assert len(parent) == 0

    def test_write_sa_app_endpoint_psi_warns(self):
        w = _warning_writer()
        pkg = _pkg()
        ep = ApplicationEndpoint(pkg, "Ep")
        ep.providedServiceInstances.append("not_a_psi")
        parent = _parent()
        w.writeSocketAddressApplicationEndpointProvidedServiceInstance(parent, ep)  # noqa: E501
        assert len(parent) == 1

    def test_write_sa_app_endpoint_psi(self, writer):
        pkg = _pkg()
        ep = ApplicationEndpoint(pkg, "Ep")
        ep.createProvidedServiceInstance("Psi")
        parent = _parent()
        writer.writeSocketAddressApplicationEndpointProvidedServiceInstance(parent, ep)  # noqa: E501
        tag = parent.find("PROVIDED-SERVICE-INSTANCES")
        assert tag is not None
        assert tag.find("PROVIDED-SERVICE-INSTANCE") is not None


class TestWriteSocketAddress:
    def test_write_sa_app_endpoint_no_endpoint(self, writer):
        pkg = _pkg()
        addr = SocketAddress(pkg, "Addr")
        parent = _parent()
        writer.writeSocketAddressApplicationEndpoint(parent, addr)
        assert len(parent) == 0

    def test_write_sa_app_endpoint_full(self, writer):
        pkg = _pkg()
        addr = SocketAddress(pkg, "Addr")
        ep = addr.createApplicationEndpoint("Ep")
        ep.createConsumedServiceInstance("Csi")
        ep.setNetworkEndpointRef(_ref("NETWORK-ENDPOINT", "/ne"))
        ep.setPriority(_pos_int("3"))
        ep.createProvidedServiceInstance("Psi")
        tp = UdpTp()
        ep.setTpConfiguration(tp)
        parent = _parent()
        writer.writeSocketAddressApplicationEndpoint(parent, addr)
        ae = parent.find("APPLICATION-ENDPOINT")
        assert ae is not None
        assert ae.find("CONSUMED-SERVICE-INSTANCES") is not None
        assert ae.find("NETWORK-ENDPOINT-REF") is not None
        assert ae.find("PRIORITY").text == "3"
        assert ae.find("PROVIDED-SERVICE-INSTANCES") is not None
        assert ae.find("TP-CONFIGURATION") is not None

    def test_write_sa_multicast_connector_refs_empty(self, writer):
        pkg = _pkg()
        addr = SocketAddress(pkg, "Addr")
        parent = _parent()
        writer.writeSocketAddressMulticastConnectorRefs(parent, addr)
        assert len(parent) == 0

    def test_write_sa_multicast_connector_refs(self, writer):
        pkg = _pkg()
        addr = SocketAddress(pkg, "Addr")
        addr.addMulticastConnectorRef(_ref("MULTICAST-CONNECTOR", "/mc"))
        parent = _parent()
        writer.writeSocketAddressMulticastConnectorRefs(parent, addr)
        refs = parent.find("MULTICAST-CONNECTOR-REFS")
        assert refs is not None
        assert len(refs.findall("MULTICAST-CONNECTOR-REF")) == 1

    def test_write_socket_address(self, writer):
        pkg = _pkg()
        addr = SocketAddress(pkg, "Addr")
        addr.createApplicationEndpoint("Ep")
        addr.addMulticastConnectorRef(_ref("MULTICAST-CONNECTOR", "/mc"))
        addr.setConnectorRef(_ref("CONNECTOR", "/conn"))
        addr.setDifferentiatedServiceField(_pos_int("46"))
        parent = _parent()
        writer.writeSocketAddress(parent, addr)
        sa = parent.find("SOCKET-ADDRESS")
        assert sa is not None
        assert sa.find("APPLICATION-ENDPOINT") is not None
        assert sa.find("MULTICAST-CONNECTOR-REFS") is not None
        assert sa.find("CONNECTOR-REF") is not None
        assert sa.find("DIFFERENTIATED-SERVICE-FIELD").text == "46"

    def test_write_soad_config_socket_addresses_empty(self, writer):
        cfg = SoAdConfig()
        parent = _parent()
        writer.writeSoAdConfigSocketAddresses(parent, cfg)
        assert len(parent) == 0

    def test_write_soad_config_socket_addresses_warns(self):
        w = _warning_writer()
        cfg = SoAdConfig()
        cfg.socketAddresses.append("not_an_addr")
        parent = _parent()
        w.writeSoAdConfigSocketAddresses(parent, cfg)
        assert len(parent) == 1

    def test_write_soad_config_socket_addresses(self, writer):
        pkg = _pkg()
        cfg = SoAdConfig()
        addr = SocketAddress(pkg, "Addr")
        cfg.socketAddresses.append(addr)
        parent = _parent()
        writer.writeSoAdConfigSocketAddresses(parent, cfg)
        tag = parent.find("SOCKET-ADDRESSS")
        assert tag is not None
        assert tag.find("SOCKET-ADDRESS") is not None

    def test_write_soad_config_none(self, writer):
        parent = _parent()
        writer.setSoAdConfig(parent, "SO-AD-CONFIG", None)
        assert len(parent) == 0

    def test_write_soad_config_full(self, writer):
        pkg = _pkg()
        cfg = SoAdConfig()
        bundle = SocketConnectionBundle(pkg, "Bundle")
        cfg.connectionBundles.append(bundle)
        addr = SocketAddress(pkg, "Addr")
        cfg.socketAddresses.append(addr)
        parent = _parent()
        writer.setSoAdConfig(parent, "SO-AD-CONFIG", cfg)
        tag = parent.find("SO-AD-CONFIG")
        assert tag is not None
        assert tag.find("CONNECTION-BUNDLES") is not None
        assert tag.find("SOCKET-ADDRESSS") is not None


class TestWriteEthernetPhysicalChannel:
    def test_write_ethernet_pc_vlan_none(self, writer):
        pkg = _pkg()
        ch = EthernetPhysicalChannel(pkg, "EthCh")
        parent = _parent()
        writer.writeEthernetPhysicalChannelVlan(parent, ch)
        assert len(parent) == 0

    def test_write_ethernet_pc_vlan(self, writer):
        pkg = _pkg()
        ch = EthernetPhysicalChannel(pkg, "EthCh")
        ch.createVlanConfig("Vlan")
        parent = _parent()
        writer.writeEthernetPhysicalChannelVlan(parent, ch)
        vlan = parent.find("VLAN")
        assert vlan is not None

    def test_write_ethernet_physical_channel(self, writer):
        pkg = _pkg()
        ch = EthernetPhysicalChannel(pkg, "EthCh")
        ch.createNetworkEndpoint("Ep")
        cfg = SoAdConfig()
        ch.setSoAdConfig(cfg)
        ch.createVlanConfig("Vlan")
        parent = _parent()
        writer.writeEthernetPhysicalChannel(parent, ch)
        epc = parent.find("ETHERNET-PHYSICAL-CHANNEL")
        assert epc is not None
        assert epc.find("NETWORK-ENDPOINTS") is not None
        assert epc.find("SO-AD-CONFIG") is not None
        assert epc.find("VLAN") is not None

    def test_write_ethernet_physical_channel_roundtrip(self, writer):
        from armodel.parser.arxml_parser import ARXMLParser

        NS = "http://autosar.org/schema/r4.0"
        pkg = _pkg()
        ch = EthernetPhysicalChannel(pkg, "EthCh")
        ch.createNetworkEndpoint("Ep")
        ch.setSoAdConfig(SoAdConfig())
        vlan = ch.createVlanConfig("Vlan")
        vlan.setVlanIdentifier(PositiveInteger().setValue("100"))
        vlan.setChecksum(String().setValue("1234"))
        vlan.setTimestamp(DateTime().setValue("2024-01-01T00:00:00Z"))

        parent = _parent()
        writer.writeEthernetPhysicalChannel(parent, ch)
        xml_str = ET.tostring(parent).decode().replace("<PARENT>", '<PARENT xmlns="%s">' % NS, 1)
        namespaced = ET.fromstring(xml_str)

        reparsed = EthernetPhysicalChannel(pkg, "EthCh2")
        parser = ARXMLParser()
        ARXMLParser().readEthernetPhysicalChannel(parser.find(namespaced, "ETHERNET-PHYSICAL-CHANNEL"), reparsed)
        endpoints = reparsed.getNetworkEndpoints()
        assert len(endpoints) == 1
        assert endpoints[0].getShortName() == "Ep"
        assert isinstance(reparsed.getSoAdConfig(), SoAdConfig)
        assert reparsed.getVlan().getShortName() == "Vlan"
        assert reparsed.getVlan().getVlanIdentifier().getValue() == 100
        assert reparsed.getVlan().getChecksum().getValue() == "1234"
        assert reparsed.getVlan().getTimestamp().getValue() == "2024-01-01T00:00:00Z"

    def test_write_ethernet_physical_channel_empty_aggrs_roundtrip(self, writer):
        from armodel.parser.arxml_parser import ARXMLParser

        NS = "http://autosar.org/schema/r4.0"
        pkg = _pkg()
        ch = EthernetPhysicalChannel(pkg, "EthCh")

        parent = _parent()
        writer.writeEthernetPhysicalChannel(parent, ch)
        epc = parent.find("ETHERNET-PHYSICAL-CHANNEL")
        assert epc.find("NETWORK-ENDPOINTS") is None
        assert epc.find("SO-AD-CONFIG") is None
        assert epc.find("VLAN") is None

        xml_str = ET.tostring(parent).decode().replace("<PARENT>", '<PARENT xmlns="%s">' % NS, 1)
        namespaced = ET.fromstring(xml_str)

        reparsed = EthernetPhysicalChannel(pkg, "EthCh2")
        parser = ARXMLParser()
        ARXMLParser().readEthernetPhysicalChannel(parser.find(namespaced, "ETHERNET-PHYSICAL-CHANNEL"), reparsed)
        assert reparsed.getNetworkEndpoints() == []
        assert reparsed.getSoAdConfig() is None
        assert reparsed.getVlan() is None


class TestWriteFlexrayPhysicalChannel:
    def test_write_flexray_physical_channel(self, writer):
        pkg = _pkg()
        ch = FlexrayPhysicalChannel(pkg, "FlCh")
        ch.setChannelName(_literal("CHANNEL-A"))
        parent = _parent()
        writer.writeFlexrayPhysicalChannel(parent, ch)
        fpc = parent.find("FLEXRAY-PHYSICAL-CHANNEL")
        assert fpc is not None
        assert fpc.find("CHANNEL-NAME").text == "CHANNEL-A"


class TestWriteCommunicationCluster:
    def test_write_comm_cluster_physical_channels_empty(self, writer):
        pkg = _pkg()
        cluster = CanCluster(pkg, "Cluster")
        parent = _parent()
        writer.writeCommunicationClusterPhysicalChannels(parent, cluster)
        assert len(parent) == 0

    def test_write_comm_cluster_physical_channels_warns(self):
        w = _warning_writer()
        pkg = _pkg()
        cluster = CanCluster(pkg, "Cluster")
        cluster.addReferrableElement(MagicMock())
        parent = _parent()
        w.writeCommunicationClusterPhysicalChannels(parent, cluster)
        assert len(parent) == 0

    def test_write_comm_cluster_physical_channels_warns_branch(self):
        w = _warning_writer()
        cluster = MagicMock()
        cluster.getPhysicalChannels.return_value = ["not_a_channel"]
        parent = _parent()
        w.writeCommunicationClusterPhysicalChannels(parent, cluster)
        assert parent.find("PHYSICAL-CHANNELS") is not None

    def test_write_comm_cluster_physical_channels_all_types(self, writer):
        pkg = _pkg()
        cluster = CanCluster(pkg, "Cluster")
        cluster.createCanPhysicalChannel("CanCh")
        cluster.createLinPhysicalChannel("LinCh")
        cluster.createEthernetPhysicalChannel("EthCh")
        cluster.createFlexrayPhysicalChannel("FlCh")
        parent = _parent()
        writer.writeCommunicationClusterPhysicalChannels(parent, cluster)
        channels = parent.find("PHYSICAL-CHANNELS")
        assert channels is not None
        assert len(channels.findall("CAN-PHYSICAL-CHANNEL")) == 1
        assert len(channels.findall("LIN-PHYSICAL-CHANNEL")) == 1
        assert len(channels.findall("ETHERNET-PHYSICAL-CHANNEL")) == 1
        assert len(channels.findall("FLEXRAY-PHYSICAL-CHANNEL")) == 1

    def test_write_communication_cluster(self, writer):
        pkg = _pkg()
        cluster = CanCluster(pkg, "Cluster")
        cluster.setBaudrate(_pos_int("500000"))
        cluster.setProtocolName(_literal("CAN"))
        cluster.setProtocolVersion(_literal("2.0"))
        cluster.createCanPhysicalChannel("CanCh")
        parent = _parent()
        writer.writeCommunicationCluster(parent, cluster)
        assert parent.find("BAUDRATE").text == "500000"
        assert parent.find("PROTOCOL-NAME").text == "CAN"
        assert parent.find("PROTOCOL-VERSION").text == "2.0"
        assert parent.find("PHYSICAL-CHANNELS") is not None


class TestWriteAbstractCanCluster:
    def test_set_can_cluster_bus_off_recovery_none(self, writer):
        parent = _parent()
        writer.setCanClusterBusOffRecovery(parent, "BUS-OFF-RECOVERY", None)
        assert len(parent) == 0

    def test_set_can_cluster_bus_off_recovery_full(self, writer):
        rec = CanClusterBusOffRecovery()
        rec.setBorCounterL1ToL2(_pos_int("8"))
        rec.setBorTimeL1(_time("0.1"))
        rec.setBorTimeL2(_time("0.2"))
        parent = _parent()
        writer.setCanClusterBusOffRecovery(parent, "BUS-OFF-RECOVERY", rec)
        tag = parent.find("BUS-OFF-RECOVERY")
        assert tag is not None
        assert tag.find("BOR-COUNTER-L-1-TO-L-2").text == "8"
        assert tag.find("BOR-TIME-L-1").text == "0.1"
        assert tag.find("BOR-TIME-L-2").text == "0.2"

    def test_write_abstract_can_cluster(self, writer):
        pkg = _pkg()
        cluster = CanCluster(pkg, "Cluster")
        rec = CanClusterBusOffRecovery()
        rec.setBorCounterL1ToL2(_pos_int("16"))
        cluster.setBusOffRecovery(rec)
        cluster.setCanFdBaudrate(_pos_int("2000000"))
        cluster.setCanXlBaudrate(_pos_int("10000000"))
        parent = _parent()
        writer.writeAbstractCanCluster(parent, cluster)
        assert parent.find("BUS-OFF-RECOVERY") is not None
        assert parent.find("CAN-FD-BAUDRATE").text == "2000000"
        assert parent.find("CAN-XL-BAUDRATE").text == "10000000"
        assert parent.find("SPEED") is None


class TestWriteLinCluster:
    def test_write_lin_cluster_none(self, writer):
        parent = _parent()
        writer.writeLinCluster(parent, None)
        assert len(parent) == 0

    def test_write_lin_cluster_full(self, writer):
        pkg = _pkg()
        cluster = LinCluster(pkg, "LinCluster")
        cluster.setBaudrate(_pos_int("19200"))
        cluster.setProtocolName(_literal("LIN"))
        cluster.setProtocolVersion(_literal("2.1"))
        cluster.createLinPhysicalChannel("LinCh")
        parent = _parent()
        writer.writeLinCluster(parent, cluster)
        lc = parent.find("LIN-CLUSTER")
        assert lc is not None
        variants = lc.find("LIN-CLUSTER-VARIANTS")
        assert variants is not None
        cond = variants.find("LIN-CLUSTER-CONDITIONAL")
        assert cond is not None
        assert cond.find("BAUDRATE").text == "19200"
        assert cond.find("PROTOCOL-NAME").text == "LIN"
        assert cond.find("PROTOCOL-VERSION").text == "2.1"
        assert cond.find("PHYSICAL-CHANNELS") is not None


class TestWriteCanCluster:
    def test_write_can_cluster_none(self, writer):
        parent = _parent()
        writer.writeCanCluster(parent, None)
        assert len(parent) == 0

    def test_write_can_cluster_full(self, writer):
        pkg = _pkg()
        cluster = CanCluster(pkg, "CanCluster")
        cluster.setBaudrate(_pos_int("500000"))
        cluster.setProtocolName(_literal("CAN"))
        cluster.setProtocolVersion(_literal("2.0"))
        cluster.createCanPhysicalChannel("CanCh")
        rec = CanClusterBusOffRecovery()
        rec.setBorCounterL1ToL2(_pos_int("4"))
        cluster.setBusOffRecovery(rec)
        cluster.setCanFdBaudrate(_pos_int("2000000"))
        parent = _parent()
        writer.writeCanCluster(parent, cluster)
        cc = parent.find("CAN-CLUSTER")
        assert cc is not None
        variants = cc.find("CAN-CLUSTER-VARIANTS")
        assert variants is not None
        cond = variants.find("CAN-CLUSTER-CONDITIONAL")
        assert cond is not None
        assert cond.find("BAUDRATE").text == "500000"
        assert cond.find("PHYSICAL-CHANNELS") is not None
        assert cond.find("BUS-OFF-RECOVERY") is not None
        assert cond.find("CAN-FD-BAUDRATE").text == "2000000"
        assert cond.find("SPEED") is None


class TestWriteFlexrayCluster:
    def test_write_flexray_cluster_none(self, writer):
        parent = _parent()
        writer.writeFlexrayCluster(parent, None)
        assert len(parent) == 0

    def test_write_flexray_cluster_full(self, writer):
        pkg = _pkg()
        cluster = FlexrayCluster(pkg, "FlxCluster")
        cluster.setActionPointOffset(_pos_int("1"))
        cluster.setBit(_time("0.1"))
        cluster.setCasRxLowMax(_pos_int("10"))
        cluster.setColdStartAttempts(_pos_int("8"))
        cluster.setCycle(_time("0.005"))
        cluster.setCycleCountMax(_pos_int("64"))
        cluster.setDetectNitError(_boolean("true"))
        cluster.setDynamicSlotIdlePhase(_pos_int("2"))
        cluster.setIgnoreAfterTx(_pos_int("5"))
        cluster.setListenNoise(_pos_int("3"))
        cluster.setMacroPerCycle(_pos_int("36"))
        cluster.setMacrotickDuration(_time("0.001"))
        cluster.setMaxWithoutClockCorrectionFatal(_pos_int("2"))
        cluster.setMaxWithoutClockCorrectionPassive(_pos_int("3"))
        cluster.setMinislotActionPointOffset(_pos_int("1"))
        cluster.setMinislotDuration(_pos_int("10"))
        cluster.setNetworkIdleTime(_pos_int("20"))
        cluster.setNetworkManagementVectorLength(_pos_int("12"))
        cluster.setNumberOfMinislots(_pos_int("790"))
        cluster.setNumberOfStaticSlots(_pos_int("70"))
        cluster.setOffsetCorrectionStart(_pos_int("2"))
        cluster.setPayloadLengthStatic(_pos_int("16"))
        cluster.setSafetyMargin(_pos_int("2"))
        cluster.setSampleClockPeriod(_time("0.05"))
        cluster.setStaticSlotDuration(_pos_int("100"))
        cluster.setSymbolWindow(_integer("101"))
        cluster.setSymbolWindowActionPointOffset(_integer("102"))
        cluster.setSyncFrameIdCountMax(_pos_int("15"))
        cluster.setTranceiverStandbyDelay(_float("0.5"))
        cluster.setTransmissionStartSequenceDuration(_pos_int("4"))
        cluster.setWakeupRxIdle(_pos_int("60"))
        cluster.setWakeupRxLow(_pos_int("180"))
        cluster.setWakeupRxWindow(_pos_int("300"))
        cluster.setWakeupTxActive(_pos_int("60"))
        cluster.setWakeupTxIdle(_pos_int("180"))
        parent = _parent()
        writer.writeFlexrayCluster(parent, cluster)
        fc = parent.find("FLEXRAY-CLUSTER")
        assert fc is not None
        variants = fc.find("FLEXRAY-CLUSTER-VARIANTS")
        assert variants is not None
        cond = variants.find("FLEXRAY-CLUSTER-CONDITIONAL")
        assert cond is not None
        assert cond.find("ACTION-POINT-OFFSET").text == "1"
        assert cond.find("BIT").text == "0.1"
        assert cond.find("CAS-RX-LOW-MAX").text == "10"
        assert cond.find("COLD-START-ATTEMPTS").text == "8"
        assert cond.find("CYCLE").text == "0.005"
        assert cond.find("CYCLE-COUNT-MAX").text == "64"
        assert cond.find("DETECT-NIT-ERROR").text == "true"
        assert cond.find("DYNAMIC-SLOT-IDLE-PHASE").text == "2"
        assert cond.find("IGNORE-AFTER-TX").text == "5"
        assert cond.find("LISTEN-NOISE").text == "3"
        assert cond.find("MACRO-PER-CYCLE").text == "36"
        assert cond.find("MACROTICK-DURATION").text == "0.001"
        assert cond.find("MAX-WITHOUT-CLOCK-CORRECTION-FATAL").text == "2"
        assert cond.find("MAX-WITHOUT-CLOCK-CORRECTION-PASSIVE").text == "3"
        assert cond.find("MINISLOT-ACTION-POINT-OFFSET").text == "1"
        assert cond.find("MINISLOT-DURATION").text == "10"
        assert cond.find("NETWORK-IDLE-TIME").text == "20"
        assert cond.find("NETWORK-MANAGEMENT-VECTOR-LENGTH").text == "12"
        assert cond.find("NUMBER-OF-MINISLOTS").text == "790"
        assert cond.find("NUMBER-OF-STATIC-SLOTS").text == "70"
        assert cond.find("OFFSET-CORRECTION-START").text == "2"
        assert cond.find("PAYLOAD-LENGTH-STATIC").text == "16"
        assert cond.find("SAFETY-MARGIN").text == "2"
        assert cond.find("SAMPLE-CLOCK-PERIOD").text == "0.05"
        assert cond.find("STATIC-SLOT-DURATION").text == "100"
        assert cond.find("SYMBOL-WINDOW").text == "101"
        assert cond.find("SYMBOL-WINDOW-ACTION-POINT-OFFSET").text == "102"
        assert cond.find("SYNC-FRAME-ID-COUNT-MAX").text == "15"
        assert cond.find("TRANCEIVER-STANDBY-DELAY").text == "0.5"
        assert cond.find("TRANSMISSION-START-SEQUENCE-DURATION").text == "4"
        assert cond.find("WAKEUP-RX-IDLE").text == "60"
        assert cond.find("WAKEUP-RX-LOW").text == "180"
        assert cond.find("WAKEUP-RX-WINDOW").text == "300"
        assert cond.find("WAKEUP-TX-ACTIVE").text == "60"
        assert cond.find("WAKEUP-TX-IDLE").text == "180"


class TestWriteFlexrayFifoRange:
    def test_write_flexray_fifo_range(self, writer):
        fifo_range = FlexrayFifoRange()
        fifo_range.setRangeMax(_integer("200"))
        fifo_range.setRangeMin(_integer("100"))
        parent = _parent()
        writer.setFlexrayFifoRange(parent, "FLEXRAY-FIFO-RANGE", fifo_range)
        range_el = parent.find("FLEXRAY-FIFO-RANGE")
        assert range_el is not None
        assert range_el.find("RANGE-MAX").text == "200"
        assert range_el.find("RANGE-MIN").text == "100"

    def test_write_flexray_fifo_range_none(self, writer):
        parent = _parent()
        writer.setFlexrayFifoRange(parent, "FLEXRAY-FIFO-RANGE", None)
        assert len(parent) == 0


class TestWriteFlexrayFifoConfiguration:
    def test_write_flexray_fifo_configuration(self, writer):
        config = FlexrayFifoConfiguration()
        config.setAdmitWithoutMessageId(_boolean(True))
        config.setBaseCycle(_integer("2"))
        ref = RefType()
        ref.setDest("FLEXRAY-PHYSICAL-CHANNEL")
        ref.setValue("/FlexrayCluster/ChannelA")
        config.setChannelRef(ref)
        config.setCycleRepetition(_integer("4"))
        config.setFifoDepth(_integer("8"))
        fifo_range = FlexrayFifoRange()
        fifo_range.setRangeMax(_integer("200"))
        fifo_range.setRangeMin(_integer("100"))
        config.addFlexrayFifoRange(fifo_range)
        config.setMsgIdMask(_integer("16"))
        config.setMsgIdMatch(_integer("32"))
        parent = _parent()
        writer.setFlexrayFifoConfiguration(parent, "FLEXRAY-FIFO-CONFIGURATION", config)
        el = parent.find("FLEXRAY-FIFO-CONFIGURATION")
        assert el is not None
        assert el.find("ADMIT-WITHOUT-MESSAGE-ID").text == "true"
        assert el.find("BASE-CYCLE").text == "2"
        channel_ref = el.find("CHANNEL-REF")
        assert channel_ref.attrib["DEST"] == "FLEXRAY-PHYSICAL-CHANNEL"
        assert channel_ref.text == "/FlexrayCluster/ChannelA"
        assert el.find("CYCLE-REPETITION").text == "4"
        assert el.find("FIFO-DEPTH").text == "8"
        range_el = el.find("FIFO-RANGES/FLEXRAY-FIFO-RANGE")
        assert range_el.find("RANGE-MAX").text == "200"
        assert range_el.find("RANGE-MIN").text == "100"
        assert el.find("MSG-ID-MASK").text == "16"
        assert el.find("MSG-ID-MATCH").text == "32"

    def test_write_flexray_fifo_configuration_none(self, writer):
        parent = _parent()
        writer.setFlexrayFifoConfiguration(parent, "FLEXRAY-FIFO-CONFIGURATION", None)
        assert len(parent) == 0


class TestFlexrayFrameTriggeringRoundTrip:
    def _build_full(self):
        pkg = _pkg()
        ft = FlexrayFrameTriggering(pkg, "FlFt")
        timing = FlexrayAbsolutelyScheduledTiming()
        counter = CycleCounter()
        counter.setCycleCounter(_integer("2"))
        timing.setCommunicationCycle(counter)
        timing.setSlotID(_pos_int("9"))
        ft.addAbsolutelyScheduledTiming(timing)
        ft.setAllowDynamicLSduLength(_boolean("true"))
        ft.setMessageId(_pos_int("1024"))
        ft.setPayloadPreambleIndicator(_boolean("false"))
        return ft

    def test_write_read_round_trip_full(self, writer):
        ft = self._build_full()
        parent = _parent()
        writer.writeFlexrayFrameTriggering(parent, ft)
        inner = ET.tostring(parent).decode("utf-8")
        root = ET.fromstring("<ROOT xmlns='%s'>%s</ROOT>" % (_NS, inner))

        reloaded = FlexrayFrameTriggering(_pkg(), "FlFt")
        ARXMLParser().readFlexrayFrameTriggering(root[0][0], reloaded)

        timings = reloaded.getAbsolutelyScheduledTimings()
        assert len(timings) == 1
        timing = timings[0]
        assert isinstance(timing, FlexrayAbsolutelyScheduledTiming)
        cycle = timing.getCommunicationCycle()
        assert isinstance(cycle, CycleCounter)
        assert cycle.getCycleCounter().getValue() == 2
        assert timing.getSlotID().getValue() == 9
        assert reloaded.getAllowDynamicLSduLength().getValue() is True
        assert reloaded.getMessageId().getValue() == 1024
        assert reloaded.getPayloadPreambleIndicator().getValue() is False

    def test_write_xsd_leaf_order(self, writer):
        ft = self._build_full()
        parent = _parent()
        writer.writeFlexrayFrameTriggering(parent, ft)
        fft = parent.find("FLEXRAY-FRAME-TRIGGERING")
        tags = [child.tag for child in fft]
        assert tags.index("ABSOLUTELY-SCHEDULED-TIMINGS") < tags.index("ALLOW-DYNAMIC-L-SDU-LENGTH")
        assert tags.index("ALLOW-DYNAMIC-L-SDU-LENGTH") < tags.index("MESSAGE-ID")
        assert tags.index("MESSAGE-ID") < tags.index("PAYLOAD-PREAMBLE-INDICATOR")

    def test_write_absent_leaves_omitted(self, writer):
        ft = FlexrayFrameTriggering(_pkg(), "EmptyFt")
        parent = _parent()
        writer.writeFlexrayFrameTriggering(parent, ft)
        fft = parent.find("FLEXRAY-FRAME-TRIGGERING")
        assert fft is not None
        assert fft.find("ABSOLUTELY-SCHEDULED-TIMINGS") is None
        assert fft.find("ALLOW-DYNAMIC-L-SDU-LENGTH") is None
        assert fft.find("MESSAGE-ID") is None
        assert fft.find("PAYLOAD-PREAMBLE-INDICATOR") is None

    def test_write_read_round_trip_empty_timing(self, writer):
        pkg = _pkg()
        ft = FlexrayFrameTriggering(pkg, "FlFt")
        ft.addAbsolutelyScheduledTiming(FlexrayAbsolutelyScheduledTiming())
        parent = _parent()
        writer.writeFlexrayFrameTriggering(parent, ft)
        inner = ET.tostring(parent).decode("utf-8")
        root = ET.fromstring("<ROOT xmlns='%s'>%s</ROOT>" % (_NS, inner))

        reloaded = FlexrayFrameTriggering(_pkg(), "FlFt")
        ARXMLParser().readFlexrayFrameTriggering(root[0][0], reloaded)

        timings = reloaded.getAbsolutelyScheduledTimings()
        assert len(timings) == 1
        assert timings[0].getCommunicationCycle() is None
        assert timings[0].getSlotID() is None
        assert reloaded.getAllowDynamicLSduLength() is None
