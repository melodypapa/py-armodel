"""
This module contains classes for representing AUTOSAR flat map structures
in the CommonStructure module. Flat maps are used to describe instance
hierarchies in a flat manner, typically used for code generation purposes.
"""

from typing import List, Optional, cast
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Identifier, RefType, String
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.AnyInstanceRef import AnyInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement


class RtePluginProps(ARObject):
    """
    The properties of a communication graph with respect to the utilization of RTE Implementation Plug-in.
    """

    # RtePluginProps method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 14.5, p.971 (R23-11)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAssociatedCrossSwClusterComRtePluginRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setAssociatedCrossSwClusterComRtePluginRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getAssociatedRtePluginRef                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setAssociatedRtePluginRef                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This associates a communication graph to a specific RTE Implementation Plug-in handling cross Software Cluster communication.
        self.associatedCrossSwClusterComRtePluginRef: Optional[RefType] = None

        # This associates a communication graph to a specific RTE Implementation Plug-in handling local Software Cluster communication or communication in a non-cluster ECU.
        self.associatedRtePluginRef: Optional[RefType] = None

    def getAssociatedCrossSwClusterComRtePluginRef(self) -> Optional[RefType]:
        """
        This associates a communication graph to a specific RTE Implementation Plug-in handling cross Software Cluster communication.
        """
        return self.associatedCrossSwClusterComRtePluginRef

    def setAssociatedCrossSwClusterComRtePluginRef(self, value: Optional[RefType]) -> "RtePluginProps":
        """
        This associates a communication graph to a specific RTE Implementation Plug-in handling cross Software Cluster communication.

        A None value is a no-op and does not overwrite an existing associatedCrossSwClusterComRtePluginRef.
        """
        if value is not None:
            self.associatedCrossSwClusterComRtePluginRef = value
        return self

    def getAssociatedRtePluginRef(self) -> Optional[RefType]:
        """
        This associates a communication graph to a specific RTE Implementation Plug-in handling local Software Cluster communication or communication in a non-cluster ECU.
        """
        return self.associatedRtePluginRef

    def setAssociatedRtePluginRef(self, value: Optional[RefType]) -> "RtePluginProps":
        """
        This associates a communication graph to a specific RTE Implementation Plug-in handling local Software Cluster communication or communication in a non-cluster ECU.

        A None value is a no-op and does not overwrite an existing associatedRtePluginRef.
        """
        if value is not None:
            self.associatedRtePluginRef = value
        return self


class FlatInstanceDescriptor(Identifiable, VariationPointCapable):
    """
    Represents exactly one node (e.g. a component instance or data element) of the instance tree of a software system. The purpose of this element is to map the various nested representations of this instance to a flat representation and assign a unique name (shortName) to it. Use cases: • Specify unique names of measurable data to be used by MCD tools • Specify unique names of calibration data to be used by MCD tool • Specify a unique name for an instance of a component prototype in the ECU extract of the system description Note that in addition it is possible to assign alias names via AliasNameAssignment.
    """

    # FlatInstanceDescriptor method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 14.2, p.967
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEcuExtractReferenceIRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEcuExtractReferenceIRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRole                      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRole                      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRtePluginProps            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRtePluginProps            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwDataDefProps            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwDataDefProps            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getUpstreamReferenceIRef     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setUpstreamReferenceIRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Refers to the instance in the ECU extract. This is valid only, if the FlatMap is used in the context of an ECU extract. The reference shall be such that it uniquely defines the object instance. For example, if a data prototype is declared as a role within an SwcInternalBehavior, it is not enough to state the SwcInternalBehavior as context and the aggregated data prototype as target. In addition, the reference shall also include the complete path identifying instance of the component prototype and the AtomicSoftwareComponentType, which is refered by the particular SwcInternalBehavior. InstanceRef implemented by: AnyInstanceRef
        self.ecuExtractReferenceIRef: Optional[AnyInstanceRef] = None

        # The role denotes the particular role of the downstream memory location described by this FlatInstanceDescriptor. It applies to use case where one upstream object results in multiple downstream objects, e.g. ModeDeclarationGroupPrototypes which are measurable. In this case the RTE will provide locations for current mode, previous mode and next mode.
        self.role: Optional[Identifier] = None

        # The properties of a communication graph with respect to the utilization of RTE Implementation Plug-in.
        self.rtePluginProps: Optional[RtePluginProps] = None

        # The properties of this FlatInstanceDescriptor.
        self.swDataDefProps: Optional[SwDataDefProps] = None

        # Refers to the instance in the context of an "upstream" description, which could be: the SYSTEM_DESCRIPTION, or SYSTEM_EXTRACT, or ECU_SYSTEM_DESCRIPTION, or SW_CLUSTER_SYSTEM_DESCRIPTION, or the basic software module description (in this case only the target reference of the AnyInstanceRef is needed), or (if a flat map is used in preliminary context) a description of an atomic component or composition. This reference is optional in case the flat map is used in ECU context. The reference shall be such that it uniquely defines the object instance in the given context. For example, if a data prototype is declared as a role within an SwcInternalBehavior, it is not enough to state the SwcInternalBehavior as context and the aggregated data prototype as target. In addition, the reference shall also include the complete path identifying the instance of the component prototype that contains the particular instance of SwcInternalBehavior. InstanceRef implemented by: AnyInstanceRef
        self.upstreamReferenceIRef: Optional[AnyInstanceRef] = None

    def getEcuExtractReferenceIRef(self) -> Optional[AnyInstanceRef]:
        """
        Refers to the instance in the ECU extract. This is valid only, if the FlatMap is used in the context of an ECU extract. The reference shall be such that it uniquely defines the object instance. For example, if a data prototype is declared as a role within an SwcInternalBehavior, it is not enough to state the SwcInternalBehavior as context and the aggregated data prototype as target. In addition, the reference shall also include the complete path identifying instance of the component prototype and the AtomicSoftwareComponentType, which is refered by the particular SwcInternalBehavior. InstanceRef implemented by: AnyInstanceRef
        """
        return self.ecuExtractReferenceIRef

    def setEcuExtractReferenceIRef(self, value: Optional[AnyInstanceRef]) -> "FlatInstanceDescriptor":
        """
        Refers to the instance in the ECU extract. This is valid only, if the FlatMap is used in the context of an ECU extract. The reference shall be such that it uniquely defines the object instance. For example, if a data prototype is declared as a role within an SwcInternalBehavior, it is not enough to state the SwcInternalBehavior as context and the aggregated data prototype as target. In addition, the reference shall also include the complete path identifying instance of the component prototype and the AtomicSoftwareComponentType, which is refered by the particular SwcInternalBehavior. InstanceRef implemented by: AnyInstanceRef

        A None value is a no-op and does not overwrite an existing ecuExtractReferenceIRef.
        """
        if value is not None:
            self.ecuExtractReferenceIRef = value
        return self

    def getRole(self) -> Optional[Identifier]:
        """
        The role denotes the particular role of the downstream memory location described by this FlatInstanceDescriptor. It applies to use case where one upstream object results in multiple downstream objects, e.g. ModeDeclarationGroupPrototypes which are measurable. In this case the RTE will provide locations for current mode, previous mode and next mode.
        """
        return self.role

    def setRole(self, value: Optional[Identifier]) -> "FlatInstanceDescriptor":
        """
        The role denotes the particular role of the downstream memory location described by this FlatInstanceDescriptor. It applies to use case where one upstream object results in multiple downstream objects, e.g. ModeDeclarationGroupPrototypes which are measurable. In this case the RTE will provide locations for current mode, previous mode and next mode.

        A None value is a no-op and does not overwrite an existing role.
        """
        if value is not None:
            self.role = value
        return self

    def getRtePluginProps(self) -> Optional[RtePluginProps]:
        """
        The properties of a communication graph with respect to the utilization of RTE Implementation Plug-in.
        """
        return self.rtePluginProps

    def setRtePluginProps(self, value: Optional[RtePluginProps]) -> "FlatInstanceDescriptor":
        """
        The properties of a communication graph with respect to the utilization of RTE Implementation Plug-in.

        A None value is a no-op and does not overwrite an existing rtePluginProps.
        """
        if value is not None:
            self.rtePluginProps = value
        return self

    def getSwDataDefProps(self) -> Optional[SwDataDefProps]:
        """
        The properties of this FlatInstanceDescriptor.
        """
        return self.swDataDefProps

    def setSwDataDefProps(self, value: Optional[SwDataDefProps]) -> "FlatInstanceDescriptor":
        """
        The properties of this FlatInstanceDescriptor.

        A None value is a no-op and does not overwrite an existing swDataDefProps.
        """
        if value is not None:
            self.swDataDefProps = value
        return self

    def getUpstreamReferenceIRef(self) -> Optional[AnyInstanceRef]:
        """
        Refers to the instance in the context of an "upstream" description, which could be: the SYSTEM_DESCRIPTION, or SYSTEM_EXTRACT, or ECU_SYSTEM_DESCRIPTION, or SW_CLUSTER_SYSTEM_DESCRIPTION, or the basic software module description (in this case only the target reference of the AnyInstanceRef is needed), or (if a flat map is used in preliminary context) a description of an atomic component or composition. This reference is optional in case the flat map is used in ECU context. The reference shall be such that it uniquely defines the object instance in the given context. For example, if a data prototype is declared as a role within an SwcInternalBehavior, it is not enough to state the SwcInternalBehavior as context and the aggregated data prototype as target. In addition, the reference shall also include the complete path identifying the instance of the component prototype that contains the particular instance of SwcInternalBehavior. InstanceRef implemented by: AnyInstanceRef
        """
        return self.upstreamReferenceIRef

    def setUpstreamReferenceIRef(self, value: Optional[AnyInstanceRef]) -> "FlatInstanceDescriptor":
        """
        Refers to the instance in the context of an "upstream" description, which could be: the SYSTEM_DESCRIPTION, or SYSTEM_EXTRACT, or ECU_SYSTEM_DESCRIPTION, or SW_CLUSTER_SYSTEM_DESCRIPTION, or the basic software module description (in this case only the target reference of the AnyInstanceRef is needed), or (if a flat map is used in preliminary context) a description of an atomic component or composition. This reference is optional in case the flat map is used in ECU context. The reference shall be such that it uniquely defines the object instance in the given context. For example, if a data prototype is declared as a role within an SwcInternalBehavior, it is not enough to state the SwcInternalBehavior as context and the aggregated data prototype as target. In addition, the reference shall also include the complete path identifying the instance of the component prototype that contains the particular instance of SwcInternalBehavior. InstanceRef implemented by: AnyInstanceRef

        A None value is a no-op and does not overwrite an existing upstreamReferenceIRef.
        """
        if value is not None:
            self.upstreamReferenceIRef = value
        return self


from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import AtpBlueprintable  # noqa: E402


class FlatMap(AtpBlueprintable, ARElement):
    """
    Contains a flat list of references to software objects. This list is used to identify instances and to resolve name conflicts. The scope is given by the RootSwCompositionPrototype for which it is used, i.e. it can be applied to a system, system extract or ECU-extract. An instance of FlatMap may also be used in a preliminary context, e.g. in the scope of a software component before integration into a system. In this case it is not referred by a RootSwCompositionPrototype.
    """

    # FlatMap method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 14.1, p.966
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createFlatInstanceDescriptor [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getInstances                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    #
    # Base chain (Rule 0001.2 / XSD-BASE, 2026-12-15 re-sync): the R23-11
    # FLAT-MAP complexType (AUTOSAR_00052.xsd L59445) sequences AR-OBJECT ->
    # REFERRABLE -> MULTILANGUAGE-REFERRABLE -> IDENTIFIABLE -> COLLECTABLE-ELEMENT
    # -> PACKAGEABLE-ELEMENT -> AR-ELEMENT -> ATP-BLUEPRINT -> ATP-BLUEPRINTABLE ->
    # FLAT-MAP, so the schema parent group leads: FlatMap(AtpBlueprintable, ARElement).
    # Both are named in Table 14.1's Base row (a diamond, not two parallel chains).
    # AtpBlueprintable is an empty R23-11 Table C.14 marker with no own attributes,
    # so no members move; ARElement stays direct so the PackageableElement ->
    # CollectableElement -> Identifiable chain and VariationPointCapable remain.
    # MRO = FlatMap -> AtpBlueprintable -> ARElement -> PackageableElement ->
    # CollectableElement -> Identifiable -> ... -> ARObject -> VariationPointCapable
    # -> ABC; every field initializes once via cooperative super(). AtpBlueprint is
    # not added: its blueprintPolicy/shortNamePattern belong to its own hierarchy,
    # not FlatMap's attributes.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # A descriptor instance aggregated in the flat map. The variation point accounts for the fact, that the system in scope can be subject to variability, and thus the existence of some instances is variable. The aggregation has been made splitable because the content might be contributed by different stakeholders at different times in the workflow. Plus, the overall size might be so big that eventually it becomes more manageable if it is distributed over several files.
        self.instances: List[FlatInstanceDescriptor] = []

    def createFlatInstanceDescriptor(self, short_name: str) -> FlatInstanceDescriptor:
        """
        A descriptor instance aggregated in the flat map. The variation point accounts for the fact, that the system in scope can be subject to variability, and thus the existence of some instances is variable. The aggregation has been made splitable because the content might be contributed by different stakeholders at different times in the workflow. Plus, the overall size might be so big that eventually it becomes more manageable if it is distributed over several files.
        """
        if not self.IsReferrableElementExists(short_name, FlatInstanceDescriptor):
            element = FlatInstanceDescriptor(self, short_name)
            self.addReferrableElement(element)
            self.instances.append(element)
        return cast(FlatInstanceDescriptor, self.getReferrableElement(short_name, FlatInstanceDescriptor))

    def getInstances(self) -> List[FlatInstanceDescriptor]:
        """
        A descriptor instance aggregated in the flat map. The variation point accounts for the fact, that the system in scope can be subject to variability, and thus the existence of some instances is variable. The aggregation has been made splitable because the content might be contributed by different stakeholders at different times in the workflow. Plus, the overall size might be so big that eventually it becomes more manageable if it is distributed over several files.
        """
        return self.instances


class AliasNameAssignment(ARObject, VariationPointCapable):
    """
    This meta-class represents the ability to associate an alternative name to a flat representations or an Identifiable. The usage of this name is defined outside of AUTOSAR. For example this name can be used by MCD tools or as a name for component instances in the ECU extract. Note that flatInstance and identifiable are mutually exclusive.
    """

    # AliasNameAssignment method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 9.3, p.175
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getFlatInstanceRef          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setFlatInstanceRef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getLabel                    [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] setLabel                    [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] getShortLabel               [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] setShortLabel               [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()

        # Assignment of a unique name to a flat representation. Tags: xml.sequenceOffset=60
        self.flatInstanceRef: Optional[RefType] = None

        # Assignment of a unique name to an Identifiable. Tags: xml.sequenceOffset=50
        self.identifiableRef: Optional[RefType] = None

        # This represents an "Alias LongName". Tags: xml.sequenceOffset=20
        self.label: Optional[MultilanguageLongName] = None

        # This attribute represents the alias name. It is modeled as string because the alias name is used outside of AUTOSAR and therefore no naming conventions can be applied within AUTOSAR. Stereotypes: atpIdentityContributor Tags: xml.sequenceOffset=10
        self.shortLabel: Optional[String] = None

    def getFlatInstanceRef(self) -> Optional[RefType]:
        """
        Assignment of a unique name to a flat representation. Tags: xml.sequenceOffset=60
        """
        return self.flatInstanceRef

    def setFlatInstanceRef(self, value: Optional[RefType]) -> "AliasNameAssignment":
        """
        Assignment of a unique name to a flat representation. Tags: xml.sequenceOffset=60
        A None value is a no-op and does not overwrite an existing flatInstanceRef.
        """
        if value is not None:
            self.flatInstanceRef = value
        return self

    def getIdentifiableRef(self) -> Optional[RefType]:
        """
        Assignment of a unique name to an Identifiable. Tags: xml.sequenceOffset=50
        """
        return self.identifiableRef

    def setIdentifiableRef(self, value: Optional[RefType]) -> "AliasNameAssignment":
        """
        Assignment of a unique name to an Identifiable. Tags: xml.sequenceOffset=50
        A None value is a no-op and does not overwrite an existing identifiableRef.
        """
        if value is not None:
            self.identifiableRef = value
        return self

    def getLabel(self) -> Optional[MultilanguageLongName]:
        """
        This represents an "Alias LongName". Tags: xml.sequenceOffset=20
        """
        return self.label

    def setLabel(self, value: Optional[MultilanguageLongName]) -> "AliasNameAssignment":
        """
        This represents an "Alias LongName". Tags: xml.sequenceOffset=20
        A None value is a no-op and does not overwrite an existing label.
        """
        if value is not None:
            self.label = value
        return self

    def getShortLabel(self) -> Optional[String]:
        """
        This attribute represents the alias name. It is modeled as string because the alias name is used outside of AUTOSAR and therefore no naming conventions can be applied within AUTOSAR. Stereotypes: atpIdentityContributor Tags: xml.sequenceOffset=10
        """
        return self.shortLabel

    def setShortLabel(self, value: Optional[String]) -> "AliasNameAssignment":
        """
        This attribute represents the alias name. It is modeled as string because the alias name is used outside of AUTOSAR and therefore no naming conventions can be applied within AUTOSAR. Stereotypes: atpIdentityContributor Tags: xml.sequenceOffset=10
        A None value is a no-op and does not overwrite an existing shortLabel.
        """
        if value is not None:
            self.shortLabel = value
        return self


class AliasNameSet(ARElement):
    """
    This meta-class represents a set of AliasNames. The AliasNameSet can for example be an input to the A2L-Generator. Tags: atp.recommendedPackage=AliasNameSets
    """

    # AliasNameSet method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 9.2, p.174
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAliasNames               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addAliasName                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # AliasNames contained in the AliasNameSet. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=aliasName.shortLabel, aliasName.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        self.aliasNames: List[AliasNameAssignment] = []

    def addAliasName(self, value: Optional[AliasNameAssignment]) -> "AliasNameSet":
        """
        AliasNames contained in the AliasNameSet. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=aliasName.shortLabel, aliasName.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not append to aliasNames.
        """
        if value is not None:
            self.aliasNames.append(value)
        return self

    def getAliasNames(self) -> List[AliasNameAssignment]:
        """
        AliasNames contained in the AliasNameSet. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=aliasName.shortLabel, aliasName.variation Point.shortLabel vh.latestBindingTime=preCompileTime
        """
        return self.aliasNames
