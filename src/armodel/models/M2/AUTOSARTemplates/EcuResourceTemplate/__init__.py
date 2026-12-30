"""
This module contains classes for representing AUTOSAR hardware element templates
in the EcuResourceTemplate module.

Hardware elements define the physical components of ECUs including pins, pin groups,
and connections between hardware elements.
"""

from __future__ import annotations


from abc import ABC
from typing import List, Optional
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Integer, RefType, String
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Describable, Identifiable, Referrable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement


class HwDescriptionEntity(Referrable, ABC):
    """
    This meta-class represents the ability to describe a hardware entity.
    """

    # HwDescriptionEntity method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUResourceTemplate.pdf, Table 2.1, p.15
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addHwAttributeValue   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getHwAttributeValues  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addHwCategoryRef      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getHwCategoryRefs     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getHwTypeRef          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setHwTypeRef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent, short_name: str):
        if type(self) is HwDescriptionEntity:
            raise TypeError("HwDescriptionEntity is an abstract class.")
        super().__init__(parent, short_name)

        # This aggregation represents a particular hardware attribute value.
        self.hwAttributeValues: List[HwAttributeValue] = []

        # One of the associations representing one particular category of the hardware entity.
        self.hwCategoryRefs: List[RefType] = []

        # This association is used to assign an optional HwType which contains the common attribute values for all occurences of this HwDescriptionEntity. Note that Hw Types can not be redefined and therefore shall not have a hwType reference.
        self.hwTypeRef: Optional[RefType] = None

    def addHwAttributeValue(self, value: Optional[HwAttributeValue]) -> HwDescriptionEntity:
        """
        This aggregation represents a particular hardware attribute value.

        A None value is a no-op and does not add an hwAttributeValue.
        """
        if value is not None:
            self.hwAttributeValues.append(value)
        return self

    def getHwAttributeValues(self) -> List[HwAttributeValue]:
        """
        This aggregation represents a particular hardware attribute value.
        """
        return self.hwAttributeValues

    def addHwCategoryRef(self, value: Optional[RefType]) -> HwDescriptionEntity:
        """
        One of the associations representing one particular category of the hardware entity.

        A None value is a no-op and does not add an hwCategoryRef.
        """
        if value is not None:
            self.hwCategoryRefs.append(value)
        return self

    def getHwCategoryRefs(self) -> List[RefType]:
        """
        One of the associations representing one particular category of the hardware entity.
        """
        return self.hwCategoryRefs

    def getHwTypeRef(self) -> Optional[RefType]:
        """
        This association is used to assign an optional HwType which contains the common attribute values for all occurences of this HwDescriptionEntity. Note that Hw Types can not be redefined and therefore shall not have a hwType reference.
        """
        return self.hwTypeRef

    def setHwTypeRef(self, value: Optional[RefType]) -> HwDescriptionEntity:
        """
        This association is used to assign an optional HwType which contains the common attribute values for all occurences of this HwDescriptionEntity. Note that Hw Types can not be redefined and therefore shall not have a hwType reference.

        A None value is a no-op and does not overwrite an existing hwTypeRef.
        """
        if value is not None:
            self.hwTypeRef = value
        return self


class HwPin(HwDescriptionEntity, Identifiable, VariationPointCapable):
    """
    This meta-class represents the possibility to describe a hardware pin.
    """

    # HwPin method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUResourceTemplate.pdf, Table 2.7, p.20
    # Spec verified: R23-11
    # Releases: R2.0 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addFunctionName      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getFunctionNames     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setFunctionNames     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getPackagingPinName  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setPackagingPinName  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getPinNumber         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setPinNumber         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent, short_name: str):
        super().__init__(parent, short_name)

        # This attribute describes the function of the pin (e.g. CLK for Clock).
        self.functionNames: List[String] = []

        # This attribute contains the name of the pin according to the packaging of the hardware element (e.g. A03).
        self.packagingPinName: Optional[String] = None

        # This attribute contains the physical pin number.
        self.pinNumber: Optional[Integer] = None

    def addFunctionName(self, value: String) -> HwPin:
        """This attribute describes the function of the pin (e.g. CLK for Clock)."""
        if value not in self.functionNames:
            self.functionNames.append(value)
        return self

    def getFunctionNames(self) -> List[String]:
        """This attribute describes the function of the pin (e.g. CLK for Clock)."""
        return self.functionNames

    def setFunctionNames(self, value: List[String]):
        """This attribute describes the function of the pin (e.g. CLK for Clock). Only sets the value if it is not None."""
        if value is not None:
            self.functionNames = value
        return self

    def getPackagingPinName(self) -> Optional[String]:
        """This attribute contains the name of the pin according to the packaging of the hardware element (e.g. A03)."""
        return self.packagingPinName

    def setPackagingPinName(self, value: String):
        """This attribute contains the name of the pin according to the packaging of the hardware element (e.g. A03). Only sets the value if it is not None."""
        if value is not None:
            self.packagingPinName = value
        return self

    def getPinNumber(self) -> Optional[Integer]:
        """This attribute contains the physical pin number."""
        return self.pinNumber

    def setPinNumber(self, value: Integer):
        """This attribute contains the physical pin number. Only sets the value if it is not None."""
        if value is not None:
            self.pinNumber = value
        return self


class HwPinGroupContent(ARObject):
    """This meta-class specifies a mixture of hwPins and hwPinGroups."""

    # HwPinGroupContent method parity checklist:
    # Spec: R26-11/AUTOSAR_CP_TPS_ECUResourceTemplate.pdf, Table 2.6, p.20
    # Spec verified: R26-11
    # Releases: R4.0.3 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] createHwPin        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getHwPin           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] createHwPinGroup   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getHwPinGroup      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11

    def __init__(self):
        super().__init__()

        # This aggregation represents a hardware pin in a hardware pin group. Stereotypes: atpVariation Tags: vh.latestBindingTime=systemDesignTime xml.roleWrapperElement=false
        self.hwPin: Optional[HwPin] = None

        # This aggregation represents a nested hardware pin group. Stereotypes: atpVariation Tags: vh.latestBindingTime=systemDesignTime xml.roleWrapperElement=false
        self.hwPinGroup: Optional[HwPinGroup] = None

    def createHwPin(self, short_name: str) -> HwPin:
        """This aggregation represents a hardware pin in a hardware pin group. Stereotypes: atpVariation Tags: vh.latestBindingTime=systemDesignTime xml.roleWrapperElement=false"""
        if self.hwPin is not None and self.hwPin.getShortName() == short_name:
            return self.hwPin
        pin = HwPin(self, short_name)
        self.hwPin = pin
        return pin

    def getHwPin(self) -> Optional[HwPin]:
        """This aggregation represents a hardware pin in a hardware pin group. Stereotypes: atpVariation Tags: vh.latestBindingTime=systemDesignTime xml.roleWrapperElement=false"""
        return self.hwPin

    def createHwPinGroup(self, short_name: str) -> HwPinGroup:
        """This aggregation represents a nested hardware pin group. Stereotypes: atpVariation Tags: vh.latestBindingTime=systemDesignTime xml.roleWrapperElement=false"""
        if self.hwPinGroup is not None and self.hwPinGroup.getShortName() == short_name:
            return self.hwPinGroup
        pin_group = HwPinGroup(self, short_name)
        self.hwPinGroup = pin_group
        return pin_group

    def getHwPinGroup(self) -> Optional[HwPinGroup]:
        """This aggregation represents a nested hardware pin group. Stereotypes: atpVariation Tags: vh.latestBindingTime=systemDesignTime xml.roleWrapperElement=false"""
        return self.hwPinGroup


class HwPinGroup(HwDescriptionEntity, Identifiable, VariationPointCapable):
    """
    This meta-class represents the ability to describe groups of pins which are used to connect hardware elements. This group acts as a bundle of pins. Thereby they allow to describe high level connections. Pin groups can even be nested.
    """

    # HwPinGroup method parity checklist:
    # Spec: R26-11/AUTOSAR_CP_TPS_ECUResourceTemplate.pdf, Table 2.5, p.19
    # Spec verified: R26-11
    # Releases: R4.0.3 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getHwPinGroupContent    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setHwPinGroupContent    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self, parent, short_name: str):
        super().__init__(parent, short_name)

        # This aggregation describes the contained pins/pin groups. Tags: atp.Splitkey=hwPinGroupContent
        self.hwPinGroupContent: Optional[HwPinGroupContent] = None

    def getHwPinGroupContent(self) -> Optional[HwPinGroupContent]:
        """
        This aggregation describes the contained pins/pin groups. Tags: atp.Splitkey=hwPinGroupContent
        """
        return self.hwPinGroupContent

    def setHwPinGroupContent(self, value: HwPinGroupContent):
        """
        This aggregation describes the contained pins/pin groups. Tags: atp.Splitkey=hwPinGroupContent
        A None value is a no-op and does not overwrite an existing hwPinGroupContent.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.hwPinGroupContent = value
        return self


class HwPinConnector(Describable):
    """
    This meta-class represents the ability to connect two pins.

    [constr_11004] Multiplicity of HwPinConnector . hwPin: For each HwPinConnector there shall exist exactly 2 references in the role hwPin.
    """

    # HwPinConnector method parity checklist:
    # Spec: R26-11/AUTOSAR_CP_TPS_ECUResourceTemplate.pdf, Table 2.10, p.22
    # Spec verified: R26-11
    # Releases: R4.0.3 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] addHwPinRef           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getHwPinRefs          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11

    def __init__(self):
        super().__init__()

        # This association connects two hardware pins. Tags: atp.Splitkey=hwPin
        self.hwPinRefs: List[RefType] = []

    def addHwPinRef(self, value: Optional[RefType]) -> HwPinConnector:
        """
        This association connects two hardware pins. Tags: atp.Splitkey=hwPin

        A None value is a no-op and does not add an hwPinRef.
        """
        if value is not None:
            self.hwPinRefs.append(value)
        return self

    def getHwPinRefs(self) -> List[RefType]:
        """
        This association connects two hardware pins. Tags: atp.Splitkey=hwPin
        """
        return self.hwPinRefs


class HwPinGroupConnector(Describable):
    """
    This meta-class represents the ability to connect two pin groups.

    [constr_11003] Multiplicity of HwPinGroupConnector . hwPinGroup: For each HwPinGroupConnector there shall exist exactly 2 references in the role hwPinGroup.
    """

    # HwPinGroupConnector method parity checklist:
    # Spec: R26-11/AUTOSAR_CP_TPS_ECUResourceTemplate.pdf, Table 2.9, p.22
    # Spec verified: R26-11
    # Releases: R4.0.3 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] addHwPinConnection        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getHwPinConnections       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] addHwPinGroupRef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getHwPinGroupRefs         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11

    def __init__(self):
        super().__init__()

        # This represents one particular connection between two hardware pins. The connected pins shall match the connection provided by the parent hwPinGroup Connection. Stereotypes: atpVariation Tags: atp.Splitkey=hwPinConnection, hwPin Connection.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime
        self.hwPinConnections: List[HwPinConnector] = []

        # This association connects two hardware pin groups. Tags: atp.Splitkey=hwPinGroup
        self.hwPinGroupRefs: List[RefType] = []

    def addHwPinConnection(self, value: Optional[HwPinConnector]) -> HwPinGroupConnector:
        """
        This represents one particular connection between two hardware pins. The connected pins shall match the connection provided by the parent hwPinGroup Connection. Stereotypes: atpVariation Tags: atp.Splitkey=hwPinConnection, hwPin Connection.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime

        A None value is a no-op and does not add an hwPinConnection.
        """
        if value is not None:
            self.hwPinConnections.append(value)
        return self

    def getHwPinConnections(self) -> List[HwPinConnector]:
        """
        This represents one particular connection between two hardware pins. The connected pins shall match the connection provided by the parent hwPinGroup Connection. Stereotypes: atpVariation Tags: atp.Splitkey=hwPinConnection, hwPin Connection.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime
        """
        return self.hwPinConnections

    def addHwPinGroupRef(self, value: Optional[RefType]) -> HwPinGroupConnector:
        """
        This association connects two hardware pin groups. Tags: atp.Splitkey=hwPinGroup

        A None value is a no-op and does not add an hwPinGroupRef.
        """
        if value is not None:
            self.hwPinGroupRefs.append(value)
        return self

    def getHwPinGroupRefs(self) -> List[RefType]:
        """
        This association connects two hardware pin groups. Tags: atp.Splitkey=hwPinGroup
        """
        return self.hwPinGroupRefs


class HwElementConnector(Describable):
    """
    This meta-class represents the ability to connect two hardware elements. The details of the connection can be refined by hwPinGroupConnection.

    [constr_11002] Multiplicity of HwElementConnector . hwElement: For each HwElementConnector there shall exist exactly 2 references in the role hwElement.
    """

    # HwElementConnector method parity checklist:
    # Spec: R26-11/AUTOSAR_CP_TPS_ECUResourceTemplate.pdf, Table 2.8, p.21
    # Spec verified: R26-11
    # Releases: R4.0.3 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] addHwElementRef             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getHwElementRefs            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] addHwPinConnection          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getHwPinConnections         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] addHwPinGroupConnection     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getHwPinGroupConnections    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11

    def __init__(self):
        super().__init__()

        # This association connects two hardware elements. Tags: atp.Splitkey=hwElement
        self.hwElementRefs: List[RefType] = []

        # This represents one particular connection between two hardware pins. This connection shall be used if pin-to-pin-connection is to be described but no description of the connection between the hierarchical composition of HwPinGroups (using HwPinGroupConnector) is required. Stereotypes: atpVariation Tags: atp.Splitkey=hwPinConnection, hwPin Connection.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=60
        self.hwPinConnections: List[HwPinConnector] = []

        # This represents one particular connection between two hardware pin groups. Stereotypes: atpVariation Tags: atp.Splitkey=hwPinGroupConnection, hwPinGroup Connection.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=50
        self.hwPinGroupConnections: List[HwPinGroupConnector] = []

    def addHwElementRef(self, value: Optional[RefType]) -> HwElementConnector:
        """
        This association connects two hardware elements. Tags: atp.Splitkey=hwElement

        A None value is a no-op and does not add an hwElementRef.
        """
        if value is not None:
            self.hwElementRefs.append(value)
        return self

    def getHwElementRefs(self) -> List[RefType]:
        """
        This association connects two hardware elements. Tags: atp.Splitkey=hwElement
        """
        return self.hwElementRefs

    def addHwPinConnection(self, value: Optional[HwPinConnector]) -> HwElementConnector:
        """
        This represents one particular connection between two hardware pins. This connection shall be used if pin-to-pin-connection is to be described but no description of the connection between the hierarchical composition of HwPinGroups (using HwPinGroupConnector) is required. Stereotypes: atpVariation Tags: atp.Splitkey=hwPinConnection, hwPin Connection.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=60

        A None value is a no-op and does not add an hwPinConnection.
        """
        if value is not None:
            self.hwPinConnections.append(value)
        return self

    def getHwPinConnections(self) -> List[HwPinConnector]:
        """
        This represents one particular connection between two hardware pins. This connection shall be used if pin-to-pin-connection is to be described but no description of the connection between the hierarchical composition of HwPinGroups (using HwPinGroupConnector) is required. Stereotypes: atpVariation Tags: atp.Splitkey=hwPinConnection, hwPin Connection.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=60
        """
        return self.hwPinConnections

    def addHwPinGroupConnection(self, value: Optional[HwPinGroupConnector]) -> HwElementConnector:
        """
        This represents one particular connection between two hardware pin groups. Stereotypes: atpVariation Tags: atp.Splitkey=hwPinGroupConnection, hwPinGroup Connection.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=50

        A None value is a no-op and does not add an hwPinGroupConnection.
        """
        if value is not None:
            self.hwPinGroupConnections.append(value)
        return self

    def getHwPinGroupConnections(self) -> List[HwPinGroupConnector]:
        """
        This represents one particular connection between two hardware pin groups. Stereotypes: atpVariation Tags: atp.Splitkey=hwPinGroupConnection, hwPinGroup Connection.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=50
        """
        return self.hwPinGroupConnections


class HwElement(HwDescriptionEntity, ARElement):
    """
    This represents the ability to describe Hardware Elements on an instance level. The particular types of hardware are distinguished by the category. This category determines the applicable attributes. The possible categories and attributes are defined in HwCategory. Tags: atp.recommendedPackage=HwElements
    """

    # HwElement method parity checklist:
    # Spec: R26-11/AUTOSAR_CP_TPS_ECUResourceTemplate.pdf, Table 2.4, p.18
    # Spec verified: R26-11
    # Releases: R2.0 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getHwElementConnections [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] addHwElementConnection  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getHwPinGroups          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] createHwPinGroup        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getNestedElementRefs    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] addNestedElementRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self, parent, short_name: str):
        super().__init__(parent, short_name)

        # This represents one particular connection between two hardware elements. Stereotypes: atpVariation Tags: atp.Splitkey=hwElementConnection, hwElement Connection.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=110
        self.hwElementConnections: List[HwElementConnector] = []

        # This aggregation is used to describe the connection facilities of a hardware element. Note that hardware element has no pins but only pingroups. Stereotypes: atpVariation Tags: atp.Splitkey=hwPinGroup, hwPinGroup.shortName, hw PinGroup.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=90
        self.hwPinGroups: List[HwPinGroup] = []

        # This association is used to establish hierarchies of hw elements. Note that one particular HwElement can be target of this association only once. I.e. multiple instantiation of the same HwElement is not supported (at any hierarchy level). Stereotypes: atpVariation Tags: atp.Splitkey=nestedElement, nestedElement.hwElement, nestedElement.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=70
        self.nestedElementRefs: List[RefType] = []

    def getHwElementConnections(self) -> List[HwElementConnector]:
        """
        This represents one particular connection between two hardware elements. Stereotypes: atpVariation Tags: atp.Splitkey=hwElementConnection, hwElement Connection.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=110

        Returns:
            The list of hwElementConnections, or an empty list if none are set
        """
        return self.hwElementConnections

    def addHwElementConnection(self, value: HwElementConnector):
        """
        This represents one particular connection between two hardware elements. Stereotypes: atpVariation Tags: atp.Splitkey=hwElementConnection, hwElement Connection.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=110

        A None value is a no-op and does not add an hwElementConnection.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.hwElementConnections.append(value)
        return self

    def getHwPinGroups(self) -> List[HwPinGroup]:
        """
        This aggregation is used to describe the connection facilities of a hardware element. Note that hardware element has no pins but only pingroups. Stereotypes: atpVariation Tags: atp.Splitkey=hwPinGroup, hwPinGroup.shortName, hw PinGroup.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=90

        Returns:
            The list of hwPinGroups, or an empty list if none are set
        """
        return self.hwPinGroups

    def createHwPinGroup(self, short_name: str) -> HwPinGroup:
        """
        This aggregation is used to describe the connection facilities of a hardware element. Note that hardware element has no pins but only pingroups. Stereotypes: atpVariation Tags: atp.Splitkey=hwPinGroup, hwPinGroup.shortName, hw PinGroup.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=90

        If a HwPinGroup with the given short name already exists, it is returned instead of creating a duplicate.

        Args:
            short_name: The short name for the new hardware pin group

        Returns:
            The created HwPinGroup instance
        """
        if not any(pin_group.getShortName() == short_name for pin_group in self.hwPinGroups):
            pin_group = HwPinGroup(self, short_name)
            self.hwPinGroups.append(pin_group)
        return next(pin_group for pin_group in self.hwPinGroups if pin_group.getShortName() == short_name)

    def getNestedElementRefs(self) -> List[RefType]:
        """
        This association is used to establish hierarchies of hw elements. Note that one particular HwElement can be target of this association only once. I.e. multiple instantiation of the same HwElement is not supported (at any hierarchy level). Stereotypes: atpVariation Tags: atp.Splitkey=nestedElement, nestedElement.hwElement, nestedElement.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=70

        Returns:
            The list of nestedElementRefs, or an empty list if none are set
        """
        return self.nestedElementRefs

    def addNestedElementRef(self, value: RefType):
        """
        This association is used to establish hierarchies of hw elements. Note that one particular HwElement can be target of this association only once. I.e. multiple instantiation of the same HwElement is not supported (at any hierarchy level). Stereotypes: atpVariation Tags: atp.Splitkey=nestedElement, nestedElement.hwElement, nestedElement.variationPoint.shortLabel vh.latestBindingTime=systemDesignTime xml.sequenceOffset=70

        A None value is a no-op and does not add a nestedElementRef.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.nestedElementRefs.append(value)
        return self


# Runtime cycle-breaker: HwElementCategory imports HwDescriptionEntity from this package, so the
# HwAttributeValue name used in HwDescriptionEntity's annotations is imported here at the bottom of
# the module (after every class definition) for the get_type_hints pin tests (Rule 0003/0005).
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate.HwElementCategory import HwAttributeValue  # noqa: E402
