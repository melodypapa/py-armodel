"""Tests for CAN FD, CouplingPort, and Ethernet priority handler methods.

Covers:
- ``getCanControllerFdConfiguration`` (L4743-4749)
- ``getCanControllerFdConfigurationRequirements`` (L4751-4765)
- ``readAbstractCanCommunicationControllerCanControllerAttributes`` (L4780-4788)
- ``readCouplingPortDetailsCouplingPortStructuralElements`` (L4811-4821)
- ``readCouplingPortDetailsEthernetPriorityRegenerations`` (L4827-4834)
- ``getCouplingPortDetails`` (L4836-4844)
- ``readVlanMembership`` (L4846-4848)
- ``readCouplingPortVlanMemberships`` (L4850-4857)

Shared fixtures (``parser``, ``warning_parser``, ``reset_autosar``) are provided
by ``conftest.py``; helper functions (``_snip``, ``_autosar_root``) live in
``_helpers.py``.
"""

import logging
from unittest.mock import MagicMock

import pytest

from armodel.models import CanControllerFdConfigurationRequirements, CouplingPortDetails
from tests.test_armodel.parser._helpers import _autosar_root, _snip

# ==================== CanControllerFdConfiguration ====================


class TestCanControllerFdConfiguration:
    """getCanControllerFdConfiguration (L4743-4749) - has TODO/incomplete impl."""

    def test_returns_none_when_child_absent(self, parser):

        element = _snip("<OTHER/>")
        result = parser.getCanControllerFdConfiguration(element, "CAN-CONTROLLER-FD-CONFIGURATION")
        assert result is None

    def test_returns_config_when_child_present(self, parser):
        from armodel.models import CanControllerFdConfiguration

        element = _snip("<CAN-CONTROLLER-FD-CONFIGURATION>" "<PADDING-VALUE>10</PADDING-VALUE>" "</CAN-CONTROLLER-FD-CONFIGURATION>")
        result = parser.getCanControllerFdConfiguration(element, "CAN-CONTROLLER-FD-CONFIGURATION")
        assert isinstance(result, CanControllerFdConfiguration)

    def test_sets_all_fields(self, parser):
        element = _snip(
            "<CAN-CONTROLLER-FD-CONFIGURATION>"
            "<PADDING-VALUE>10</PADDING-VALUE>"
            "<PROP-SEG>4</PROP-SEG>"
            "<SSP-OFFSET>5</SSP-OFFSET>"
            "<SYNC-JUMP-WIDTH>1</SYNC-JUMP-WIDTH>"
            "<TIME-SEG-1>13</TIME-SEG-1>"
            "<TIME-SEG-2>2</TIME-SEG-2>"
            "<TX-BIT-RATE-SWITCH>true</TX-BIT-RATE-SWITCH>"
            "</CAN-CONTROLLER-FD-CONFIGURATION>"
        )
        result = parser.getCanControllerFdConfiguration(element, "CAN-CONTROLLER-FD-CONFIGURATION")
        assert result is not None
        assert result.getPaddingValue().getValue() == 10
        assert result.getPropSeg().getValue() == 4
        assert result.getSspOffset().getValue() == 5
        assert result.getSyncJumpWidth().getValue() == 1
        assert result.getTimeSeg1().getValue() == 13
        assert result.getTimeSeg2().getValue() == 2
        assert result.getTxBitRateSwitch().getValue() is True


# ==================== CanControllerFdConfigurationRequirements ====================


class TestCanControllerFdConfigurationRequirements:
    """getCanControllerFdConfigurationRequirements (L4751-4765)."""

    def test_returns_none_when_child_absent(self, parser):
        element = _snip("<OTHER/>")
        result = parser.readCanControllerFdConfigurationRequirements(element, CanControllerFdConfigurationRequirements())
        assert result is None

    def test_sets_all_fields(self, parser):
        element = _snip(
            "<CAN-CONTROLLER-FD-REQUIREMENTS>"
            "<MAX-NUMBER-OF-TIME-QUANTA-PER-BIT>32</MAX-NUMBER-OF-TIME-QUANTA-PER-BIT>"
            "<MAX-SAMPLE-POINT>0.8</MAX-SAMPLE-POINT>"
            "<MAX-SYNC-JUMP-WIDTH>0.2</MAX-SYNC-JUMP-WIDTH>"
            "<MAX-TRCV-DELAY-COMPENSATION-OFFSET>0.0001</MAX-TRCV-DELAY-COMPENSATION-OFFSET>"
            "<MIN-NUMBER-OF-TIME-QUANTA-PER-BIT>16</MIN-NUMBER-OF-TIME-QUANTA-PER-BIT>"
            "<MIN-SAMPLE-POINT>0.7</MIN-SAMPLE-POINT>"
            "<MIN-SYNC-JUMP-WIDTH>0.1</MIN-SYNC-JUMP-WIDTH>"
            "<MIN-TRCV-DELAY-COMPENSATION-OFFSET>0.00005</MIN-TRCV-DELAY-COMPENSATION-OFFSET>"
            "<TX-BIT-RATE-SWITCH>true</TX-BIT-RATE-SWITCH>"
            "</CAN-CONTROLLER-FD-REQUIREMENTS>"
        )
        result = parser.readCanControllerFdConfigurationRequirements(element, CanControllerFdConfigurationRequirements())
        assert result is not None
        assert result.getMaxNumberOfTimeQuantaPerBit().getValue() == 32
        assert result.getMaxSamplePoint().getValue() == 0.8
        assert result.getMaxSyncJumpWidth().getValue() == 0.2
        assert result.getMaxTrcvDelayCompensationOffset().getValue() == 0.0001
        assert result.getMinNumberOfTimeQuantaPerBit().getValue() == 16
        assert result.getMinSamplePoint().getValue() == 0.7
        assert result.getMinSyncJumpWidth().getValue() == 0.1
        assert result.getMinTrcvDelayCompensationOffset().getValue() == 0.00005
        assert result.getTxBitRateSwitch().getValue() is True


# ==================== CanControllerXlConfiguration ====================


class TestCanControllerXlConfiguration:
    """getCanControllerXlConfiguration (Table 3.18, R23-11)."""

    def test_returns_none_when_child_absent(self, parser):
        element = _snip("<OTHER/>")
        result = parser.getCanControllerXlConfiguration(element, "CAN-CONTROLLER-XL-CONFIGURATION")
        assert result is None

    def test_sets_all_fields(self, parser):
        from armodel.models import CanControllerXlConfiguration

        element = _snip(
            "<CAN-CONTROLLER-XL-CONFIGURATION>"
            "<ERROR-SIGNALING-ENABLED>true</ERROR-SIGNALING-ENABLED>"
            "<PROP-SEG>4</PROP-SEG>"
            "<PWM-L>5</PWM-L>"
            "<PWM-O>6</PWM-O>"
            "<PWM-S>7</PWM-S>"
            "<SSP-OFFSET>8</SSP-OFFSET>"
            "<SYNC-JUMP-WIDTH>1</SYNC-JUMP-WIDTH>"
            "<TIME-SEG-1>13</TIME-SEG-1>"
            "<TIME-SEG-2>2</TIME-SEG-2>"
            "<TRCV-PWM-MODE-ENABLED>true</TRCV-PWM-MODE-ENABLED>"
            "</CAN-CONTROLLER-XL-CONFIGURATION>"
        )
        result = parser.getCanControllerXlConfiguration(element, "CAN-CONTROLLER-XL-CONFIGURATION")
        assert isinstance(result, CanControllerXlConfiguration)
        assert result.getErrorSignalingEnabled().getValue() is True
        assert result.getPropSeg().getValue() == 4
        assert result.getPwmL().getValue() == 5
        assert result.getPwmO().getValue() == 6
        assert result.getPwmS().getValue() == 7
        assert result.getSspOffset().getValue() == 8
        assert result.getSyncJumpWidth().getValue() == 1
        assert result.getTimeSeg1().getValue() == 13
        assert result.getTimeSeg2().getValue() == 2
        assert result.getTrcvPwmModeEnabled().getValue() is True


# ==================== CanControllerXlConfigurationRequirements ====================


class TestCanControllerXlConfigurationRequirements:
    """getCanControllerXlConfigurationRequirements (Table 3.19, R23-11)."""

    def test_returns_none_when_child_absent(self, parser):
        element = _snip("<OTHER/>")
        result = parser.getCanControllerXlConfigurationRequirements(element, "CAN-CONTROLLER-XL-CONFIGURATION-REQUIREMENTS")
        assert result is None

    def test_sets_all_fields(self, parser):
        from armodel.models import CanControllerXlConfigurationRequirements

        element = _snip(
            "<CAN-CONTROLLER-XL-CONFIGURATION-REQUIREMENTS>"
            "<ERROR-SIGNALING-ENABLED>true</ERROR-SIGNALING-ENABLED>"
            "<MAX-NUMBER-OF-TIME-QUANTA-PER-BIT>32</MAX-NUMBER-OF-TIME-QUANTA-PER-BIT>"
            "<MAX-PWM-L>5</MAX-PWM-L>"
            "<MAX-PWM-O>6</MAX-PWM-O>"
            "<MAX-PWM-S>7</MAX-PWM-S>"
            "<MAX-SAMPLE-POINT>0.8</MAX-SAMPLE-POINT>"
            "<MAX-SYNC-JUMP-WIDTH>0.2</MAX-SYNC-JUMP-WIDTH>"
            "<MAX-TRCV-DELAY-COMPENSATION-OFFSET>0.001</MAX-TRCV-DELAY-COMPENSATION-OFFSET>"
            "<MIN-NUMBER-OF-TIME-QUANTA-PER-BIT>16</MIN-NUMBER-OF-TIME-QUANTA-PER-BIT>"
            "<MIN-PWM-L>3</MIN-PWM-L>"
            "<MIN-PWM-O>4</MIN-PWM-O>"
            "<MIN-PWM-S>5</MIN-PWM-S>"
            "<MIN-SAMPLE-POINT>0.7</MIN-SAMPLE-POINT>"
            "<MIN-SYNC-JUMP-WIDTH>0.1</MIN-SYNC-JUMP-WIDTH>"
            "<MIN-TRCV-DELAY-COMPENSATION-OFFSET>0.0005</MIN-TRCV-DELAY-COMPENSATION-OFFSET>"
            "<TRCV-PWM-MODE-ENABLED>true</TRCV-PWM-MODE-ENABLED>"
            "</CAN-CONTROLLER-XL-CONFIGURATION-REQUIREMENTS>"
        )
        result = parser.getCanControllerXlConfigurationRequirements(element, "CAN-CONTROLLER-XL-CONFIGURATION-REQUIREMENTS")
        assert isinstance(result, CanControllerXlConfigurationRequirements)
        assert result.getErrorSignalingEnabled().getValue() is True
        assert result.getMaxNumberOfTimeQuantaPerBit().getValue() == 32
        assert result.getMaxPwmL().getValue() == 5
        assert result.getMaxPwmO().getValue() == 6
        assert result.getMaxPwmS().getValue() == 7
        assert result.getMaxSamplePoint().getValue() == 0.8
        assert result.getMaxSyncJumpWidth().getValue() == 0.2
        assert result.getMaxTrcvDelayCompensationOffset().getValue() == 0.001
        assert result.getMinNumberOfTimeQuantaPerBit().getValue() == 16
        assert result.getMinPwmL().getValue() == 3
        assert result.getMinPwmO().getValue() == 4
        assert result.getMinPwmS().getValue() == 5
        assert result.getMinSamplePoint().getValue() == 0.7
        assert result.getMinSyncJumpWidth().getValue() == 0.1
        assert result.getMinTrcvDelayCompensationOffset().getValue() == 0.0005
        assert result.getTrcvPwmModeEnabled().getValue() is True


# ==================== AbstractCanCommunicationControllerCanControllerAttributes ====================


class TestAbstractCanCommunicationControllerCanControllerAttributes:
    """readAbstractCanCommunicationControllerCanControllerAttributes (L4780-4788)."""

    def test_sets_requirements_branch(self, parser):
        from armodel.models import CanCommunicationController

        controller = CanCommunicationController(parent=_autosar_root(), short_name="ctrl")
        element = _snip(
            "<CAN-CONTROLLER-ATTRIBUTES>"
            "<CAN-CONTROLLER-CONFIGURATION-REQUIREMENTS>"
            "<MAX-NUMBER-OF-TIME-QUANTA-PER-BIT>32</MAX-NUMBER-OF-TIME-QUANTA-PER-BIT>"
            "</CAN-CONTROLLER-CONFIGURATION-REQUIREMENTS>"
            "</CAN-CONTROLLER-ATTRIBUTES>"
        )
        parser.readAbstractCanCommunicationControllerCanControllerAttributes(element, controller)
        attrs = controller.getCanControllerAttributes()
        assert attrs is not None
        assert attrs.getMaxNumberOfTimeQuantaPerBit().getValue() == 32

    def test_unsupported_branch_raises_by_default(self, parser):
        from armodel.models import CanCommunicationController

        controller = CanCommunicationController(parent=_autosar_root(), short_name="ctrl")
        element = _snip("<CAN-CONTROLLER-ATTRIBUTES>" "<UNKNOWN-ATTRS/>" "</CAN-CONTROLLER-ATTRIBUTES>")
        with pytest.raises(NotImplementedError):
            parser.readAbstractCanCommunicationControllerCanControllerAttributes(element, controller)

    def test_unsupported_branch_logs_warning(self, warning_parser, caplog):
        from armodel.models import CanCommunicationController

        controller = CanCommunicationController(parent=_autosar_root(), short_name="ctrl")
        element = _snip("<CAN-CONTROLLER-ATTRIBUTES>" "<UNKNOWN-ATTRS/>" "</CAN-CONTROLLER-ATTRIBUTES>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readAbstractCanCommunicationControllerCanControllerAttributes(element, controller)
        assert any("Unsupported CanControllerAttributes" in rec.getMessage() for rec in caplog.records)


# ==================== AbstractCanCommunicationControllerAttributes ====================


class TestReadAbstractCanCommunicationControllerAttributes:
    """readAbstractCanCommunicationControllerAttributes (Table 3.13, R23-11)."""

    def test_reads_xl_attributes(self, parser):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanTopology import (
            CanControllerConfigurationRequirements,
            CanControllerXlConfiguration,
            CanControllerXlConfigurationRequirements,
        )

        attributes = CanControllerConfigurationRequirements()
        element = _snip(
            "<CAN-CONTROLLER-XL-ATTRIBUTES>"
            "<ERROR-SIGNALING-ENABLED>true</ERROR-SIGNALING-ENABLED>"
            "<PROP-SEG>4</PROP-SEG>"
            "<TRCV-PWM-MODE-ENABLED>true</TRCV-PWM-MODE-ENABLED>"
            "</CAN-CONTROLLER-XL-ATTRIBUTES>"
            "<CAN-CONTROLLER-XL-REQUIREMENTS>"
            "<ERROR-SIGNALING-ENABLED>false</ERROR-SIGNALING-ENABLED>"
            "</CAN-CONTROLLER-XL-REQUIREMENTS>"
        )
        parser.readAbstractCanCommunicationControllerAttributes(element, attributes)
        xl = attributes.getCanControllerXlAttributes()
        assert isinstance(xl, CanControllerXlConfiguration)
        assert xl.getErrorSignalingEnabled().getValue() is True
        assert xl.getPropSeg().getValue() == 4
        assert xl.getTrcvPwmModeEnabled().getValue() is True
        xl_req = attributes.getCanControllerXlRequirements()
        assert isinstance(xl_req, CanControllerXlConfigurationRequirements)
        assert xl_req.getErrorSignalingEnabled().getValue() is False

    def test_missing_xl_attributes_left_none(self, parser):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Can.CanTopology import (
            CanControllerConfigurationRequirements,
        )

        attributes = CanControllerConfigurationRequirements()
        element = _snip("<OTHER/>")
        parser.readAbstractCanCommunicationControllerAttributes(element, attributes)
        assert attributes.getCanControllerXlAttributes() is None
        assert attributes.getCanControllerXlRequirements() is None


# ==================== CouplingPortDetailsCouplingPortStructuralElements ====================


class TestCouplingPortDetailsCouplingPortStructuralElements:
    """readCouplingPortDetailsCouplingPortStructuralElements (L4811-4821)."""

    def test_creates_fifo(self, parser):
        from armodel.models import CouplingPortDetails

        details = CouplingPortDetails()
        element = _snip("<COUPLING-PORT-STRUCTURAL-ELEMENTS>" "<COUPLING-PORT-FIFO>" "<SHORT-NAME>fifo1</SHORT-NAME>" "</COUPLING-PORT-FIFO>" "</COUPLING-PORT-STRUCTURAL-ELEMENTS>")
        parser.readCouplingPortDetailsCouplingPortStructuralElements(element, details)
        elements = details.getCouplingPortStructuralElements()
        assert len(elements) == 1
        from armodel.models import CouplingPortFifo

        assert isinstance(elements[0], CouplingPortFifo)
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import CouplingPortStructuralElement

        assert isinstance(elements[0], CouplingPortStructuralElement)
        assert elements[0].getShortName() == "fifo1"

    def test_creates_scheduler(self, parser):
        from armodel.models import CouplingPortDetails

        details = CouplingPortDetails()
        element = _snip(
            "<COUPLING-PORT-STRUCTURAL-ELEMENTS>"
            "<COUPLING-PORT-SCHEDULER>"
            "<SHORT-NAME>sched1</SHORT-NAME>"
            "<PORT-SCHEDULER>WEIGHTED_ROUND_ROBIN</PORT-SCHEDULER>"
            "</COUPLING-PORT-SCHEDULER>"
            "</COUPLING-PORT-STRUCTURAL-ELEMENTS>"
        )
        parser.readCouplingPortDetailsCouplingPortStructuralElements(element, details)
        elements = details.getCouplingPortStructuralElements()
        assert len(elements) == 1
        from armodel.models import CouplingPortScheduler

        assert isinstance(elements[0], CouplingPortScheduler)
        assert elements[0].getShortName() == "sched1"
        assert elements[0].getPortScheduler() is not None

    def test_creates_shaper(self, parser):
        from armodel.models import CouplingPortDetails

        details = CouplingPortDetails()
        element = _snip(
            "<COUPLING-PORT-STRUCTURAL-ELEMENTS>"
            "<COUPLING-PORT-SHAPER>"
            "<SHORT-NAME>shaper1</SHORT-NAME>"
            "<IDLE-SLOPE>12500000</IDLE-SLOPE>"
            "<PREDECESSOR-FIFO-REF DEST='COUPLING-PORT-FIFO'>/Clusters/Switch/Fifo1</PREDECESSOR-FIFO-REF>"
            "</COUPLING-PORT-SHAPER>"
            "</COUPLING-PORT-STRUCTURAL-ELEMENTS>"
        )
        parser.readCouplingPortDetailsCouplingPortStructuralElements(element, details)
        elements = details.getCouplingPortStructuralElements()
        assert len(elements) == 1
        from armodel.models import CouplingPortShaper

        assert isinstance(elements[0], CouplingPortShaper)
        assert elements[0].getShortName() == "shaper1"
        assert elements[0].getIdleSlope() is not None
        assert elements[0].getIdleSlope().getValue() == 12500000
        assert elements[0].getPredecessorFifoRef() is not None
        assert elements[0].getPredecessorFifoRef().getValue() == "/Clusters/Switch/Fifo1"

    def test_unsupported_branch_raises_by_default(self, parser):
        from armodel.models import CouplingPortDetails

        details = CouplingPortDetails()
        element = _snip("<COUPLING-PORT-STRUCTURAL-ELEMENTS>" "<UNKNOWN-ELEMENT/>" "</COUPLING-PORT-STRUCTURAL-ELEMENTS>")
        with pytest.raises(NotImplementedError):
            parser.readCouplingPortDetailsCouplingPortStructuralElements(element, details)

    def test_unsupported_branch_logs_warning(self, warning_parser, caplog):
        from armodel.models import CouplingPortDetails

        details = CouplingPortDetails()
        element = _snip("<COUPLING-PORT-STRUCTURAL-ELEMENTS>" "<UNKNOWN-ELEMENT/>" "</COUPLING-PORT-STRUCTURAL-ELEMENTS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readCouplingPortDetailsCouplingPortStructuralElements(element, details)
        assert any("Unsupported CouplingPortStructuralElement" in rec.getMessage() for rec in caplog.records)


# ==================== CouplingPortDetailsEthernetPriorityRegenerations ====================


class TestCouplingPortDetailsEthernetPriorityRegenerations:
    """readCouplingPortDetailsEthernetPriorityRegenerations (L4827-4834)."""

    def test_creates_regeneration(self, parser):
        from armodel.models import CouplingPortDetails

        details = CouplingPortDetails()
        element = _snip(
            "<ETHERNET-PRIORITY-REGENERATIONS>"
            "<ETHERNET-PRIORITY-REGENERATION>"
            "<SHORT-NAME>regen1</SHORT-NAME>"
            "<INGRESS-PRIORITY>1</INGRESS-PRIORITY>"
            "<REGENERATED-PRIORITY>2</REGENERATED-PRIORITY>"
            "</ETHERNET-PRIORITY-REGENERATION>"
            "</ETHERNET-PRIORITY-REGENERATIONS>"
        )
        parser.readCouplingPortDetailsEthernetPriorityRegenerations(element, details)
        regens = details.getEthernetPriorityRegenerations()
        assert len(regens) == 1
        assert regens[0].getShortName() == "regen1"
        assert regens[0].getIngressPriority().getValue() == 1
        assert regens[0].getRegeneratedPriority().getValue() == 2

    def test_unsupported_branch_raises_by_default(self, parser):
        from armodel.models import CouplingPortDetails

        details = CouplingPortDetails()
        element = _snip("<ETHERNET-PRIORITY-REGENERATIONS>" "<UNKNOWN-REGEN/>" "</ETHERNET-PRIORITY-REGENERATIONS>")
        with pytest.raises(NotImplementedError):
            parser.readCouplingPortDetailsEthernetPriorityRegenerations(element, details)

    def test_unsupported_branch_logs_warning(self, warning_parser, caplog):
        from armodel.models import CouplingPortDetails

        details = CouplingPortDetails()
        element = _snip("<ETHERNET-PRIORITY-REGENERATIONS>" "<UNKNOWN-REGEN/>" "</ETHERNET-PRIORITY-REGENERATIONS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readCouplingPortDetailsEthernetPriorityRegenerations(element, details)
        assert any("Unsupported EthernetPriorityRegeneration" in rec.getMessage() for rec in caplog.records)


# ==================== CouplingPortDetails (getCouplingPortDetails) ====================


class TestGetCouplingPortDetails:
    """getCouplingPortDetails (L4836-4844)."""

    def test_returns_none_when_child_absent(self, parser):
        element = _snip("<OTHER/>")
        result = parser.readCouplingPortDetails(element, CouplingPortDetails())
        assert result is None

    def test_reads_full_details(self, parser):
        from armodel.models import CouplingPortDetails

        element = _snip(
            "<COUPLING-PORT-DETAILS>"
            "<COUPLING-PORT-STRUCTURAL-ELEMENTS>"
            "<COUPLING-PORT-FIFO>"
            "<SHORT-NAME>fifo1</SHORT-NAME>"
            "</COUPLING-PORT-FIFO>"
            "</COUPLING-PORT-STRUCTURAL-ELEMENTS>"
            "<ETHERNET-PRIORITY-REGENERATIONS>"
            "<ETHERNET-PRIORITY-REGENERATION>"
            "<SHORT-NAME>regen1</SHORT-NAME>"
            "<INGRESS-PRIORITY>1</INGRESS-PRIORITY>"
            "<REGENERATED-PRIORITY>2</REGENERATED-PRIORITY>"
            "</ETHERNET-PRIORITY-REGENERATION>"
            "</ETHERNET-PRIORITY-REGENERATIONS>"
            '<LAST-EGRESS-SCHEDULER-REF DEST="COUPLING-PORT-SCHEDULER">'
            "/pkg/sched1"
            "</LAST-EGRESS-SCHEDULER-REF>"
            "</COUPLING-PORT-DETAILS>"
        )
        result = parser.readCouplingPortDetails(element, CouplingPortDetails())
        assert isinstance(result, CouplingPortDetails)
        assert len(result.getCouplingPortStructuralElements()) == 1
        assert len(result.getEthernetPriorityRegenerations()) == 1
        ref = result.getLastEgressSchedulerRef()
        assert ref is not None
        assert ref.getDest() == "COUPLING-PORT-SCHEDULER"
        assert ref.getValue() == "/pkg/sched1"


# ==================== VlanMembership & CouplingPortVlanMemberships ====================


class TestVlanMembership:
    """readVlanMembership (L4846-4848)."""

    def test_sets_send_activity_and_vlan_ref(self, parser):
        from armodel.models import VlanMembership

        membership = VlanMembership()
        element = _snip(
            "<SEND-ACTIVITY>TAGGED</SEND-ACTIVITY>" '<VLAN-REF DEST="VLAN">/pkg/vlan1</VLAN-REF>',
            root_tag="VLAN-MEMBERSHIP",
        )
        parser.readVlanMembership(element, membership)
        assert membership.getSendActivity() is not None
        assert membership.getSendActivity().getValue() == "TAGGED"
        ref = membership.getVlanRef()
        assert ref is not None
        assert ref.getDest() == "VLAN"
        assert ref.getValue() == "/pkg/vlan1"


class TestCouplingPortVlanMemberships:
    """readCouplingPortVlanMemberships (L4850-4857)."""

    def test_creates_membership(self, parser):
        from armodel.models import CouplingPort

        port = CouplingPort(parent=_autosar_root(), short_name="cp")
        element = _snip("<VLAN-MEMBERSHIPS>" "<VLAN-MEMBERSHIP>" "<SEND-ACTIVITY>TAGGED</SEND-ACTIVITY>" '<VLAN-REF DEST="VLAN">/pkg/vlan1</VLAN-REF>' "</VLAN-MEMBERSHIP>" "</VLAN-MEMBERSHIPS>")
        parser.readCouplingPortVlanMemberships(element, port)
        memberships = port.getVlanMemberships()
        assert len(memberships) == 1
        assert memberships[0].getSendActivity().getValue() == "TAGGED"
        assert memberships[0].getVlanRef().getValue() == "/pkg/vlan1"

    def test_unsupported_branch_raises_by_default(self, parser):
        from armodel.models import CouplingPort

        port = CouplingPort(parent=_autosar_root(), short_name="cp")
        element = _snip("<VLAN-MEMBERSHIPS>" "<UNKNOWN-MEMBERSHIP/>" "</VLAN-MEMBERSHIPS>")
        with pytest.raises(NotImplementedError):
            parser.readCouplingPortVlanMemberships(element, port)

    def test_unsupported_branch_logs_warning(self, warning_parser, caplog):
        from armodel.models import CouplingPort

        port = CouplingPort(parent=_autosar_root(), short_name="cp")
        element = _snip("<VLAN-MEMBERSHIPS>" "<UNKNOWN-MEMBERSHIP/>" "</VLAN-MEMBERSHIPS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readCouplingPortVlanMemberships(element, port)
        assert any("Unsupported VlanMembership" in rec.getMessage() for rec in caplog.records)


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestCommunicationClusterPhysicalChannels:
    def test_readPhysicalChannels_creates_all_channel_types(self, parser):
        from armodel.models import CanCluster, EthernetCluster, FlexrayCluster, LinCluster

        can_cluster = CanCluster(parent=MagicMock(), short_name="Can")
        lin_cluster = LinCluster(parent=MagicMock(), short_name="Lin")
        eth_cluster = EthernetCluster(parent=MagicMock(), short_name="Eth")
        flx_cluster = FlexrayCluster(parent=MagicMock(), short_name="Flx")

        can_el = _snip("<PHYSICAL-CHANNELS>" "<CAN-PHYSICAL-CHANNEL><SHORT-NAME>cpc</SHORT-NAME></CAN-PHYSICAL-CHANNEL>" "</PHYSICAL-CHANNELS>")
        parser.readCommunicationClusterPhysicalChannels(can_el, can_cluster)
        assert len(can_cluster.getPhysicalChannels()) == 1

        lin_el = _snip("<PHYSICAL-CHANNELS>" "<LIN-PHYSICAL-CHANNEL><SHORT-NAME>lpc</SHORT-NAME></LIN-PHYSICAL-CHANNEL>" "</PHYSICAL-CHANNELS>")
        parser.readCommunicationClusterPhysicalChannels(lin_el, lin_cluster)
        assert len(lin_cluster.getPhysicalChannels()) == 1

        eth_el = _snip("<PHYSICAL-CHANNELS>" "<ETHERNET-PHYSICAL-CHANNEL><SHORT-NAME>epc</SHORT-NAME></ETHERNET-PHYSICAL-CHANNEL>" "</PHYSICAL-CHANNELS>")
        parser.readCommunicationClusterPhysicalChannels(eth_el, eth_cluster)
        assert len(eth_cluster.getPhysicalChannels()) == 1

        flx_el = _snip("<PHYSICAL-CHANNELS>" "<FLEXRAY-PHYSICAL-CHANNEL><SHORT-NAME>fpc</SHORT-NAME></FLEXRAY-PHYSICAL-CHANNEL>" "</PHYSICAL-CHANNELS>")
        parser.readCommunicationClusterPhysicalChannels(flx_el, flx_cluster)
        assert len(flx_cluster.getPhysicalChannels()) == 1


# ==================== DiagnosticConnection / DiagnosticServiceTable (L3607, L3618) ====================


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestHwElementAndCategory:
    def test_readHwElementHwPinGroups_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import HwElement

        hw_element = HwElement(parent=MagicMock(), short_name="Hw")
        element = _snip("<HW-PIN-GROUPS><BAD/></HW-PIN-GROUPS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readHwElementHwPinGroups(element, hw_element)
        assert any("Unsupported Hw Pin Group" in r.getMessage() for r in caplog.records)

    def test_readHwCategoryHwAttributeDef_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import HwCategory

        hw_category = HwCategory(parent=MagicMock(), short_name="Hc")
        element = _snip("<HW-ATTRIBUTE-DEFS><BAD/></HW-ATTRIBUTE-DEFS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readHwCategoryHwAttributeDef(element, hw_category)
        assert any("Unsupported Hw Attribute Defs" in r.getMessage() for r in caplog.records)


# ==================== ISignalToIPduMapping / NmPdu / SecureCommunication (L3862-3863, L3870-3875, L3899-3900) ====================


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestCouplingPort:
    def test_readEthernetCommunicationControllerCouplingPorts_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import EthernetCommunicationController

        controller = EthernetCommunicationController(parent=MagicMock(), short_name="Ecc")
        element = _snip("<COUPLING-PORTS><BAD/></COUPLING-PORTS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readEthernetCommunicationControllerCouplingPorts(element, controller)
        assert any("Unsupported Coupling Port" in r.getMessage() for r in caplog.records)


# ==================== TargetIPduRef (L5033-5034) ====================
