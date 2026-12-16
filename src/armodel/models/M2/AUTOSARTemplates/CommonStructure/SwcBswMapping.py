"""
This module contains classes for representing AUTOSAR SWC-BSW mapping structures
in the CommonStructure module. SWC-BSW mapping defines relationships between
software component entities and basic software module entities for integration purposes.
"""

from __future__ import annotations

from typing import List, Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.AbstractStructure import AtpStructureElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import PModeGroupInAtomicSwcInstanceRef, PTriggerInAtomicSwcTypeInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType


class SwcBswRunnableMapping(ARObject, VariationPointCapable):
    """
    Maps a BswModuleEntity to a RunnableEntity if it is implemented as part of a BSW module (in the case of an AUTOSAR Service, a Complex Driver or an ECU Abstraction). The mapping can be used by a tool to find relevant information on the behavior, e.g. whether the bswEntity shall be running in interrupt context.
    """

    # SwcBswRunnableMapping method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.47, p.110
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBswEntityRef     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBswEntityRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwcRunnableRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwcRunnableRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # The mapped BswModuleEntity
        self.bswEntityRef: Optional[RefType] = None

        # The mapped SWC runnable.
        self.swcRunnableRef: Optional[RefType] = None

    def getBswEntityRef(self) -> Optional[RefType]:
        """
        The mapped BswModuleEntity
        """
        return self.bswEntityRef

    def setBswEntityRef(self, value: Optional[RefType]) -> SwcBswRunnableMapping:
        """
        The mapped BswModuleEntity
        A None value is a no-op and does not overwrite an existing bswEntityRef.
        """
        if value is not None:
            self.bswEntityRef = value
        return self

    def getSwcRunnableRef(self) -> Optional[RefType]:
        """
        The mapped SWC runnable.
        """
        return self.swcRunnableRef

    def setSwcRunnableRef(self, value: Optional[RefType]) -> SwcBswRunnableMapping:
        """
        The mapped SWC runnable.
        A None value is a no-op and does not overwrite an existing swcRunnableRef.
        """
        if value is not None:
            self.swcRunnableRef = value
        return self


class SwcBswMapping(AtpStructureElement, ARElement):
    """
    Maps an SwcInternalBehavior to an BswInternalBehavior. This is required to coordinate the API generation and the scheduling for AUTOSAR Service Components, ECU Abstraction Components and Complex Driver Components by the RTE and the BSW scheduling mechanisms. Tags: atp.recommendedPackage=SwcBswMappings
    """

    # SwcBswMapping method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.46, p.110
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBswBehaviorRef         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBswBehaviorRef         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRunnableMappings       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addRunnableMapping        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwcBehaviorRef         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwcBehaviorRef         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSynchronizedModeGroups [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSynchronizedModeGroups [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addSynchronizedModeGroup  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSynchronizedTriggers   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSynchronizedTriggers   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addSynchronizedTrigger    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # Base chain (Rule 0001.2 / XSD-BASE, 2026-12-16 re-sync): the R23-11
    # SWC-BSW-MAPPING complexType (AUTOSAR_00052.xsd L116803) sequences AR-OBJECT ->
    # REFERRABLE -> MULTILANGUAGE-REFERRABLE -> IDENTIFIABLE -> COLLECTABLE-ELEMENT
    # -> PACKAGEABLE-ELEMENT -> AR-ELEMENT -> ATP-CLASSIFIER -> ATP-FEATURE ->
    # ATP-STRUCTURE-ELEMENT -> own group, so the schema parent group leads:
    # SwcBswMapping(AtpStructureElement, ARElement). Both are named in Table 5.46's
    # Base row (a diamond, not two parallel chains). AtpStructureElement is an
    # empty AbstractStructure (Table 5.5) marker with no own attributes, so no
    # members move; ARElement stays direct so the PackageableElement ->
    # CollectableElement -> Identifiable chain and VariationPointCapable remain.
    # MRO = SwcBswMapping -> AtpStructureElement -> AtpClassifier -> AtpFeature ->
    # ARElement -> PackageableElement -> CollectableElement -> Identifiable -> ...
    # -> ARObject -> VariationPointCapable -> ABC; every field initializes once
    # via cooperative super(). The ATP-CLASSIFIER/ATP-FEATURE groups are empty or
    # atpDerived in the XSD, so no XML element or reader/writer change results.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The mapped BswInternalBehavior
        self.bswBehaviorRef: Optional[RefType] = None

        # A mapping between a pair of SWC and BSW runnables. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=runnableMapping, runnable Mapping.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        self.runnableMappings: List[SwcBswRunnableMapping] = []

        # The mapped SwcInternalBehavior.
        self.swcBehaviorRef: Optional[RefType] = None

        # A pair of SWC and BSW mode group prototypes to be synchronized by the scheduler. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=synchronizedModeGroup, synchronized ModeGroup.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        self.synchronizedModeGroups: List[SwcBswSynchronizedModeGroupPrototype] = []

        # A pair of SWC and BSW Triggers to be synchronized by the scheduler. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=synchronizedTrigger, synchronized Trigger.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        self.synchronizedTriggers: List[SwcBswSynchronizedTrigger] = []

    def getBswBehaviorRef(self) -> Optional[RefType]:
        """
        The mapped BswInternalBehavior
        """
        return self.bswBehaviorRef

    def setBswBehaviorRef(self, value: Optional[RefType]) -> SwcBswMapping:
        """
        The mapped BswInternalBehavior
        A None value is a no-op and does not overwrite an existing bswBehaviorRef.
        """
        if value is not None:
            self.bswBehaviorRef = value
        return self

    def getRunnableMappings(self) -> List[SwcBswRunnableMapping]:
        """
        A mapping between a pair of SWC and BSW runnables. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=runnableMapping, runnable Mapping.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        """
        return self.runnableMappings

    def addRunnableMapping(self, value: Optional[SwcBswRunnableMapping]) -> SwcBswMapping:
        """
        A mapping between a pair of SWC and BSW runnables. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=runnableMapping, runnable Mapping.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not append anything.
        """
        if value is not None:
            self.runnableMappings.append(value)
        return self

    def getSwcBehaviorRef(self) -> Optional[RefType]:
        """
        The mapped SwcInternalBehavior.
        """
        return self.swcBehaviorRef

    def setSwcBehaviorRef(self, value: Optional[RefType]) -> SwcBswMapping:
        """
        The mapped SwcInternalBehavior.
        A None value is a no-op and does not overwrite an existing swcBehaviorRef.
        """
        if value is not None:
            self.swcBehaviorRef = value
        return self

    def getSynchronizedModeGroups(self) -> List[SwcBswSynchronizedModeGroupPrototype]:
        """
        A pair of SWC and BSW mode group prototypes to be synchronized by the scheduler. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=synchronizedModeGroup, synchronized ModeGroup.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        """
        return self.synchronizedModeGroups

    def setSynchronizedModeGroups(self, value: List[SwcBswSynchronizedModeGroupPrototype]) -> SwcBswMapping:
        """
        A pair of SWC and BSW mode group prototypes to be synchronized by the scheduler. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=synchronizedModeGroup, synchronized ModeGroup.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not overwrite an existing synchronizedModeGroups.
        """
        if value is not None:
            self.synchronizedModeGroups = value
        return self

    def addSynchronizedModeGroup(self, value: Optional[SwcBswSynchronizedModeGroupPrototype]) -> SwcBswMapping:
        """
        A pair of SWC and BSW mode group prototypes to be synchronized by the scheduler. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=synchronizedModeGroup, synchronized ModeGroup.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not append anything.
        """
        if value is not None:
            self.synchronizedModeGroups.append(value)
        return self

    def getSynchronizedTriggers(self) -> List[SwcBswSynchronizedTrigger]:
        """
        A pair of SWC and BSW Triggers to be synchronized by the scheduler. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=synchronizedTrigger, synchronized Trigger.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        """
        return self.synchronizedTriggers

    def setSynchronizedTriggers(self, value: List[SwcBswSynchronizedTrigger]) -> SwcBswMapping:
        """
        A pair of SWC and BSW Triggers to be synchronized by the scheduler. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=synchronizedTrigger, synchronized Trigger.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not overwrite an existing synchronizedTriggers.
        """
        if value is not None:
            self.synchronizedTriggers = value
        return self

    def addSynchronizedTrigger(self, value: Optional[SwcBswSynchronizedTrigger]) -> SwcBswMapping:
        """
        A pair of SWC and BSW Triggers to be synchronized by the scheduler. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=synchronizedTrigger, synchronized Trigger.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not append anything.
        """
        if value is not None:
            self.synchronizedTriggers.append(value)
        return self


class SwcBswSynchronizedModeGroupPrototype(ARObject, VariationPointCapable):
    """
    Synchronizes a mode group provided by a component via a port with a mode group provided by a BSW module or cluster.
    """

    # SwcBswSynchronizedModeGroupPrototype method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.48, p.111
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBswModeGroupRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBswModeGroupRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwcModeGroupIRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwcModeGroupIRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # The BSW mode group prototype. For each SwcBswSynchronizedModeGroupPrototype, the reference in the role bswModeGroup shall exist at the time when the configuration of the BSW module is finished (constr_10336).
        self.bswModeGroupRef: Optional[RefType] = None

        # The SWC mode group prototype provided by a particular port. InstanceRef implemented by: PModeGroupInAtomicSwcInstanceRef. For each SwcBswSynchronizedModeGroupPrototype, the instanceRef in the role swcModeGroup shall exist at the time when the configuration of the BSW module is finished (constr_10337).
        self.swcModeGroupIRef: Optional[PModeGroupInAtomicSwcInstanceRef] = None

    def getBswModeGroupRef(self) -> Optional[RefType]:
        """
        The BSW mode group prototype.
        """
        return self.bswModeGroupRef

    def setBswModeGroupRef(self, value: Optional[RefType]) -> SwcBswSynchronizedModeGroupPrototype:
        """
        The BSW mode group prototype.
        A None value is a no-op and does not overwrite an existing bswModeGroupRef.
        """
        if value is not None:
            self.bswModeGroupRef = value
        return self

    def getSwcModeGroupIRef(self) -> Optional[PModeGroupInAtomicSwcInstanceRef]:
        """
        The SWC mode group prototype provided by a particular port.
        """
        return self.swcModeGroupIRef

    def setSwcModeGroupIRef(self, value: Optional[PModeGroupInAtomicSwcInstanceRef]) -> SwcBswSynchronizedModeGroupPrototype:
        """
        The SWC mode group prototype provided by a particular port.
        A None value is a no-op and does not overwrite an existing swcModeGroupIRef.
        """
        if value is not None:
            self.swcModeGroupIRef = value
        return self


class SwcBswSynchronizedTrigger(ARObject, VariationPointCapable):
    """
    Synchronizes a Trigger provided by a component via a port with a Trigger provided by a BSW module or cluster.
    """

    # SwcBswSynchronizedTrigger method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.49, p.111
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBswTriggerRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBswTriggerRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwcTriggerIRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwcTriggerIRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # The BSW Trigger. For each SwcBswSynchronizedTrigger, the reference in the role bswTrigger shall exist at the time when the configuration of the BSW module is finished (constr_10300).
        self.bswTriggerRef: Optional[RefType] = None

        # The SWC Trigger provided by a particular port. InstanceRef implemented by: PTriggerInAtomicSwcTypeInstanceRef. For each SwcBswSynchronizedTrigger, the instanceRef in the role swcTrigger shall exist at the time when the configuration of the BSW module is finished (constr_10301).
        self.swcTriggerIRef: Optional[PTriggerInAtomicSwcTypeInstanceRef] = None

    def getBswTriggerRef(self) -> Optional[RefType]:
        """
        The BSW Trigger.
        """
        return self.bswTriggerRef

    def setBswTriggerRef(self, value: Optional[RefType]) -> SwcBswSynchronizedTrigger:
        """
        The BSW Trigger.
        A None value is a no-op and does not overwrite an existing bswTriggerRef.
        """
        if value is not None:
            self.bswTriggerRef = value
        return self

    def getSwcTriggerIRef(self) -> Optional[PTriggerInAtomicSwcTypeInstanceRef]:
        """
        The SWC Trigger provided by a particular port.
        """
        return self.swcTriggerIRef

    def setSwcTriggerIRef(self, value: Optional[PTriggerInAtomicSwcTypeInstanceRef]) -> SwcBswSynchronizedTrigger:
        """
        The SWC Trigger provided by a particular port.
        A None value is a no-op and does not overwrite an existing swcTriggerIRef.
        """
        if value is not None:
            self.swcTriggerIRef = value
        return self
