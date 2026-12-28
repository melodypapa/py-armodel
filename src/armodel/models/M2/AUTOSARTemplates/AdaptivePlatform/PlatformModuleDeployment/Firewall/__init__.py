from typing import List, Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum, Boolean, Ip4AddressString, Ip6AddressString, MacAddressString, PositiveInteger, RefType

__all__ = [
    "FirewallActionEnum",
    "FirewallRule",
    "FirewallRuleProps",
    "StateDependentFirewall",
    "DataLinkLayerRule",
    "DdsRule",
    "DoIpRule",
    "IcmpRule",
    "Ipv4Rule",
    "Ipv6Rule",
    "NetworkLayerRule",
    "PayloadBytePatternRule",
    "PayloadBytePatternRulePart",
    "SomeipProtocolRule",
    "SomeipSdRule",
    "TcpRule",
    "TransportLayerRule",
    "UdpRule",
]


class DoIpRule(ARObject):
    """Configuration of a generic firewall rule"""

    # DoIpRule method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.116, p.724
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getDestinationMaxAddress     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDestinationMaxAddress     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getDestinationMinAddress     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDestinationMinAddress     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getInverseProtocolVersion    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setInverseProtocolVersion    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getPayloadLength             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setPayloadLength             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getPayloadType               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setPayloadType               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getProtocolVersion           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setProtocolVersion           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getSourceMaxAddress          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setSourceMaxAddress          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getSourceMinAddress          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setSourceMinAddress          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getUdsService                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setUdsService                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # Filter to match DoIP messages in which the destinationAddress is smaller or equal than destinationMaxAddress.
        self.destinationMaxAddress: Optional[PositiveInteger] = None

        # Filter to match DoIP messages in which the destinationAddress is greater or equal than destinationMinAddress.
        self.destinationMinAddress: Optional[PositiveInteger] = None

        # Filter to match DoIP messages in which the inverseprotocolVersion in the DoIP header matches.
        self.inverseProtocolVersion: Optional[PositiveInteger] = None

        # Filter to match DoIP messages in which the payloadLength in the DoIP header matches.
        self.payloadLength: Optional[PositiveInteger] = None

        # Filter to match DoIP messages in which the payloadType in the DoIP header matches.
        self.payloadType: Optional[PositiveInteger] = None

        # Filter to match DoIP messages in which the protocolVersion in the DoIP header matches.
        self.protocolVersion: Optional[PositiveInteger] = None

        # Filter to match DoIP messages in which the sourceAddress is smaller or equal than sourceMaxAddress.
        self.sourceMaxAddress: Optional[PositiveInteger] = None

        # Filter to match DoIP messages in which the sourceAddress is greater or equal than sourceMinAddress..
        self.sourceMinAddress: Optional[PositiveInteger] = None

        # Filter to match DoIP messages that contain the udsService.
        self.udsService: Optional[PositiveInteger] = None

    def getDestinationMaxAddress(self) -> Optional[PositiveInteger]:
        """Filter to match DoIP messages in which the destinationAddress is smaller or equal than destinationMaxAddress."""
        return self.destinationMaxAddress

    def setDestinationMaxAddress(self, value: Optional[PositiveInteger]) -> "DoIpRule":
        """
        Filter to match DoIP messages in which the destinationAddress is smaller or equal than destinationMaxAddress.
        A None value is a no-op and does not overwrite an existing destinationMaxAddress.
        """
        if value is not None:
            self.destinationMaxAddress = value
        return self

    def getDestinationMinAddress(self) -> Optional[PositiveInteger]:
        """Filter to match DoIP messages in which the destinationAddress is greater or equal than destinationMinAddress."""
        return self.destinationMinAddress

    def setDestinationMinAddress(self, value: Optional[PositiveInteger]) -> "DoIpRule":
        """
        Filter to match DoIP messages in which the destinationAddress is greater or equal than destinationMinAddress.
        A None value is a no-op and does not overwrite an existing destinationMinAddress.
        """
        if value is not None:
            self.destinationMinAddress = value
        return self

    def getInverseProtocolVersion(self) -> Optional[PositiveInteger]:
        """Filter to match DoIP messages in which the inverseprotocolVersion in the DoIP header matches."""
        return self.inverseProtocolVersion

    def setInverseProtocolVersion(self, value: Optional[PositiveInteger]) -> "DoIpRule":
        """
        Filter to match DoIP messages in which the inverseprotocolVersion in the DoIP header matches.
        A None value is a no-op and does not overwrite an existing inverseProtocolVersion.
        """
        if value is not None:
            self.inverseProtocolVersion = value
        return self

    def getPayloadLength(self) -> Optional[PositiveInteger]:
        """Filter to match DoIP messages in which the payloadLength in the DoIP header matches."""
        return self.payloadLength

    def setPayloadLength(self, value: Optional[PositiveInteger]) -> "DoIpRule":
        """
        Filter to match DoIP messages in which the payloadLength in the DoIP header matches.
        A None value is a no-op and does not overwrite an existing payloadLength.
        """
        if value is not None:
            self.payloadLength = value
        return self

    def getPayloadType(self) -> Optional[PositiveInteger]:
        """Filter to match DoIP messages in which the payloadType in the DoIP header matches."""
        return self.payloadType

    def setPayloadType(self, value: Optional[PositiveInteger]) -> "DoIpRule":
        """
        Filter to match DoIP messages in which the payloadType in the DoIP header matches.
        A None value is a no-op and does not overwrite an existing payloadType.
        """
        if value is not None:
            self.payloadType = value
        return self

    def getProtocolVersion(self) -> Optional[PositiveInteger]:
        """Filter to match DoIP messages in which the protocolVersion in the DoIP header matches."""
        return self.protocolVersion

    def setProtocolVersion(self, value: Optional[PositiveInteger]) -> "DoIpRule":
        """
        Filter to match DoIP messages in which the protocolVersion in the DoIP header matches.
        A None value is a no-op and does not overwrite an existing protocolVersion.
        """
        if value is not None:
            self.protocolVersion = value
        return self

    def getSourceMaxAddress(self) -> Optional[PositiveInteger]:
        """Filter to match DoIP messages in which the sourceAddress is smaller or equal than sourceMaxAddress."""
        return self.sourceMaxAddress

    def setSourceMaxAddress(self, value: Optional[PositiveInteger]) -> "DoIpRule":
        """
        Filter to match DoIP messages in which the sourceAddress is smaller or equal than sourceMaxAddress.
        A None value is a no-op and does not overwrite an existing sourceMaxAddress.
        """
        if value is not None:
            self.sourceMaxAddress = value
        return self

    def getSourceMinAddress(self) -> Optional[PositiveInteger]:
        """Filter to match DoIP messages in which the sourceAddress is greater or equal than sourceMinAddress.."""
        return self.sourceMinAddress

    def setSourceMinAddress(self, value: Optional[PositiveInteger]) -> "DoIpRule":
        """
        Filter to match DoIP messages in which the sourceAddress is greater or equal than sourceMinAddress..
        A None value is a no-op and does not overwrite an existing sourceMinAddress.
        """
        if value is not None:
            self.sourceMinAddress = value
        return self

    def getUdsService(self) -> Optional[PositiveInteger]:
        """Filter to match DoIP messages that contain the udsService."""
        return self.udsService

    def setUdsService(self, value: Optional[PositiveInteger]) -> "DoIpRule":
        """
        Filter to match DoIP messages that contain the udsService.
        A None value is a no-op and does not overwrite an existing udsService.
        """
        if value is not None:
            self.udsService = value
        return self


class NetworkLayerRule(ARObject):
    """
    Configuration of filter rules on the Network layer
    """

    # NetworkLayerRule method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.105, p.718
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # (abstract class: the NETWORK-LAYER-RULE group is an empty sequence with no
    #  complexType; the FirewallRule.networkLayerRule element carries a choice of
    #  the concrete subtypes Ipv4Rule/Ipv6Rule (both synced, IPV-4-RULE/IPV-6-RULE
    #  dispatch) — the class stays instantiable as the aggregation placeholder per
    #  Rule 0001.10 and dispatch is per concrete subtype)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()


class IcmpRule(ARObject):
    """Configuration of filter rules for ICMP (Internet Control Message Protocol)."""

    # IcmpRule method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.108, p.720
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getChecksumVerification  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setChecksumVerification  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getCode                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setCode                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getType                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setType                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # Defines whether a Icmp header checksum verification is performed or not.
        self.checksumVerification: Optional[Boolean] = None

        # Filter to match packets with the Icmp code.
        self.code: Optional[PositiveInteger] = None

        # Filter to match packets with the Icmp type.
        self.type: Optional[PositiveInteger] = None

    def getChecksumVerification(self) -> Optional[Boolean]:
        """Defines whether a Icmp header checksum verification is performed or not."""
        return self.checksumVerification

    def setChecksumVerification(self, value: Optional[Boolean]) -> "IcmpRule":
        """
        Defines whether a Icmp header checksum verification is performed or not.
        A None value is a no-op and does not overwrite an existing checksumVerification.
        """
        if value is not None:
            self.checksumVerification = value
        return self

    def getCode(self) -> Optional[PositiveInteger]:
        """Filter to match packets with the Icmp code."""
        return self.code

    def setCode(self, value: Optional[PositiveInteger]) -> "IcmpRule":
        """
        Filter to match packets with the Icmp code.
        A None value is a no-op and does not overwrite an existing code.
        """
        if value is not None:
            self.code = value
        return self

    def getType(self) -> Optional[PositiveInteger]:
        """Filter to match packets with the Icmp type."""
        return self.type

    def setType(self, value: Optional[PositiveInteger]) -> "IcmpRule":
        """
        Filter to match packets with the Icmp type.
        A None value is a no-op and does not overwrite an existing type.
        """
        if value is not None:
            self.type = value
        return self


class Ipv4Rule(NetworkLayerRule):
    """Configuration of filter rules on IPv4 level."""

    # Ipv4Rule method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.106, p.719
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getChecksumVerification        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setChecksumVerification        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getDestinationIpAddress        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDestinationIpAddress        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getDestinationNetworkMask      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDestinationNetworkMask      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getDifferentiatedServiceCodePoint [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDifferentiatedServiceCodePoint [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getDoNotFragment               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDoNotFragment               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getExplicitCongestionNotification [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setExplicitCongestionNotification [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getIcmpRule                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setIcmpRule                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getInternetHeaderLength        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setInternetHeaderLength        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMoreFragments               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setMoreFragments               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getProtocol                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setProtocol                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getSourceIpAddress             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setSourceIpAddress             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getSourceNetworkMask           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setSourceNetworkMask           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getTtlMax                      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setTtlMax                      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getTtlMin                      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setTtlMin                      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # Defines whether a Ipv4 header checksum verification is performed or not.
        self.checksumVerification: Optional[Boolean] = None

        # Filter to match packets with the destination IPv4 address.
        self.destinationIpAddress: Optional[Ip4AddressString] = None

        # Filter to match packets with the destination IPv4 address range. The destinationIpAddress with the destinationNetworkMask defines the IP address range.
        self.destinationNetworkMask: Optional[Ip4AddressString] = None

        # Filter to match packets with a DSCP value.
        self.differentiatedServiceCodePoint: Optional[PositiveInteger] = None

        # Filter to match packets that have the doNotFragment bit in the Header set.
        self.doNotFragment: Optional[Boolean] = None

        # Filter to match packets with a ECN code point.
        self.explicitCongestionNotification: Optional[PositiveInteger] = None

        # Configuration of filter rules for ICMP (Internet Control Message Protocol). Tags: atp.Splitkey=icmpRule
        self.icmpRule: Optional[IcmpRule] = None

        # Filter to match packets with a minimum ipv4 header length.
        self.internetHeaderLength: Optional[PositiveInteger] = None

        # Filter to match packets that have the moreFragments flag in the Header set.
        self.moreFragments: Optional[Boolean] = None

        # Filter to match packets with a IP protocol number .
        self.protocol: Optional[PositiveInteger] = None

        # Filter to match packets with the source IPv4 address.
        self.sourceIpAddress: Optional[Ip4AddressString] = None

        # Filter to match packets with the source IPv4 address range. The sourceIpAddress with the sourceNetworkMask defines the IP address range.
        self.sourceNetworkMask: Optional[Ip4AddressString] = None

        # Filter to match packets with a maximum ttl value (TimeTo Live defines the lifetime of data on the network).
        self.ttlMax: Optional[PositiveInteger] = None

        # Filter to match packets with a minimum ttl value (TimeTo Live defines the lifetime of data on the network).
        self.ttlMin: Optional[PositiveInteger] = None

    def getChecksumVerification(self) -> Optional[Boolean]:
        """Defines whether a Ipv4 header checksum verification is performed or not."""
        return self.checksumVerification

    def setChecksumVerification(self, value: Optional[Boolean]) -> "Ipv4Rule":
        """
        Defines whether a Ipv4 header checksum verification is performed or not.
        A None value is a no-op and does not overwrite an existing checksumVerification.
        """
        if value is not None:
            self.checksumVerification = value
        return self

    def getDestinationIpAddress(self) -> Optional[Ip4AddressString]:
        """Filter to match packets with the destination IPv4 address."""
        return self.destinationIpAddress

    def setDestinationIpAddress(self, value: Optional[Ip4AddressString]) -> "Ipv4Rule":
        """
        Filter to match packets with the destination IPv4 address.
        A None value is a no-op and does not overwrite an existing destinationIpAddress.
        """
        if value is not None:
            self.destinationIpAddress = value
        return self

    def getDestinationNetworkMask(self) -> Optional[Ip4AddressString]:
        """Filter to match packets with the destination IPv4 address range. The destinationIpAddress with the destinationNetworkMask defines the IP address range."""
        return self.destinationNetworkMask

    def setDestinationNetworkMask(self, value: Optional[Ip4AddressString]) -> "Ipv4Rule":
        """
        Filter to match packets with the destination IPv4 address range. The destinationIpAddress with the destinationNetworkMask defines the IP address range.
        A None value is a no-op and does not overwrite an existing destinationNetworkMask.
        """
        if value is not None:
            self.destinationNetworkMask = value
        return self

    def getDifferentiatedServiceCodePoint(self) -> Optional[PositiveInteger]:
        """Filter to match packets with a DSCP value."""
        return self.differentiatedServiceCodePoint

    def setDifferentiatedServiceCodePoint(self, value: Optional[PositiveInteger]) -> "Ipv4Rule":
        """
        Filter to match packets with a DSCP value.
        A None value is a no-op and does not overwrite an existing differentiatedServiceCodePoint.
        """
        if value is not None:
            self.differentiatedServiceCodePoint = value
        return self

    def getDoNotFragment(self) -> Optional[Boolean]:
        """Filter to match packets that have the doNotFragment bit in the Header set."""
        return self.doNotFragment

    def setDoNotFragment(self, value: Optional[Boolean]) -> "Ipv4Rule":
        """
        Filter to match packets that have the doNotFragment bit in the Header set.
        A None value is a no-op and does not overwrite an existing doNotFragment.
        """
        if value is not None:
            self.doNotFragment = value
        return self

    def getExplicitCongestionNotification(self) -> Optional[PositiveInteger]:
        """Filter to match packets with a ECN code point."""
        return self.explicitCongestionNotification

    def setExplicitCongestionNotification(self, value: Optional[PositiveInteger]) -> "Ipv4Rule":
        """
        Filter to match packets with a ECN code point.
        A None value is a no-op and does not overwrite an existing explicitCongestionNotification.
        """
        if value is not None:
            self.explicitCongestionNotification = value
        return self

    def getIcmpRule(self) -> Optional[IcmpRule]:
        """Configuration of filter rules for ICMP (Internet Control Message Protocol). Tags: atp.Splitkey=icmpRule"""
        return self.icmpRule

    def setIcmpRule(self, value: Optional[IcmpRule]) -> "Ipv4Rule":
        """
        Configuration of filter rules for ICMP (Internet Control Message Protocol). Tags: atp.Splitkey=icmpRule
        A None value is a no-op and does not overwrite an existing icmpRule.
        """
        if value is not None:
            self.icmpRule = value
        return self

    def getInternetHeaderLength(self) -> Optional[PositiveInteger]:
        """Filter to match packets with a minimum ipv4 header length."""
        return self.internetHeaderLength

    def setInternetHeaderLength(self, value: Optional[PositiveInteger]) -> "Ipv4Rule":
        """
        Filter to match packets with a minimum ipv4 header length.
        A None value is a no-op and does not overwrite an existing internetHeaderLength.
        """
        if value is not None:
            self.internetHeaderLength = value
        return self

    def getMoreFragments(self) -> Optional[Boolean]:
        """Filter to match packets that have the moreFragments flag in the Header set."""
        return self.moreFragments

    def setMoreFragments(self, value: Optional[Boolean]) -> "Ipv4Rule":
        """
        Filter to match packets that have the moreFragments flag in the Header set.
        A None value is a no-op and does not overwrite an existing moreFragments.
        """
        if value is not None:
            self.moreFragments = value
        return self

    def getProtocol(self) -> Optional[PositiveInteger]:
        """Filter to match packets with a IP protocol number ."""
        return self.protocol

    def setProtocol(self, value: Optional[PositiveInteger]) -> "Ipv4Rule":
        """
        Filter to match packets with a IP protocol number .
        A None value is a no-op and does not overwrite an existing protocol.
        """
        if value is not None:
            self.protocol = value
        return self

    def getSourceIpAddress(self) -> Optional[Ip4AddressString]:
        """Filter to match packets with the source IPv4 address."""
        return self.sourceIpAddress

    def setSourceIpAddress(self, value: Optional[Ip4AddressString]) -> "Ipv4Rule":
        """
        Filter to match packets with the source IPv4 address.
        A None value is a no-op and does not overwrite an existing sourceIpAddress.
        """
        if value is not None:
            self.sourceIpAddress = value
        return self

    def getSourceNetworkMask(self) -> Optional[Ip4AddressString]:
        """Filter to match packets with the source IPv4 address range. The sourceIpAddress with the sourceNetworkMask defines the IP address range."""
        return self.sourceNetworkMask

    def setSourceNetworkMask(self, value: Optional[Ip4AddressString]) -> "Ipv4Rule":
        """
        Filter to match packets with the source IPv4 address range. The sourceIpAddress with the sourceNetworkMask defines the IP address range.
        A None value is a no-op and does not overwrite an existing sourceNetworkMask.
        """
        if value is not None:
            self.sourceNetworkMask = value
        return self

    def getTtlMax(self) -> Optional[PositiveInteger]:
        """Filter to match packets with a maximum ttl value (TimeTo Live defines the lifetime of data on the network)."""
        return self.ttlMax

    def setTtlMax(self, value: Optional[PositiveInteger]) -> "Ipv4Rule":
        """
        Filter to match packets with a maximum ttl value (TimeTo Live defines the lifetime of data on the network).
        A None value is a no-op and does not overwrite an existing ttlMax.
        """
        if value is not None:
            self.ttlMax = value
        return self

    def getTtlMin(self) -> Optional[PositiveInteger]:
        """Filter to match packets with a minimum ttl value (TimeTo Live defines the lifetime of data on the network)."""
        return self.ttlMin

    def setTtlMin(self, value: Optional[PositiveInteger]) -> "Ipv4Rule":
        """
        Filter to match packets with a minimum ttl value (TimeTo Live defines the lifetime of data on the network).
        A None value is a no-op and does not overwrite an existing ttlMin.
        """
        if value is not None:
            self.ttlMin = value
        return self


class Ipv6Rule(NetworkLayerRule):
    """Configuration of filter rules on IPv6 level."""

    # Ipv6Rule method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.107, p.719
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getDestinationIpAddress  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDestinationIpAddress  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getDestinationNetworkMask  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDestinationNetworkMask  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getFlowLabel             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setFlowLabel             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getHopLimit              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setHopLimit              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getIcmpRule              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setIcmpRule              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getNextHeader            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setNextHeader            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getSourceIpAddress       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setSourceIpAddress       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getSourceNetworkMask     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setSourceNetworkMask     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getTrafficClass          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setTrafficClass          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # Filter to match packets with the destination IPv6 address.
        self.destinationIpAddress: Optional[Ip6AddressString] = None

        # Filter to match packets with the destination IPv6 address range. The destinationIpAddress with the destination NetworkMask defines the MAC address range.
        self.destinationNetworkMask: Optional[Ip6AddressString] = None

        # Filter to match packets with a defined flow label.
        self.flowLabel: Optional[PositiveInteger] = None

        # Filter to match packets with a minimum hop limit.
        self.hopLimit: Optional[PositiveInteger] = None

        # Configuration of filter rules for ICMP (Internet Control Message Protocol). Tags: atp.Splitkey=icmpRule
        self.icmpRule: Optional[IcmpRule] = None

        # Filter to match packets with a defined type of an extension header.
        self.nextHeader: Optional[PositiveInteger] = None

        # Filter to match packets with the source IPv6 address.
        self.sourceIpAddress: Optional[Ip6AddressString] = None

        # Filter to match packets with the source IPv6 address range. The sourceIpAddress with the sourceNetwork Mask defines the IP address range.
        self.sourceNetworkMask: Optional[Ip6AddressString] = None

        # Filter to match packets with a defined traffic class or priority.
        self.trafficClass: Optional[PositiveInteger] = None

    def getDestinationIpAddress(self) -> Optional[Ip6AddressString]:
        """Filter to match packets with the destination IPv6 address."""
        return self.destinationIpAddress

    def setDestinationIpAddress(self, value: Optional[Ip6AddressString]) -> "Ipv6Rule":
        """
        Filter to match packets with the destination IPv6 address.
        A None value is a no-op and does not overwrite an existing destinationIpAddress.
        """
        if value is not None:
            self.destinationIpAddress = value
        return self

    def getDestinationNetworkMask(self) -> Optional[Ip6AddressString]:
        """Filter to match packets with the destination IPv6 address range. The destinationIpAddress with the destination NetworkMask defines the MAC address range."""
        return self.destinationNetworkMask

    def setDestinationNetworkMask(self, value: Optional[Ip6AddressString]) -> "Ipv6Rule":
        """
        Filter to match packets with the destination IPv6 address range. The destinationIpAddress with the destination NetworkMask defines the MAC address range.
        A None value is a no-op and does not overwrite an existing destinationNetworkMask.
        """
        if value is not None:
            self.destinationNetworkMask = value
        return self

    def getFlowLabel(self) -> Optional[PositiveInteger]:
        """Filter to match packets with a defined flow label."""
        return self.flowLabel

    def setFlowLabel(self, value: Optional[PositiveInteger]) -> "Ipv6Rule":
        """
        Filter to match packets with a defined flow label.
        A None value is a no-op and does not overwrite an existing flowLabel.
        """
        if value is not None:
            self.flowLabel = value
        return self

    def getHopLimit(self) -> Optional[PositiveInteger]:
        """Filter to match packets with a minimum hop limit."""
        return self.hopLimit

    def setHopLimit(self, value: Optional[PositiveInteger]) -> "Ipv6Rule":
        """
        Filter to match packets with a minimum hop limit.
        A None value is a no-op and does not overwrite an existing hopLimit.
        """
        if value is not None:
            self.hopLimit = value
        return self

    def getIcmpRule(self) -> Optional[IcmpRule]:
        """Configuration of filter rules for ICMP (Internet Control Message Protocol). Tags: atp.Splitkey=icmpRule"""
        return self.icmpRule

    def setIcmpRule(self, value: Optional[IcmpRule]) -> "Ipv6Rule":
        """
        Configuration of filter rules for ICMP (Internet Control Message Protocol). Tags: atp.Splitkey=icmpRule
        A None value is a no-op and does not overwrite an existing icmpRule.
        """
        if value is not None:
            self.icmpRule = value
        return self

    def getNextHeader(self) -> Optional[PositiveInteger]:
        """Filter to match packets with a defined type of an extension header."""
        return self.nextHeader

    def setNextHeader(self, value: Optional[PositiveInteger]) -> "Ipv6Rule":
        """
        Filter to match packets with a defined type of an extension header.
        A None value is a no-op and does not overwrite an existing nextHeader.
        """
        if value is not None:
            self.nextHeader = value
        return self

    def getSourceIpAddress(self) -> Optional[Ip6AddressString]:
        """Filter to match packets with the source IPv6 address."""
        return self.sourceIpAddress

    def setSourceIpAddress(self, value: Optional[Ip6AddressString]) -> "Ipv6Rule":
        """
        Filter to match packets with the source IPv6 address.
        A None value is a no-op and does not overwrite an existing sourceIpAddress.
        """
        if value is not None:
            self.sourceIpAddress = value
        return self

    def getSourceNetworkMask(self) -> Optional[Ip6AddressString]:
        """Filter to match packets with the source IPv6 address range. The sourceIpAddress with the sourceNetwork Mask defines the IP address range."""
        return self.sourceNetworkMask

    def setSourceNetworkMask(self, value: Optional[Ip6AddressString]) -> "Ipv6Rule":
        """
        Filter to match packets with the source IPv6 address range. The sourceIpAddress with the sourceNetwork Mask defines the IP address range.
        A None value is a no-op and does not overwrite an existing sourceNetworkMask.
        """
        if value is not None:
            self.sourceNetworkMask = value
        return self

    def getTrafficClass(self) -> Optional[PositiveInteger]:
        """Filter to match packets with a defined traffic class or priority."""
        return self.trafficClass

    def setTrafficClass(self, value: Optional[PositiveInteger]) -> "Ipv6Rule":
        """
        Filter to match packets with a defined traffic class or priority.
        A None value is a no-op and does not overwrite an existing trafficClass.
        """
        if value is not None:
            self.trafficClass = value
        return self


class PayloadBytePatternRulePart(ARObject):
    """Configuration of one byte in the datagram,"""

    # PayloadBytePatternRulePart method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.113, p.722
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getOffset  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setOffset  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getValue   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setValue   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # This attribute defines the byte offset in the datagram (start byte of the Ethernet frame, i.e. offset 0 corresponds to the first byte of the destination MAC address).
        self.offset: Optional[PositiveInteger] = None

        # This attribute defines the byteValue (0..255) in the datagram.
        self.value: Optional[PositiveInteger] = None

    def getOffset(self) -> Optional[PositiveInteger]:
        """This attribute defines the byte offset in the datagram (start byte of the Ethernet frame, i.e. offset 0 corresponds to the first byte of the destination MAC address)."""
        return self.offset

    def setOffset(self, value: Optional[PositiveInteger]) -> "PayloadBytePatternRulePart":
        """
        This attribute defines the byte offset in the datagram (start byte of the Ethernet frame, i.e. offset 0 corresponds to the first byte of the destination MAC address).
        A None value is a no-op and does not overwrite an existing offset.
        """
        if value is not None:
            self.offset = value
        return self

    def getValue(self) -> Optional[PositiveInteger]:
        """This attribute defines the byteValue (0..255) in the datagram."""
        return self.value

    def setValue(self, value: Optional[PositiveInteger]) -> "PayloadBytePatternRulePart":
        """
        This attribute defines the byteValue (0..255) in the datagram.
        A None value is a no-op and does not overwrite an existing value.
        """
        if value is not None:
            self.value = value
        return self


class PayloadBytePatternRule(ARObject):
    """Configuration of a generic firewall rule that defines the individual bytes of a message that shall match."""

    # PayloadBytePatternRule method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.112, p.721
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] addPayloadBytePatternRulePart  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getPayloadBytePatternRuleParts [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11

    def __init__(self):
        super().__init__()

        # Configuration of bytes in the message, Tags: atp.Splitkey=payloadBytePatternRulePart
        self.payloadBytePatternRuleParts: List[PayloadBytePatternRulePart] = []

    def addPayloadBytePatternRulePart(self, value: Optional[PayloadBytePatternRulePart]) -> "PayloadBytePatternRule":
        """
        Configuration of bytes in the message, Tags: atp.Splitkey=payloadBytePatternRulePart
        A None value is a no-op and does not overwrite an existing payloadBytePatternRulePart.
        """
        if value is not None:
            self.payloadBytePatternRuleParts.append(value)
        return self

    def getPayloadBytePatternRuleParts(self) -> List[PayloadBytePatternRulePart]:
        """Configuration of bytes in the message, Tags: atp.Splitkey=payloadBytePatternRulePart"""
        return self.payloadBytePatternRuleParts


class SomeipProtocolRule(ARObject):
    """Configuration of SOME/IP firewall rules"""

    # SomeipProtocolRule method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.114, p.723
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getClientId             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setClientId             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getLengthVerification   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setLengthVerification   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMajorVersion         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setMajorVersion         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMessageType          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setMessageType          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMethodId             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setMethodId             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getProtocolVersion      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setProtocolVersion      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getReturnCode           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setReturnCode           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getServiceInterfaceId   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setServiceInterfaceId   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # Filter for SOME/IP messages in which the clientId in the SOME/IP header matches.
        self.clientId: Optional[PositiveInteger] = None

        # Defines whether length verification is performed or not.
        self.lengthVerification: Optional[Boolean] = None

        # Filter for SOME/IP messages in which the majorVersion in the SOME/IP header matches.
        self.majorVersion: Optional[PositiveInteger] = None

        # Filter for SOME/IP messages in which the messageType in the SOME/IP header matches.
        self.messageType: Optional[PositiveInteger] = None

        # Filter for SOME/IP messages in which the methodId in the SOME/IP header matches.
        self.methodId: Optional[PositiveInteger] = None

        # Filter for SOME/IP messages in which the protocolVersion in the SOME/IP header matches.
        self.protocolVersion: Optional[PositiveInteger] = None

        # Filter for SOME/IP messages in which the returnCode in the SOME/IP header matches.
        self.returnCode: Optional[PositiveInteger] = None

        # Filter for SOME/IP messages in which the serviceInterfaceId in the SOME/IP header matches.
        self.serviceInterfaceId: Optional[PositiveInteger] = None

    def getClientId(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP messages in which the clientId in the SOME/IP header matches."""
        return self.clientId

    def setClientId(self, value: Optional[PositiveInteger]) -> "SomeipProtocolRule":
        """
        Filter for SOME/IP messages in which the clientId in the SOME/IP header matches.
        A None value is a no-op and does not overwrite an existing clientId.
        """
        if value is not None:
            self.clientId = value
        return self

    def getLengthVerification(self) -> Optional[Boolean]:
        """Defines whether length verification is performed or not."""
        return self.lengthVerification

    def setLengthVerification(self, value: Optional[Boolean]) -> "SomeipProtocolRule":
        """
        Defines whether length verification is performed or not.
        A None value is a no-op and does not overwrite an existing lengthVerification.
        """
        if value is not None:
            self.lengthVerification = value
        return self

    def getMajorVersion(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP messages in which the majorVersion in the SOME/IP header matches."""
        return self.majorVersion

    def setMajorVersion(self, value: Optional[PositiveInteger]) -> "SomeipProtocolRule":
        """
        Filter for SOME/IP messages in which the majorVersion in the SOME/IP header matches.
        A None value is a no-op and does not overwrite an existing majorVersion.
        """
        if value is not None:
            self.majorVersion = value
        return self

    def getMessageType(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP messages in which the messageType in the SOME/IP header matches."""
        return self.messageType

    def setMessageType(self, value: Optional[PositiveInteger]) -> "SomeipProtocolRule":
        """
        Filter for SOME/IP messages in which the messageType in the SOME/IP header matches.
        A None value is a no-op and does not overwrite an existing messageType.
        """
        if value is not None:
            self.messageType = value
        return self

    def getMethodId(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP messages in which the methodId in the SOME/IP header matches."""
        return self.methodId

    def setMethodId(self, value: Optional[PositiveInteger]) -> "SomeipProtocolRule":
        """
        Filter for SOME/IP messages in which the methodId in the SOME/IP header matches.
        A None value is a no-op and does not overwrite an existing methodId.
        """
        if value is not None:
            self.methodId = value
        return self

    def getProtocolVersion(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP messages in which the protocolVersion in the SOME/IP header matches."""
        return self.protocolVersion

    def setProtocolVersion(self, value: Optional[PositiveInteger]) -> "SomeipProtocolRule":
        """
        Filter for SOME/IP messages in which the protocolVersion in the SOME/IP header matches.
        A None value is a no-op and does not overwrite an existing protocolVersion.
        """
        if value is not None:
            self.protocolVersion = value
        return self

    def getReturnCode(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP messages in which the returnCode in the SOME/IP header matches."""
        return self.returnCode

    def setReturnCode(self, value: Optional[PositiveInteger]) -> "SomeipProtocolRule":
        """
        Filter for SOME/IP messages in which the returnCode in the SOME/IP header matches.
        A None value is a no-op and does not overwrite an existing returnCode.
        """
        if value is not None:
            self.returnCode = value
        return self

    def getServiceInterfaceId(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP messages in which the serviceInterfaceId in the SOME/IP header matches."""
        return self.serviceInterfaceId

    def setServiceInterfaceId(self, value: Optional[PositiveInteger]) -> "SomeipProtocolRule":
        """
        Filter for SOME/IP messages in which the serviceInterfaceId in the SOME/IP header matches.
        A None value is a no-op and does not overwrite an existing serviceInterfaceId.
        """
        if value is not None:
            self.serviceInterfaceId = value
        return self


class SomeipSdRule(ARObject):
    """Configuration of SOME/IP Service Discovery firewall rules"""

    # SomeipSdRule method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.115, p.723
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getEntryType             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setEntryType             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getEventGroupId          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setEventGroupId          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMaxMajorVersion       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setMaxMajorVersion       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMaxMinorVersion       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setMaxMinorVersion       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMinMajorVersion       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setMinMajorVersion       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMinMinorVersion       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setMinMinorVersion       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getServiceInstanceId     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setServiceInstanceId     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getServiceInterfaceId    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setServiceInterfaceId    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # Filter for SOME/IP SD messages in which the entryType in the SOME/IP header matches.
        self.entryType: Optional[PositiveInteger] = None

        # Filter for SOME/IP SD messages in which the eventGroupId in the SOME/IP header matches.
        self.eventGroupId: Optional[PositiveInteger] = None

        # Filter for SOME/IP SD messages in which the MajorVersion in the SOME/IP header is smaller or equal than maxMajorVersion.
        self.maxMajorVersion: Optional[PositiveInteger] = None

        # Filter for SOME/IP SD messages in which the MinorVersion in the SOME/IP header is smaller or equal than maxMinorVersion.
        self.maxMinorVersion: Optional[PositiveInteger] = None

        # Filter for SOME/IP SD messages in which the MajorVersion in the SOME/IP header is greater or equal than minMajorVersion.
        self.minMajorVersion: Optional[PositiveInteger] = None

        # Filter for SOME/IP SD messages in which the MinorVersion in the SOME/IP header is greater or equal than minMinorVersion.
        self.minMinorVersion: Optional[PositiveInteger] = None

        # Filter for SOME/IP SD messages in which the serviceInstanceId in the SOME/IP header matches.
        self.serviceInstanceId: Optional[PositiveInteger] = None

        # Filter for SOME/IP SD messages in which the serviceInterfaceId in the SOME/IP header matches.
        self.serviceInterfaceId: Optional[PositiveInteger] = None

    def getEntryType(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP SD messages in which the entryType in the SOME/IP header matches."""
        return self.entryType

    def setEntryType(self, value: Optional[PositiveInteger]) -> "SomeipSdRule":
        """
        Filter for SOME/IP SD messages in which the entryType in the SOME/IP header matches.
        A None value is a no-op and does not overwrite an existing entryType.
        """
        if value is not None:
            self.entryType = value
        return self

    def getEventGroupId(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP SD messages in which the eventGroupId in the SOME/IP header matches."""
        return self.eventGroupId

    def setEventGroupId(self, value: Optional[PositiveInteger]) -> "SomeipSdRule":
        """
        Filter for SOME/IP SD messages in which the eventGroupId in the SOME/IP header matches.
        A None value is a no-op and does not overwrite an existing eventGroupId.
        """
        if value is not None:
            self.eventGroupId = value
        return self

    def getMaxMajorVersion(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP SD messages in which the MajorVersion in the SOME/IP header is smaller or equal than maxMajorVersion."""
        return self.maxMajorVersion

    def setMaxMajorVersion(self, value: Optional[PositiveInteger]) -> "SomeipSdRule":
        """
        Filter for SOME/IP SD messages in which the MajorVersion in the SOME/IP header is smaller or equal than maxMajorVersion.
        A None value is a no-op and does not overwrite an existing maxMajorVersion.
        """
        if value is not None:
            self.maxMajorVersion = value
        return self

    def getMaxMinorVersion(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP SD messages in which the MinorVersion in the SOME/IP header is smaller or equal than maxMinorVersion."""
        return self.maxMinorVersion

    def setMaxMinorVersion(self, value: Optional[PositiveInteger]) -> "SomeipSdRule":
        """
        Filter for SOME/IP SD messages in which the MinorVersion in the SOME/IP header is smaller or equal than maxMinorVersion.
        A None value is a no-op and does not overwrite an existing maxMinorVersion.
        """
        if value is not None:
            self.maxMinorVersion = value
        return self

    def getMinMajorVersion(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP SD messages in which the MajorVersion in the SOME/IP header is greater or equal than minMajorVersion."""
        return self.minMajorVersion

    def setMinMajorVersion(self, value: Optional[PositiveInteger]) -> "SomeipSdRule":
        """
        Filter for SOME/IP SD messages in which the MajorVersion in the SOME/IP header is greater or equal than minMajorVersion.
        A None value is a no-op and does not overwrite an existing minMajorVersion.
        """
        if value is not None:
            self.minMajorVersion = value
        return self

    def getMinMinorVersion(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP SD messages in which the MinorVersion in the SOME/IP header is greater or equal than minMinorVersion."""
        return self.minMinorVersion

    def setMinMinorVersion(self, value: Optional[PositiveInteger]) -> "SomeipSdRule":
        """
        Filter for SOME/IP SD messages in which the MinorVersion in the SOME/IP header is greater or equal than minMinorVersion.
        A None value is a no-op and does not overwrite an existing minMinorVersion.
        """
        if value is not None:
            self.minMinorVersion = value
        return self

    def getServiceInstanceId(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP SD messages in which the serviceInstanceId in the SOME/IP header matches."""
        return self.serviceInstanceId

    def setServiceInstanceId(self, value: Optional[PositiveInteger]) -> "SomeipSdRule":
        """
        Filter for SOME/IP SD messages in which the serviceInstanceId in the SOME/IP header matches.
        A None value is a no-op and does not overwrite an existing serviceInstanceId.
        """
        if value is not None:
            self.serviceInstanceId = value
        return self

    def getServiceInterfaceId(self) -> Optional[PositiveInteger]:
        """Filter for SOME/IP SD messages in which the serviceInterfaceId in the SOME/IP header matches."""
        return self.serviceInterfaceId

    def setServiceInterfaceId(self, value: Optional[PositiveInteger]) -> "SomeipSdRule":
        """
        Filter for SOME/IP SD messages in which the serviceInterfaceId in the SOME/IP header matches.
        A None value is a no-op and does not overwrite an existing serviceInterfaceId.
        """
        if value is not None:
            self.serviceInterfaceId = value
        return self


class TransportLayerRule(ARObject):
    """Configuration of filter rules on Transport Layer level."""

    # TransportLayerRule method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.109, p.720
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # (abstract class: the TRANSPORT-LAYER-RULE group has no own complexType; the
    #  5 group members below are inherited by the concrete subtypes TcpRule/UdpRule
    #  per the XSD group composition; the class stays instantiable as the bare
    #  TRANSPORT-LAYER-RULE aggregation placeholder in read/writeFirewallRule)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getChecksumVerification       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setChecksumVerification       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMaxDestinationPortNumber   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setMaxDestinationPortNumber   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMaxSourcePortNumber        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setMaxSourcePortNumber        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMinDestinationPortNumber   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setMinDestinationPortNumber   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMinSourcePortNumber        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setMinSourcePortNumber        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # Defines whether checksum verification is performed or not.
        self.checksumVerification: Optional[Boolean] = None

        # Filter to match packets with the maximum destination UDP/TCP port number.
        self.maxDestinationPortNumber: Optional[PositiveInteger] = None

        # Filter to match packets with the maximum source UDP/ TCP port number.
        self.maxSourcePortNumber: Optional[PositiveInteger] = None

        # Filter to match packets with the minimum destination UDP/TCP port number.
        self.minDestinationPortNumber: Optional[PositiveInteger] = None

        # Filter to match packets with the minimum source UDP/ TCP port number.
        self.minSourcePortNumber: Optional[PositiveInteger] = None

    def getChecksumVerification(self) -> Optional[Boolean]:
        """Defines whether checksum verification is performed or not."""
        return self.checksumVerification

    def setChecksumVerification(self, value: Optional[Boolean]) -> "TransportLayerRule":
        """
        Defines whether checksum verification is performed or not.
        A None value is a no-op and does not overwrite an existing checksumVerification.
        """
        if value is not None:
            self.checksumVerification = value
        return self

    def getMaxDestinationPortNumber(self) -> Optional[PositiveInteger]:
        """Filter to match packets with the maximum destination UDP/TCP port number."""
        return self.maxDestinationPortNumber

    def setMaxDestinationPortNumber(self, value: Optional[PositiveInteger]) -> "TransportLayerRule":
        """
        Filter to match packets with the maximum destination UDP/TCP port number.
        A None value is a no-op and does not overwrite an existing maxDestinationPortNumber.
        """
        if value is not None:
            self.maxDestinationPortNumber = value
        return self

    def getMaxSourcePortNumber(self) -> Optional[PositiveInteger]:
        """Filter to match packets with the maximum source UDP/ TCP port number."""
        return self.maxSourcePortNumber

    def setMaxSourcePortNumber(self, value: Optional[PositiveInteger]) -> "TransportLayerRule":
        """
        Filter to match packets with the maximum source UDP/ TCP port number.
        A None value is a no-op and does not overwrite an existing maxSourcePortNumber.
        """
        if value is not None:
            self.maxSourcePortNumber = value
        return self

    def getMinDestinationPortNumber(self) -> Optional[PositiveInteger]:
        """Filter to match packets with the minimum destination UDP/TCP port number."""
        return self.minDestinationPortNumber

    def setMinDestinationPortNumber(self, value: Optional[PositiveInteger]) -> "TransportLayerRule":
        """
        Filter to match packets with the minimum destination UDP/TCP port number.
        A None value is a no-op and does not overwrite an existing minDestinationPortNumber.
        """
        if value is not None:
            self.minDestinationPortNumber = value
        return self

    def getMinSourcePortNumber(self) -> Optional[PositiveInteger]:
        """Filter to match packets with the minimum source UDP/ TCP port number."""
        return self.minSourcePortNumber

    def setMinSourcePortNumber(self, value: Optional[PositiveInteger]) -> "TransportLayerRule":
        """
        Filter to match packets with the minimum source UDP/ TCP port number.
        A None value is a no-op and does not overwrite an existing minSourcePortNumber.
        """
        if value is not None:
            self.minSourcePortNumber = value
        return self


class TcpRule(TransportLayerRule):
    """Configuration of TCP filter rules."""

    # TcpRule method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.111, p.721
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getNumberOfParallelTcpSessions    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setNumberOfParallelTcpSessions    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getStateManagementBasedOnTcpFlags [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setStateManagementBasedOnTcpFlags [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getTimeoutCheck                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setTimeoutCheck                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # This attribute defines the maximal number of TCP Sessions that are allowed to be established.
        self.numberOfParallelTcpSessions: Optional[PositiveInteger] = None

        # This attribute defines whether the StateManagement is based on TCP flags or not.
        self.stateManagementBasedOnTcpFlags: Optional[Boolean] = None

        # This attribute defines the TCP Session timeout in seconds
        self.timeoutCheck: Optional[PositiveInteger] = None

    def getNumberOfParallelTcpSessions(self) -> Optional[PositiveInteger]:
        """This attribute defines the maximal number of TCP Sessions that are allowed to be established."""
        return self.numberOfParallelTcpSessions

    def setNumberOfParallelTcpSessions(self, value: Optional[PositiveInteger]) -> "TcpRule":
        """
        This attribute defines the maximal number of TCP Sessions that are allowed to be established.
        A None value is a no-op and does not overwrite an existing numberOfParallelTcpSessions.
        """
        if value is not None:
            self.numberOfParallelTcpSessions = value
        return self

    def getStateManagementBasedOnTcpFlags(self) -> Optional[Boolean]:
        """This attribute defines whether the StateManagement is based on TCP flags or not."""
        return self.stateManagementBasedOnTcpFlags

    def setStateManagementBasedOnTcpFlags(self, value: Optional[Boolean]) -> "TcpRule":
        """
        This attribute defines whether the StateManagement is based on TCP flags or not.
        A None value is a no-op and does not overwrite an existing stateManagementBasedOnTcpFlags.
        """
        if value is not None:
            self.stateManagementBasedOnTcpFlags = value
        return self

    def getTimeoutCheck(self) -> Optional[PositiveInteger]:
        """This attribute defines the TCP Session timeout in seconds"""
        return self.timeoutCheck

    def setTimeoutCheck(self, value: Optional[PositiveInteger]) -> "TcpRule":
        """
        This attribute defines the TCP Session timeout in seconds
        A None value is a no-op and does not overwrite an existing timeoutCheck.
        """
        if value is not None:
            self.timeoutCheck = value
        return self


class UdpRule(TransportLayerRule):
    """Configuration of UDP filter rules."""

    # UdpRule method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.110, p.721
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # (class owns no own attributes — the UDP-RULE group is an empty sequence; the
    #  5 TRANSPORT-LAYER-RULE members are inherited from TransportLayerRule and
    #  carry no rows here, their reader/writer lives in the base helpers)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()


class DataLinkLayerRule(ARObject):
    """Configuration of filter rules on the DataLink layer"""

    # DataLinkLayerRule method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.104, p.717
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getDestinationMacAddress        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDestinationMacAddress        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getDestinationMacAddressMask    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDestinationMacAddressMask    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getEtherType                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setEtherType                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getSourceMacAddress             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setSourceMacAddress             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getSourceMacAddressMask         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setSourceMacAddressMask         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getVlanId                       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setVlanId                       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getVlanPriority                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setVlanPriority                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # Filter to match packets with the destination MAC address.
        self.destinationMacAddress: Optional[MacAddressString] = None

        # Filter to match packets with the destination MAC address range. The destinationMacAddress with the destinationMacAddressMask defines the MAC address range.
        self.destinationMacAddressMask: Optional[MacAddressString] = None

        # Filter to match packets based on the EtherType field in the Ethernet frame. The EtherType is used to indicate which protocol is encapsulated in the payload of the frame.
        self.etherType: Optional[PositiveInteger] = None

        # Filter to match packets with the source MAC address.
        self.sourceMacAddress: Optional[MacAddressString] = None

        # Filter to match packets with the source MAC address range. The sourceMacAddress with the sourceMacAddressMask defines the MAC address range.
        self.sourceMacAddressMask: Optional[MacAddressString] = None

        # Filter of packets with a specific VlanId.
        self.vlanId: Optional[PositiveInteger] = None

        # Filter of packets with a specific Vlan priority.
        self.vlanPriority: Optional[PositiveInteger] = None

    def getDestinationMacAddress(self) -> Optional[MacAddressString]:
        """Filter to match packets with the destination MAC address."""
        return self.destinationMacAddress

    def setDestinationMacAddress(self, value: Optional[MacAddressString]) -> "DataLinkLayerRule":
        """
        Filter to match packets with the destination MAC address.
        A None value is a no-op and does not overwrite an existing destinationMacAddress.
        """
        if value is not None:
            self.destinationMacAddress = value
        return self

    def getDestinationMacAddressMask(self) -> Optional[MacAddressString]:
        """Filter to match packets with the destination MAC address range. The destinationMacAddress with the destinationMacAddressMask defines the MAC address range."""
        return self.destinationMacAddressMask

    def setDestinationMacAddressMask(self, value: Optional[MacAddressString]) -> "DataLinkLayerRule":
        """
        Filter to match packets with the destination MAC address range. The destinationMacAddress with the destinationMacAddressMask defines the MAC address range.
        A None value is a no-op and does not overwrite an existing destinationMacAddressMask.
        """
        if value is not None:
            self.destinationMacAddressMask = value
        return self

    def getEtherType(self) -> Optional[PositiveInteger]:
        """Filter to match packets based on the EtherType field in the Ethernet frame. The EtherType is used to indicate which protocol is encapsulated in the payload of the frame."""
        return self.etherType

    def setEtherType(self, value: Optional[PositiveInteger]) -> "DataLinkLayerRule":
        """
        Filter to match packets based on the EtherType field in the Ethernet frame. The EtherType is used to indicate which protocol is encapsulated in the payload of the frame.
        A None value is a no-op and does not overwrite an existing etherType.
        """
        if value is not None:
            self.etherType = value
        return self

    def getSourceMacAddress(self) -> Optional[MacAddressString]:
        """Filter to match packets with the source MAC address."""
        return self.sourceMacAddress

    def setSourceMacAddress(self, value: Optional[MacAddressString]) -> "DataLinkLayerRule":
        """
        Filter to match packets with the source MAC address.
        A None value is a no-op and does not overwrite an existing sourceMacAddress.
        """
        if value is not None:
            self.sourceMacAddress = value
        return self

    def getSourceMacAddressMask(self) -> Optional[MacAddressString]:
        """Filter to match packets with the source MAC address range. The sourceMacAddress with the sourceMacAddressMask defines the MAC address range."""
        return self.sourceMacAddressMask

    def setSourceMacAddressMask(self, value: Optional[MacAddressString]) -> "DataLinkLayerRule":
        """
        Filter to match packets with the source MAC address range. The sourceMacAddress with the sourceMacAddressMask defines the MAC address range.
        A None value is a no-op and does not overwrite an existing sourceMacAddressMask.
        """
        if value is not None:
            self.sourceMacAddressMask = value
        return self

    def getVlanId(self) -> Optional[PositiveInteger]:
        """Filter of packets with a specific VlanId."""
        return self.vlanId

    def setVlanId(self, value: Optional[PositiveInteger]) -> "DataLinkLayerRule":
        """
        Filter of packets with a specific VlanId.
        A None value is a no-op and does not overwrite an existing vlanId.
        """
        if value is not None:
            self.vlanId = value
        return self

    def getVlanPriority(self) -> Optional[PositiveInteger]:
        """Filter of packets with a specific Vlan priority."""
        return self.vlanPriority

    def setVlanPriority(self, value: Optional[PositiveInteger]) -> "DataLinkLayerRule":
        """
        Filter of packets with a specific Vlan priority.
        A None value is a no-op and does not overwrite an existing vlanPriority.
        """
        if value is not None:
            self.vlanPriority = value
        return self


class DdsRule(ARObject):
    """Configuration of a DDS firewall rule"""

    # DdsRule method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.117, p.726
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getAppId                     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setAppId                     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getHostId                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setHostId                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getInstanceId                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setInstanceId                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMajorProtocolVersion      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setMajorProtocolVersion      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMinorProtocolVersion      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setMinorProtocolVersion      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getProductId                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setProductId                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getReaderEntityId            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setReaderEntityId            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getSubmessageType            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setSubmessageType            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getVendorId                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setVendorId                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getWriterEntityId            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setWriterEntityId            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # Filter for DDSI-RTPS messages in which the appId in the DDSI-RTPS header and the INFO_DST (0x0E) submessage matches.
        self.appId: Optional[PositiveInteger] = None

        # Filter for DDSI-RTPS messages in which the hostId in the DDSI-RTPS header and the INFO_DST (0x0E) submessage matches.
        self.hostId: Optional[PositiveInteger] = None

        # Filter for DDSI-RTPS messages in which the instanceId in the DDSI-RTPS header and the INFO_DST (0x0E) submessage matches.
        self.instanceId: Optional[PositiveInteger] = None

        # Filter for DDSI-RTPS messages in which the majorProtocolVersion in the DDSI-RTPS header matches.
        self.majorProtocolVersion: Optional[PositiveInteger] = None

        # Filter for DDSI-RTPS messages in which the minorProtocolVersion in the DDSI-RTPS header matches.
        self.minorProtocolVersion: Optional[PositiveInteger] = None

        # Filter for DDSI-RTPS messages in which the productId in the DDSI-RTPS header matches.
        self.productId: Optional[PositiveInteger] = None

        # Filter for DDSI-RTPS messages in which the readerEntityID in a DDSI-RTPS submessage matches
        self.readerEntityId: Optional[PositiveInteger] = None

        # Defines the allowed submessage type in the DDSI-RTPS message
        self.submessageType: Optional[PositiveInteger] = None

        # Filter for DDSI-RTPS messages in which the vendorId in the DDSI-RTPS header matches.
        self.vendorId: Optional[PositiveInteger] = None

        # Filter for DDSI-RTPS messages in which the writerEntityID in a DDSI-RTPS submessage matches
        self.writerEntityId: Optional[PositiveInteger] = None

    def getAppId(self) -> Optional[PositiveInteger]:
        """Filter for DDSI-RTPS messages in which the appId in the DDSI-RTPS header and the INFO_DST (0x0E) submessage matches."""
        return self.appId

    def setAppId(self, value: Optional[PositiveInteger]) -> "DdsRule":
        """
        Filter for DDSI-RTPS messages in which the appId in the DDSI-RTPS header and the INFO_DST (0x0E) submessage matches.
        A None value is a no-op and does not overwrite an existing appId.
        """
        if value is not None:
            self.appId = value
        return self

    def getHostId(self) -> Optional[PositiveInteger]:
        """Filter for DDSI-RTPS messages in which the hostId in the DDSI-RTPS header and the INFO_DST (0x0E) submessage matches."""
        return self.hostId

    def setHostId(self, value: Optional[PositiveInteger]) -> "DdsRule":
        """
        Filter for DDSI-RTPS messages in which the hostId in the DDSI-RTPS header and the INFO_DST (0x0E) submessage matches.
        A None value is a no-op and does not overwrite an existing hostId.
        """
        if value is not None:
            self.hostId = value
        return self

    def getInstanceId(self) -> Optional[PositiveInteger]:
        """Filter for DDSI-RTPS messages in which the instanceId in the DDSI-RTPS header and the INFO_DST (0x0E) submessage matches."""
        return self.instanceId

    def setInstanceId(self, value: Optional[PositiveInteger]) -> "DdsRule":
        """
        Filter for DDSI-RTPS messages in which the instanceId in the DDSI-RTPS header and the INFO_DST (0x0E) submessage matches.
        A None value is a no-op and does not overwrite an existing instanceId.
        """
        if value is not None:
            self.instanceId = value
        return self

    def getMajorProtocolVersion(self) -> Optional[PositiveInteger]:
        """Filter for DDSI-RTPS messages in which the majorProtocolVersion in the DDSI-RTPS header matches."""
        return self.majorProtocolVersion

    def setMajorProtocolVersion(self, value: Optional[PositiveInteger]) -> "DdsRule":
        """
        Filter for DDSI-RTPS messages in which the majorProtocolVersion in the DDSI-RTPS header matches.
        A None value is a no-op and does not overwrite an existing majorProtocolVersion.
        """
        if value is not None:
            self.majorProtocolVersion = value
        return self

    def getMinorProtocolVersion(self) -> Optional[PositiveInteger]:
        """Filter for DDSI-RTPS messages in which the minorProtocolVersion in the DDSI-RTPS header matches."""
        return self.minorProtocolVersion

    def setMinorProtocolVersion(self, value: Optional[PositiveInteger]) -> "DdsRule":
        """
        Filter for DDSI-RTPS messages in which the minorProtocolVersion in the DDSI-RTPS header matches.
        A None value is a no-op and does not overwrite an existing minorProtocolVersion.
        """
        if value is not None:
            self.minorProtocolVersion = value
        return self

    def getProductId(self) -> Optional[PositiveInteger]:
        """Filter for DDSI-RTPS messages in which the productId in the DDSI-RTPS header matches."""
        return self.productId

    def setProductId(self, value: Optional[PositiveInteger]) -> "DdsRule":
        """
        Filter for DDSI-RTPS messages in which the productId in the DDSI-RTPS header matches.
        A None value is a no-op and does not overwrite an existing productId.
        """
        if value is not None:
            self.productId = value
        return self

    def getReaderEntityId(self) -> Optional[PositiveInteger]:
        """Filter for DDSI-RTPS messages in which the readerEntityID in a DDSI-RTPS submessage matches"""
        return self.readerEntityId

    def setReaderEntityId(self, value: Optional[PositiveInteger]) -> "DdsRule":
        """
        Filter for DDSI-RTPS messages in which the readerEntityID in a DDSI-RTPS submessage matches
        A None value is a no-op and does not overwrite an existing readerEntityId.
        """
        if value is not None:
            self.readerEntityId = value
        return self

    def getSubmessageType(self) -> Optional[PositiveInteger]:
        """Defines the allowed submessage type in the DDSI-RTPS message"""
        return self.submessageType

    def setSubmessageType(self, value: Optional[PositiveInteger]) -> "DdsRule":
        """
        Defines the allowed submessage type in the DDSI-RTPS message
        A None value is a no-op and does not overwrite an existing submessageType.
        """
        if value is not None:
            self.submessageType = value
        return self

    def getVendorId(self) -> Optional[PositiveInteger]:
        """Filter for DDSI-RTPS messages in which the vendorId in the DDSI-RTPS header matches."""
        return self.vendorId

    def setVendorId(self, value: Optional[PositiveInteger]) -> "DdsRule":
        """
        Filter for DDSI-RTPS messages in which the vendorId in the DDSI-RTPS header matches.
        A None value is a no-op and does not overwrite an existing vendorId.
        """
        if value is not None:
            self.vendorId = value
        return self

    def getWriterEntityId(self) -> Optional[PositiveInteger]:
        """Filter for DDSI-RTPS messages in which the writerEntityID in a DDSI-RTPS submessage matches"""
        return self.writerEntityId

    def setWriterEntityId(self, value: Optional[PositiveInteger]) -> "DdsRule":
        """
        Filter for DDSI-RTPS messages in which the writerEntityID in a DDSI-RTPS submessage matches
        A None value is a no-op and does not overwrite an existing writerEntityId.
        """
        if value is not None:
            self.writerEntityId = value
        return self


class FirewallRule(ARElement):
    """Firewall Rule that defines the control information in individual packets. Tags: atp.recommendedPackage=FirewallRules"""

    # FirewallRule method parity checklist:
    # Spec: R26-11/AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.101, p.715
    # Spec verified: R26-11
    # Releases: R22-11 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getBucketSize                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setBucketSize                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getDataLinkLayerRule         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDataLinkLayerRule         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getDdsRule                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDdsRule                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getDoIpRule                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setDoIpRule                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getNetworkLayerRule          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setNetworkLayerRule          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] addPayloadBytePatternRule    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getPayloadBytePatternRules   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] getRefillAmount              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setRefillAmount              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getSomeipRule                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setSomeipRule                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getSomeipSdRule              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setSomeipSdRule              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getTransportLayerRule        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setTransportLayerRule        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self, parent, short_name: str):
        super().__init__(parent, short_name)

        # This attribute defines the capacity of the queue for rate limitation (leaky-bucket Algorithm).
        self.bucketSize: Optional[PositiveInteger] = None

        # Configuration of rules on the Data Link Layer Tags: atp.Splitkey=dataLinkLayerRule
        self.dataLinkLayerRule: Optional[DataLinkLayerRule] = None

        # Configuration of firewall rules for DDS. Tags: atp.Splitkey=ddsRule
        self.ddsRule: Optional[DdsRule] = None

        # Configuration of firewall rules for DoIP messages Tags: atp.Splitkey=doIpRule
        self.doIpRule: Optional[DoIpRule] = None

        # Configuration of rules on the Network Layer Tags: atp.Splitkey=networkLayerRule
        self.networkLayerRule: Optional[NetworkLayerRule] = None

        # Configuration of generic firewall rules Tags: atp.Splitkey=payloadBytePatternRule
        self.payloadBytePatternRules: List[PayloadBytePatternRule] = []

        # This attribute defines the output rate that describes how many packets leave the queue per second (leaky-bucket Algorithm).
        self.refillAmount: Optional[PositiveInteger] = None

        # Configuration of firewall rules for SOME/IP messages Tags: atp.Splitkey=someipRule
        self.someipRule: Optional[SomeipProtocolRule] = None

        # Configuration of firewall rules for SOME/IP Service Discovery messages Tags: atp.Splitkey=someipSdRule
        self.someipSdRule: Optional[SomeipSdRule] = None

        # Configuration of rules on the Transport Layer Tags: atp.Splitkey=transportLayerRule
        self.transportLayerRule: Optional[TransportLayerRule] = None

    def getBucketSize(self) -> Optional[PositiveInteger]:
        """This attribute defines the capacity of the queue for rate limitation (leaky-bucket Algorithm)."""
        return self.bucketSize

    def setBucketSize(self, value: Optional[PositiveInteger]) -> "FirewallRule":
        """
        This attribute defines the capacity of the queue for rate limitation (leaky-bucket Algorithm).
        A None value is a no-op and does not overwrite an existing bucketSize.
        """
        if value is not None:
            self.bucketSize = value
        return self

    def getDataLinkLayerRule(self) -> Optional[DataLinkLayerRule]:
        """Configuration of rules on the Data Link Layer Tags: atp.Splitkey=dataLinkLayerRule"""
        return self.dataLinkLayerRule

    def setDataLinkLayerRule(self, value: Optional[DataLinkLayerRule]) -> "FirewallRule":
        """
        Configuration of rules on the Data Link Layer Tags: atp.Splitkey=dataLinkLayerRule
        A None value is a no-op and does not overwrite an existing dataLinkLayerRule.
        """
        if value is not None:
            self.dataLinkLayerRule = value
        return self

    def getDdsRule(self) -> Optional[DdsRule]:
        """Configuration of firewall rules for DDS. Tags: atp.Splitkey=ddsRule"""
        return self.ddsRule

    def setDdsRule(self, value: Optional[DdsRule]) -> "FirewallRule":
        """
        Configuration of firewall rules for DDS. Tags: atp.Splitkey=ddsRule
        A None value is a no-op and does not overwrite an existing ddsRule.
        """
        if value is not None:
            self.ddsRule = value
        return self

    def getDoIpRule(self) -> Optional[DoIpRule]:
        """Configuration of firewall rules for DoIP messages Tags: atp.Splitkey=doIpRule"""
        return self.doIpRule

    def setDoIpRule(self, value: Optional[DoIpRule]) -> "FirewallRule":
        """
        Configuration of firewall rules for DoIP messages Tags: atp.Splitkey=doIpRule
        A None value is a no-op and does not overwrite an existing doIpRule.
        """
        if value is not None:
            self.doIpRule = value
        return self

    def getNetworkLayerRule(self) -> Optional[NetworkLayerRule]:
        """Configuration of rules on the Network Layer Tags: atp.Splitkey=networkLayerRule"""
        return self.networkLayerRule

    def setNetworkLayerRule(self, value: Optional[NetworkLayerRule]) -> "FirewallRule":
        """
        Configuration of rules on the Network Layer Tags: atp.Splitkey=networkLayerRule
        A None value is a no-op and does not overwrite an existing networkLayerRule.
        """
        if value is not None:
            self.networkLayerRule = value
        return self

    def addPayloadBytePatternRule(self, value: Optional[PayloadBytePatternRule]) -> "FirewallRule":
        """
        Configuration of generic firewall rules Tags: atp.Splitkey=payloadBytePatternRule
        A None value is a no-op and does not overwrite an existing payloadBytePatternRule.
        """
        if value is not None:
            self.payloadBytePatternRules.append(value)
        return self

    def getPayloadBytePatternRules(self) -> List[PayloadBytePatternRule]:
        """Configuration of generic firewall rules Tags: atp.Splitkey=payloadBytePatternRule"""
        return self.payloadBytePatternRules

    def getRefillAmount(self) -> Optional[PositiveInteger]:
        """This attribute defines the output rate that describes how many packets leave the queue per second (leaky-bucket Algorithm)."""
        return self.refillAmount

    def setRefillAmount(self, value: Optional[PositiveInteger]) -> "FirewallRule":
        """
        This attribute defines the output rate that describes how many packets leave the queue per second (leaky-bucket Algorithm).
        A None value is a no-op and does not overwrite an existing refillAmount.
        """
        if value is not None:
            self.refillAmount = value
        return self

    def getSomeipRule(self) -> Optional[SomeipProtocolRule]:
        """Configuration of firewall rules for SOME/IP messages Tags: atp.Splitkey=someipRule"""
        return self.someipRule

    def setSomeipRule(self, value: Optional[SomeipProtocolRule]) -> "FirewallRule":
        """
        Configuration of firewall rules for SOME/IP messages Tags: atp.Splitkey=someipRule
        A None value is a no-op and does not overwrite an existing someipRule.
        """
        if value is not None:
            self.someipRule = value
        return self

    def getSomeipSdRule(self) -> Optional[SomeipSdRule]:
        """Configuration of firewall rules for SOME/IP Service Discovery messages Tags: atp.Splitkey=someipSdRule"""
        return self.someipSdRule

    def setSomeipSdRule(self, value: Optional[SomeipSdRule]) -> "FirewallRule":
        """
        Configuration of firewall rules for SOME/IP Service Discovery messages Tags: atp.Splitkey=someipSdRule
        A None value is a no-op and does not overwrite an existing someipSdRule.
        """
        if value is not None:
            self.someipSdRule = value
        return self

    def getTransportLayerRule(self) -> Optional[TransportLayerRule]:
        """Configuration of rules on the Transport Layer Tags: atp.Splitkey=transportLayerRule"""
        return self.transportLayerRule

    def setTransportLayerRule(self, value: Optional[TransportLayerRule]) -> "FirewallRule":
        """
        Configuration of rules on the Transport Layer Tags: atp.Splitkey=transportLayerRule
        A None value is a no-op and does not overwrite an existing transportLayerRule.
        """
        if value is not None:
            self.transportLayerRule = value
        return self


class FirewallActionEnum(AREnum):
    """List of actions that the Firewall is able to perform."""

    # FirewallActionEnum method parity checklist:
    # Spec: AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 12.103, p.716
    # Spec verified: R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11

    # Firewall allows the communication Tags: atp.EnumerationLiteralIndex=1
    # Active PDF literal (R26-11 Table 12.103 / R22-11 Table 10.104); XSD R23-11 marks it atp.Status="candidate"
    ALLOW = "ALLOW"

    # Firewall blocks the communication Tags: atp.EnumerationLiteralIndex=0
    # Active PDF literal (R26-11 Table 12.103 / R22-11 Table 10.104); XSD R23-11 marks it atp.Status="candidate"
    BLOCK = "BLOCK"

    def __init__(self):
        super().__init__(
            (
                FirewallActionEnum.ALLOW,
                FirewallActionEnum.BLOCK,
            )
        )


class FirewallRuleProps(ARObject):
    """Firewall rule that is defined by an action that is performed if the referenced pattern matches."""

    # FirewallRuleProps method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.235, p.584 (R23-11)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] getAction                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setAction                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addMatchingEgressRuleRef     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getMatchingEgressRuleRefs    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addMatchingIngressRuleRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getMatchingIngressRuleRefs   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Action that is performed by the firewall if the matching Rule is fulfilled.
        self.action: Optional[FirewallActionEnum] = None

        # This element defines an egress rule expression against which the network traffic is matched.
        self.matchingEgressRuleRefs: List[RefType] = []

        # This element defines an ingress rule expression against which the network traffic is matched.
        self.matchingIngressRuleRefs: List[RefType] = []

    def getAction(self) -> Optional[FirewallActionEnum]:
        """
        Action that is performed by the firewall if the matching Rule is fulfilled.
        """
        return self.action

    def setAction(self, value: Optional[FirewallActionEnum]):
        """
        Sets the action value.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.action = value
        return self

    def addMatchingEgressRuleRef(self, value: RefType):
        """
        This element defines an egress rule expression against which the network traffic is matched.

        Returns:
            self for method chaining
        """
        self.matchingEgressRuleRefs.append(value)
        return self

    def getMatchingEgressRuleRefs(self) -> List[RefType]:
        """
        This element defines an egress rule expression against which the network traffic is matched.
        """
        return self.matchingEgressRuleRefs

    def addMatchingIngressRuleRef(self, value: RefType):
        """
        This element defines an ingress rule expression against which the network traffic is matched.

        Returns:
            self for method chaining
        """
        self.matchingIngressRuleRefs.append(value)
        return self

    def getMatchingIngressRuleRefs(self) -> List[RefType]:
        """
        This element defines an ingress rule expression against which the network traffic is matched.
        """
        return self.matchingIngressRuleRefs


class StateDependentFirewall(ARElement):
    """Firewall rules that are defined in a firewall state Tags: atp.Status=candidate atp.recommendedPackage=StateDependentFirewallRules"""

    # StateDependentFirewall method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.234, p.584
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDefaultAction                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDefaultAction                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addFirewallRuleProps                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getFirewallRuleProps                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addFirewallStateModeDeclarationRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getFirewallStateModeDeclarationRefs [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent, short_name: str):
        super().__init__(parent, short_name)

        # This attribute defines a defaultAction in case that the VehicleMode is not yet set. Tags: atp.Status=candidate
        self.defaultAction: Optional[FirewallActionEnum] = None

        # Collection of firewall rules that apply in the vehicle mode Tags: atp.Status=candidate
        self.firewallRuleProps: List[FirewallRuleProps] = []

        # Reference to firewall states in which the Firewall is active. If one of the referenced ModeDeclarations is the current firewall state then the firewall rule shall be considered as active. Tags: atp.Status=candidate
        self.firewallStateModeDeclarationRefs: List[RefType] = []

    def getDefaultAction(self) -> Optional[FirewallActionEnum]:
        """This attribute defines a defaultAction in case that the VehicleMode is not yet set. Tags: atp.Status=candidate"""
        return self.defaultAction

    def setDefaultAction(self, value: Optional[FirewallActionEnum]) -> "StateDependentFirewall":
        """
        This attribute defines a defaultAction in case that the VehicleMode is not yet set. Tags: atp.Status=candidate
        A None value is a no-op and does not overwrite an existing defaultAction.
        """
        if value is not None:
            self.defaultAction = value
        return self

    def addFirewallRuleProps(self, value: Optional[FirewallRuleProps]) -> "StateDependentFirewall":
        """
        Collection of firewall rules that apply in the vehicle mode Tags: atp.Status=candidate
        A None value is a no-op and does not overwrite an existing firewallRuleProps.
        """
        if value is not None:
            self.firewallRuleProps.append(value)
        return self

    def getFirewallRuleProps(self) -> List[FirewallRuleProps]:
        """Collection of firewall rules that apply in the vehicle mode Tags: atp.Status=candidate"""
        return self.firewallRuleProps

    def addFirewallStateModeDeclarationRef(self, value: Optional[RefType]) -> "StateDependentFirewall":
        """
        Reference to firewall states in which the Firewall is active. If one of the referenced ModeDeclarations is the current firewall state then the firewall rule shall be considered as active. Tags: atp.Status=candidate
        A None value is a no-op and does not overwrite an existing firewallStateModeDeclarationRefs.
        """
        if value is not None:
            self.firewallStateModeDeclarationRefs.append(value)
        return self

    def getFirewallStateModeDeclarationRefs(self) -> List[RefType]:
        """Reference to firewall states in which the Firewall is active. If one of the referenced ModeDeclarations is the current firewall state then the firewall rule shall be considered as active. Tags: atp.Status=candidate"""
        return self.firewallStateModeDeclarationRefs
