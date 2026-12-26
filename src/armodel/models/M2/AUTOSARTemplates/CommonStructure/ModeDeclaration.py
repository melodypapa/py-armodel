"""
This module contains classes for representing AUTOSAR mode declaration structures
in the CommonStructure module. Mode declarations define different operational states
that software components or BSW modules can be in, along with transitions between states.
"""

from __future__ import annotations


from typing import List, Optional, cast
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable

from armodel.models.M2.AUTOSARTemplates.GenericStructure.AbstractStructure import AtpPrototype, AtpType, AtpStructureElement
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import AtpBlueprintable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger, RefType, TRefType, AREnum
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwCalibrationAccessEnum


class ModeActivationKind(AREnum):
    """
    Kind of mode switch condition used for activation of an event, as further described for each enumeration field.
    """

    # ModeActivationKind method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 5.34, p.96
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on BswModeSwitchEvent.activation, SwcModeSwitchEvent.activation
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # On entering the referred mode. Tags: atp.EnumerationLiteralIndex=0
    ON_ENTRY = "ON-ENTRY"

    # On exiting the referred mode. Tags: atp.EnumerationLiteralIndex=1
    ON_EXIT = "ON-EXIT"

    # On transition of the 1st referred mode to the 2nd referred mode. Tags: atp.EnumerationLiteralIndex=2
    ON_TRANSITION = "ON-TRANSITION"

    def __init__(self):
        super().__init__(
            (
                ModeActivationKind.ON_ENTRY,
                ModeActivationKind.ON_EXIT,
                ModeActivationKind.ON_TRANSITION,
            )
        )


class ModeDeclarationGroupPrototypeMapping(ARObject):
    """
    Defines the mapping of two particular ModeDeclarationGroupPrototypes (in the given context) that are unequally named and/or require a reference to a ModeDeclarationMappingSet in order to become compatible by definition of ModeDeclarationMappings.
    """

    # ModeDeclarationGroupPrototypeMapping method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.27, p.130
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getFirstModeGroupRef            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setFirstModeGroupRef            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getModeDeclarationMappingSetRef [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setModeDeclarationMappingSetRef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSecondModeGroupRef           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSecondModeGroupRef           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # ModeDeclarationGroupPrototype to be mapped.
        self.firstModeGroupRef: Optional[RefType] = None

        # This represents the available mappings of Mode Declarations in the context ot this ModeDeclarationGroup Prototype.
        self.modeDeclarationMappingSetRef: Optional[RefType] = None

        # ModeDeclarationGroupPrototype to be mapped.
        self.secondModeGroupRef: Optional[RefType] = None

    def getFirstModeGroupRef(self) -> Optional[RefType]:
        """
        ModeDeclarationGroupPrototype to be mapped.

        Returns:
            Optional[RefType]: The first mode group reference
        """
        return self.firstModeGroupRef

    def setFirstModeGroupRef(self, value: Optional[RefType]) -> ModeDeclarationGroupPrototypeMapping:
        """
        ModeDeclarationGroupPrototype to be mapped.
        A None value is a no-op and does not overwrite an existing firstModeGroupRef.

        Args:
            value: The value to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.firstModeGroupRef = value
        return self

    def getModeDeclarationMappingSetRef(self) -> Optional[RefType]:
        """
        This represents the available mappings of Mode Declarations in the context ot this ModeDeclarationGroup Prototype.

        Returns:
            Optional[RefType]: The mode declaration mapping set reference
        """
        return self.modeDeclarationMappingSetRef

    def setModeDeclarationMappingSetRef(self, value: Optional[RefType]) -> ModeDeclarationGroupPrototypeMapping:
        """
        This represents the available mappings of Mode Declarations in the context ot this ModeDeclarationGroup Prototype.
        A None value is a no-op and does not overwrite an existing modeDeclarationMappingSetRef.

        Args:
            value: The value to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.modeDeclarationMappingSetRef = value
        return self

    def getSecondModeGroupRef(self) -> Optional[RefType]:
        """
        ModeDeclarationGroupPrototype to be mapped.

        Returns:
            Optional[RefType]: The second mode group reference
        """
        return self.secondModeGroupRef

    def setSecondModeGroupRef(self, value: Optional[RefType]) -> ModeDeclarationGroupPrototypeMapping:
        """
        ModeDeclarationGroupPrototype to be mapped.
        A None value is a no-op and does not overwrite an existing secondModeGroupRef.

        Args:
            value: The value to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.secondModeGroupRef = value
        return self


class ModeDeclaration(AtpStructureElement, AtpBlueprintable, VariationPointCapable):
    """
    Declaration of one Mode. The name and semantics of a specific mode is not defined in the meta-model.
    """

    # ModeDeclaration method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.11, p.43
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getValue     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setValue     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The RTE shall take the value of this attribute for generating the source code representation of this Mode Declaration.
        self.value: Optional[PositiveInteger] = None

    def getValue(self) -> Optional[PositiveInteger]:
        """
        The RTE shall take the value of this attribute for generating the source code representation of this Mode Declaration.

        Returns:
            Optional[PositiveInteger]: The mode value
        """
        return self.value

    def setValue(self, value: Optional[PositiveInteger]) -> ModeDeclaration:
        """
        The RTE shall take the value of this attribute for generating the source code representation of this Mode Declaration.
        A None value is a no-op and does not overwrite an existing value.

        Args:
            value: The value to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.value = value
        return self


class ModeRequestTypeMap(ARObject):
    """
    Specifies a mapping between a ModeDeclarationGroup and an ImplementationDataType. This ImplementationDataType shall be used to implement the ModeDeclarationGroup.

    [constr_1166] Restrictions of ModeRequestTypeMap: For every ModeDeclarationGroup referenced by a ModeDeclarationGroupPrototype used in a PortPrototype typed by a ModeSwitchInterface a ModeRequestTypeMap shall exist that points to the ModeDeclarationGroup and also to an eligible ImplementationDataType. The ModeRequestTypeMap shall be aggregated by a DataTypeMappingSet which is referenced from the SwcInternalBehavior that is owned by the ApplicationSwComponentType that also owns the PortPrototype.

    [constr_1871] Existence of attribute ModeRequestTypeMap.implementationDataType: For each ModeRequestTypeMap, attribute implementationDataType shall exist at the time when the contract phase generation is executed.

    [constr_1872] Existence of attribute ModeRequestTypeMap.modeGroup: For each ModeRequestTypeMap, attribute modeGroup shall exist at the time when the contract phase generation is executed.

    [constr_1167] ImplementationDataTypes used as ModeRequestTypeMap.implementationDataType: The ImplementationDataType referenced by a ModeRequestTypeMap shall either be of category VALUE or of category TYPE_REFERENCE that in turn references an ImplementationDataType of category VALUE. The baseType referenced by the ImplementationDataType shall have set the value of the attribute BaseTypeDirectDefinition.baseTypeEncoding to NONE. This rule shall be imposed at the time when the contract phase generation is executed.
    """

    # ModeRequestTypeMap method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.18, p.115
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getImplementationDataTypeRef [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setImplementationDataTypeRef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getModeGroupRef              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setModeGroupRef              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This is the corresponding AbstractImplementationDataType. It shall be modeled along the idea of an "unsigned integer-like" data type.
        self.implementationDataTypeRef: Optional[RefType] = None

        # This is the corresponding ModeDeclarationGroup.
        self.modeGroupRef: Optional[RefType] = None

    def getImplementationDataTypeRef(self) -> Optional[RefType]:
        """
        This is the corresponding AbstractImplementationDataType. It shall be modeled along the idea of an "unsigned integer-like" data type.
        """
        return self.implementationDataTypeRef

    def setImplementationDataTypeRef(self, value: Optional[RefType]) -> ModeRequestTypeMap:
        """
        This is the corresponding AbstractImplementationDataType. It shall be modeled along the idea of an "unsigned integer-like" data type.

        A None value is a no-op and does not overwrite an existing implementationDataTypeRef.
        """
        if value is not None:
            self.implementationDataTypeRef = value
        return self

    def getModeGroupRef(self) -> Optional[RefType]:
        """
        This is the corresponding ModeDeclarationGroup.
        """
        return self.modeGroupRef

    def setModeGroupRef(self, value: Optional[RefType]) -> ModeRequestTypeMap:
        """
        This is the corresponding ModeDeclarationGroup.

        A None value is a no-op and does not overwrite an existing modeGroupRef.
        """
        if value is not None:
            self.modeGroupRef = value
        return self


class ModeDeclarationGroup(AtpType):
    """
    A collection of Mode Declarations. Also, the initial mode is explicitly identified. Tags: atp.recommendedPackage=ModeDeclarationGroups
    """

    # ModeDeclarationGroup method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table C.68, p.197
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createModeDeclaration        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getModeDeclarations          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setInitialModeRef            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getInitialModeRef            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setOnTransitionValue         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getOnTransitionValue         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createModeTransition         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getModeTransitions           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getModeManagerErrorBehavior  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setModeManagerErrorBehavior  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getModeUserErrorBehavior     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setModeUserErrorBehavior     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The initial mode of the ModeDeclarationGroup. This mode is active before any mode switches occurred.
        self.initialModeRef: Optional[RefType] = None

        # The ModeDeclarations collected in this ModeDeclaration Group. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=modeDeclaration.shortName, mode Declaration.variationPoint.shortLabel vh.latestBindingTime=blueprintDerivationTime
        self.modeDeclarations: List[ModeDeclaration] = []

        # This represents the ability to define the error behavior expected by the mode manager in case of errors on the mode user side (e.g. terminated mode user).
        self.modeManagerErrorBehavior: Optional[ModeErrorBehavior] = None

        # This represents the avaliable ModeTransitions of the ModeDeclarationGroup
        self.modeTransitions: List[ModeTransition] = []

        # This represents the definition of the error behavior expected by the mode user in case of errors on the mode manager side (e.g. terminated mode manager).
        self.modeUserErrorBehavior: Optional[ModeErrorBehavior] = None

        # The value of this attribute shall be taken into account by the RTE generator for programmatically representing a value used for the transition between two statuses.
        self.onTransitionValue: Optional[PositiveInteger] = None

    def createModeDeclaration(self, short_name: str) -> ModeDeclaration:
        """
        Creates and adds a ModeDeclaration to this mode declaration group.

        Args:
            short_name: The short name for the new mode declaration

        Returns:
            The created ModeDeclaration instance
        """
        if not self.IsReferrableElementExists(short_name, ModeDeclaration):
            spec = ModeDeclaration(self, short_name)
            self.addReferrableElement(spec)
        return cast(ModeDeclaration, self.getReferrableElement(short_name, ModeDeclaration))

    def getModeDeclarations(self) -> List[ModeDeclaration]:
        """
        The ModeDeclarations collected in this ModeDeclaration Group. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=modeDeclaration.shortName, mode Declaration.variationPoint.shortLabel vh.latestBindingTime=blueprintDerivationTime

        Returns:
            List of ModeDeclaration instances
        """
        return list(sorted((a for a in self.referrableElements if isinstance(a, ModeDeclaration)), key=lambda o: o.shortName))

    def setInitialModeRef(self, ref: Optional[RefType]) -> ModeDeclarationGroup:
        """
        The initial mode of the ModeDeclarationGroup. This mode is active before any mode switches occurred.
        A None value is a no-op and does not overwrite an existing value.

        Args:
            ref: The value to set

        Returns:
            self for method chaining
        """
        if ref is not None:
            self.initialModeRef = ref
        return self

    def getInitialModeRef(self) -> Optional[RefType]:
        """
        The initial mode of the ModeDeclarationGroup. This mode is active before any mode switches occurred.

        Returns:
            Optional[RefType]: The initial mode reference
        """
        return self.initialModeRef

    def setOnTransitionValue(self, value: Optional[PositiveInteger]) -> ModeDeclarationGroup:
        """
        The value of this attribute shall be taken into account by the RTE generator for programmatically representing a value used for the transition between two statuses.
        A None value is a no-op and does not overwrite an existing value.

        Args:
            value: The value to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.onTransitionValue = value
        return self

    def getOnTransitionValue(self) -> Optional[PositiveInteger]:
        """
        The value of this attribute shall be taken into account by the RTE generator for programmatically representing a value used for the transition between two statuses.

        Returns:
            Optional[PositiveInteger]: The transition value
        """
        return self.onTransitionValue

    def createModeTransition(self, short_name: str) -> ModeTransition:
        """
        Creates and adds a ModeTransition to this mode declaration group.

        Args:
            short_name: The short name for the new mode transition

        Returns:
            The created ModeTransition instance
        """
        if not self.IsReferrableElementExists(short_name, ModeTransition):
            spec = ModeTransition(self, short_name)
            self.addReferrableElement(spec)
            self.modeTransitions.append(spec)
        return cast(ModeTransition, self.getReferrableElement(short_name, ModeTransition))

    def getModeTransitions(self) -> List[ModeTransition]:
        """
        This represents the avaliable ModeTransitions of the ModeDeclarationGroup

        Returns:
            List of ModeTransition instances
        """
        return self.modeTransitions

    def getModeManagerErrorBehavior(self) -> Optional[ModeErrorBehavior]:
        """
        This represents the ability to define the error behavior expected by the mode manager in case of errors on the mode user side (e.g. terminated mode user).

        Returns:
            Optional["ModeErrorBehavior"]: The mode manager error behavior
        """
        return self.modeManagerErrorBehavior

    def setModeManagerErrorBehavior(self, value: Optional[ModeErrorBehavior]) -> ModeDeclarationGroup:
        """
        This represents the ability to define the error behavior expected by the mode manager in case of errors on the mode user side (e.g. terminated mode user).
        A None value is a no-op and does not overwrite an existing value.

        Args:
            value: The value to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.modeManagerErrorBehavior = value
        return self

    def getModeUserErrorBehavior(self) -> Optional[ModeErrorBehavior]:
        """
        This represents the definition of the error behavior expected by the mode user in case of errors on the mode manager side (e.g. terminated mode manager).

        Returns:
            Optional["ModeErrorBehavior"]: The mode user error behavior
        """
        return self.modeUserErrorBehavior

    def setModeUserErrorBehavior(self, value: Optional[ModeErrorBehavior]) -> ModeDeclarationGroup:
        """
        This represents the definition of the error behavior expected by the mode user in case of errors on the mode manager side (e.g. terminated mode manager).
        A None value is a no-op and does not overwrite an existing value.

        Args:
            value: The value to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.modeUserErrorBehavior = value
        return self


class ModeDeclarationGroupPrototype(AtpPrototype, VariationPointCapable):
    """
    The ModeDeclarationGroupPrototype specifies a set of Modes (ModeDeclarationGroup) which is provided or required in the given context.
    """

    # ModeDeclarationGroupPrototype method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.9, p.42
    # Spec verified: R23-11
    # Releases: R2.0, R2.1.20 - R4.0.3, R4.1.1 - R4.2.2, R4.3.1 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getSwCalibrationAccess  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwCalibrationAccess  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTypeTRef             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTypeTRef             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # Heritage drift (2026-09-02, AtpPrototype re-parent AtpBlueprintable -> AtpFeature):
    # ModeDeclarationGroupPrototype's spec Base closure (BSW Table 4.9) is ARObject, AtpFeature,
    # AtpPrototype, Identifiable, MultilanguageReferrable, Referrable -- AtpBlueprintable is NOT in
    # the closure, so losing it transitively via the AtpPrototype re-parent is spec-correct (no
    # CollectableElement reliance). Reader/writer cover swCalibrationAccess (SW-CALIBRATION-ACCESS)
    # and type (TYPE-TREF) via the shared readModeDeclarationGroupPrototype/writeModeDeclarationGroupPrototype.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This allows for specifying whether or not the enclosing ModeDeclarationGroupPrototype can be measured at run-time.
        self.swCalibrationAccess: Optional[SwCalibrationAccessEnum] = None

        # The "collection of ModeDeclarations" ( = ModeDeclarationGroup) supported by a component
        self.typeTRef: Optional[TRefType] = None

    def getSwCalibrationAccess(self) -> Optional[SwCalibrationAccessEnum]:
        """
        This allows for specifying whether or not the enclosing ModeDeclarationGroupPrototype can be measured at run-time.

        Returns:
            SwCalibrationAccessEnum representing the calibration access, or None if not set
        """
        return self.swCalibrationAccess

    def setSwCalibrationAccess(self, value: Optional[SwCalibrationAccessEnum]) -> ModeDeclarationGroupPrototype:
        """
        This allows for specifying whether or not the enclosing ModeDeclarationGroupPrototype can be measured at run-time. A None value is a no-op and does not overwrite an existing calibration access.

        Args:
            value: The SwCalibrationAccessEnum to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.swCalibrationAccess = value
        return self

    def getTypeTRef(self) -> Optional[TRefType]:
        """
        The "collection of ModeDeclarations" ( = ModeDeclarationGroup) supported by a component.

        Returns:
            TRefType referencing the ModeDeclarationGroup, or None if not set
        """
        return self.typeTRef

    def setTypeTRef(self, value: Optional[TRefType]) -> ModeDeclarationGroupPrototype:
        """
        The "collection of ModeDeclarations" ( = ModeDeclarationGroup) supported by a component. A None value is a no-op and does not overwrite an existing typeTRef.

        Args:
            value: The ModeDeclarationGroup type reference to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.typeTRef = value
        return self


class ModeTransition(AtpStructureElement):
    """
    This meta-class represents the ability to describe possible ModeTransitions in the context of a Mode DeclarationGroup.
    """

    # ModeTransition method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.12, p.43
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEnteredModeRef           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEnteredModeRef           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getExitedModeRef            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setExitedModeRef            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents the entered model of the ModeTransition.
        self.enteredModeRef: Optional[RefType] = None

        # This represents the exited mode of the ModeTransition
        self.exitedModeRef: Optional[RefType] = None

    def getEnteredModeRef(self) -> Optional[RefType]:
        """
        This represents the entered model of the ModeTransition.

        Returns:
            Optional[RefType]: The entered mode reference
        """
        return self.enteredModeRef

    def setEnteredModeRef(self, value: Optional[RefType]) -> ModeTransition:
        """
        This represents the entered model of the ModeTransition.
        A None value is a no-op and does not overwrite an existing value.

        Args:
            value: The value to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.enteredModeRef = value
        return self

    def getExitedModeRef(self) -> Optional[RefType]:
        """
        This represents the exited mode of the ModeTransition

        Returns:
            Optional[RefType]: The exited mode reference
        """
        return self.exitedModeRef

    def setExitedModeRef(self, value: Optional[RefType]) -> ModeTransition:
        """
        This represents the exited mode of the ModeTransition
        A None value is a no-op and does not overwrite an existing value.

        Args:
            value: The value to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.exitedModeRef = value
        return self


class ModeErrorBehavior(ARObject):
    """
    This represents the ability to define the error behavior in the context of mode handling.
    """

    # ModeErrorBehavior method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.13, p.44
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDefaultModeRef           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDefaultModeRef           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getErrorReactionPolicy      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setErrorReactionPolicy      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This represents the ModeDeclaration that is considered the error mode in the context of the enclosing Mode DeclarationGroup.
        self.defaultModeRef: Optional[RefType] = None

        # This represents the ability to define the policy in terms of which default model shall apply in case an error occurs.
        self.errorReactionPolicy: Optional[ModeErrorReactionPolicyEnum] = None

    def getDefaultModeRef(self) -> Optional[RefType]:
        """
        This represents the ModeDeclaration that is considered the error mode in the context of the enclosing Mode DeclarationGroup.

        Returns:
            Optional[RefType]: The default mode reference
        """
        return self.defaultModeRef

    def setDefaultModeRef(self, value: Optional[RefType]) -> ModeErrorBehavior:
        """
        This represents the ModeDeclaration that is considered the error mode in the context of the enclosing Mode DeclarationGroup.
        A None value is a no-op and does not overwrite an existing value.

        Args:
            value: The value to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.defaultModeRef = value
        return self

    def getErrorReactionPolicy(self) -> Optional[ModeErrorReactionPolicyEnum]:
        """
        This represents the ability to define the policy in terms of which default model shall apply in case an error occurs.

        Returns:
            Optional[ModeErrorReactionPolicyEnum]: The error reaction policy
        """
        return self.errorReactionPolicy

    def setErrorReactionPolicy(self, value: Optional[ModeErrorReactionPolicyEnum]) -> ModeErrorBehavior:
        """
        This represents the ability to define the policy in terms of which default model shall apply in case an error occurs.
        A None value is a no-op and does not overwrite an existing value.

        Args:
            value: The value to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.errorReactionPolicy = value
        return self


class ModeErrorReactionPolicyEnum(AREnum):
    """
    This represents the ability to specify the reaction on a mode error.
    """

    # ModeErrorReactionPolicyEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 4.14, p.44
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on ModeErrorBehavior.errorReactionPolicy
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # This represents the ability to switch to the defaultMode in case of a mode error. Tags: atp.EnumerationLiteralIndex=0
    DEFAULT_MODE = "DEFAULT-MODE"

    # This represents the ability to keep the last mode in case of a mode error. Tags: atp.EnumerationLiteralIndex=1
    LAST_MODE = "LAST-MODE"

    def __init__(self):
        super().__init__(
            [
                ModeErrorReactionPolicyEnum.DEFAULT_MODE,
                ModeErrorReactionPolicyEnum.LAST_MODE,
            ]
        )
