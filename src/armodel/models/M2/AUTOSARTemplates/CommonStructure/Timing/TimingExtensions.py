"""
This module defines timing extension classes for AUTOSAR software component timing specifications.

Classes:
    TimingExtension: Abstract base class for timing extensions
    SwcTiming: Software component timing specification
"""

from typing import List, Optional, cast
from abc import ABC

from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingClock import TDLETZoneClock, TimingClock, TimingClockSyncAccuracy
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingCondition import TimingCondition, TimingExtensionResource
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.ExecutionOrderConstraint import ExecutionOrderConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint import TimingConstraint
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription import (
    TimingDescription,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType


class TimingExtension(ARElement, ABC):
    """
    The abstract parent class of the different template specific timing extensions. Depending on the specific timing extension the timing descriptions and timing constraints, that can be used to specify the timing behavior, are restricted.
    """

    # TimingExtension method parity checklist:
    # Spec: AUTOSAR_CP_TPS_TimingExtensions.pdf, Table D.65, p.255
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createTDLETZoneClock            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTimingClocks                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createTimingClockSyncAccuracy   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTimingClockSyncAccuracies    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createTimingCondition           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTimingConditions             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addTimingDescription            [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] getTimingDescriptions           [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] addTimingGuarantee              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTimingGuarantees             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addTimingRequirement            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTimingRequirements           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createTimingResource            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTimingResource               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createExecutionOrderConstraint  [x] impl  [—] docstring  [x] test  [—] reader  [—] writer  R23-11

    __metaclass__ = ABC

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is TimingExtension:
            raise TypeError("TimingExtension is an abstract class.")

        super().__init__(parent, short_name)

        # A list of abstract model Clocks.
        self.timingClocks: List[TimingClock] = []

        # A list of accuracies - which may be used to specify synchronizations from one model clock to another model clock.
        self.timingClockSyncAccuracies: List[TimingClockSyncAccuracy] = []

        # The timing condition specifies a specific condition.
        self.timingConditions: List[TimingCondition] = []

        # The timing descriptions that belong to a specific timing specification.
        # In order to support different timing description variants within a timing specification, the aggregation is marked with the stereotype "atpVariation".
        self.timingDescriptions: List[TimingDescription] = []

        # The timing constraints that belong to a specific timing specification in the role of a timing guarantee. In order to support different timing constraint variants within a timing specification, the aggregation is marked with the stereotype "atpVariation".
        self.timingGuarantees: List[TimingConstraint] = []

        # The timing constraints that belong to a specific timing specification in the role of a timing requirement. In order to support different timing constraint variants within a timing specification, the aggregation is marked with the stereotype "atpVariation".
        self.timingRequirements: List[TimingConstraint] = []

        # The timing resource contains all instance references referred from within a timing condition formula of a timing view.
        self.timingResource: Optional[TimingExtensionResource] = None

    def createTDLETZoneClock(self, short_name: str) -> TDLETZoneClock:
        """A list of abstract model Clocks.

        Args:
            short_name: The short name of the TDLETZoneClock

        Returns:
            The created (or existing) TDLETZoneClock
        """
        if not self.IsReferrableElementExists(short_name, TDLETZoneClock):
            clock = TDLETZoneClock(self, short_name)
            self.addReferrableElement(clock)
            self.timingClocks.append(clock)
        return cast(TDLETZoneClock, self.getReferrableElement(short_name, TDLETZoneClock))

    def getTimingClocks(self) -> List[TimingClock]:
        """A list of abstract model Clocks."""
        return self.timingClocks

    def createTimingClockSyncAccuracy(self, short_name: str) -> TimingClockSyncAccuracy:
        """A list of accuracies - which may be used to specify synchronizations from one model clock to another model clock."""
        if not self.IsReferrableElementExists(short_name, TimingClockSyncAccuracy):
            accuracy = TimingClockSyncAccuracy(self, short_name)
            self.addReferrableElement(accuracy)
            self.timingClockSyncAccuracies.append(accuracy)
        return cast(TimingClockSyncAccuracy, self.getReferrableElement(short_name, TimingClockSyncAccuracy))

    def getTimingClockSyncAccuracies(self) -> List[TimingClockSyncAccuracy]:
        """A list of accuracies - which may be used to specify synchronizations from one model clock to another model clock."""
        return self.timingClockSyncAccuracies

    def createTimingCondition(self, short_name: str) -> TimingCondition:
        """The timing condition specifies a specific condition."""
        if not self.IsReferrableElementExists(short_name, TimingCondition):
            condition = TimingCondition(self, short_name)
            self.addReferrableElement(condition)
            self.timingConditions.append(condition)
        return cast(TimingCondition, self.getReferrableElement(short_name, TimingCondition))

    def getTimingConditions(self) -> List[TimingCondition]:
        """The timing condition specifies a specific condition."""
        return self.timingConditions

    def addTimingDescription(self, value: Optional[TimingDescription]) -> "TimingExtension":
        """The timing descriptions that belong to a specific timing specification. In order to support different timing description variants within a timing specification, the aggregation is marked with the stereotype "atpVariation". A None value is a no-op and does not append anything."""
        if value is not None:
            self.addReferrableElement(value)
            self.timingDescriptions.append(value)
        return self

    def getTimingDescriptions(self) -> List[TimingDescription]:
        """The timing descriptions that belong to a specific timing specification. In order to support different timing description variants within a timing specification, the aggregation is marked with the stereotype "atpVariation"."""
        return self.timingDescriptions

    def addTimingGuarantee(self, value: Optional[TimingConstraint]) -> "TimingExtension":
        """The timing constraints that belong to a specific timing specification in the role of a timing guarantee. In order to support different timing constraint variants within a timing specification, the aggregation is marked with the stereotype "atpVariation". A None value is a no-op and does not append anything."""
        if value is not None:
            self.timingGuarantees.append(value)
        return self

    def getTimingGuarantees(self) -> List[TimingConstraint]:
        """The timing constraints that belong to a specific timing specification in the role of a timing guarantee. In order to support different timing constraint variants within a timing specification, the aggregation is marked with the stereotype "atpVariation"."""
        return self.timingGuarantees

    def addTimingRequirement(self, value: Optional[TimingConstraint]) -> "TimingExtension":
        """The timing constraints that belong to a specific timing specification in the role of a timing requirement. In order to support different timing constraint variants within a timing specification, the aggregation is marked with the stereotype "atpVariation". A None value is a no-op and does not append anything."""
        if value is not None:
            self.timingRequirements.append(value)
        return self

    def getTimingRequirements(self) -> List[TimingConstraint]:
        """The timing constraints that belong to a specific timing specification in the role of a timing requirement. In order to support different timing constraint variants within a timing specification, the aggregation is marked with the stereotype "atpVariation"."""
        return self.timingRequirements

    def createTimingResource(self, short_name: str) -> TimingExtensionResource:
        """The timing resource contains all instance references referred from within a timing condition formula of a timing view."""
        if self.timingResource is None:
            resource = TimingExtensionResource(self, short_name)
            self.addReferrableElement(resource)
            self.timingResource = resource
        return self.timingResource

    def getTimingResource(self) -> Optional[TimingExtensionResource]:
        """The timing resource contains all instance references referred from within a timing condition formula of a timing view."""
        return self.timingResource

    def createExecutionOrderConstraint(self, short_name: str) -> ExecutionOrderConstraint:
        if not self.IsReferrableElementExists(short_name, ExecutionOrderConstraint):
            constraint = ExecutionOrderConstraint(self, short_name)
            self.addReferrableElement(constraint)
            self.timingRequirements.append(constraint)
        return cast(ExecutionOrderConstraint, self.getReferrableElement(short_name, ExecutionOrderConstraint))


class VfbTiming(TimingExtension):
    """
    A model element used to define timing descriptions and constraints at VFB level. TimingDescriptions aggregated by VfbTiming are restricted to event chains referring to events which are derived from the class TDEventVfb. Tags: atp.recommendedPackage=TimingExtensions
    """

    # VfbTiming method parity checklist:
    # Spec: AUTOSAR_CP_TPS_TimingExtensions.pdf, Table 3.1, p.24
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__         [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getComponentRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setComponentRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This defines the scope of a VfbTiming. All corresponding timing descriptions and constraints shall be defined within this scope.
        self.componentRef: Optional[RefType] = None

    def getComponentRef(self) -> Optional[RefType]:
        """
        This defines the scope of a VfbTiming. All corresponding timing descriptions and constraints shall be defined within this scope.
        """
        return self.componentRef

    def setComponentRef(self, value: Optional[RefType]) -> "VfbTiming":
        """
        This defines the scope of a VfbTiming. All corresponding timing descriptions and constraints shall be defined within this scope.

        A None value is a no-op and does not overwrite an existing componentRef.
        """
        if value is not None:
            self.componentRef = value
        return self


class SwcTiming(TimingExtension):
    """
    The SwcTiming is used to describe the timing of an atomic software component. TimingDescriptions aggregated by SwcTiming are restricted to event chains referring to events which are derived from the classes TDEventVfb and TDEventSwcInternalBehavior. Tags: atp.recommendedPackage=TimingExtensions
    """

    # SwcTiming method parity checklist:
    # Spec: AUTOSAR_CP_TPS_TimingExtensions.pdf, Table 3.2, p.25
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBehaviorRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBehaviorRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This defines the scope of a SwcTiming. All corresponding timing descriptions and constraints shall be defined within this scope. Note! The reason for the cardinality of 0..1 is to ensure backward compatibility.
        self.behaviorRef: Optional[RefType] = None

    def getBehaviorRef(self) -> Optional[RefType]:
        """
        This defines the scope of a SwcTiming. All corresponding timing descriptions and constraints shall be defined within this scope. Note! The reason for the cardinality of 0..1 is to ensure backward compatibility.
        """
        return self.behaviorRef

    def setBehaviorRef(self, value: Optional[RefType]) -> "SwcTiming":
        """
        This defines the scope of a SwcTiming. All corresponding timing descriptions and constraints shall be defined within this scope. Note! The reason for the cardinality of 0..1 is to ensure backward compatibility.

        A None value is a no-op and does not overwrite an existing behaviorRef.
        """
        if value is not None:
            self.behaviorRef = value
        return self


class SystemTiming(TimingExtension):
    """
    A model element used to refine timing descriptions and constraints (from a VfbTiming) at System level, utilizing information about topology, software deployment, and signal mapping described in the System Template. TimingDescriptions aggregated by SystemTiming are restricted to events which are derived from the class TDEventVfb, TDEventSwcInternalBehavior and TDEventCom. Tags: atp.recommendedPackage=TimingExtensions
    """

    # SystemTiming method parity checklist:
    # Spec: AUTOSAR_CP_TPS_TimingExtensions.pdf, Table 3.3, p.27
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getSystemRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSystemRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This defines the scope of a SystemTiming. All corresponding timing descriptions and constraints shall be defined within this scope.
        self.systemRef: Optional[RefType] = None

    def getSystemRef(self) -> Optional[RefType]:
        """
        This defines the scope of a SystemTiming. All corresponding timing descriptions and constraints shall be defined within this scope.
        """
        return self.systemRef

    def setSystemRef(self, value: Optional[RefType]) -> "SystemTiming":
        """
        This defines the scope of a SystemTiming. All corresponding timing descriptions and constraints shall be defined within this scope.

        A None value is a no-op and does not overwrite an existing systemRef.
        """
        if value is not None:
            self.systemRef = value
        return self


class BswModuleTiming(TimingExtension):
    """
    A model element used to define timing descriptions and constraints for the BswInternalBehavior of one BSW Module. Thereby, for each BswInternalBehavior a separate timing can be specified. A constraint defined at this level holds true for all Implementations of that BswInternalBehavior. TimingDescriptions aggregated by BswModuleTiming are restricted to event chains referring to events which are derived from the class TDEventBswInternalBehavior. Tags: atp.recommendedPackage=TimingExtensions
    """

    # BswModuleTiming method parity checklist:
    # Spec: AUTOSAR_CP_TPS_TimingExtensions.pdf, Table 3.4, p.28
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBehaviorRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBehaviorRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This defines the scope of a BswModuleTiming. All corresponding timing descriptions and constraints shall be defined within this scope.
        self.behaviorRef: Optional[RefType] = None

    def getBehaviorRef(self) -> Optional[RefType]:
        """
        This defines the scope of a BswModuleTiming. All corresponding timing descriptions and constraints shall be defined within this scope.
        """
        return self.behaviorRef

    def setBehaviorRef(self, value: Optional[RefType]) -> "BswModuleTiming":
        """
        This defines the scope of a BswModuleTiming. All corresponding timing descriptions and constraints shall be defined within this scope.

        A None value is a no-op and does not overwrite an existing behaviorRef.
        """
        if value is not None:
            self.behaviorRef = value
        return self


class BswCompositionTiming(TimingExtension):
    """
    A model element used to define timing descriptions and constraints for a set of BswImplementations representing a BSW composition. A constraint defined at this level holds true for all referenced BswImplementations. Note, that multiple implementations of the same basic software module could be involved. TimingDescriptions aggregated by BswCompositionTiming are restricted to event chains referring to events which are derived from the class TDEventBswInternalBehavior and TDEventBsw. Tags: atp.recommendedPackage=TimingExtensions
    """

    # BswCompositionTiming method parity checklist:
    # Spec: AUTOSAR_CP_TPS_TimingExtensions.pdf, Table 3.5, p.29
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addImplementationRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getImplementationRefs  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This defines the scope of a BswCompositionTiming. All corresponding timing descriptions and constraints shall be defined within this scope.
        self.implementationRefs: List[RefType] = []

    def addImplementationRef(self, value: Optional[RefType]) -> "BswCompositionTiming":
        """
        This defines the scope of a BswCompositionTiming. All corresponding timing descriptions and constraints shall be defined within this scope.
        """
        if value is not None:
            self.implementationRefs.append(value)
        return self

    def getImplementationRefs(self) -> List[RefType]:
        """
        This defines the scope of a BswCompositionTiming. All corresponding timing descriptions and constraints shall be defined within this scope.
        """
        return self.implementationRefs


class EcuTiming(TimingExtension):
    """
    A model element used to define timing descriptions and constraints within the scope of one ECU configuration. TimingDescriptions aggregated by EcuTiming are allowed to use all events derived from the class TimingDescriptionEvent. Tags: atp.recommendedPackage=TimingExtensions
    """

    # EcuTiming method parity checklist:
    # Spec: AUTOSAR_CP_TPS_TimingExtensions.pdf, Table 3.6, p.30
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEcuConfigurationRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEcuConfigurationRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This defines the scope of an EcuTiming. All corresponding timing descriptions and constraints shall be defined within this scope.
        self.ecuConfigurationRef: Optional[RefType] = None

    def getEcuConfigurationRef(self) -> Optional[RefType]:
        """
        This defines the scope of an EcuTiming. All corresponding timing descriptions and constraints shall be defined within this scope.
        """
        return self.ecuConfigurationRef

    def setEcuConfigurationRef(self, value: Optional[RefType]) -> "EcuTiming":
        """
        This defines the scope of an EcuTiming. All corresponding timing descriptions and constraints shall be defined within this scope.

        A None value is a no-op and does not overwrite an existing ecuConfigurationRef.
        """
        if value is not None:
            self.ecuConfigurationRef = value
        return self
