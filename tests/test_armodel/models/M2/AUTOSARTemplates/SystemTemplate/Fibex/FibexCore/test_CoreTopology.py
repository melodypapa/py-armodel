import inspect
import typing

import pytest

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, Integer, Limit, PositiveInteger, PositiveUnlimitedInteger, RefType, TimeValue
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanCommunication import CanFrameTriggering
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanTopology import (
    AbstractCanPhysicalChannel,
    CanClusterBusOffRecovery,
    CanCommunicationConnector,
    CanCommunicationController,
    CanPhysicalChannel,
    TtcanCommunicationConnector,
    TtcanCommunicationController,
    TtcanPhysicalChannel,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetFrame import EthernetFrameTriggering
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import (
    EthernetCommunicationConnector,
    EthernetCommunicationController,
    EthernetPhysicalChannel,
    NetworkEndpoint,
    VlanConfig,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Flexray.FlexrayCommunication import FlexrayFrameTriggering
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Flexray.FlexrayTopology import FlexrayCommunicationConnector, FlexrayCommunicationController, FlexrayPhysicalChannel
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinCommunication import LinFrameTriggering, LinScheduleTable
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinTopology import LinCommunicationConnector, LinMaster, LinPhysicalChannel
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    CommConnectorPort,
    CommunicationDirectionType,
    FibexElement,
    FramePort,
    FrameTriggering,
    IPduPort,
    IPduSignalProcessingEnum,
    ISignalPort,
    ISignalTriggering,
    PduTriggering,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreTopology import (
    AbstractCanCluster,
    CanCluster,
    ClientIdRange,
    CommunicationCluster,
    CommunicationConnector,
    CommunicationController,
    CommunicationCycle,
    CycleCounter,
    CycleRepetition,
    CycleRepetitionType,
    EcuInstance,
    FlexrayChannelName,
    PhysicalChannel,
    PncGatewayTypeEnum,
    TtcanCluster,
)


class MockParent(ARObject):
    def __init__(self):
        super().__init__()


def _assert_return_is(hints: dict, expected: type):
    # On Python 3.8 a module with `from __future__ import annotations` leaves
    # bare-name forward references unresolved in get_type_hints results.
    hint = hints["return"]
    if isinstance(hint, typing.ForwardRef):
        assert hint.__forward_arg__ == expected.__name__
    else:
        assert hint == expected


class Test_FibexCoreTopology:
    """Test cases for FibexCore Topology classes."""

    def test_PhysicalChannel(self):
        """Test PhysicalChannel abstract class instantiation."""
        parent = MockParent()
        with pytest.raises(TypeError):
            PhysicalChannel(parent, "test_physical_channel")

    def test_AbstractCanPhysicalChannel(self):
        """Test AbstractCanPhysicalChannel abstract class instantiation."""
        parent = MockParent()
        with pytest.raises(TypeError):
            AbstractCanPhysicalChannel(parent, "test_abstract_can_physical_channel")

    def test_CanPhysicalChannel(self):
        """Test CanPhysicalChannel class functionality (Table 3.21)."""
        parent = MockParent()
        channel = CanPhysicalChannel(parent, "test_can_physical_channel")

        assert isinstance(channel, PhysicalChannel)
        assert isinstance(channel, AbstractCanPhysicalChannel)

    def test_LinPhysicalChannel(self):
        """Test LinPhysicalChannel class functionality."""
        parent = MockParent()
        channel = LinPhysicalChannel(parent, "test_lin_physical_channel")

        assert isinstance(channel, PhysicalChannel)

        # Test default values
        assert channel.getBusIdleTimeoutPeriod() is None
        assert channel.getScheduleTables() == []

        # Test setter/getter methods with method chaining - with None
        assert channel == channel.setBusIdleTimeoutPeriod(None)  # Test method chaining with None
        assert channel.getBusIdleTimeoutPeriod() is None  # Should remain None

        # Test setter/getter methods with method chaining - with actual value
        period = 1000
        channel.setBusIdleTimeoutPeriod(period)
        assert channel.getBusIdleTimeoutPeriod() == period
        assert channel == channel.setBusIdleTimeoutPeriod(period)  # Test method chaining

        # Test schedule table creation
        schedule_table = channel.createLinScheduleTable("test_schedule")
        assert isinstance(schedule_table, LinScheduleTable)
        assert len(channel.getScheduleTables()) == 1

    def test_VlanConfig(self):
        """Test VlanConfig class functionality."""
        parent = MockParent()
        config = VlanConfig(parent, "test_vlan_config")

        assert isinstance(config, Identifiable)

        # Test default values
        assert config.getVlanIdentifier() is None

        # Test setter/getter methods with method chaining - with None
        assert config == config.setVlanIdentifier(None)  # Test method chaining with None
        assert config.getVlanIdentifier() is None  # Should remain None

        # Test setter/getter methods with method chaining - with actual value
        config.setVlanIdentifier(100)
        assert config.getVlanIdentifier() == 100
        assert config == config.setVlanIdentifier(100)  # Test method chaining

    def test_EthernetPhysicalChannel(self):
        """Test EthernetPhysicalChannel class functionality."""
        parent = MockParent()
        channel = EthernetPhysicalChannel(parent, "test_ethernet_physical_channel")

        assert isinstance(channel, PhysicalChannel)

        # Test default values
        assert channel.getNetworkEndpoints() == []
        assert channel.getSoAdConfig() is None
        assert channel.getVlan() is None

        # Test setter/getter methods with method chaining
        soad_config = object()
        channel.setSoAdConfig(soad_config)
        assert channel.getSoAdConfig() == soad_config
        assert channel == channel.setSoAdConfig(soad_config)  # Test method chaining

        # Test network endpoint creation
        endpoint = channel.createNetworkEndpoint("test_endpoint")
        assert isinstance(endpoint, NetworkEndpoint)
        assert len(channel.getNetworkEndpoints()) == 1

        # Test VLAN config creation
        vlan_config = channel.createVlanConfig("test_vlan")
        assert isinstance(vlan_config, VlanConfig)
        assert channel.getVlan() == vlan_config

    def test_FlexrayChannelName(self):
        """Test FlexrayChannelName enum functionality."""
        enum = FlexrayChannelName()
        assert enum is not None
        assert FlexrayChannelName.CHANNEL_A in enum.getEnumValues()
        assert FlexrayChannelName.CHANNEL_B in enum.getEnumValues()

    def test_FlexrayPhysicalChannel(self):
        """Test FlexrayPhysicalChannel class functionality."""
        parent = MockParent()
        channel = FlexrayPhysicalChannel(parent, "test_flexray_physical_channel")

        assert isinstance(channel, PhysicalChannel)

        # Test default values
        assert channel.getChannelName() is None

        # Test setter/getter methods with method chaining - with None
        assert channel == channel.setChannelName(None)  # Test method chaining with None
        assert channel.getChannelName() is None  # Should remain None

        # Test setter/getter methods with method chaining - with actual value
        channel.setChannelName(FlexrayChannelName.CHANNEL_A)
        assert channel.getChannelName() == FlexrayChannelName.CHANNEL_A
        assert channel == channel.setChannelName(FlexrayChannelName.CHANNEL_A)  # Test method chaining

    def test_CommunicationCluster(self):
        """Test CommunicationCluster abstract class instantiation."""
        parent = MockParent()
        with pytest.raises(TypeError):
            CommunicationCluster(parent, "test_communication_cluster")

    def test_CanClusterBusOffRecovery(self):
        """Test CanClusterBusOffRecovery class functionality."""
        recovery = CanClusterBusOffRecovery()

        assert isinstance(recovery, ARObject)

        # Test default values
        assert recovery.getBorCounterL1ToL2() is None
        assert recovery.getBorTimeL1() is None
        assert recovery.getBorTimeL2() is None
        assert recovery.getBorTimeTxEnsured() is None
        assert recovery.getMainFunctionPeriod() is None

        # Test setter/getter methods with method chaining - with None
        assert recovery == recovery.setBorCounterL1ToL2(None)  # Test method chaining with None
        assert recovery.getBorCounterL1ToL2() is None  # Should remain None

        assert recovery == recovery.setBorTimeL1(None)  # Test method chaining with None
        assert recovery.getBorTimeL1() is None  # Should remain None

        assert recovery == recovery.setBorTimeL2(None)  # Test method chaining with None
        assert recovery.getBorTimeL2() is None  # Should remain None

        assert recovery == recovery.setBorTimeTxEnsured(None)  # Test method chaining with None
        assert recovery.getBorTimeTxEnsured() is None  # Should remain None

        assert recovery == recovery.setMainFunctionPeriod(None)  # Test method chaining with None
        assert recovery.getMainFunctionPeriod() is None  # Should remain None

        # Test setter/getter methods with method chaining - with actual values
        recovery.setBorCounterL1ToL2(5)
        assert recovery.getBorCounterL1ToL2() == 5
        assert recovery == recovery.setBorCounterL1ToL2(5)  # Test method chaining

        recovery.setBorTimeL1(1000)
        assert recovery.getBorTimeL1() == 1000
        assert recovery == recovery.setBorTimeL1(1000)  # Test method chaining

        recovery.setBorTimeL2(2000)
        assert recovery.getBorTimeL2() == 2000
        assert recovery == recovery.setBorTimeL2(2000)  # Test method chaining

        recovery.setBorTimeTxEnsured(3000)
        assert recovery.getBorTimeTxEnsured() == 3000
        assert recovery == recovery.setBorTimeTxEnsured(3000)  # Test method chaining

        recovery.setMainFunctionPeriod(4000)
        assert recovery.getMainFunctionPeriod() == 4000
        assert recovery == recovery.setMainFunctionPeriod(4000)  # Test method chaining

    def test_AbstractCanCluster(self):
        """Test AbstractCanCluster abstract class instantiation."""
        parent = MockParent()
        with pytest.raises(TypeError):
            AbstractCanCluster(parent, "test_abstract_can_cluster")

        # Verify inherited accessors via a concrete subclass (CanCluster).
        cluster = CanCluster(parent, "test_can_cluster_base")

        assert cluster.getBusOffRecovery() is None
        assert cluster.getCanFdBaudrate() is None
        assert cluster.getCanXlBaudrate() is None
        assert not hasattr(cluster, "getSpeed")  # no fabricated SPEED member (Rule 0001.3)

        recovery = CanClusterBusOffRecovery()
        assert cluster == cluster.setBusOffRecovery(recovery)
        assert cluster.getBusOffRecovery() == recovery

        assert cluster == cluster.setCanFdBaudrate(500000)
        assert cluster.getCanFdBaudrate() == 500000
        assert cluster == cluster.setCanXlBaudrate(10000000)
        assert cluster.getCanXlBaudrate() == 10000000

    def test_CommunicationController(self):
        """Test CommunicationController abstract class instantiation."""
        parent = MockParent()
        with pytest.raises(TypeError):
            CommunicationController(parent, "test_communication_controller")

    def test_PncGatewayTypeEnum(self):
        """Test PncGatewayTypeEnum enum functionality."""
        enum = PncGatewayTypeEnum()
        assert enum is not None
        assert PncGatewayTypeEnum.ACTIVE in enum.getEnumValues()
        assert PncGatewayTypeEnum.NONE in enum.getEnumValues()
        assert PncGatewayTypeEnum.PASSIVE in enum.getEnumValues()

    def test_CommunicationDirectionType(self):
        """Test CommunicationDirectionType enum functionality."""
        enum = CommunicationDirectionType()
        assert enum is not None
        assert CommunicationDirectionType.IN in enum.getEnumValues()
        assert CommunicationDirectionType.OUT in enum.getEnumValues()

    def test_CommConnectorPort(self):
        """Test CommConnectorPort abstract class instantiation."""
        parent = MockParent()
        with pytest.raises(TypeError):
            CommConnectorPort(parent, "test_comm_connector_port")

    def test_CommConnectorPort_base_properties(self):
        parent = MockParent()
        port = FramePort(parent, "test_frame_port")

        assert isinstance(port, CommConnectorPort)

        # Test default values
        assert port.getCommunicationDirection() is None

        # Test setter/getter methods with method chaining - with actual value
        direction = CommunicationDirectionType()
        direction.setValue(CommunicationDirectionType.IN)
        assert port == port.setCommunicationDirection(direction)
        assert port.getCommunicationDirection() == direction

        # Test None no-op (guarded setter must not overwrite an existing value)
        assert port == port.setCommunicationDirection(None)
        assert port.getCommunicationDirection() == direction

        # Test 0..1 Optional typing contract (getter/setter agree on Optional[T])
        # localns is required because CommunicationDirectionType lives in CoreCommunication
        # (spec package) while CommConnectorPort lives in CoreTopology - a runtime import
        # there would create a circular import.
        localns = {"CommunicationDirectionType": CommunicationDirectionType}
        hints = typing.get_type_hints(FramePort.getCommunicationDirection, localns=localns)
        assert hints["return"] == typing.Optional[CommunicationDirectionType]
        hints = typing.get_type_hints(FramePort.setCommunicationDirection, localns=localns)
        assert hints["value"] == typing.Optional[CommunicationDirectionType]
        _assert_return_is(hints, CommConnectorPort)

    def test_IPduSignalProcessingEnum(self):
        """Test IPduSignalProcessingEnum enum functionality."""
        enum = IPduSignalProcessingEnum()
        assert enum is not None
        assert IPduSignalProcessingEnum.DEFERRED in enum.getEnumValues()
        assert IPduSignalProcessingEnum.IMMEDIATE in enum.getEnumValues()
        assert IPduSignalProcessingEnum.DEFERRED == "DEFERRED"
        assert IPduSignalProcessingEnum.IMMEDIATE == "IMMEDIATE"

    def test_CommunicationController_methods(self):
        """Test CommunicationController concrete implementation methods."""

        class ConcreteCommunicationController(CommunicationController):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        parent = MockParent()
        controller = ConcreteCommunicationController(parent, "test_communication_controller")

        # Test default values
        assert controller.getWakeUpByControllerSupported() is None

        # Test setter/getter methods with method chaining - with None
        controller.setWakeUpByControllerSupported(None)
        assert controller.getWakeUpByControllerSupported() is None
        assert controller == controller.setWakeUpByControllerSupported(None)  # Test method chaining

        # Test setter/getter methods with method chaining - with actual value
        supported = Boolean()
        supported.setValue(True)
        controller.setWakeUpByControllerSupported(supported)
        assert controller.getWakeUpByControllerSupported() is supported
        assert controller == controller.setWakeUpByControllerSupported(supported)  # Test method chaining

        # Test None no-op (guarded setter must not overwrite an existing value)
        assert controller == controller.setWakeUpByControllerSupported(None)
        assert controller.getWakeUpByControllerSupported() is supported  # Should remain unchanged

    def test_IPduPort(self):
        """Test IPduPort class functionality."""
        parent = MockParent()
        port = IPduPort(parent, "test_ipdu_port")

        assert isinstance(port, CommConnectorPort)

        # Test default values
        assert port.getIPduSignalProcessing() is None
        assert port.getRxSecurityVerification() is None
        assert port.getTimestampRxAcceptanceWindow() is None
        assert port.getUseAuthDataFreshness() is None

        # keyId is removed upstream (atp.Status="removed") and must not be modeled
        assert not hasattr(port, "keyId")
        assert not hasattr(port, "getKeyId")
        assert not hasattr(port, "setKeyId")

        # Test setter/getter methods with method chaining - with actual values
        processing = IPduSignalProcessingEnum()
        processing.setValue(IPduSignalProcessingEnum.IMMEDIATE)
        assert port == port.setIPduSignalProcessing(processing)
        assert port.getIPduSignalProcessing() == processing

        rx_security = Boolean()
        rx_security.setValue(True)
        assert port == port.setRxSecurityVerification(rx_security)
        assert port.getRxSecurityVerification().getValue() is True

        window = TimeValue()
        window.setValue("0.05")
        assert port == port.setTimestampRxAcceptanceWindow(window)
        assert float(port.getTimestampRxAcceptanceWindow().getValue()) == 0.05

        use_auth = Boolean()
        use_auth.setValue(False)
        assert port == port.setUseAuthDataFreshness(use_auth)
        assert port.getUseAuthDataFreshness().getValue() is False

        # Test None no-op (guarded setters must not overwrite existing values)
        assert port == port.setIPduSignalProcessing(None)
        assert port.getIPduSignalProcessing() == processing
        assert port == port.setRxSecurityVerification(None)
        assert port.getRxSecurityVerification().getValue() is True
        assert port == port.setTimestampRxAcceptanceWindow(None)
        assert float(port.getTimestampRxAcceptanceWindow().getValue()) == 0.05
        assert port == port.setUseAuthDataFreshness(None)
        assert port.getUseAuthDataFreshness().getValue() is False

        # Test 0..1 Optional typing contract (getter/setter agree on Optional[T])
        hints = typing.get_type_hints(IPduPort.getIPduSignalProcessing)
        assert hints["return"] == typing.Optional[IPduSignalProcessingEnum]
        hints = typing.get_type_hints(IPduPort.setIPduSignalProcessing)
        assert hints["value"] == typing.Optional[IPduSignalProcessingEnum]
        _assert_return_is(hints, IPduPort)

        for getter, setter, value_type in [
            ("getRxSecurityVerification", "setRxSecurityVerification", Boolean),
            ("getTimestampRxAcceptanceWindow", "setTimestampRxAcceptanceWindow", TimeValue),
            ("getUseAuthDataFreshness", "setUseAuthDataFreshness", Boolean),
        ]:
            hints = typing.get_type_hints(getattr(IPduPort, getter))
            assert hints["return"] == typing.Optional[value_type]
            hints = typing.get_type_hints(getattr(IPduPort, setter))
            assert hints["value"] == typing.Optional[value_type]
            _assert_return_is(hints, IPduPort)

    def test_ISignalPort(self):
        """Test ISignalPort class functionality."""
        parent = MockParent()
        port = ISignalPort(parent, "test_isignal_port")

        assert isinstance(port, CommConnectorPort)

        # Test default values
        assert port.getDataFilter() is None
        assert port.getDdsQosProfileRef() is None
        assert port.getFirstTimeout() is None
        assert port.getHandleInvalid() is None
        assert port.getTimeout() is None

        # Test setter/getter methods with method chaining - with None
        assert port == port.setDataFilter(None)  # Test method chaining with None
        assert port.getDataFilter() is None  # Should remain None

        assert port == port.setDdsQosProfileRef(None)  # Test method chaining with None
        assert port.getDdsQosProfileRef() is None  # Should remain None

        assert port == port.setFirstTimeout(None)  # Test method chaining with None
        assert port.getFirstTimeout() is None  # Should remain None

        assert port == port.setHandleInvalid(None)  # Test method chaining with None
        assert port.getHandleInvalid() is None  # Should remain None

        assert port == port.setTimeout(None)  # Test method chaining with None
        assert port.getTimeout() is None  # Should remain None

        # Test setter/getter methods with method chaining - with actual values
        data_filter = object()
        port.setDataFilter(data_filter)
        assert port.getDataFilter() == data_filter
        assert port == port.setDataFilter(data_filter)  # Test method chaining

        ref = object()
        port.setDdsQosProfileRef(ref)
        assert port.getDdsQosProfileRef() == ref
        assert port == port.setDdsQosProfileRef(ref)  # Test method chaining

        port.setFirstTimeout(500)
        assert port.getFirstTimeout() == 500
        assert port == port.setFirstTimeout(500)  # Test method chaining

        port.setHandleInvalid("IGNORE")
        assert port.getHandleInvalid() == "IGNORE"
        assert port == port.setHandleInvalid("IGNORE")  # Test method chaining

        port.setTimeout(1000)
        assert port.getTimeout() == 1000
        assert port == port.setTimeout(1000)  # Test method chaining

    def test_CommunicationConnector(self):
        """Test CommunicationConnector abstract class instantiation."""
        parent = MockParent()
        with pytest.raises(TypeError):
            CommunicationConnector(parent, "test_communication_connector")

    def test_PhysicalChannel_methods(self):
        """Test PhysicalChannel concrete implementation methods."""

        class ConcretePhysicalChannel(PhysicalChannel):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        parent = MockParent()
        channel = ConcretePhysicalChannel(parent, "test_physical_channel")

        # Test default values
        assert channel.getCommConnectorRefs() == []
        assert channel.getFrameTriggerings() == []
        assert channel.getISignalTriggerings() == []
        assert channel.getManagedPhysicalChannelRefs() == []
        assert channel.getPduTriggerings() == []

        # Test setter/getter methods with method chaining
        ref1 = object()
        channel.addCommConnectorRef(ref1)
        assert ref1 in channel.getCommConnectorRefs()
        assert channel == channel.addCommConnectorRef(ref1)  # Test method chaining

        ref2 = object()
        channel.addManagedPhysicalChannelRef(ref2)
        assert ref2 in channel.getManagedPhysicalChannelRefs()
        assert channel == channel.addManagedPhysicalChannelRef(ref2)  # Test method chaining

        # Test frame triggering creation methods
        can_triggering = channel.createCanFrameTriggering("can_triggering")
        assert isinstance(can_triggering, CanFrameTriggering)
        assert len(channel.getFrameTriggerings()) >= 1  # At least one triggering created

        lin_triggering = channel.createLinFrameTriggering("lin_triggering")
        assert isinstance(lin_triggering, LinFrameTriggering)
        assert len(channel.getFrameTriggerings()) >= 2  # Another triggering created

        flexray_triggering = channel.createFlexrayFrameTriggering("flexray_triggering")
        assert isinstance(flexray_triggering, FlexrayFrameTriggering)
        assert len(channel.getFrameTriggerings()) >= 3  # Another triggering created

        # Test ISignalTriggering creation
        isignal_triggering = channel.createISignalTriggering("isignal_triggering")
        assert isinstance(isignal_triggering, ISignalTriggering)
        assert len(channel.getISignalTriggerings()) >= 1  # At least one ISignalTriggering created

        # Test PduTriggering creation
        pdu_triggering = channel.createPduTriggering("pdu_triggering")
        assert isinstance(pdu_triggering, PduTriggering)
        assert len(channel.getPduTriggerings()) >= 1  # At least one PduTriggering created

    def test_CommunicationCluster_methods(self):
        """Test CommunicationCluster concrete implementation methods."""

        class ConcreteCommunicationCluster(CommunicationCluster):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        parent = MockParent()
        cluster = ConcreteCommunicationCluster(parent, "test_communication_cluster")

        # Test default values
        assert cluster.getBaudrate() is None
        assert cluster.getProtocolName() is None
        assert cluster.getProtocolVersion() is None
        assert cluster.getPhysicalChannels() == []

        # Test setter/getter methods with method chaining
        cluster.setBaudrate(500000)
        assert cluster.getBaudrate() == 500000
        assert cluster == cluster.setBaudrate(500000)  # Test method chaining

        cluster.setProtocolName("CAN")
        assert cluster.getProtocolName() == "CAN"
        assert cluster == cluster.setProtocolName("CAN")  # Test method chaining

        cluster.setProtocolVersion("2.0A")
        assert cluster.getProtocolVersion() == "2.0A"
        assert cluster == cluster.setProtocolVersion("2.0A")  # Test method chaining

        # Test None no-op (guarded setters must not overwrite an existing value)
        assert cluster == cluster.setBaudrate(None)
        assert cluster.getBaudrate() == 500000  # Should remain unchanged
        assert cluster == cluster.setProtocolName(None)
        assert cluster.getProtocolName() == "CAN"  # Should remain unchanged
        assert cluster == cluster.setProtocolVersion(None)
        assert cluster.getProtocolVersion() == "2.0A"  # Should remain unchanged

        # Test physical channel creation methods
        can_channel = cluster.createCanPhysicalChannel("can_channel")
        assert isinstance(can_channel, CanPhysicalChannel)
        assert len(cluster.getPhysicalChannels()) >= 1  # At least one channel created
        assert len(cluster.getCanPhysicalChannels()) >= 1  # At least one CAN channel

        lin_channel = cluster.createLinPhysicalChannel("lin_channel")
        assert isinstance(lin_channel, LinPhysicalChannel)
        assert len(cluster.getPhysicalChannels()) >= 2  # Another channel created
        assert len(cluster.getLinPhysicalChannels()) >= 1  # At least one LIN channel

        eth_channel = cluster.createEthernetPhysicalChannel("eth_channel")
        assert isinstance(eth_channel, EthernetPhysicalChannel)
        assert len(cluster.getPhysicalChannels()) >= 3  # Another channel created
        assert len(cluster.getEthernetPhysicalChannels()) >= 1  # At least one Ethernet channel

        flexray_channel = cluster.createFlexrayPhysicalChannel("flexray_channel")
        assert isinstance(flexray_channel, FlexrayPhysicalChannel)
        assert len(cluster.getPhysicalChannels()) >= 4  # Another channel created

    def test_CommunicationCluster_create_ttcan_physical_channel(self):
        """Test createTtcanPhysicalChannel: create, dedup by short name, append to physicalChannel (Table 3.26 consumer)."""
        parent = MockParent()
        cluster = CanCluster(parent, "test_cluster_ttcan")

        channel = cluster.createTtcanPhysicalChannel("ttcan_channel")
        assert isinstance(channel, TtcanPhysicalChannel)
        assert channel.getShortName() == "ttcan_channel"
        assert channel in cluster.getPhysicalChannels()

        again = cluster.createTtcanPhysicalChannel("ttcan_channel")
        assert again is channel
        assert len(cluster.getPhysicalChannels()) == 1

        # The concrete class is a TYPE_CHECKING-only import in CoreTopology - resolve via localns
        hints = typing.get_type_hints(CommunicationCluster.createTtcanPhysicalChannel, localns={"TtcanPhysicalChannel": TtcanPhysicalChannel})
        assert hints["return"] is TtcanPhysicalChannel

    def test_PhysicalChannel_spec_attributes(self):
        """Test PhysicalChannel spec attributes (Table 3.7) per Rule 0001."""

        class ConcretePhysicalChannel(PhysicalChannel):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        parent = MockParent()
        channel = ConcretePhysicalChannel(parent, "test_physical_channel")

        # commConnector (ref, CommunicationConnector, *)
        assert channel.getCommConnectorRefs() == []
        ref1 = object()
        channel.addCommConnectorRef(ref1)
        assert ref1 in channel.getCommConnectorRefs()
        assert channel == channel.addCommConnectorRef(ref1)  # chaining

        # managedPhysicalChannel (ref, PhysicalChannel, *)
        assert channel.getManagedPhysicalChannelRefs() == []
        ref2 = object()
        channel.addManagedPhysicalChannelRef(ref2)
        assert ref2 in channel.getManagedPhysicalChannelRefs()
        assert channel == channel.addManagedPhysicalChannelRef(ref2)  # chaining

        # frameTriggering (aggr, FrameTriggering, *) -> dedicated list
        assert channel.getFrameTriggerings() == []
        can_triggering = channel.createCanFrameTriggering("can_triggering")
        assert isinstance(can_triggering, CanFrameTriggering)
        assert can_triggering in channel.getFrameTriggerings()
        lin_triggering = channel.createLinFrameTriggering("lin_triggering")
        assert isinstance(lin_triggering, LinFrameTriggering)
        assert len(channel.getFrameTriggerings()) == 2

        # iSignalTriggering (aggr, ISignalTriggering, *) -> dedicated list
        assert channel.getISignalTriggerings() == []
        isignal_triggering = channel.createISignalTriggering("isignal_triggering")
        assert isinstance(isignal_triggering, ISignalTriggering)
        assert isignal_triggering in channel.getISignalTriggerings()

        # pduTriggering (aggr, PduTriggering, *) -> dedicated list
        assert channel.getPduTriggerings() == []
        pdu_triggering = channel.createPduTriggering("pdu_triggering")
        assert isinstance(pdu_triggering, PduTriggering)
        assert pdu_triggering in channel.getPduTriggerings()


COMMUNICATION_CONNECTOR_CLASS_NOTE = "The connection between the referencing ECU and the referenced channel via the referenced controller. Connectors are used to describe the bus interfaces of the ECUs and to specify the sending/receiving behavior. Each CommunicationConnector has a reference to exactly one communicationController. Note: Several CommunicationConnectors can be assigned to one PhysicalChannel in the scope of one ECU Instance."


class ConcreteCommunicationConnector(CommunicationConnector):
    pass


class TestCommunicationConnector:
    """Test cases for CommunicationConnector (Table 3.4, p.54)."""

    MEMBERS = [
        "commControllerRef",
        "createEcuWakeupSource",
        "dynamicPncToChannelMappingEnabled",
        "ecuCommPortInstances",
        "pncFilterArrayMasks",
        "pncGatewayType",
    ]

    def test_inheritance(self):
        assert issubclass(CommunicationConnector, Identifiable)
        assert issubclass(CommunicationConnector, VariationPointCapable)
        assert issubclass(CommunicationConnector, ARObject)

    def test_abstract_guard(self):
        with pytest.raises(TypeError, match="CommunicationConnector is an abstract class"):
            CommunicationConnector(MockParent(), "test_communication_connector")

    def test_class_docstring_note(self):
        assert inspect.cleandoc(CommunicationConnector.__doc__) == COMMUNICATION_CONNECTOR_CLASS_NOTE

    def test_init_docless(self):
        assert CommunicationConnector.__init__.__doc__ is None

    def test_initialization_defaults(self):
        connector = ConcreteCommunicationConnector(MockParent(), "conn")

        assert connector.getCommControllerRef() is None
        assert connector.getCreateEcuWakeupSource() is None
        assert connector.getDynamicPncToChannelMappingEnabled() is None
        assert connector.getEcuCommPortInstances() == []
        assert connector.getPncFilterArrayMasks() == []
        assert connector.getPncGatewayType() is None

    def test_member_order(self):
        connector = ConcreteCommunicationConnector(MockParent(), "conn")
        members = [k for k in vars(connector) if k in set(self.MEMBERS)]
        assert members == self.MEMBERS

    def test_get_set_comm_controller_ref(self):
        connector = ConcreteCommunicationConnector(MockParent(), "conn")
        ref = RefType()
        ref.setValue("/Systems/S/ECUS/Ecu/CTRL")
        ref.setDest("CAN-COMMUNICATION-CONTROLLER")

        assert connector == connector.setCommControllerRef(ref)
        assert connector.getCommControllerRef() is ref
        assert connector.getCommControllerRef().getValue() == "/Systems/S/ECUS/Ecu/CTRL"

        assert connector == connector.setCommControllerRef(None)  # None no-op
        assert connector.getCommControllerRef() is ref  # unchanged

    def test_get_set_create_ecu_wakeup_source(self):
        connector = ConcreteCommunicationConnector(MockParent(), "conn")
        flag = Boolean()
        flag.setValue(True)

        assert connector == connector.setCreateEcuWakeupSource(flag)
        assert connector.getCreateEcuWakeupSource() is flag
        assert connector.getCreateEcuWakeupSource().getValue() is True

        assert connector == connector.setCreateEcuWakeupSource(None)  # None no-op
        assert connector.getCreateEcuWakeupSource() is flag  # unchanged

    def test_get_set_dynamic_pnc_to_channel_mapping_enabled(self):
        connector = ConcreteCommunicationConnector(MockParent(), "conn")
        flag = Boolean()
        flag.setValue(False)

        assert connector == connector.setDynamicPncToChannelMappingEnabled(flag)
        assert connector.getDynamicPncToChannelMappingEnabled() is flag
        assert connector.getDynamicPncToChannelMappingEnabled().getValue() is False

        assert connector == connector.setDynamicPncToChannelMappingEnabled(None)  # None no-op
        assert connector.getDynamicPncToChannelMappingEnabled() is flag  # unchanged

    def test_get_set_pnc_gateway_type(self):
        connector = ConcreteCommunicationConnector(MockParent(), "conn")
        gateway_type = PncGatewayTypeEnum()
        gateway_type.setValue(PncGatewayTypeEnum.ACTIVE)

        assert connector == connector.setPncGatewayType(gateway_type)
        assert connector.getPncGatewayType() is gateway_type
        assert connector.getPncGatewayType().getValue() == "ACTIVE"

        assert connector == connector.setPncGatewayType(None)  # None no-op
        assert connector.getPncGatewayType() is gateway_type  # unchanged

    def test_add_pnc_filter_array_mask(self):
        connector = ConcreteCommunicationConnector(MockParent(), "conn")
        mask1 = PositiveInteger()
        mask1.setValue("255")
        mask2 = PositiveInteger()
        mask2.setValue("1")

        assert connector == connector.addPncFilterArrayMask(mask1)
        assert connector == connector.addPncFilterArrayMask(mask2)
        assert connector.getPncFilterArrayMasks() == [mask1, mask2]  # ordered, insertion order
        assert connector.getPncFilterArrayMasks()[0].getValue() == 255

        assert connector == connector.addPncFilterArrayMask(None)  # None no-op
        assert connector.getPncFilterArrayMasks() == [mask1, mask2]  # unchanged

    def test_create_ports_append(self):
        connector = ConcreteCommunicationConnector(MockParent(), "conn")

        frame_port = connector.createFramePort("frame_port")
        assert isinstance(frame_port, FramePort)
        assert frame_port.getShortName() == "frame_port"
        assert connector.getEcuCommPortInstances() == [frame_port]

        ipdu_port = connector.createIPduPort("ipdu_port")
        assert isinstance(ipdu_port, IPduPort)
        assert connector.getEcuCommPortInstances() == [frame_port, ipdu_port]

        isignal_port = connector.createISignalPort("isignal_port")
        assert isinstance(isignal_port, ISignalPort)
        assert connector.getEcuCommPortInstances() == [frame_port, ipdu_port, isignal_port]

    def test_create_port_duplicate_returns_existing(self):
        connector = ConcreteCommunicationConnector(MockParent(), "conn")
        frame_port = connector.createFramePort("frame_port")
        ipdu_port = connector.createIPduPort("ipdu_port")
        isignal_port = connector.createISignalPort("isignal_port")

        assert connector.createFramePort("frame_port") is frame_port
        assert connector.createIPduPort("ipdu_port") is ipdu_port
        assert connector.createISignalPort("isignal_port") is isignal_port
        assert len(connector.getEcuCommPortInstances()) == 3

    def test_get_ecu_comm_port_instances_preserves_insertion_order(self):
        connector = ConcreteCommunicationConnector(MockParent(), "conn")
        second = connector.createFramePort("b_port")
        first = connector.createFramePort("a_port")

        assert connector.getEcuCommPortInstances() == [second, first]

    def test_type_hints(self):
        for getter, setter, value_type in [
            ("getCommControllerRef", "setCommControllerRef", RefType),
            ("getCreateEcuWakeupSource", "setCreateEcuWakeupSource", Boolean),
            ("getDynamicPncToChannelMappingEnabled", "setDynamicPncToChannelMappingEnabled", Boolean),
            ("getPncGatewayType", "setPncGatewayType", PncGatewayTypeEnum),
        ]:
            hints = typing.get_type_hints(getattr(CommunicationConnector, getter))
            assert hints["return"] == typing.Optional[value_type], getter
            hints = typing.get_type_hints(getattr(CommunicationConnector, setter))
            assert hints["value"] == typing.Optional[value_type], setter
            _assert_return_is(hints, CommunicationConnector)

        hints = typing.get_type_hints(CommunicationConnector.getEcuCommPortInstances)
        assert hints["return"] == typing.List[CommConnectorPort]
        hints = typing.get_type_hints(CommunicationConnector.addPncFilterArrayMask)
        assert hints["value"] == typing.Optional[PositiveInteger]
        assert typing.get_type_hints(CommunicationConnector.getPncFilterArrayMasks)["return"] == typing.List[PositiveInteger]

        # concrete port classes are TYPE_CHECKING-only imports in CoreTopology - resolve via localns
        localns = {"FramePort": FramePort, "IPduPort": IPduPort, "ISignalPort": ISignalPort}
        for creator, port_type in [
            ("createFramePort", FramePort),
            ("createIPduPort", IPduPort),
            ("createISignalPort", ISignalPort),
        ]:
            hints = typing.get_type_hints(getattr(CommunicationConnector, creator), localns=localns)
            assert hints["short_name"] is str, creator
            _assert_return_is(hints, port_type)


PHYSICAL_CHANNEL_CLASS_NOTE = "A physical channel is the transmission medium that is used to send and receive information between communicating ECUs. Each CommunicationCluster has at least one physical channel. Bus systems like CAN and LIN only have exactly one PhysicalChannel. A FlexRay cluster may have more than one PhysicalChannels that may be used in parallel for redundant communication. An ECU is part of a cluster if it contains at least one controller that is connected to at least one channel of the cluster.#"

PHYSICAL_CHANNEL_ATTRIBUTE_NOTES = {
    "commConnectorRefs": (
        "Reference to the ECUInstance via a Communication Connector to which the channel is connected. "
        "atpVariation: Variable assignment of Physical Channels to different CommunicationConnectors is expressed with this variation. "
        "Stereotypes: atpSplitable; atpVariation "
        "Tags: atp.Splitkey=commConnector.communicationConnector, commConnector.variationPoint.shortLabel vh.latestBindingTime=postBuild"
    ),
    "frameTriggerings": (
        "One frame triggering is defined for exactly one channel. Channels may have assigned an arbitrary number of frame triggerings. "
        "atpVariation: If signals/PDUs/frames are variable, the corresponding triggerings shall be variable, too. "
        "Stereotypes: atpSplitable; atpVariation "
        "Tags: atp.Splitkey=frameTriggering.shortName, frame Triggering.variationPoint.shortLabel vh.latestBindingTime=postBuild"
    ),
    "iSignalTriggerings": (
        "One ISignalTriggering is defined for exactly one channel. Channels may have assigned an arbitrary number of ISignaltriggerings. "
        "atpVariation: If signals/PDUs/frames are variable, the corresponding triggerings shall be variable, too. "
        "Stereotypes: atpSplitable; atpVariation "
        "Tags: atp.Splitkey=iSignalTriggering.shortName, iSignal Triggering.variationPoint.shortLabel vh.latestBindingTime=postBuild"
    ),
    "managedPhysicalChannelRefs": "Reference between a channel with role managing channel and a channel with role managed channel.",
    "pduTriggerings": (
        "One PduTriggering is defined for exactly one channel. Channels may have assigned an arbitrary number of I-Pdu triggerings. "
        "atpVariation: If signals/PDUs/frames are variable, the corresponding triggerings shall be variable, too. "
        "Stereotypes: atpSplitable; atpVariation "
        "Tags: atp.Splitkey=pduTriggering.shortName, pdu Triggering.variationPoint.shortLabel vh.latestBindingTime=postBuild"
    ),
}


class ConcretePhysicalChannel(PhysicalChannel):
    pass


class TestPhysicalChannel:
    """Test cases for PhysicalChannel (Table 3.7, p.59)."""

    MEMBERS = [
        "commConnectorRefs",
        "frameTriggerings",
        "iSignalTriggerings",
        "managedPhysicalChannelRefs",
        "pduTriggerings",
    ]

    def test_inheritance(self):
        assert issubclass(PhysicalChannel, Identifiable)
        assert issubclass(PhysicalChannel, VariationPointCapable)
        assert issubclass(PhysicalChannel, ARObject)

    def test_abstract_guard(self):
        with pytest.raises(TypeError, match="PhysicalChannel is an abstract class"):
            PhysicalChannel(MockParent(), "test_physical_channel")

    def test_class_docstring_note(self):
        assert inspect.cleandoc(PhysicalChannel.__doc__) == PHYSICAL_CHANNEL_CLASS_NOTE

    def test_init_docless(self):
        assert PhysicalChannel.__init__.__doc__ is None

    def test_initialization_defaults(self):
        channel = ConcretePhysicalChannel(MockParent(), "ch")

        assert channel.getCommConnectorRefs() == []
        assert channel.getFrameTriggerings() == []
        assert channel.getISignalTriggerings() == []
        assert channel.getManagedPhysicalChannelRefs() == []
        assert channel.getPduTriggerings() == []

    def test_member_order(self):
        channel = ConcretePhysicalChannel(MockParent(), "ch")
        members = [k for k in vars(channel) if k in set(self.MEMBERS)]
        assert members == self.MEMBERS

    def test_add_comm_connector_ref(self):
        channel = ConcretePhysicalChannel(MockParent(), "ch")
        ref1 = RefType()
        ref1.setValue("/ECU/CONN1")
        ref2 = RefType()
        ref2.setValue("/ECU/CONN2")

        assert channel == channel.addCommConnectorRef(ref1)
        assert channel == channel.addCommConnectorRef(ref2)
        assert channel.getCommConnectorRefs() == [ref1, ref2]  # insertion order

        assert channel == channel.addCommConnectorRef(None)  # None no-op
        assert channel.getCommConnectorRefs() == [ref1, ref2]  # unchanged

    def test_add_managed_physical_channel_ref(self):
        channel = ConcretePhysicalChannel(MockParent(), "ch")
        ref1 = RefType()
        ref1.setValue("/CLUSTER/CH1")
        ref2 = RefType()
        ref2.setValue("/CLUSTER/CH2")

        assert channel == channel.addManagedPhysicalChannelRef(ref1)
        assert channel == channel.addManagedPhysicalChannelRef(ref2)
        assert channel.getManagedPhysicalChannelRefs() == [ref1, ref2]  # insertion order

        assert channel == channel.addManagedPhysicalChannelRef(None)  # None no-op
        assert channel.getManagedPhysicalChannelRefs() == [ref1, ref2]  # unchanged

    def test_create_frame_triggerings_append(self):
        channel = ConcretePhysicalChannel(MockParent(), "ch")

        # non-alphabetical insertion order proves the getter does not sort
        can_triggering = channel.createCanFrameTriggering("z_can")
        ethernet_triggering = channel.createEthernetFrameTriggering("a_ethernet")
        flexray_triggering = channel.createFlexrayFrameTriggering("m_flexray")
        lin_triggering = channel.createLinFrameTriggering("b_lin")

        assert isinstance(can_triggering, CanFrameTriggering)
        assert isinstance(ethernet_triggering, EthernetFrameTriggering)
        assert isinstance(flexray_triggering, FlexrayFrameTriggering)
        assert isinstance(lin_triggering, LinFrameTriggering)
        assert channel.getFrameTriggerings() == [can_triggering, ethernet_triggering, flexray_triggering, lin_triggering]

    def test_create_frame_triggering_duplicate_returns_existing(self):
        channel = ConcretePhysicalChannel(MockParent(), "ch")
        can_triggering = channel.createCanFrameTriggering("ft")
        ethernet_triggering = channel.createEthernetFrameTriggering("ft")

        # same short name may coexist across different types (Rule 0004)
        assert channel.createCanFrameTriggering("ft") is can_triggering
        assert channel.createEthernetFrameTriggering("ft") is ethernet_triggering
        assert channel.createFlexrayFrameTriggering("ft").getShortName() == "ft"
        assert channel.createLinFrameTriggering("ft").getShortName() == "ft"
        assert len(channel.getFrameTriggerings()) == 4

    def test_create_isignal_triggering(self):
        channel = ConcretePhysicalChannel(MockParent(), "ch")

        triggering = channel.createISignalTriggering("ist")
        assert isinstance(triggering, ISignalTriggering)
        assert triggering.getShortName() == "ist"
        assert channel.createISignalTriggering("ist") is triggering
        assert channel.getISignalTriggerings() == [triggering]  # duplicate returns existing, no append

    def test_create_pdu_triggering(self):
        channel = ConcretePhysicalChannel(MockParent(), "ch")

        triggering = channel.createPduTriggering("pdt")
        assert isinstance(triggering, PduTriggering)
        assert triggering.getShortName() == "pdt"
        assert channel.createPduTriggering("pdt") is triggering
        assert channel.getPduTriggerings() == [triggering]  # duplicate returns existing, no append

    def test_get_triggerings_preserve_insertion_order(self):
        channel = ConcretePhysicalChannel(MockParent(), "ch")
        second = channel.createISignalTriggering("b_ist")
        first = channel.createISignalTriggering("a_ist")

        assert channel.getISignalTriggerings() == [second, first]

        pdu_second = channel.createPduTriggering("b_pdt")
        pdu_first = channel.createPduTriggering("a_pdt")
        assert channel.getPduTriggerings() == [pdu_second, pdu_first]

    def test_accessor_notes(self):
        mutators = {
            "commConnectorRefs": "addCommConnectorRef",
            "frameTriggerings": "createCanFrameTriggering",
            "iSignalTriggerings": "createISignalTriggering",
            "managedPhysicalChannelRefs": "addManagedPhysicalChannelRef",
            "pduTriggerings": "createPduTriggering",
        }
        getters = {
            "commConnectorRefs": "getCommConnectorRefs",
            "frameTriggerings": "getFrameTriggerings",
            "iSignalTriggerings": "getISignalTriggerings",
            "managedPhysicalChannelRefs": "getManagedPhysicalChannelRefs",
            "pduTriggerings": "getPduTriggerings",
        }
        for field, note in PHYSICAL_CHANNEL_ATTRIBUTE_NOTES.items():
            getter = getattr(PhysicalChannel, getters[field])
            mutator = getattr(PhysicalChannel, mutators[field])
            assert getter.__doc__ is not None and getter.__doc__.strip() == note, getters[field]
            assert mutator.__doc__ is not None and mutator.__doc__.strip().startswith(note), mutators[field]
            if field in ("commConnectorRefs", "managedPhysicalChannelRefs"):
                assert ("A None value is a no-op and does not overwrite an existing %s." % field) in mutator.__doc__, mutators[field]

    def test_type_hints(self):
        hints = typing.get_type_hints(PhysicalChannel.addCommConnectorRef)
        assert hints["value"] == typing.Optional[RefType]
        assert typing.get_type_hints(PhysicalChannel.getCommConnectorRefs)["return"] == typing.List[RefType]

        hints = typing.get_type_hints(PhysicalChannel.addManagedPhysicalChannelRef)
        assert hints["value"] == typing.Optional[RefType]
        assert typing.get_type_hints(PhysicalChannel.getManagedPhysicalChannelRefs)["return"] == typing.List[RefType]

        hints = typing.get_type_hints(PhysicalChannel.createISignalTriggering, localns={"ISignalTriggering": ISignalTriggering})
        assert hints["short_name"] is str
        _assert_return_is(hints, ISignalTriggering)
        # aggregated child types are TYPE_CHECKING-only imports in CoreTopology - resolve via localns
        assert typing.get_type_hints(PhysicalChannel.getISignalTriggerings, localns={"ISignalTriggering": ISignalTriggering})["return"] == typing.List[ISignalTriggering]

        hints = typing.get_type_hints(PhysicalChannel.createPduTriggering, localns={"PduTriggering": PduTriggering})
        _assert_return_is(hints, PduTriggering)
        assert typing.get_type_hints(PhysicalChannel.getPduTriggerings, localns={"PduTriggering": PduTriggering})["return"] == typing.List[PduTriggering]

        # concrete frame triggering classes are TYPE_CHECKING-only imports in CoreTopology - resolve via localns
        localns = {
            "CanFrameTriggering": CanFrameTriggering,
            "EthernetFrameTriggering": EthernetFrameTriggering,
            "FlexrayFrameTriggering": FlexrayFrameTriggering,
            "LinFrameTriggering": LinFrameTriggering,
        }
        for creator, triggering_type in [
            ("createCanFrameTriggering", CanFrameTriggering),
            ("createEthernetFrameTriggering", EthernetFrameTriggering),
            ("createFlexrayFrameTriggering", FlexrayFrameTriggering),
            ("createLinFrameTriggering", LinFrameTriggering),
        ]:
            hints = typing.get_type_hints(getattr(PhysicalChannel, creator), localns=localns)
            assert hints["short_name"] is str, creator
            _assert_return_is(hints, triggering_type)
        assert typing.get_type_hints(PhysicalChannel.getFrameTriggerings, localns={"FrameTriggering": FrameTriggering})["return"] == typing.List[FrameTriggering]


ABSTRACT_CAN_CLUSTER_CLASS_NOTE = "Abstract class that is used to collect the common TtCAN, J1939 and CAN Cluster attributes."

ABSTRACT_CAN_CLUSTER_ATTRIBUTE_NOTES = {
    "busOffRecovery": "CAN bus off monitoring / recovery at system level.",
    "canFdBaudrate": "Specifies the data segment baud rate of the controller in bits/s.",
    "canXlBaudrate": "Specifies the data segment baud rate of the CAN XL controller in bits/s.",
}


class TestAbstractCanCluster:
    """Test cases for AbstractCanCluster (Table 3.8, p.62)."""

    MEMBERS = [
        "busOffRecovery",
        "canFdBaudrate",
        "canXlBaudrate",
    ]

    def test_inheritance(self):
        assert issubclass(AbstractCanCluster, CommunicationCluster)
        assert issubclass(AbstractCanCluster, FibexElement)
        assert issubclass(AbstractCanCluster, ARObject)

    def test_abstract_guard(self):
        with pytest.raises(TypeError, match="AbstractCanCluster is an abstract class"):
            AbstractCanCluster(MockParent(), "test_abstract_can_cluster")

    def test_class_docstring_note(self):
        assert inspect.cleandoc(AbstractCanCluster.__doc__) == ABSTRACT_CAN_CLUSTER_CLASS_NOTE

    def test_init_docless(self):
        assert AbstractCanCluster.__init__.__doc__ is None

    def test_initialization_defaults(self):
        cluster = CanCluster(MockParent(), "cluster")

        assert cluster.getBusOffRecovery() is None
        assert cluster.getCanFdBaudrate() is None
        assert cluster.getCanXlBaudrate() is None

    def test_member_order(self):
        cluster = CanCluster(MockParent(), "cluster")
        members = [k for k in vars(cluster) if k in set(self.MEMBERS)]
        assert members == self.MEMBERS

    def test_get_set_bus_off_recovery(self):
        cluster = CanCluster(MockParent(), "cluster")
        recovery = CanClusterBusOffRecovery()

        assert cluster == cluster.setBusOffRecovery(recovery)
        assert cluster.getBusOffRecovery() is recovery

        assert cluster == cluster.setBusOffRecovery(None)  # None no-op
        assert cluster.getBusOffRecovery() is recovery  # unchanged

    def test_get_set_can_fd_baudrate(self):
        cluster = CanCluster(MockParent(), "cluster")
        baudrate = PositiveUnlimitedInteger()
        baudrate.setValue("500000")

        assert cluster == cluster.setCanFdBaudrate(baudrate)
        assert cluster.getCanFdBaudrate() is baudrate
        assert cluster.getCanFdBaudrate().getValue() == 500000

        assert cluster == cluster.setCanFdBaudrate(None)  # None no-op
        assert cluster.getCanFdBaudrate() is baudrate  # unchanged

    def test_get_set_can_xl_baudrate(self):
        cluster = CanCluster(MockParent(), "cluster")
        baudrate = PositiveUnlimitedInteger()
        baudrate.setValue("10000000")

        assert cluster == cluster.setCanXlBaudrate(baudrate)
        assert cluster.getCanXlBaudrate() is baudrate
        assert cluster.getCanXlBaudrate().getValue() == 10000000

        assert cluster == cluster.setCanXlBaudrate(None)  # None no-op
        assert cluster.getCanXlBaudrate() is baudrate  # unchanged

    def test_accessor_notes(self):
        for field, note in ABSTRACT_CAN_CLUSTER_ATTRIBUTE_NOTES.items():
            getter = getattr(AbstractCanCluster, "get" + field[0].upper() + field[1:])
            setter = getattr(AbstractCanCluster, "set" + field[0].upper() + field[1:])
            assert getter.__doc__ is not None and getter.__doc__.strip() == note, "get" + field
            assert setter.__doc__ is not None and setter.__doc__.strip().startswith(note), "set" + field
            assert ("A None value is a no-op and does not overwrite an existing %s." % field) in setter.__doc__, "set" + field

    def test_type_hints(self):
        # CanClusterBusOffRecovery is a TYPE_CHECKING-only import in CoreTopology - resolve via localns
        localns = {"CanClusterBusOffRecovery": CanClusterBusOffRecovery}
        hints = typing.get_type_hints(AbstractCanCluster.getBusOffRecovery, localns=localns)
        assert hints["return"] == typing.Optional[CanClusterBusOffRecovery]
        hints = typing.get_type_hints(AbstractCanCluster.setBusOffRecovery, localns=localns)
        assert hints["value"] == typing.Optional[CanClusterBusOffRecovery]
        _assert_return_is(hints, AbstractCanCluster)

        for getter, setter in [
            ("getCanFdBaudrate", "setCanFdBaudrate"),
            ("getCanXlBaudrate", "setCanXlBaudrate"),
        ]:
            hints = typing.get_type_hints(getattr(AbstractCanCluster, getter))
            assert hints["return"] == typing.Optional[PositiveUnlimitedInteger], getter
            hints = typing.get_type_hints(getattr(AbstractCanCluster, setter))
            assert hints["value"] == typing.Optional[PositiveUnlimitedInteger], setter
            _assert_return_is(hints, AbstractCanCluster)


CAN_CLUSTER_CLASS_NOTE = "CAN bus specific cluster attributes. Tags: atp.recommendedPackage=CommunicationClusters"


class TestCanCluster:
    """Test cases for CanCluster (Table 3.9, p.62)."""

    INHERITED_MEMBERS = [
        "baudrate",
        "physicalChannels",
        "protocolName",
        "protocolVersion",
        "busOffRecovery",
        "canFdBaudrate",
        "canXlBaudrate",
    ]

    def test_inheritance(self):
        assert issubclass(CanCluster, AbstractCanCluster)
        assert issubclass(CanCluster, CommunicationCluster)
        assert issubclass(CanCluster, FibexElement)
        assert issubclass(CanCluster, ARObject)

    def test_concrete_instantiation(self):
        cluster = CanCluster(MockParent(), "cluster")  # Table 3.9 carries no abstract stereotype

        assert isinstance(cluster, AbstractCanCluster)

    def test_class_docstring_note(self):
        assert inspect.cleandoc(CanCluster.__doc__) == CAN_CLUSTER_CLASS_NOTE

    def test_init_docless(self):
        assert CanCluster.__init__.__doc__ is None

    def test_no_own_members(self):
        # Table 3.9's Attribute row is "-" — CanCluster adds no fields or accessors beyond its bases (Rule 0001.3)
        own = [name for name, value in vars(CanCluster).items() if not name.startswith("_")]
        assert own == []

    def test_initialization_defaults(self):
        cluster = CanCluster(MockParent(), "cluster")

        for getter in ["getBaudrate", "getProtocolName", "getProtocolVersion", "getBusOffRecovery", "getCanFdBaudrate", "getCanXlBaudrate"]:
            assert getattr(cluster, getter)() is None, getter
        assert cluster.getPhysicalChannels() == []

    def test_member_order(self):
        cluster = CanCluster(MockParent(), "cluster")
        members = [k for k in vars(cluster) if k in set(self.INHERITED_MEMBERS)]
        assert members == self.INHERITED_MEMBERS

    def test_inherited_accessors_round_trip(self):
        cluster = CanCluster(MockParent(), "cluster")
        recovery = CanClusterBusOffRecovery()
        recovery.setBorTimeL1(TimeValue().setValue("0.1"))
        fd_baudrate = PositiveUnlimitedInteger().setValue("2000000")
        xl_baudrate = PositiveUnlimitedInteger().setValue("10000000")

        assert cluster == cluster.setBusOffRecovery(recovery)
        assert cluster.getBusOffRecovery() is recovery
        assert cluster == cluster.setBusOffRecovery(None)  # None no-op
        assert cluster.getBusOffRecovery() is recovery  # unchanged

        assert cluster == cluster.setCanFdBaudrate(fd_baudrate)
        assert cluster.getCanFdBaudrate() is fd_baudrate
        assert cluster.getCanFdBaudrate().getValue() == 2000000
        assert cluster == cluster.setCanFdBaudrate(None)  # None no-op
        assert cluster.getCanFdBaudrate() is fd_baudrate  # unchanged

        assert cluster == cluster.setCanXlBaudrate(xl_baudrate)
        assert cluster.getCanXlBaudrate() is xl_baudrate
        assert cluster.getCanXlBaudrate().getValue() == 10000000
        assert cluster == cluster.setCanXlBaudrate(None)  # None no-op
        assert cluster.getCanXlBaudrate() is xl_baudrate  # unchanged


TTCAN_CLUSTER_CLASS_NOTE = "TTCAN bus specific cluster attributes. Tags: atp.recommendedPackage=CommunicationClusters"

TTCAN_CLUSTER_ATTRIBUTE_NOTES = {
    "basicCycleLength": "Length of a basic-cycle. Unit: NTUs",
    "ntu": "Unit measuring all times and providing a constant of the whole network. For level 1, this is always the CAN bit time. Unit: seconds.",
    "operationMode": "Possible operation modes True: Time-Triggered False: Event-Synchronised-Time-Triggered",
}


class TestTtcanCluster:
    """Test cases for TtcanCluster (Table 3.24, p.76)."""

    MEMBERS = [
        "basicCycleLength",
        "ntu",
        "operationMode",
    ]

    def test_inheritance(self):
        assert issubclass(TtcanCluster, AbstractCanCluster)
        assert issubclass(TtcanCluster, CommunicationCluster)
        assert issubclass(TtcanCluster, FibexElement)
        assert issubclass(TtcanCluster, ARObject)

    def test_concrete_instantiation(self):
        cluster = TtcanCluster(MockParent(), "cluster")  # Table 3.24 carries no abstract stereotype

        assert isinstance(cluster, AbstractCanCluster)

    def test_class_docstring_note(self):
        assert inspect.cleandoc(TtcanCluster.__doc__) == TTCAN_CLUSTER_CLASS_NOTE

    def test_init_docless(self):
        assert TtcanCluster.__init__.__doc__ is None

    def test_initialization_defaults(self):
        cluster = TtcanCluster(MockParent(), "cluster")

        assert cluster.getBasicCycleLength() is None
        assert cluster.getNtu() is None
        assert cluster.getOperationMode() is None

    def test_member_order(self):
        cluster = TtcanCluster(MockParent(), "cluster")
        members = [k for k in vars(cluster) if k in set(self.MEMBERS)]
        assert members == self.MEMBERS

    def test_get_set_basic_cycle_length(self):
        cluster = TtcanCluster(MockParent(), "cluster")
        length = Integer()
        length.setValue(19)

        assert cluster == cluster.setBasicCycleLength(length)
        assert cluster.getBasicCycleLength() is length
        assert cluster.getBasicCycleLength().getValue() == 19

        assert cluster == cluster.setBasicCycleLength(None)  # None no-op
        assert cluster.getBasicCycleLength() is length  # unchanged

    def test_get_set_ntu(self):
        cluster = TtcanCluster(MockParent(), "cluster")
        ntu = TimeValue()
        ntu.setValue("0.0001")

        assert cluster == cluster.setNtu(ntu)
        assert cluster.getNtu() is ntu
        assert cluster.getNtu().getValue() == 0.0001

        assert cluster == cluster.setNtu(None)  # None no-op
        assert cluster.getNtu() is ntu  # unchanged

    def test_get_set_operation_mode(self):
        cluster = TtcanCluster(MockParent(), "cluster")
        mode = Boolean()
        mode.setValue(True)

        assert cluster == cluster.setOperationMode(mode)
        assert cluster.getOperationMode() is mode
        assert cluster.getOperationMode().getValue() is True

        assert cluster == cluster.setOperationMode(None)  # None no-op
        assert cluster.getOperationMode() is mode  # unchanged

    def test_inherited_accessors_round_trip(self):
        cluster = TtcanCluster(MockParent(), "cluster")
        recovery = CanClusterBusOffRecovery()
        recovery.setBorTimeL1(TimeValue().setValue("0.1"))
        fd_baudrate = PositiveUnlimitedInteger().setValue("2000000")

        assert cluster == cluster.setBusOffRecovery(recovery)
        assert cluster.getBusOffRecovery() is recovery
        assert cluster == cluster.setBusOffRecovery(None)  # None no-op
        assert cluster.getBusOffRecovery() is recovery  # unchanged

        assert cluster == cluster.setCanFdBaudrate(fd_baudrate)
        assert cluster.getCanFdBaudrate() is fd_baudrate
        assert cluster == cluster.setCanFdBaudrate(None)  # None no-op
        assert cluster.getCanFdBaudrate() is fd_baudrate  # unchanged

    def test_accessor_notes(self):
        for field, note in TTCAN_CLUSTER_ATTRIBUTE_NOTES.items():
            getter = getattr(TtcanCluster, "get" + field[0].upper() + field[1:])
            setter = getattr(TtcanCluster, "set" + field[0].upper() + field[1:])
            assert getter.__doc__ is not None and getter.__doc__.strip() == note, "get" + field
            assert setter.__doc__ is not None and setter.__doc__.strip().startswith(note), "set" + field
            assert ("A None value is a no-op and does not overwrite an existing %s." % field) in setter.__doc__, "set" + field

    def test_type_hints(self):
        for getter, setter, member_type in [
            ("getBasicCycleLength", "setBasicCycleLength", Integer),
            ("getNtu", "setNtu", TimeValue),
            ("getOperationMode", "setOperationMode", Boolean),
        ]:
            hints = typing.get_type_hints(getattr(TtcanCluster, getter))
            assert hints["return"] == typing.Optional[member_type], getter
            hints = typing.get_type_hints(getattr(TtcanCluster, setter))
            assert hints["value"] == typing.Optional[member_type], setter
            _assert_return_is(hints, TtcanCluster)


ECU_INSTANCE_CLASS_NOTE = "ECUInstances are used to define the ECUs used in the topology. " "The type of the ECU is defined by a reference to an ECU specified with the ECU resource description."
ECU_INSTANCE_CONSTR_3008 = (
    "[constr_3008] EcuInstance subelements: The CommunicationConnector and the CommunicationController " "that is referenced by the CommunicationConnector shall be owned by the same EcuInstance."
)

ECU_INSTANCE_NOTES = {
    "associatedComIPduGroup": (
        "With this reference it is possible to identify which ISignalIPduGroups are applicable for which CommunicationConnector/ ECU. "
        "Only top level ISignalIPduGroups shall be referenced by an EcuInstance. "
        "If an ISignalIPduGroup contains other ISignalIPduGroups than these contained ISignalIPduGroups shall not be referenced by the EcuInstance. "
        "Contained ISignalIPduGroups are associated to an EcuInstance via the top level ISignalIPduGroup."
    ),
    "associatedConsumedProvidedServiceInstanceGroup": ("With this reference it is possible to identify which ConsumedProvidedServiceInstanceGroups are applicable for which ECUInstance."),
    "associatedPdurIPduGroup": ("With this reference it is possible to identify which PduR IPdu Groups are applicable for which CommunicationConnector/ ECU."),
    "channelSynchronousWakeup": (
        "If this parameter is available and set to true, then all available channels will be woken up as soon as at least one "
        "channel wakeup occurs. If PNCs are configured, then all PNCs will be requested upon a channel wakeup."
    ),
    "clientIdRange": (
        "Restriction of the Client Identifier for this Ecu to an allowed range of numerical values. "
        "The Client Identifier of the transaction handle is generated by the client RTE for inter-Ecu Client/Server communication."
    ),
    "comConfigurationGwTimeBase": "The period between successive calls to Com_MainFunctionRouteSignals of the AUTOSAR COM module in seconds.",
    "comConfigurationRxTimeBase": "The period between successive calls to Com_MainFunctionRx of the AUTOSAR COM module in seconds.",
    "comConfigurationTxTimeBase": "The period between successive calls to Com_MainFunctionTx of the AUTOSAR COM module in seconds.",
    "comEnableMDTForCyclicTransmission": (
        "Enables for the Com module of this EcuInstance the minimum delay time monitoring for cyclic and repeated transmissions "
        "(TransmissionModeTiming has cyclicTiming assigned or eventControlledTiming with numberOfRepetitions > 0)."
    ),
    "commController": "CommunicationControllers of the ECU.",
    "connector": "All channels controlled by a single controller.",
    "dltConfig": "Describes the Dlt configuration on this EcuInstance.",
    "doIpConfig": "DoIp configuration on this EcuInstance.",
    "ecuTaskProxy": "Reference to OsTaskProxies assigned to the EcuInstance.",
    "ethSwitchPortGroupDerivation": (
        "Defines whether the derivation of SwitchPortGroups based on VLAN and/or CouplingPort.pncMapping shall be performed " "for this EcuInstance. If not defined the derivation shall not be done."
    ),
    "firewallRule": "Firewall rules defined in the context of an EcuInstance.",
    "partition": "Optional definition of Partitions within an Ecu.",
    "pncNmRequest": ("Defines if this EcuInstance shall request Nm on all its PhysicalChannels which have Nm variant set to FULL " "each time a PNC is requested."),
    "pncPrepareSleepTimer": "Time in seconds the PNC state machine shall wait in PNC_PREPARE_SLEEP.",
    "pncSynchronousWakeup": (
        "If this parameter is available and set to true then all available PNCs will be woken up as soon as a channel wakeup occurs. "
        "This is ensured by adding all PNCs to all channel wakeup sources during upstream mapping."
    ),
    "pnResetTime": ("Specifies the runtime of the reset timer in seconds. " "This reset time is valid for the reset of PN requests in the EIRA and in the ERA."),
    "sleepModeSupported": (
        'Specifies whether the ECU instance may be put to a "low power mode" '
        "• true: sleep mode is supported "
        "• false: sleep mode is not supported "
        'Note: This flag may only be set to "true" if the feature is supported by both hardware and basic software.'
    ),
    "tcpIpIcmpProps": "EcuInstance specific ICMP (Internet Control Message Protocol) attributes",
    "tcpIpProps": "EcuInstance specific TcpIp Stack attributes.",
    "v2xSupported": "This attribute is used to control the existence of the V2X stack on the given EcuInstance.",
    "wakeUpOverBusSupported": "Driver support for wakeup over Bus.",
}


class Test_FibexCoreEcuInstance:
    """Test cases for FibexCore EcuInstance class."""

    def test_EcuInstance(self):
        """Test EcuInstance class functionality."""
        parent = MockParent()
        ecu = EcuInstance(parent, "test_ecu_instance")

        assert isinstance(ecu, FibexElement)

        # Test default values
        assert ecu.getAssociatedComIPduGroupRefs() == []
        assert ecu.getAssociatedConsumedProvidedServiceInstanceGroupRefs() == []
        assert ecu.getAssociatedPdurIPduGroupRefs() == []
        assert ecu.getChannelSynchronousWakeup() is None
        assert ecu.getClientIdRange() is None
        assert ecu.getComConfigurationGwTimeBase() is None
        assert ecu.getComConfigurationRxTimeBase() is None
        assert ecu.getComConfigurationTxTimeBase() is None
        assert ecu.getComEnableMDTForCyclicTransmission() is None
        assert ecu.getCommControllers() == []
        assert ecu.getConnectors() == []
        assert ecu.getDltConfig() is None
        assert ecu.getDoIpConfig() is None
        assert ecu.getEcuTaskProxyRefs() == []
        assert ecu.getEthSwitchPortGroupDerivation() is None
        assert ecu.getFirewallRuleRefs() == []
        assert ecu.getPartitions() == []
        assert ecu.getPncNmRequest() is None
        assert ecu.getPncPrepareSleepTimer() is None
        assert ecu.getPncSynchronousWakeup() is None
        assert ecu.getPnResetTime() is None
        assert ecu.getSleepModeSupported() is None
        assert ecu.getTcpIpIcmpPropsRef() is None
        assert ecu.getTcpIpPropsRef() is None
        assert ecu.getV2xSupported() is None
        assert ecu.getWakeUpOverBusSupported() is None

    def test_EcuInstance_setters_with_none_handling(self):
        """Test EcuInstance setter methods with None values and method chaining."""
        parent = MockParent()
        ecu = EcuInstance(parent, "test_ecu_instance")

        # Test setter/getter methods with method chaining - with None values
        assert ecu == ecu.setChannelSynchronousWakeup(None)
        assert ecu.getChannelSynchronousWakeup() is None

        assert ecu == ecu.setClientIdRange(None)
        assert ecu.getClientIdRange() is None

        assert ecu == ecu.setComConfigurationGwTimeBase(None)
        assert ecu.getComConfigurationGwTimeBase() is None

        assert ecu == ecu.setComConfigurationRxTimeBase(None)
        assert ecu.getComConfigurationRxTimeBase() is None

        assert ecu == ecu.setComConfigurationTxTimeBase(None)
        assert ecu.getComConfigurationTxTimeBase() is None

        assert ecu == ecu.setComEnableMDTForCyclicTransmission(None)
        assert ecu.getComEnableMDTForCyclicTransmission() is None

        assert ecu == ecu.setDltConfig(None)
        assert ecu.getDltConfig() is None

        assert ecu == ecu.setDoIpConfig(None)
        assert ecu.getDoIpConfig() is None

        assert ecu.getEcuTaskProxyRefs() == []

        assert ecu == ecu.setEthSwitchPortGroupDerivation(None)
        assert ecu.getEthSwitchPortGroupDerivation() is None

        assert ecu.getFirewallRuleRefs() == []

        assert ecu == ecu.setPncNmRequest(None)
        assert ecu.getPncNmRequest() is None

        assert ecu == ecu.setPncPrepareSleepTimer(None)
        assert ecu.getPncPrepareSleepTimer() is None

        assert ecu == ecu.setPncSynchronousWakeup(None)
        assert ecu.getPncSynchronousWakeup() is None

        assert ecu == ecu.setPnResetTime(None)
        assert ecu.getPnResetTime() is None

        assert ecu == ecu.setSleepModeSupported(None)
        assert ecu.getSleepModeSupported() is None

        assert ecu == ecu.setTcpIpIcmpPropsRef(None)
        assert ecu.getTcpIpIcmpPropsRef() is None

        assert ecu == ecu.setTcpIpPropsRef(None)
        assert ecu.getTcpIpPropsRef() is None

        assert ecu == ecu.setV2xSupported(None)
        assert ecu.getV2xSupported() is None

        assert ecu == ecu.setWakeUpOverBusSupported(None)
        assert ecu.getWakeUpOverBusSupported() is None

    def test_EcuInstance_setters_with_actual_values(self):
        """Test EcuInstance setter methods with actual values and method chaining."""
        parent = MockParent()
        ecu = EcuInstance(parent, "test_ecu_instance")

        # Test setter/getter methods with method chaining - with actual values
        ecu.setChannelSynchronousWakeup(True)
        assert ecu.getChannelSynchronousWakeup() is True
        assert ecu == ecu.setChannelSynchronousWakeup(True)

        ecu.setClientIdRange("client_range")
        assert ecu.getClientIdRange() == "client_range"
        assert ecu == ecu.setClientIdRange("client_range")

        ecu.setComConfigurationGwTimeBase(100)
        assert ecu.getComConfigurationGwTimeBase() == 100
        assert ecu == ecu.setComConfigurationGwTimeBase(100)

        ecu.setComConfigurationRxTimeBase(200)
        assert ecu.getComConfigurationRxTimeBase() == 200
        assert ecu == ecu.setComConfigurationRxTimeBase(200)

        ecu.setComConfigurationTxTimeBase(300)
        assert ecu.getComConfigurationTxTimeBase() == 300
        assert ecu == ecu.setComConfigurationTxTimeBase(300)

        ecu.setComEnableMDTForCyclicTransmission(False)
        assert ecu.getComEnableMDTForCyclicTransmission() is False
        assert ecu == ecu.setComEnableMDTForCyclicTransmission(False)

        ecu.setDltConfig("dlt_config_value")
        assert ecu.getDltConfig() == "dlt_config_value"
        assert ecu == ecu.setDltConfig("dlt_config_value")

        ecu.setDoIpConfig("doip_config_value")
        assert ecu.getDoIpConfig() == "doip_config_value"
        assert ecu == ecu.setDoIpConfig("doip_config_value")

        ecu.addEcuTaskProxyRef("task1")
        ecu.addEcuTaskProxyRef("task2")
        assert ecu.getEcuTaskProxyRefs() == ["task1", "task2"]
        assert ecu == ecu.addEcuTaskProxyRef("task3")

        ecu.setEthSwitchPortGroupDerivation(True)
        assert ecu.getEthSwitchPortGroupDerivation() is True
        assert ecu == ecu.setEthSwitchPortGroupDerivation(True)

        ecu.addFirewallRuleRef("firewall_rule")
        ecu.addFirewallRuleRef("firewall_rule2")
        assert ecu.getFirewallRuleRefs() == ["firewall_rule", "firewall_rule2"]
        assert ecu == ecu.addFirewallRuleRef("firewall_rule3")

        ecu.setPncNmRequest(True)
        assert ecu.getPncNmRequest() is True
        assert ecu == ecu.setPncNmRequest(True)

        ecu.setPncPrepareSleepTimer(500)
        assert ecu.getPncPrepareSleepTimer() == 500
        assert ecu == ecu.setPncPrepareSleepTimer(500)

        ecu.setPncSynchronousWakeup(False)
        assert ecu.getPncSynchronousWakeup() is False
        assert ecu == ecu.setPncSynchronousWakeup(False)

        ecu.setPnResetTime(600)
        assert ecu.getPnResetTime() == 600
        assert ecu == ecu.setPnResetTime(600)

        ecu.setSleepModeSupported(True)
        assert ecu.getSleepModeSupported() is True
        assert ecu == ecu.setSleepModeSupported(True)

        ecu.setTcpIpIcmpPropsRef("tcpip_icmp")
        assert ecu.getTcpIpIcmpPropsRef() == "tcpip_icmp"
        assert ecu == ecu.setTcpIpIcmpPropsRef("tcpip_icmp")

        ecu.setTcpIpPropsRef("tcpip")
        assert ecu.getTcpIpPropsRef() == "tcpip"
        assert ecu == ecu.setTcpIpPropsRef("tcpip")

        ecu.setV2xSupported(True)
        assert ecu.getV2xSupported() is True
        assert ecu == ecu.setV2xSupported(True)

        ecu.setWakeUpOverBusSupported(False)
        assert ecu.getWakeUpOverBusSupported() is False
        assert ecu == ecu.setWakeUpOverBusSupported(False)

    def test_EcuInstance_add_methods(self):
        """Test EcuInstance add methods with method chaining."""
        parent = MockParent()
        ecu = EcuInstance(parent, "test_ecu_instance")

        # Test addAssociatedComIPduGroupRef with method chaining
        ecu.addAssociatedComIPduGroupRef("com_ipdu_ref")
        assert "com_ipdu_ref" in ecu.getAssociatedComIPduGroupRefs()
        assert ecu == ecu.addAssociatedComIPduGroupRef("com_ipdu_ref2")
        assert len(ecu.getAssociatedComIPduGroupRefs()) == 2

        # Test addAssociatedConsumedProvidedServiceInstanceGroupRef with method chaining
        ecu.addAssociatedConsumedProvidedServiceInstanceGroupRef("service_instance_ref")
        assert "service_instance_ref" in ecu.getAssociatedConsumedProvidedServiceInstanceGroupRefs()
        assert ecu == ecu.addAssociatedConsumedProvidedServiceInstanceGroupRef("service_instance_ref2")
        assert len(ecu.getAssociatedConsumedProvidedServiceInstanceGroupRefs()) == 2

        # Test addAssociatedPdurIPduGroupRef with method chaining
        ecu.addAssociatedPdurIPduGroupRef("pdur_ipdu_ref")
        assert "pdur_ipdu_ref" in ecu.getAssociatedPdurIPduGroupRefs()
        assert ecu == ecu.addAssociatedPdurIPduGroupRef("pdur_ipdu_ref2")
        assert len(ecu.getAssociatedPdurIPduGroupRefs()) == 2

        # Test addPartition with method chaining
        ecu.addPartition("partition_value")
        assert "partition_value" in ecu.getPartitions()
        assert ecu == ecu.addPartition("partition_value2")
        assert len(ecu.getPartitions()) == 2

        # Test addEcuTaskProxyRef with method chaining
        ecu.addEcuTaskProxyRef("task1")
        assert "task1" in ecu.getEcuTaskProxyRefs()
        assert ecu == ecu.addEcuTaskProxyRef("task2")
        assert len(ecu.getEcuTaskProxyRefs()) == 2

        # Test addFirewallRuleRef with method chaining
        ecu.addFirewallRuleRef("firewall_rule")
        assert "firewall_rule" in ecu.getFirewallRuleRefs()
        assert ecu == ecu.addFirewallRuleRef("firewall_rule2")
        assert len(ecu.getFirewallRuleRefs()) == 2

    def test_EcuInstance_create_methods(self):
        """Test EcuInstance create methods for communication controllers and connectors."""
        parent = MockParent()
        ecu = EcuInstance(parent, "test_ecu_instance")

        # Test createCanCommunicationController
        controller = ecu.createCanCommunicationController("can_controller_1")
        assert isinstance(controller, CanCommunicationController)
        assert controller.getShortName() == "can_controller_1"
        assert controller in ecu.getCommControllers()

        # Test createEthernetCommunicationController
        eth_controller = ecu.createEthernetCommunicationController("eth_controller_1")
        assert isinstance(eth_controller, EthernetCommunicationController)
        assert eth_controller.getShortName() == "eth_controller_1"
        assert eth_controller in ecu.getCommControllers()

        # Test createLinMaster
        lin_controller = ecu.createLinMaster("lin_controller_1")
        assert isinstance(lin_controller, LinMaster)
        assert lin_controller.getShortName() == "lin_controller_1"
        assert lin_controller in ecu.getCommControllers()

        # Test createFlexrayCommunicationController
        flex_controller = ecu.createFlexrayCommunicationController("flex_controller_1")
        assert isinstance(flex_controller, FlexrayCommunicationController)
        assert flex_controller.getShortName() == "flex_controller_1"
        assert flex_controller in ecu.getCommControllers()

        # Test createCanCommunicationConnector
        connector = ecu.createCanCommunicationConnector("can_connector_1")
        assert isinstance(connector, CanCommunicationConnector)
        assert connector.getShortName() == "can_connector_1"
        assert connector in ecu.getConnectors()

        # Test createEthernetCommunicationConnector
        eth_connector = ecu.createEthernetCommunicationConnector("eth_connector_1")
        assert isinstance(eth_connector, EthernetCommunicationConnector)
        assert eth_connector.getShortName() == "eth_connector_1"
        assert eth_connector in ecu.getConnectors()

        # Test createLinCommunicationConnector
        lin_connector = ecu.createLinCommunicationConnector("lin_connector_1")
        assert isinstance(lin_connector, LinCommunicationConnector)
        assert lin_connector.getShortName() == "lin_connector_1"
        assert lin_connector in ecu.getConnectors()

        # Test createFlexrayCommunicationConnector
        flex_connector = ecu.createFlexrayCommunicationConnector("flex_connector_1")
        assert isinstance(flex_connector, FlexrayCommunicationConnector)
        assert flex_connector.getShortName() == "flex_connector_1"
        assert flex_connector in ecu.getConnectors()

    def test_EcuInstance_spec_docstrings(self):
        """Test Table 3.1 docstrings: class Note verbatim, docless __init__, per-attribute Notes verbatim."""
        paragraphs = EcuInstance.__doc__.strip().split("\n\n")
        assert paragraphs[0] == ECU_INSTANCE_CLASS_NOTE
        assert paragraphs[1].strip() == ECU_INSTANCE_CONSTR_3008
        assert EcuInstance.__init__.__doc__ is None

        accessor_notes = [
            ("associatedComIPduGroup", "addAssociatedComIPduGroupRef", "getAssociatedComIPduGroupRefs"),
            ("associatedConsumedProvidedServiceInstanceGroup", "addAssociatedConsumedProvidedServiceInstanceGroupRef", "getAssociatedConsumedProvidedServiceInstanceGroupRefs"),
            ("associatedPdurIPduGroup", "addAssociatedPdurIPduGroupRef", "getAssociatedPdurIPduGroupRefs"),
            ("channelSynchronousWakeup", "setChannelSynchronousWakeup", "getChannelSynchronousWakeup"),
            ("clientIdRange", "setClientIdRange", "getClientIdRange"),
            ("comConfigurationGwTimeBase", "setComConfigurationGwTimeBase", "getComConfigurationGwTimeBase"),
            ("comConfigurationRxTimeBase", "setComConfigurationRxTimeBase", "getComConfigurationRxTimeBase"),
            ("comConfigurationTxTimeBase", "setComConfigurationTxTimeBase", "getComConfigurationTxTimeBase"),
            ("comEnableMDTForCyclicTransmission", "setComEnableMDTForCyclicTransmission", "getComEnableMDTForCyclicTransmission"),
            ("commController", "createCanCommunicationController", "getCommControllers"),
            ("connector", "createCanCommunicationConnector", "getConnectors"),
            ("dltConfig", "setDltConfig", "getDltConfig"),
            ("doIpConfig", "setDoIpConfig", "getDoIpConfig"),
            ("ecuTaskProxy", "addEcuTaskProxyRef", "getEcuTaskProxyRefs"),
            ("ethSwitchPortGroupDerivation", "setEthSwitchPortGroupDerivation", "getEthSwitchPortGroupDerivation"),
            ("firewallRule", "addFirewallRuleRef", "getFirewallRuleRefs"),
            ("partition", "addPartition", "getPartitions"),
            ("pncNmRequest", "setPncNmRequest", "getPncNmRequest"),
            ("pncPrepareSleepTimer", "setPncPrepareSleepTimer", "getPncPrepareSleepTimer"),
            ("pncSynchronousWakeup", "setPncSynchronousWakeup", "getPncSynchronousWakeup"),
            ("pnResetTime", "setPnResetTime", "getPnResetTime"),
            ("sleepModeSupported", "setSleepModeSupported", "getSleepModeSupported"),
            ("tcpIpIcmpProps", "setTcpIpIcmpPropsRef", "getTcpIpIcmpPropsRef"),
            ("tcpIpProps", "setTcpIpPropsRef", "getTcpIpPropsRef"),
            ("v2xSupported", "setV2xSupported", "getV2xSupported"),
            ("wakeUpOverBusSupported", "setWakeUpOverBusSupported", "getWakeUpOverBusSupported"),
        ]
        for attr, mutator_name, getter_name in accessor_notes:
            note = ECU_INSTANCE_NOTES[attr]
            getter = getattr(EcuInstance, getter_name)
            mutator = getattr(EcuInstance, mutator_name)
            assert getter.__doc__ is not None and getter.__doc__.strip() == note, getter_name
            assert mutator.__doc__ is not None and mutator.__doc__.strip().startswith(note), mutator_name

    def test_EcuInstance_spec_optional_typing(self):
        """Test Table 3.1 typing contract: 0..1 -> Optional[T], * -> List[T] (Rule 0001.4)."""
        hints = typing.get_type_hints(EcuInstance.getAssociatedComIPduGroupRefs)
        assert hints["return"] == typing.List[RefType]
        hints = typing.get_type_hints(EcuInstance.addAssociatedComIPduGroupRef)
        assert hints["value"] == typing.Optional[RefType]

        hints = typing.get_type_hints(EcuInstance.getEcuTaskProxyRefs)
        assert hints["return"] == typing.List[RefType]
        hints = typing.get_type_hints(EcuInstance.addEcuTaskProxyRef)
        assert hints["value"] == typing.Optional[RefType]

        hints = typing.get_type_hints(EcuInstance.getFirewallRuleRefs)
        assert hints["return"] == typing.List[RefType]
        hints = typing.get_type_hints(EcuInstance.addFirewallRuleRef)
        assert hints["value"] == typing.Optional[RefType]

        hints = typing.get_type_hints(EcuInstance.getCommControllers)
        assert hints["return"] == typing.List[CommunicationController]
        hints = typing.get_type_hints(EcuInstance.getConnectors)
        assert hints["return"] == typing.List[CommunicationConnector]

        for getter, setter, value_type in [
            ("getChannelSynchronousWakeup", "setChannelSynchronousWakeup", Boolean),
            ("getComConfigurationGwTimeBase", "setComConfigurationGwTimeBase", TimeValue),
            ("getComConfigurationRxTimeBase", "setComConfigurationRxTimeBase", TimeValue),
            ("getComConfigurationTxTimeBase", "setComConfigurationTxTimeBase", TimeValue),
            ("getComEnableMDTForCyclicTransmission", "setComEnableMDTForCyclicTransmission", Boolean),
            ("getEthSwitchPortGroupDerivation", "setEthSwitchPortGroupDerivation", Boolean),
            ("getPncNmRequest", "setPncNmRequest", Boolean),
            ("getPncPrepareSleepTimer", "setPncPrepareSleepTimer", TimeValue),
            ("getPncSynchronousWakeup", "setPncSynchronousWakeup", Boolean),
            ("getPnResetTime", "setPnResetTime", TimeValue),
            ("getSleepModeSupported", "setSleepModeSupported", Boolean),
            ("getTcpIpIcmpPropsRef", "setTcpIpIcmpPropsRef", RefType),
            ("getTcpIpPropsRef", "setTcpIpPropsRef", RefType),
            ("getWakeUpOverBusSupported", "setWakeUpOverBusSupported", Boolean),
        ]:
            hints = typing.get_type_hints(getattr(EcuInstance, getter))
            assert hints["return"] == typing.Optional[value_type], getter
            hints = typing.get_type_hints(getattr(EcuInstance, setter))
            assert hints["value"] == typing.Optional[value_type], setter

        # placeholder-typed members: forward references to classes not yet implemented (Rule 0001.10);
        # the module uses `from __future__ import annotations`, so raw annotation strings are compared
        # (quote characters stripped - quote style differs across Python versions)
        def raw_annotation(func, key):
            return func.__annotations__[key].replace("'", "").replace('"', "")

        assert raw_annotation(EcuInstance.getClientIdRange, "return") == "Optional[ClientIdRange]"
        assert raw_annotation(EcuInstance.setClientIdRange, "value") == "Optional[ClientIdRange]"
        assert raw_annotation(EcuInstance.getDltConfig, "return") == "Optional[DltConfig]"
        assert raw_annotation(EcuInstance.setDltConfig, "value") == "Optional[DltConfig]"
        assert raw_annotation(EcuInstance.getDoIpConfig, "return") == "Optional[DoIpConfig]"
        assert raw_annotation(EcuInstance.setDoIpConfig, "value") == "Optional[DoIpConfig]"
        assert raw_annotation(EcuInstance.getPartitions, "return") == "List[EcuPartition]"
        assert raw_annotation(EcuInstance.addPartition, "value") == "Optional[EcuPartition]"
        assert raw_annotation(EcuInstance.getV2xSupported, "return") == "Optional[V2xSupportEnum]"
        assert raw_annotation(EcuInstance.setV2xSupported, "value") == "Optional[V2xSupportEnum]"

    def test_EcuInstance_none_noop_guards(self):
        """Test Table 3.1 scalar setters and list adders are no-ops on None (Rule 0004)."""
        parent = MockParent()
        ecu = EcuInstance(parent, "test_ecu_none_noop")

        boolean_value = Boolean()
        boolean_value.setValue(True)
        assert ecu == ecu.setChannelSynchronousWakeup(boolean_value)
        assert ecu == ecu.setChannelSynchronousWakeup(None)
        assert ecu.getChannelSynchronousWakeup() == boolean_value

        gw_time = TimeValue()
        gw_time.setValue("0.02")
        assert ecu == ecu.setComConfigurationGwTimeBase(gw_time)
        assert ecu == ecu.setComConfigurationGwTimeBase(None)
        assert ecu.getComConfigurationGwTimeBase() == gw_time

        icmp_ref = RefType()
        icmp_ref.setValue("/EthSystem/ECUS/Ecu1/TCP-IP-ICMP-PROPS")
        assert ecu == ecu.setTcpIpIcmpPropsRef(icmp_ref)
        assert ecu == ecu.setTcpIpIcmpPropsRef(None)
        assert ecu.getTcpIpIcmpPropsRef() == icmp_ref

        ref = RefType()
        ref.setValue("/Systems/S/ISIGNAL-I-PDU-GROUPS/G1")
        ecu.addAssociatedComIPduGroupRef(ref)
        assert ecu == ecu.addAssociatedComIPduGroupRef(None)
        assert ecu.getAssociatedComIPduGroupRefs() == [ref]

        ecu.addEcuTaskProxyRef(ref)
        assert ecu == ecu.addEcuTaskProxyRef(None)
        assert ecu.getEcuTaskProxyRefs() == [ref]

        ecu.addFirewallRuleRef(ref)
        assert ecu == ecu.addFirewallRuleRef(None)
        assert ecu.getFirewallRuleRefs() == [ref]

    def test_EcuInstance_dedicated_list_fields(self):
        """Test commController/connector getters read the dedicated typed list fields in insertion order (Rule 0004)."""
        parent = MockParent()
        ecu = EcuInstance(parent, "test_ecu_fields")

        second = ecu.createCanCommunicationController("b_controller")
        first = ecu.createEthernetCommunicationController("a_controller")
        assert ecu.getCommControllers() == [second, first]  # insertion order, not registry-sorted

        connector_second = ecu.createCanCommunicationConnector("b_connector")
        connector_first = ecu.createEthernetCommunicationConnector("a_connector")
        assert ecu.getConnectors() == [connector_second, connector_first]

        # The concrete classes are TYPE_CHECKING-only imports in CoreTopology - resolve via localns
        localns = {
            "CanCommunicationController": CanCommunicationController,
            "CanCommunicationConnector": CanCommunicationConnector,
        }
        hints = typing.get_type_hints(EcuInstance.createCanCommunicationController, localns=localns)
        assert hints["return"] is CanCommunicationController
        hints = typing.get_type_hints(EcuInstance.createCanCommunicationConnector, localns=localns)
        assert hints["return"] is CanCommunicationConnector

    def test_EcuInstance_create_ttcan_communication_controller(self):
        """Test createTtcanCommunicationController: create, dedup by short name, append to commControllers."""
        parent = MockParent()
        ecu = EcuInstance(parent, "test_ecu_ttcan")

        controller = ecu.createTtcanCommunicationController("ttcan_controller")
        assert isinstance(controller, TtcanCommunicationController)
        assert controller.getShortName() == "ttcan_controller"
        assert controller in ecu.getCommControllers()

        again = ecu.createTtcanCommunicationController("ttcan_controller")
        assert again is controller
        assert len(ecu.getCommControllers()) == 1

        # The concrete class is a TYPE_CHECKING-only import in CoreTopology - resolve via localns
        hints = typing.get_type_hints(EcuInstance.createTtcanCommunicationController, localns={"TtcanCommunicationController": TtcanCommunicationController})
        assert hints["return"] is TtcanCommunicationController

    def test_EcuInstance_create_ttcan_communication_connector(self):
        """Test createTtcanCommunicationConnector: create, dedup by short name, append to connectors (Table 3.27 consumer)."""
        parent = MockParent()
        ecu = EcuInstance(parent, "test_ecu_ttcan_conn")

        connector = ecu.createTtcanCommunicationConnector("ttcan_connector")
        assert isinstance(connector, TtcanCommunicationConnector)
        assert connector.getShortName() == "ttcan_connector"
        assert connector in ecu.getConnectors()

        again = ecu.createTtcanCommunicationConnector("ttcan_connector")
        assert again is connector
        assert len(ecu.getConnectors()) == 1

        # The concrete class is a TYPE_CHECKING-only import in CoreTopology - resolve via localns
        hints = typing.get_type_hints(EcuInstance.createTtcanCommunicationConnector, localns={"TtcanCommunicationConnector": TtcanCommunicationConnector})
        assert hints["return"] is TtcanCommunicationConnector


class Test_ClientIdRange:
    """Test cases for ClientIdRange (Table 3.2, p.52)."""

    MEMBERS = [
        "lowerLimit",
        "upperLimit",
    ]

    def test_inheritance(self):
        assert issubclass(ClientIdRange, ARObject)

    def test_class_docstring_note(self):
        expected = (
            "With this element it is possible to restrict the Client Identifier of the transaction handle that is generated by the client RTE for inter-Ecu Client/Server communication to an allowed range of numerical values.\n"
            "\n"
            "[constr_3116] Overlap of ClientIdRanges in the context of the enclosing System: The ClientIdRange defined for an EcuInstance shall not overlap with the ClientIdRange of any other EcuInstance in the context of the enclosing System.\n"
            "\n"
            "[constr_5396] Existence of ClientIdRange.lowerLimit: For each ClientIdRange, the attribute lowerLimit shall exist at the time when the System Description is complete.\n"
            "\n"
            "[constr_5397] Existence of ClientIdRange.upperLimit: For each ClientIdRange, the attribute upperLimit shall exist at the time when the System Description is complete."
        )
        assert inspect.cleandoc(ClientIdRange.__doc__) == expected

    def test_initialization_defaults(self):
        id_range = ClientIdRange()
        assert id_range.getLowerLimit() is None
        assert id_range.getUpperLimit() is None

    def test_member_order(self):
        id_range = ClientIdRange()
        members = [k for k in vars(id_range) if k in set(self.MEMBERS)]
        assert members == self.MEMBERS

    def test_get_set_lower_limit(self):
        id_range = ClientIdRange()
        limit = Limit()
        limit.setValue("4")
        assert id_range == id_range.setLowerLimit(limit)
        assert id_range.getLowerLimit() is limit
        assert id_range.setLowerLimit(None) is id_range
        assert id_range.getLowerLimit() is limit

    def test_get_set_upper_limit(self):
        id_range = ClientIdRange()
        limit = Limit()
        limit.setValue("8")
        assert id_range == id_range.setUpperLimit(limit)
        assert id_range.getUpperLimit() is limit
        assert id_range.setUpperLimit(None) is id_range
        assert id_range.getUpperLimit() is limit


class Test_CycleCounter:
    """Test cases for CycleCounter (Table 6.84, p.424)."""

    MEMBERS = [
        "CycleCounter",
    ]

    def test_inheritance(self):
        assert issubclass(CycleCounter, CommunicationCycle)
        assert issubclass(CycleCounter, ARObject)

    def test_class_docstring_note(self):
        expected = (
            'The communication cycle where the frame is send is described by the attribute "cycleCounter".\n'
            "\n"
            "[constr_9128] Existence of CycleCounter.CycleCounter: For each CycleCounter, the attribute CycleCounter shall exist at the time when the System Description is complete."
        )
        assert inspect.cleandoc(CycleCounter.__doc__) == expected

    def test_init_docless(self):
        assert CycleCounter.__init__.__doc__ is None

    def test_initialization_defaults(self):
        counter = CycleCounter()
        assert counter.getCycleCounter() is None

    def test_member_order(self):
        counter = CycleCounter()
        members = [k for k in vars(counter) if k in set(self.MEMBERS)]
        assert members == self.MEMBERS

    def test_get_set_cycle_counter(self):
        counter = CycleCounter()
        value = Integer()
        value.setValue("5")
        assert counter == counter.setCycleCounter(value)
        assert counter.getCycleCounter() is value
        assert counter.getCycleCounter().getValue() == 5
        assert counter == counter.setCycleCounter(None)
        assert counter.getCycleCounter() is value


CYCLE_REPETITION_TYPE_CLASS_NOTE = "The number of communication cycles (after the first cycle) whenever the frame is sent again. " "The FlexRay communication controller allows only determined values."


class Test_CycleRepetitionType:
    """Test cases for CycleRepetitionType (Table 6.86, pp.425-426, 12 literals)."""

    def test_class_docstring_note(self):
        assert inspect.cleandoc(CycleRepetitionType.__doc__) == CYCLE_REPETITION_TYPE_CLASS_NOTE

    def test_init_docless(self):
        assert CycleRepetitionType.__init__.__doc__ is None

    def test_initialization(self):
        enum = CycleRepetitionType()
        assert enum is not None
        enum.setValue(CycleRepetitionType.ENUM_CYCLE_REPETITION_1)
        assert enum.getValue() == CycleRepetitionType.ENUM_CYCLE_REPETITION_1

    def test_literals(self):
        assert CycleRepetitionType.ENUM_CYCLE_REPETITION_1 == "CYCLE-REPETITION-1"
        assert CycleRepetitionType.ENUM_CYCLE_REPETITION_10 == "CYCLE-REPETITION-10"
        assert CycleRepetitionType.ENUM_CYCLE_REPETITION_16 == "CYCLE-REPETITION-16"
        assert CycleRepetitionType.ENUM_CYCLE_REPETITION_2 == "CYCLE-REPETITION-2"
        assert CycleRepetitionType.ENUM_CYCLE_REPETITION_20 == "CYCLE-REPETITION-20"
        assert CycleRepetitionType.ENUM_CYCLE_REPETITION_32 == "CYCLE-REPETITION-32"
        assert CycleRepetitionType.ENUM_CYCLE_REPETITION_4 == "CYCLE-REPETITION-4"
        assert CycleRepetitionType.ENUM_CYCLE_REPETITION_40 == "CYCLE-REPETITION-40"
        assert CycleRepetitionType.ENUM_CYCLE_REPETITION_5 == "CYCLE-REPETITION-5"
        assert CycleRepetitionType.ENUM_CYCLE_REPETITION_50 == "CYCLE-REPETITION-50"
        assert CycleRepetitionType.ENUM_CYCLE_REPETITION_64 == "CYCLE-REPETITION-64"
        assert CycleRepetitionType.ENUM_CYCLE_REPETITION_8 == "CYCLE-REPETITION-8"

        enum = CycleRepetitionType()
        assert CycleRepetitionType.ENUM_CYCLE_REPETITION_1 in enum.getEnumValues()
        assert CycleRepetitionType.ENUM_CYCLE_REPETITION_40 in enum.getEnumValues()
        assert len(enum.getEnumValues()) == 12


class Test_CycleRepetition:
    """Test cases for CycleRepetition (Table 6.85, p.425)."""

    MEMBERS = [
        "BaseCycle",
        "CycleRepetition",
    ]

    def test_inheritance(self):
        assert issubclass(CycleRepetition, CommunicationCycle)
        assert issubclass(CycleRepetition, ARObject)

    def test_class_docstring_note(self):
        expected = "The communication cycle where the frame is send is described by the attributes baseCycle and cycle Repetition."
        assert inspect.cleandoc(CycleRepetition.__doc__) == expected

    def test_init_docless(self):
        assert CycleRepetition.__init__.__doc__ is None

    def test_initialization_defaults(self):
        repetition = CycleRepetition()
        assert repetition.getBaseCycle() is None
        assert repetition.getCycleRepetition() is None

    def test_member_order(self):
        repetition = CycleRepetition()
        members = [k for k in vars(repetition) if k in set(self.MEMBERS)]
        assert members == self.MEMBERS

    def test_get_set_base_cycle(self):
        repetition = CycleRepetition()
        value = Integer()
        value.setValue("3")
        assert repetition == repetition.setBaseCycle(value)
        assert repetition.getBaseCycle() is value
        assert repetition.getBaseCycle().getValue() == 3
        assert repetition == repetition.setBaseCycle(None)
        assert repetition.getBaseCycle() is value

    def test_get_set_cycle_repetition(self):
        repetition = CycleRepetition()
        value = CycleRepetitionType()
        value.setValue(CycleRepetitionType.ENUM_CYCLE_REPETITION_4)
        assert repetition == repetition.setCycleRepetition(value)
        assert repetition.getCycleRepetition() is value
        assert repetition.getCycleRepetition().getValue() == CycleRepetitionType.ENUM_CYCLE_REPETITION_4
        assert repetition == repetition.setCycleRepetition(None)
        assert repetition.getCycleRepetition() is value


class Test_CommunicationCycle:
    """Test cases for CommunicationCycle (Table 6.83, p.424)."""

    def test_inheritance(self):
        assert issubclass(CommunicationCycle, ARObject)

    def test_abstract_guard(self):
        with pytest.raises(TypeError, match="CommunicationCycle is an abstract class"):
            CommunicationCycle()

    def test_concrete_subclasses(self):
        assert issubclass(CycleCounter, CommunicationCycle)
        assert issubclass(CycleRepetition, CommunicationCycle)
        assert isinstance(CycleCounter(), CommunicationCycle)
        assert isinstance(CycleRepetition(), CommunicationCycle)

    def test_class_docstring_note(self):
        expected = "The communication cycle where the frame is sent."
        assert inspect.cleandoc(CommunicationCycle.__doc__) == expected

    def test_init_docless(self):
        assert CommunicationCycle.__init__.__doc__ is None


COMMUNICATION_CONTROLLER_CLASS_NOTE = "The communication controller is a dedicated hardware device by means of which hosts are sending frames to and receiving frames from the communication medium."

COMMUNICATION_CONTROLLER_WAKE_UP_NOTE = "Defines whether the ECU shall be woken up by this CommunicationController. TRUE: wake up is possible FALSE: wake up is not supported Note: If wakeUpByControllerSupported is set to TRUE the feature shall be supported by both hardware and basic software."


class ConcreteCommunicationController(CommunicationController):
    pass


class Test_CommunicationController:
    """Test cases for CommunicationController (SystemTemplate Table 3.3, p.53)."""

    MEMBERS = [
        "wakeUpByControllerSupported",
    ]

    def test_inheritance(self):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable

        assert issubclass(CommunicationController, Identifiable)
        assert issubclass(CommunicationController, VariationPointCapable)
        assert issubclass(CommunicationController, ARObject)

    def test_abstract_guard(self):
        with pytest.raises(TypeError, match="CommunicationController is an abstract class"):
            CommunicationController(MockParent(), "test_communication_controller")

    def test_class_docstring_note(self):
        assert inspect.cleandoc(CommunicationController.__doc__) == COMMUNICATION_CONTROLLER_CLASS_NOTE

    def test_init_docless(self):
        assert CommunicationController.__init__.__doc__ is None

    def test_initialization_defaults(self):
        controller = ConcreteCommunicationController(MockParent(), "ctrl")
        assert controller.getWakeUpByControllerSupported() is None

    def test_member_order(self):
        controller = ConcreteCommunicationController(MockParent(), "ctrl")
        members = [k for k in vars(controller) if k in set(self.MEMBERS)]
        assert members == self.MEMBERS

    def test_get_set_wake_up_by_controller_supported(self):
        controller = ConcreteCommunicationController(MockParent(), "ctrl")
        supported = Boolean()
        supported.setValue(True)
        assert controller == controller.setWakeUpByControllerSupported(supported)
        assert controller.getWakeUpByControllerSupported() is supported
        assert controller.getWakeUpByControllerSupported().getValue() is True
        assert controller == controller.setWakeUpByControllerSupported(None)
        assert controller.getWakeUpByControllerSupported() is supported

    def test_docstrings_verbatim(self):
        getter = CommunicationController.getWakeUpByControllerSupported.__doc__
        setter = CommunicationController.setWakeUpByControllerSupported.__doc__
        assert getter is not None
        assert getter.strip().split("\n")[0] == COMMUNICATION_CONTROLLER_WAKE_UP_NOTE
        assert COMMUNICATION_CONTROLLER_WAKE_UP_NOTE in setter
        assert "A None value is a no-op and does not overwrite an existing wakeUpByControllerSupported." in setter

    def test_type_hints(self):
        import typing

        hints = typing.get_type_hints(CommunicationController.getWakeUpByControllerSupported)
        assert hints["return"] == typing.Optional[Boolean]
        hints = typing.get_type_hints(CommunicationController.setWakeUpByControllerSupported)
        assert hints["value"] == typing.Optional[Boolean]
        _assert_return_is(hints, CommunicationController)


COMM_CONNECTOR_PORT_CLASS_NOTE = (
    "The Ecu communication relationship defines which signals, Pdus and frames are actually received and transmitted by this ECU. "
    "For each signal, Pdu or Frame that is transmitted or received and used by the Ecu an association between an ISignalPort, IPduPort or FramePort with the corresponding Triggering shall be created. "
    "An ISignalPort shall be created only if the corresponding signal is handled by COM (RTE or Signal Gateway). "
    "If a Pdu Gateway ECU only routes the Pdu without being interested in the content only a FramePort and an IPduPort needs to be created."
)

COMM_CONNECTOR_PORT_DIRECTION_NOTE = "Communication Direction of the Connector Port (input or output Port)."


class TestCommConnectorPort:
    """Test cases for CommConnectorPort (SystemTemplate Table 6.1, p.303)."""

    MEMBERS = [
        "communicationDirection",
    ]

    def test_inheritance(self):
        assert issubclass(CommConnectorPort, Identifiable)
        assert issubclass(CommConnectorPort, VariationPointCapable)
        assert issubclass(CommConnectorPort, ARObject)

    def test_abstract_guard(self):
        with pytest.raises(TypeError, match="CommConnectorPort is an abstract class"):
            CommConnectorPort(MockParent(), "test_comm_connector_port")

    def test_class_docstring_note(self):
        expected = (
            COMM_CONNECTOR_PORT_CLASS_NOTE
            + "\n\n[constr_9103] Existence of communicationDirection: For each CommConnectorPort, the attribute communicationDirection shall exist at the time when the System Description is complete."
        )
        assert inspect.cleandoc(CommConnectorPort.__doc__) == expected

    def test_init_docless(self):
        assert CommConnectorPort.__init__.__doc__ is None

    def test_initialization_defaults(self):
        # Abstract class — defaults + base accessors exercised through the concrete
        # FramePort subclass (Rule 0006); the same contract is inherited by
        # IPduPort and ISignalPort.
        port = FramePort(MockParent(), "fp")
        assert port.getCommunicationDirection() is None

    def test_member_order(self):
        port = FramePort(MockParent(), "fp")
        members = [k for k in vars(port) if k in set(self.MEMBERS)]
        assert members == self.MEMBERS

    def test_get_set_communication_direction(self):
        port = FramePort(MockParent(), "fp")
        direction = CommunicationDirectionType()
        direction.setValue(CommunicationDirectionType.IN)

        assert port == port.setCommunicationDirection(direction)
        assert port.getCommunicationDirection() is direction
        assert port.getCommunicationDirection().getValue() == "IN"

        assert port == port.setCommunicationDirection(None)  # None no-op
        assert port.getCommunicationDirection() is direction  # unchanged

    def test_docstrings_verbatim(self):
        getter = CommConnectorPort.getCommunicationDirection.__doc__
        setter = CommConnectorPort.setCommunicationDirection.__doc__
        assert getter is not None
        assert getter.strip() == COMM_CONNECTOR_PORT_DIRECTION_NOTE
        assert COMM_CONNECTOR_PORT_DIRECTION_NOTE in setter
        assert "A None value is a no-op and does not overwrite an existing communicationDirection." in setter

    def test_type_hints(self):
        # CommunicationDirectionType lives in CoreCommunication (spec package) while
        # CommConnectorPort lives in CoreTopology - a runtime import there would
        # create a circular import, so resolve via localns.
        localns = {"CommunicationDirectionType": CommunicationDirectionType}
        hints = typing.get_type_hints(CommConnectorPort.getCommunicationDirection, localns=localns)
        assert hints["return"] == typing.Optional[CommunicationDirectionType]
        hints = typing.get_type_hints(CommConnectorPort.setCommunicationDirection, localns=localns)
        assert hints["value"] == typing.Optional[CommunicationDirectionType]
        _assert_return_is(hints, CommConnectorPort)
