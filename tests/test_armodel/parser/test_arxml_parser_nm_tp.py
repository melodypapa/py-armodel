"""Tests for Network Management (NM) and Transport Protocol (TP) handler methods.

Covers:
- ``readUdpNmEcu`` (UdpNmEcu handler)
- ``readBusDependentNmEcus`` (bus-dependent NM ECU collection)
- ``readLinTpConfigTpConnections`` (LIN TP connections)
- ``readLinTpNode`` (LIN TP node properties)
- ``readLinTpConfigTpNodes`` (LIN TP node collection)

Shared fixtures (``parser``, ``warning_parser``, ``reset_autosar``) are provided
by ``conftest.py``; helper functions (``_snip``, ``_autosar_root``) live in
``_helpers.py``.
"""

import logging

import pytest

from tests.test_armodel.parser._helpers import _autosar_root, _snip


class TestUdpNmEcuHandler:
    def test_readUdpNmEcu_sets_nmSynchronizationPointEnabled(self, parser):
        from armodel.models import UdpNmEcu

        ecu = UdpNmEcu()
        element = _snip(
            "<NM-SYNCHRONIZATION-POINT-ENABLED>true</NM-SYNCHRONIZATION-POINT-ENABLED>",
            root_tag="UDP-NM-ECU",
        )
        parser.readUdpNmEcu(element, ecu)
        assert ecu.getNmSynchronizationPointEnabled() is not None
        assert ecu.getNmSynchronizationPointEnabled().getValue() is True

    def test_readUdpNmEcu_without_synchronizationPointEnabled(self, parser):
        from armodel.models import UdpNmEcu

        ecu = UdpNmEcu()
        element = _snip("", root_tag="UDP-NM-ECU")
        parser.readUdpNmEcu(element, ecu)
        assert ecu.getNmSynchronizationPointEnabled() is None


class TestBusDependentNmEcusHandler:
    def test_readBusDependentNmEcus_creates_udpNmEcu(self, parser):
        from armodel.models import NmConfig, NmEcu

        config = NmConfig(parent=_autosar_root(), short_name="nmConfig")
        nm_ecu = NmEcu(parent=config, short_name="ecu")
        element = _snip(
            "<BUS-DEPENDENT-NM-ECUS>" "<UDP-NM-ECU>" "<NM-SYNCHRONIZATION-POINT-ENABLED>true</NM-SYNCHRONIZATION-POINT-ENABLED>" "</UDP-NM-ECU>" "</BUS-DEPENDENT-NM-ECUS>",
            root_tag="NM-ECU",
        )
        parser.readBusDependentNmEcus(element, nm_ecu)
        dependents = nm_ecu.getBusDependentNmEcus()
        assert len(dependents) == 1
        assert dependents[0].getNmSynchronizationPointEnabled() is not None
        assert dependents[0].getNmSynchronizationPointEnabled().getValue() is True

    def test_readBusDependentNmEcus_creates_canNmEcu(self, parser):
        from armodel.models import CanNmEcu, NmConfig, NmEcu

        config = NmConfig(parent=_autosar_root(), short_name="nmConfig")
        nm_ecu = NmEcu(parent=config, short_name="ecu")
        element = _snip(
            "<BUS-DEPENDENT-NM-ECUS><CAN-NM-ECU/></BUS-DEPENDENT-NM-ECUS>",
            root_tag="NM-ECU",
        )
        parser.readBusDependentNmEcus(element, nm_ecu)
        dependents = nm_ecu.getBusDependentNmEcus()
        assert len(dependents) == 1
        assert isinstance(dependents[0], CanNmEcu)

    def test_readBusDependentNmEcus_udp_ecu_is_busspecific_nm_ecu(self, parser):
        from armodel.models import BusspecificNmEcu, NmConfig, NmEcu, UdpNmEcu

        config = NmConfig(parent=_autosar_root(), short_name="nmConfig")
        nm_ecu = NmEcu(parent=config, short_name="ecu")
        element = _snip(
            "<BUS-DEPENDENT-NM-ECUS>" "<UDP-NM-ECU>" "<NM-SYNCHRONIZATION-POINT-ENABLED>true</NM-SYNCHRONIZATION-POINT-ENABLED>" "</UDP-NM-ECU>" "</BUS-DEPENDENT-NM-ECUS>",
            root_tag="NM-ECU",
        )
        parser.readBusDependentNmEcus(element, nm_ecu)
        dependents = nm_ecu.getBusDependentNmEcus()
        assert len(dependents) == 1
        assert isinstance(dependents[0], UdpNmEcu)
        assert isinstance(dependents[0], BusspecificNmEcu)

    def test_readBusDependentNmEcus_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import NmConfig, NmEcu

        config = NmConfig(parent=_autosar_root(), short_name="nmConfig")
        nm_ecu = NmEcu(parent=config, short_name="ecu")
        element = _snip(
            "<BUS-DEPENDENT-NM-ECUS><BAD/></BUS-DEPENDENT-NM-ECUS>",
            root_tag="NM-ECU",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readBusDependentNmEcus(element, nm_ecu)
        assert any("Unsupported BusDependentNmEcu" in r.getMessage() for r in caplog.records)
        assert len(nm_ecu.getBusDependentNmEcus()) == 0

    def test_readBusDependentNmEcus_unsupported_raises(self, parser):
        from armodel.models import NmConfig, NmEcu

        config = NmConfig(parent=_autosar_root(), short_name="nmConfig")
        nm_ecu = NmEcu(parent=config, short_name="ecu")
        element = _snip(
            "<BUS-DEPENDENT-NM-ECUS><BAD/></BUS-DEPENDENT-NM-ECUS>",
            root_tag="NM-ECU",
        )
        with pytest.raises(NotImplementedError):
            parser.readBusDependentNmEcus(element, nm_ecu)


class TestLinTpConfigTpConnectionsHandler:
    def test_readLinTpConfigTpConnections_creates_connection(self, parser):
        from armodel.models import LinTpConfig

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        element = _snip(
            "<TP-CONNECTIONS>" "<LIN-TP-CONNECTION>" "<IDENT><SHORT-NAME>conn</SHORT-NAME></IDENT>" "<TIMEOUT-AS>0.1</TIMEOUT-AS>" "</LIN-TP-CONNECTION>" "</TP-CONNECTIONS>",
            root_tag="LIN-TP-CONFIG",
        )
        parser.readLinTpConfigTpConnections(element, config)
        connections = config.getTpConnections()
        assert len(connections) == 1
        assert connections[0].getTimeoutAs() is not None
        assert connections[0].getTimeoutAs().getValue() == 0.1

    def test_readLinTpConfigTpConnections_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import LinTpConfig

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        element = _snip(
            "<TP-CONNECTIONS><BAD/></TP-CONNECTIONS>",
            root_tag="LIN-TP-CONFIG",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readLinTpConfigTpConnections(element, config)
        assert any("Unsupported TpConnection" in r.getMessage() for r in caplog.records)
        assert len(config.getTpConnections()) == 0

    def test_readLinTpConfigTpConnections_unsupported_raises(self, parser):
        from armodel.models import LinTpConfig

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        element = _snip(
            "<TP-CONNECTIONS><BAD/></TP-CONNECTIONS>",
            root_tag="LIN-TP-CONFIG",
        )
        with pytest.raises(NotImplementedError):
            parser.readLinTpConfigTpConnections(element, config)

    def test_readLinTpConfigTpConnections_empty(self, parser):
        from armodel.models import LinTpConfig

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        element = _snip(
            "<TP-CONNECTIONS></TP-CONNECTIONS>",
            root_tag="LIN-TP-CONFIG",
        )
        parser.readLinTpConfigTpConnections(element, config)
        assert len(config.getTpConnections()) == 0


class TestLinTpNodeHandler:
    def test_readLinTpNode_sets_connectorRef(self, parser):
        from armodel.models import LinTpConfig, LinTpNode

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        node = LinTpNode(parent=config, short_name="node")
        element = _snip(
            "<SHORT-NAME>node</SHORT-NAME>" "<CONNECTOR-REF DEST='COMMUNICATION-CONNECTOR'>/conn</CONNECTOR-REF>",
            root_tag="LIN-TP-NODE",
        )
        parser.readLinTpNode(element, node)
        assert node.getConnectorRef() is not None
        assert node.getConnectorRef().getValue() == "/conn"

    def test_readLinTpNode_sets_dropNotRequestedNad(self, parser):
        from armodel.models import LinTpConfig, LinTpNode

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        node = LinTpNode(parent=config, short_name="node")
        element = _snip(
            "<SHORT-NAME>node</SHORT-NAME>" "<DROP-NOT-REQUESTED-NAD>true</DROP-NOT-REQUESTED-NAD>",
            root_tag="LIN-TP-NODE",
        )
        parser.readLinTpNode(element, node)
        assert node.getDropNotRequestedNad() is not None
        assert node.getDropNotRequestedNad().getValue() is True

    def test_readLinTpNode_sets_p2Max(self, parser):
        from armodel.models import LinTpConfig, LinTpNode

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        node = LinTpNode(parent=config, short_name="node")
        element = _snip(
            "<SHORT-NAME>node</SHORT-NAME>" "<P-2-MAX>0.05</P-2-MAX>",
            root_tag="LIN-TP-NODE",
        )
        parser.readLinTpNode(element, node)
        assert node.getP2Max() is not None
        assert node.getP2Max().getValue() == 0.05

    def test_readLinTpNode_sets_p2Timing(self, parser):
        from armodel.models import LinTpConfig, LinTpNode

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        node = LinTpNode(parent=config, short_name="node")
        element = _snip(
            "<SHORT-NAME>node</SHORT-NAME>" "<P-2-TIMING>0.01</P-2-TIMING>",
            root_tag="LIN-TP-NODE",
        )
        parser.readLinTpNode(element, node)
        assert node.getP2Timing() is not None
        assert node.getP2Timing().getValue() == 0.01

    def test_readLinTpNode_sets_tpAddressRef(self, parser):
        from armodel.models import LinTpConfig, LinTpNode

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        node = LinTpNode(parent=config, short_name="node")
        element = _snip(
            "<SHORT-NAME>node</SHORT-NAME>" "<TP-ADDRESS-REF DEST='TP-ADDRESS'>/addr</TP-ADDRESS-REF>",
            root_tag="LIN-TP-NODE",
        )
        parser.readLinTpNode(element, node)
        assert node.getTpAddressRef() is not None
        assert node.getTpAddressRef().getValue() == "/addr"

    def test_readLinTpNode_sets_all_properties(self, parser):
        from armodel.models import LinTpConfig, LinTpNode

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        node = LinTpNode(parent=config, short_name="node")
        element = _snip(
            "<SHORT-NAME>node</SHORT-NAME>"
            "<CONNECTOR-REF DEST='COMMUNICATION-CONNECTOR'>/conn</CONNECTOR-REF>"
            "<DROP-NOT-REQUESTED-NAD>false</DROP-NOT-REQUESTED-NAD>"
            "<P-2-MAX>0.05</P-2-MAX>"
            "<P-2-TIMING>0.01</P-2-TIMING>"
            "<TP-ADDRESS-REF DEST='TP-ADDRESS'>/addr</TP-ADDRESS-REF>",
            root_tag="LIN-TP-NODE",
        )
        parser.readLinTpNode(element, node)
        assert node.getShortName() == "node"
        assert node.getConnectorRef().getValue() == "/conn"
        assert node.getDropNotRequestedNad().getValue() is False
        assert node.getP2Max().getValue() == 0.05
        assert node.getP2Timing().getValue() == 0.01
        assert node.getTpAddressRef().getValue() == "/addr"

    def test_readLinTpNode_without_optional_fields(self, parser):
        from armodel.models import LinTpConfig, LinTpNode

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        node = LinTpNode(parent=config, short_name="node")
        element = _snip(
            "<SHORT-NAME>node</SHORT-NAME>",
            root_tag="LIN-TP-NODE",
        )
        parser.readLinTpNode(element, node)
        assert node.getShortName() == "node"
        assert node.getConnectorRef() is None
        assert node.getDropNotRequestedNad() is None
        assert node.getP2Max() is None
        assert node.getP2Timing() is None
        assert node.getTpAddressRef() is None


class TestLinTpConfigTpNodesHandler:
    def test_readLinTpConfigTpNodes_creates_node(self, parser):
        from armodel.models import LinTpConfig

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        element = _snip(
            "<TP-NODES>" "<LIN-TP-NODE>" "<SHORT-NAME>node</SHORT-NAME>" "<P-2-MAX>0.05</P-2-MAX>" "</LIN-TP-NODE>" "</TP-NODES>",
            root_tag="LIN-TP-CONFIG",
        )
        parser.readLinTpConfigTpNodes(element, config)
        nodes = config.getTpNodes()
        assert len(nodes) == 1
        assert nodes[0].getShortName() == "node"
        assert nodes[0].getP2Max() is not None
        assert nodes[0].getP2Max().getValue() == 0.05

    def test_readLinTpConfigTpNodes_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import LinTpConfig

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        element = _snip(
            "<TP-NODES><BAD/></TP-NODES>",
            root_tag="LIN-TP-CONFIG",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readLinTpConfigTpNodes(element, config)
        assert any("Unsupported TpNode" in r.getMessage() for r in caplog.records)
        assert len(config.getTpNodes()) == 0

    def test_readLinTpConfigTpNodes_unsupported_raises(self, parser):
        from armodel.models import LinTpConfig

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        element = _snip(
            "<TP-NODES><BAD/></TP-NODES>",
            root_tag="LIN-TP-CONFIG",
        )
        with pytest.raises(NotImplementedError):
            parser.readLinTpConfigTpNodes(element, config)

    def test_readLinTpConfigTpNodes_empty(self, parser):
        from armodel.models import LinTpConfig

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        element = _snip(
            "<TP-NODES></TP-NODES>",
            root_tag="LIN-TP-CONFIG",
        )
        parser.readLinTpConfigTpNodes(element, config)
        assert len(config.getTpNodes()) == 0

    def test_readLinTpConfigTpNodes_multiple_nodes(self, parser):
        from armodel.models import LinTpConfig

        config = LinTpConfig(parent=_autosar_root(), short_name="linTp")
        element = _snip(
            "<TP-NODES>"
            "<LIN-TP-NODE>"
            "<SHORT-NAME>node1</SHORT-NAME>"
            "<P-2-MAX>0.05</P-2-MAX>"
            "</LIN-TP-NODE>"
            "<LIN-TP-NODE>"
            "<SHORT-NAME>node2</SHORT-NAME>"
            "<P-2-TIMING>0.02</P-2-TIMING>"
            "</LIN-TP-NODE>"
            "</TP-NODES>",
            root_tag="LIN-TP-CONFIG",
        )
        parser.readLinTpConfigTpNodes(element, config)
        nodes = config.getTpNodes()
        assert len(nodes) == 2
        assert nodes[0].getShortName() == "node1"
        assert nodes[1].getShortName() == "node2"


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestNmConfigGaps:
    def test_readNmConfigNmClusterCouplings_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import NmConfig

        config = NmConfig(parent=_autosar_root(), short_name="Nmc")
        element = _snip("<NM-CLUSTER-COUPLINGS><BAD/></NM-CLUSTER-COUPLINGS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readNmConfigNmClusterCouplings(element, config)
        assert any("Unsupported Nm Node" in r.getMessage() for r in caplog.records)

    def test_readNmConfigNmIfEcus_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import NmConfig

        config = NmConfig(parent=_autosar_root(), short_name="Nmc")
        element = _snip("<NM-IF-ECUS><BAD/></NM-IF-ECUS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readNmConfigNmIfEcus(element, config)
        assert any("Unsupported NmIfEcus" in r.getMessage() for r in caplog.records)


# ==================== TpConfig (L4097, L4111, L4122, L4165, L4183, L4205) ====================


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestTpConfigGaps:
    def test_readCanTpConfigTpAddresses_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import CanTpConfig

        config = CanTpConfig(parent=_autosar_root(), short_name="Ctp")
        element = _snip("<TP-ADDRESSS><BAD/></TP-ADDRESSS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readCanTpConfigTpAddresses(element, config)
        assert any("Unsupported TpAddress" in r.getMessage() for r in caplog.records)

    def test_readCanTpConfigTpChannels_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import CanTpConfig

        config = CanTpConfig(parent=_autosar_root(), short_name="Ctp")
        element = _snip("<TP-CHANNELS><BAD/></TP-CHANNELS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readCanTpConfigTpChannels(element, config)
        assert any("Unsupported TpChannel" in r.getMessage() for r in caplog.records)

    def test_readTpConnectionReceiverRefs_adds_ref(self, parser):
        from armodel.models import CanTpConnection

        conn = CanTpConnection()
        element = _snip("<RECEIVER-REFS>" '<RECEIVER-REF DEST="ECU-INSTANCE">/r</RECEIVER-REF>' "</RECEIVER-REFS>")
        parser.readTpConnectionReceiverRefs(element, conn)
        assert len(conn.getReceiverRefs()) == 1

    def test_readCanTpConfigTpEcus_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import CanTpConfig

        config = CanTpConfig(parent=_autosar_root(), short_name="Ctp")
        element = _snip("<TP-ECUS><BAD/></TP-ECUS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readCanTpConfigTpEcus(element, config)
        assert any("Unsupported TpEcu" in r.getMessage() for r in caplog.records)

    def test_readCanTpConfigTpNodes_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import CanTpConfig

        config = CanTpConfig(parent=_autosar_root(), short_name="Ctp")
        element = _snip("<TP-NODES><BAD/></TP-NODES>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readCanTpConfigTpNodes(element, config)
        assert any("Unsupported TpNode" in r.getMessage() for r in caplog.records)

    def test_readLinTpConfigTpAddresses_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import LinTpConfig

        config = LinTpConfig(parent=_autosar_root(), short_name="Ltp")
        element = _snip("<TP-ADDRESSS><BAD/></TP-ADDRESSS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readLinTpConfigTpAddresses(element, config)
        assert any("Unsupported TpAddress" in r.getMessage() for r in caplog.records)


# ==================== CanTpAddress (Table 6.255) ====================


class TestCanTpAddressHandler:
    def test_readCanTpConfigTpAddresses_creates_address(self, parser):
        from armodel.models import CanTpConfig

        config = CanTpConfig(parent=_autosar_root(), short_name="Ctp")
        element = _snip(
            "<TP-ADDRESSS>"
            "<CAN-TP-ADDRESS>"
            "<SHORT-NAME>addr</SHORT-NAME>"
            "<TP-ADDRESS>2047</TP-ADDRESS>"
            "<TP-ADDRESS-EXTENSION-VALUE>5</TP-ADDRESS-EXTENSION-VALUE>"
            "</CAN-TP-ADDRESS>"
            "</TP-ADDRESSS>",
        )
        parser.readCanTpConfigTpAddresses(element, config)
        addresses = config.getTpAddresses()
        assert len(addresses) == 1
        assert addresses[0].getShortName() == "addr"
        assert addresses[0].getTpAddress().getValue() == 2047
        assert addresses[0].getTpAddressExtensionValue().getValue() == 5

    def test_readCanTpAddress_without_optional_fields(self, parser):
        from armodel.models import CanTpAddress, CanTpConfig

        config = CanTpConfig(parent=_autosar_root(), short_name="Ctp")
        address = CanTpAddress(parent=config, short_name="addr")
        element = _snip("<SHORT-NAME>addr</SHORT-NAME>", root_tag="CAN-TP-ADDRESS")
        parser.readCanTpAddress(element, address)
        assert address.getShortName() == "addr"
        assert address.getTpAddress() is None
        assert address.getTpAddressExtensionValue() is None

    def test_readCanTpConfigTpAddresses_empty(self, parser):
        from armodel.models import CanTpConfig

        config = CanTpConfig(parent=_autosar_root(), short_name="Ctp")
        element = _snip("<TP-ADDRESSS></TP-ADDRESSS>")
        parser.readCanTpConfigTpAddresses(element, config)
        assert len(config.getTpAddresses()) == 0


# ==================== CanTpChannel (Table 6.252) ====================


class TestCanTpChannelHandler:
    def test_readCanTpConfigTpChannels_creates_channel(self, parser):
        from armodel.models import CanTpConfig

        config = CanTpConfig(parent=_autosar_root(), short_name="Ctp")
        element = _snip(
            "<TP-CHANNELS>" "<CAN-TP-CHANNEL>" "<SHORT-NAME>channel</SHORT-NAME>" "<CHANNEL-ID>1</CHANNEL-ID>" "</CAN-TP-CHANNEL>" "</TP-CHANNELS>",
        )
        parser.readCanTpConfigTpChannels(element, config)
        channels = config.getTpChannels()
        assert len(channels) == 1
        assert channels[0].getShortName() == "channel"
        assert channels[0].getChannelId().getValue() == 1

    def test_readCanTpChannel_without_optional_fields(self, parser):
        from armodel.models import CanTpChannel, CanTpConfig

        config = CanTpConfig(parent=_autosar_root(), short_name="Ctp")
        channel = CanTpChannel(parent=config, short_name="channel")
        element = _snip("<SHORT-NAME>channel</SHORT-NAME>", root_tag="CAN-TP-CHANNEL")
        parser.readCanTpChannel(element, channel)
        assert channel.getShortName() == "channel"
        assert channel.getChannelId() is None
        assert channel.getChannelMode() is None

    def test_readCanTpChannel_channel_mode(self, parser):
        from armodel.models import CanTpChannel, CanTpChannelModeType, CanTpConfig

        config = CanTpConfig(parent=_autosar_root(), short_name="Ctp")
        channel = CanTpChannel(parent=config, short_name="channel")
        element = _snip(
            "<SHORT-NAME>channel</SHORT-NAME><CHANNEL-MODE>HALF-DUPLEX-MODE</CHANNEL-MODE>",
            root_tag="CAN-TP-CHANNEL",
        )
        parser.readCanTpChannel(element, channel)
        mode = channel.getChannelMode()
        assert mode is not None
        assert mode.getValue() == CanTpChannelModeType.ENUM_HALF_DUPLEX_MODE

    def test_readCanTpConfigTpChannels_empty(self, parser):
        from armodel.models import CanTpConfig

        config = CanTpConfig(parent=_autosar_root(), short_name="Ctp")
        element = _snip("<TP-CHANNELS></TP-CHANNELS>")
        parser.readCanTpConfigTpChannels(element, config)
        assert len(config.getTpChannels()) == 0


# ==================== TpConnection (Table 6.272) / TpConnectionIdent (Table 6.273) ====================


class TestTpConnectionHandler:
    def test_readTpConnection_creates_ident(self, parser):
        from armodel.models import CanTpConnection

        connection = CanTpConnection()
        element = _snip("<IDENT><SHORT-NAME>connIdent</SHORT-NAME></IDENT>", root_tag="CAN-TP-CONNECTION")
        parser.readTpConnection(element, connection)
        ident = connection.getIdent()
        assert ident is not None
        assert ident.getShortName() == "connIdent"

    def test_readTpConnection_without_ident(self, parser):
        from armodel.models import CanTpConnection

        connection = CanTpConnection()
        element = _snip("", root_tag="CAN-TP-CONNECTION")
        parser.readTpConnection(element, connection)
        assert connection.getIdent() is None


# ==================== BufferProperties (L4311-4313) ====================
