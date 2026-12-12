"""
This module contains classes for representing identifiable elements in AUTOSAR models
in the GenericStructure module.
"""

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonDiagnostics import DiagnosticParameter

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import (
    ARObject,
    BinaryManifestItemValue,
    ClassTailoring,
    CpSoftwareClusterCommunicationResourceProps,
    FMAttributeValue,
    DdsCpServiceInstanceEvent,
    DdsCpServiceInstanceOperation,
    DdsDeadline,
    DdsDestinationOrder,
    DdsDurability,
    DdsDurabilityService,
    DdsHistory,
    DdsLatencyBudget,
    DdsLifespan,
    DdsLiveliness,
    DdsOwnership,
    DdsOwnershipStrength,
    DdsReliability,
    DdsResourceLimits,
    DdsTopicData,
    DdsTransportPriority,
    DiagnosticAbstractParameter,
    EthTSynSubTlvConfig,
    RoleBasedResourceDependency,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Enumerations import BindingTimeEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    Address,
    AnyVersionString,
    CategoryString,
    DiagnosticConnectedIndicatorBehaviorEnum,
    DiagnosticDebounceBehaviorEnum,
    FMFeatureSelectionState,
    Float,
    GlobalTimeCrcSupportEnum,
    GlobalTimeCrcValidationEnum,
    GlobalTimeIcvSupportEnum,
    GlobalTimeIcvVerificationEnum,
    Identifier,
    Limit,
    Numerical,
    PositiveInteger,
    Boolean,
    RefType,
    SecurityEventContextDataSourceEnum,
    SecurityEventReportingModeEnum,
    String,
    SymbolString,
    TimeValue,
    VerbatimString,
    DefaultValueApplicationStrategyEnum,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
from abc import ABC
from typing import Dict, List, Optional, TYPE_CHECKING, Union, cast

if TYPE_CHECKING:
    from armodel.models.M2.AUTOSARTemplates.FeatureModelTemplate import FMConditionByFeaturesAndAttributes, FMConditionByFeaturesAndSwSystemconsts
    from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.AnyInstanceRef import FunctionGroupStateInFunctionGroupSetInstanceRef
    from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import SecurityEventContextData
    from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import AbstractCondition, ClassTailoring
    from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ModelRestrictionTypes import ValueRestrictionWithSeverity
    from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import MultiplicityRestrictionWithSeverity, VariationRestrictionWithSeverity
    from armodel.models.M2.MSR.AsamHdo.AdminData import AdminData
    from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName, MultiLanguageOverviewParagraph
    from armodel.models.M2.MSR.Documentation.TextModel.SingleLanguageData import SingleLanguageLongName
    from armodel.models.M2.MSR.Documentation.Annotation import Annotation
    from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
    from armodel.models.M2.AUTOSARTemplates.CommonStructure.ImplementationDataTypes import ArraySizeSemanticsEnum
    from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagEventDebounceAlgorithm, DiagEventDebounceCounterBased, DiagEventDebounceMonitorInternal, DiagEventDebounceTimeBased
    from armodel.models.M2.AUTOSARTemplates.SystemTemplate.InstanceRefs import (
        ModeDeclarationGroupPrototypeInSystemInstanceRef,
        OperationInSystemInstanceRef,
        ParameterDataPrototypeInSystemInstanceRef,
        TriggerInSystemInstanceRef,
        VariableDataPrototypeInSystemInstanceRef,
    )
    from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps


class Referrable(ARObject, ABC):
    """
    Instances of this class can be referred to by their identifier (while adhering to namespace borders).
    """

    # Referrable method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.10, p.63
    # Spec verified: R23-11 (2026-10-11, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] short_name             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] short_name             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getShortName           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getParent              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] fullName              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] full_name              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getFullName            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addShortNameFragment   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getShortNameFragments  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    #
    # The Table 4.10 `shortName` attribute is the plain attribute `self.shortName` (the spec
    # Attribute-column name, Rule 0001.5); `getShortName()` is its accessor. The `short_name`
    # property rows above are the deprecated backward-compatibility alias only — it emits a
    # DeprecationWarning and forwards to `shortName`.
    #
    # Internal members (no Table 4.10 counterpart — structural link / derived path helpers,
    # cf. the ARObject `parent` decision in docs/examples/method_deviation_by_class_v2.md):
    # `parent`/`getParent` carry the containment link every Referrable is constructed with;
    # `fullName`/`getFullName` derive the slash-joined qualified path from it. `full_name` is the
    # deprecated alias of `fullName` (paired with the `shortName`/`short_name` aliasing above).

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is Referrable:
            raise TypeError("Referrable is an abstract class.")

        super().__init__()

        self.parent: Optional[ARObject] = parent

        # This specifies an identifying shortName for the object. It needs to be unique within its context and is intended for humans but even more for technical reference. Stereotypes: atpIdentityContributor Tags: xml.enforceMinMultiplicity=true xml.sequenceOffset=-100
        self.shortName: str = short_name

        # This specifies how the Referrable.shortName is composed of several shortNameFragments. Tags: xml.sequenceOffset=-90
        self.shortNameFragments: List[ShortNameFragment] = []

    @property
    def short_name(self) -> str:
        """
        Deprecated alias for `shortName`, the Table 4.10 attribute name.

        Use `shortName` (or `getShortName()`) instead; this alias is kept only for
        backward compatibility and will be removed.
        """
        warnings.warn("Referrable.short_name is deprecated; use Referrable.shortName instead.", DeprecationWarning, stacklevel=2)
        return self.shortName

    @short_name.setter
    def short_name(self, value: str):
        """
        Deprecated alias for `shortName`, the Table 4.10 attribute name.

        Use `shortName` instead; this alias is kept only for backward compatibility
        and will be removed.
        """
        warnings.warn("Referrable.short_name is deprecated; use Referrable.shortName instead.", DeprecationWarning, stacklevel=2)
        self.shortName = value

    def getShortName(self) -> str:
        """
        This specifies an identifying shortName for the object. It needs to be unique within its context and is intended for humans but even more for technical reference. Stereotypes: atpIdentityContributor Tags: xml.enforceMinMultiplicity=true xml.sequenceOffset=-100

        Returns:
            The identifying shortName of this element
        """
        return self.shortName

    def getParent(self) -> ARObject:
        """
        Gets the parent of this referrable element.

        Returns:
            The parent ARObject
        """
        return cast(ARObject, self.parent)

    @property
    def fullName(self) -> str:
        """
        str: The full name of this element, including the parent's full name.

        Raises:
            TypeError: if the parent is neither an `Identifiable` nor a document root.
        """
        # Imported here, not at module scope: AutosarTopLevelStructure imports Identifiable,
        # so a top-level import of AbstractAUTOSAR would be circular.
        from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AbstractAUTOSAR

        if not isinstance(self.parent, (Identifiable, AbstractAUTOSAR)):
            raise TypeError("Referrable.fullName requires an Identifiable or document-root parent; got %s. Pass an Identifiable (or a document root) as the parent." % type(self.parent).__name__)
        return self.parent.fullName + "/" + self.shortName

    @property
    def full_name(self) -> str:
        """
        Deprecated alias for `fullName`.

        Use `fullName` (or `getFullName()`) instead; this alias is kept only for
        backward compatibility and will be removed.
        """
        warnings.warn("Referrable.full_name is deprecated; use Referrable.fullName instead.", DeprecationWarning, stacklevel=2)
        return self.fullName

    def getFullName(self) -> str:
        """
        Gets the full name of this element, including the parent's full name.

        Returns:
            The full name of this element
        """
        return self.fullName

    def addShortNameFragment(self, value: Optional[ShortNameFragment]) -> Referrable:
        """
        This specifies how the Referrable.shortName is composed of several shortNameFragments. Tags: xml.sequenceOffset=-90
        A None value is a no-op and does not append anything.

        Args:
            value: The ShortNameFragment to add

        Returns:
            self for method chaining
        """
        if value is not None:
            self.shortNameFragments.append(value)
        return self

    def getShortNameFragments(self) -> List[ShortNameFragment]:
        """
        This specifies how the Referrable.shortName is composed of several shortNameFragments. Tags: xml.sequenceOffset=-90

        Returns:
            List of ShortNameFragment instances
        """
        return self.shortNameFragments


class ShortNameFragment(ARObject):
    """
    This class describes how the Referrable.shortName is composed of several shortNameFragments.
    """

    # ShortNameFragment method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.13, p.64
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getFragment     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setFragment     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRole         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRole         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This specifies a single shortName (fragment) which is part of the composed shortName. Tags: xml.sequenceOffset=20
        self.fragment: Optional[Identifier] = None

        # This specifies the role of fragment to define e.g. the order of the fragments. Tags: xml.sequenceOffset=10
        self.role: Optional[String] = None

    def getFragment(self) -> Optional[Identifier]:
        """
        This specifies a single shortName (fragment) which is part of the composed shortName.
        """
        return self.fragment

    def setFragment(self, value: Optional[Identifier]) -> ShortNameFragment:
        """
        This specifies a single shortName (fragment) which is part of the composed shortName. A None value is a no-op and does not overwrite an existing fragment.
        """
        if value is not None:
            self.fragment = value
        return self

    def getRole(self) -> Optional[String]:
        """
        This specifies the role of fragment to define e.g. the order of the fragments.
        """
        return self.role

    def setRole(self, value: Optional[String]) -> ShortNameFragment:
        """
        This specifies the role of fragment to define e.g. the order of the fragments. A None value is a no-op and does not overwrite an existing role.
        """
        if value is not None:
            self.role = value
        return self


class MultilanguageReferrable(Referrable, ABC):
    """
    Instances of this class can be referred to by their identifier (while adhering to namespace borders). They also may have a longName. But they are not considered to contribute substantially to the overall structure of an AUTOSAR description. In particular it does not contain other Referrables.
    """

    # MultilanguageReferrable method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.11, p.64
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getLongName   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setLongName   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is MultilanguageReferrable:
            raise TypeError("MultilanguageReferrable is an abstract class.")

        super().__init__(parent, short_name)

        # This specifies the long name of the object. Long name is targeted to human readers and acts like a headline.
        self.longName: Optional[MultilanguageLongName] = None

    def getLongName(self) -> Optional[MultilanguageLongName]:
        """
        This specifies the long name of the object. Long name is targeted to human readers and acts like a headline.
        """
        return self.longName

    def setLongName(self, value: Optional[MultilanguageLongName]) -> MultilanguageReferrable:
        """
        This specifies the long name of the object. Long name is targeted to human readers and acts like a headline.
        A None value is a no-op and does not overwrite an existing longName.

        Args:
            value: The long name to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.longName = value
        return self


class SingleLanguageReferrable(Referrable, ABC):
    """
    Instances of this class can be referred to by their identifier (while adhering to namespace borders). They also may have a longName but in one language only. Specializations of this class only occur as inline elements in one particular language. Therefore they aggregate But they are not considered to contribute substantially to the overall structure of an AUTOSAR description. In particular it does not contain other Referrables.
    """

    # SingleLanguageReferrable method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.12, p.64
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getLongName1   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setLongName1   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is SingleLanguageReferrable:
            raise TypeError("SingleLanguageReferrable is an abstract class.")

        super().__init__(parent, short_name)

        # This specifies the long name of the object. The role is longName1 for compatibiilty to ASAM FSX
        self.longName1: Optional[SingleLanguageLongName] = None

    def getLongName1(self) -> Optional[SingleLanguageLongName]:
        """
        This specifies the long name of the object. The role is longName1 for compatibiilty to ASAM FSX
        """
        return self.longName1

    def setLongName1(self, value: Optional[SingleLanguageLongName]) -> SingleLanguageReferrable:
        """
        This specifies the long name of the object. The role is longName1 for compatibiilty to ASAM FSX. A None value is a no-op and does not overwrite an existing longName1.
        """
        if value is not None:
            self.longName1 = value
        return self


class Identifiable(MultilanguageReferrable, ABC):
    """
    Instances of this class can be referred to by their identifier (within the namespace borders). In addition to this, Identifiables are objects which contribute significantly to the overall structure of an AUTOSAR description. In particular, Identifiables might contain Identifiables.
    """

    # Identifiable method parity checklist:
    # Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.4, p.61 (R23-11)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAdminData       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setAdminData       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] removeAdminData    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addAnnotation      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getAnnotations     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getCategory        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCategory        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDesc            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDesc            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIntroduction    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIntroduction    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getUuid            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setUuid            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # Internal members (no spec counterpart — element-collection infra, cf. the CollectableElement
    # decision in docs/examples/method_deviation_by_class_v2.md). Owned here because some direct
    # subclasses, e.g. Fibex PhysicalChannel, are not CollectableElement:
    # [x] getTotalReferrableElement    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] removeReferrableElement      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getReferrableElements        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addReferrableElement         [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getReferrableElement         [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] IsReferrableElementExists    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    #
    # Deviation RESOLVED: variationPoint was never a Table 4.4 attribute of
    # Identifiable (the IDENTIFIABLE group carries no VARIATION-POINT in the XSD).
    # Capability now lives in the VariationPointCapable mixin, anchored on the
    # XSD atpVariation classes (see VariationPointCapable.py and
    # docs/superpowers/plans/vp_anchors.txt).

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is Identifiable:
            raise TypeError("Identifiable is an abstract class.")

        super().__init__(parent, short_name)

        # This represents the administrative data for the identifiable object.
        self.adminData: Optional[AdminData] = None

        # Possibility to provide additional notes while defining a model element (e.g. the ECU Configuration Parameter Values). These are not intended as documentation but are mere design notes.
        self.annotations: List[Annotation] = []

        # The category is a keyword that specializes the semantics of the Identifiable. It affects the expected existence of attributes and the applicability of constraints.
        self.category: Optional[CategoryString] = None

        # This represents a general but brief (one paragraph) description what the object in question is about. It is only one paragraph! Desc is intended to be collected into overview tables. This property helps a human reader to identify the object in question. More elaborate documentation, (in particular how the object is built or used) should go to "introduction".
        self.desc: Optional[MultiLanguageOverviewParagraph] = None

        # This represents more information about how the object in question is built or is used. Therefore it is a DocumentationBlock.
        self.introduction: Optional[DocumentationBlock] = None

        # The purpose of this attribute is to provide a globally unique identifier for an instance of a meta-class. The values of this attribute should be globally unique strings prefixed by the type of identifier. For example, to include a DCE UUID as defined by The Open Group, the UUID would be preceded by "DCE:". The values of this attribute may be used to support merging of different AUTOSAR models. The form of the UUID (Universally Unique Identifier) is taken from a standard defined by the Open Group (was Open Software Foundation). This standard is widely used, including by Microsoft for COM (GUIDs) and by many companies for DCE, which is based on CORBA. The method for generating these 128-bit IDs is published in the standard and the effectiveness and uniqueness of the IDs is not in practice disputed. If the id namespace is omitted, DCE is assumed. An example is "DCE:2fac1234-31f8-11b4-a222-08002b34c003". The uuid attribute has no semantic meaning for an AUTOSAR model and there is no requirement for AUTOSAR tools to manage the timestamp.
        self.uuid: Optional[String] = None

        # Element collection registry (shared infra; kept on Identifiable because some direct subclasses, e.g. Fibex PhysicalChannel, are not CollectableElement).
        self.referrableElements: List[Referrable] = []

        self.referrableElementMappings: Dict[str, List[Referrable]] = {}

    def getAdminData(self) -> Optional[AdminData]:
        """
        This represents the administrative data for the identifiable object.
        """
        return self.adminData

    def setAdminData(self, value: Optional[AdminData]) -> Identifiable:
        """
        This represents the administrative data for the identifiable object. Only sets the value if it is not None.
        """
        if value is not None:
            self.adminData = value
        return self

    def removeAdminData(self) -> None:
        """
        Removes the administrative data for this identifiable element.
        """
        self.adminData = None

    def addAnnotation(self, annotation: Optional[Annotation]) -> Identifiable:
        """
        Possibility to provide additional notes while defining a model element (e.g. the ECU Configuration Parameter Values). These are not intended as documentation but are mere design notes. A None value is a no-op and does not append anything.
        """
        if annotation is not None:
            self.annotations.append(annotation)
        return self

    def getAnnotations(self) -> List[Annotation]:
        """
        Possibility to provide additional notes while defining a model element (e.g. the ECU Configuration Parameter Values). These are not intended as documentation but are mere design notes.
        """
        return self.annotations

    def getCategory(self) -> Optional[CategoryString]:
        """
        The category is a keyword that specializes the semantics of the Identifiable. It affects the expected existence of attributes and the applicability of constraints.
        """
        return self.category

    def setCategory(self, value: Optional[Union[CategoryString, str]]) -> Identifiable:
        """
        The category is a keyword that specializes the semantics of the Identifiable. It affects the expected existence of attributes and the applicability of constraints. Only sets the value if it is not None.
        """
        if value is not None:
            if isinstance(value, str):
                self.category = CategoryString().setValue(value)
            else:
                self.category = value
        return self

    def getDesc(self) -> Optional[MultiLanguageOverviewParagraph]:
        """
        This represents a general but brief (one paragraph) description what the object in question is about. It is only one paragraph! Desc is intended to be collected into overview tables. This property helps a human reader to identify the object in question. More elaborate documentation, (in particular how the object is built or used) should go to "introduction".
        """
        return self.desc

    def setDesc(self, value: Optional[MultiLanguageOverviewParagraph]) -> Identifiable:
        """
        This represents a general but brief (one paragraph) description what the object in question is about. It is only one paragraph! Desc is intended to be collected into overview tables. This property helps a human reader to identify the object in question. More elaborate documentation, (in particular how the object is built or used) should go to "introduction". Only sets the value if it is not None.
        """
        if value is not None:
            self.desc = value
        return self

    def getIntroduction(self) -> Optional[DocumentationBlock]:
        """
        This represents more information about how the object in question is built or is used. Therefore it is a DocumentationBlock.
        """
        return self.introduction

    def setIntroduction(self, value: Optional[DocumentationBlock]) -> Identifiable:
        """
        This represents more information about how the object in question is built or is used. Therefore it is a DocumentationBlock. Only sets the value if it is not None.
        """
        if value is not None:
            self.introduction = value
        return self

    def getUuid(self) -> Optional[String]:
        """
        The purpose of this attribute is to provide a globally unique identifier for an instance of a meta-class. The values of this attribute should be globally unique strings prefixed by the type of identifier. For example, to include a DCE UUID as defined by The Open Group, the UUID would be preceded by "DCE:". The values of this attribute may be used to support merging of different AUTOSAR models. The form of the UUID (Universally Unique Identifier) is taken from a standard defined by the Open Group (was Open Software Foundation). This standard is widely used, including by Microsoft for COM (GUIDs) and by many companies for DCE, which is based on CORBA. The method for generating these 128-bit IDs is published in the standard and the effectiveness and uniqueness of the IDs is not in practice disputed. If the id namespace is omitted, DCE is assumed. An example is "DCE:2fac1234-31f8-11b4-a222-08002b34c003". The uuid attribute has no semantic meaning for an AUTOSAR model and there is no requirement for AUTOSAR tools to manage the timestamp.
        """
        return self.uuid

    def setUuid(self, value: Optional[String]) -> Identifiable:
        """
        The purpose of this attribute is to provide a globally unique identifier for an instance of a meta-class. The values of this attribute should be globally unique strings prefixed by the type of identifier. For example, to include a DCE UUID as defined by The Open Group, the UUID would be preceded by "DCE:". The values of this attribute may be used to support merging of different AUTOSAR models. The form of the UUID (Universally Unique Identifier) is taken from a standard defined by the Open Group (was Open Software Foundation). This standard is widely used, including by Microsoft for COM (GUIDs) and by many companies for DCE, which is based on CORBA. The method for generating these 128-bit IDs is published in the standard and the effectiveness and uniqueness of the IDs is not in practice disputed. If the id namespace is omitted, DCE is assumed. An example is "DCE:2fac1234-31f8-11b4-a222-08002b34c003". The uuid attribute has no semantic meaning for an AUTOSAR model and there is no requirement for AUTOSAR tools to manage the timestamp. Only sets the value if it is not None.
        """
        if value is not None:
            self.uuid = value
        return self

    def getTotalReferrableElement(self) -> int:
        """
        Gets the total number of elements in this collection.

        Returns:
            The count of elements in the collection
        """
        return len(self.referrableElements)

    def removeReferrableElement(self, short_name: str, type=None) -> None:
        """
        Removes an element from this collection.

        Args:
            short_name: The short name of the element to remove
            type: The type of element to remove (optional)
        """
        if short_name not in self.referrableElementMappings:
            raise KeyError("Invalid key <%s> for removing element" % short_name)
        if type is None:
            item = self.referrableElementMappings[short_name][0]
        else:
            item = next(filter(lambda a: isinstance(a, type), self.referrableElementMappings[short_name]))
        if item is not None:
            self.referrableElements.remove(item)
            self.referrableElementMappings[short_name].remove(item)

    def getReferrableElements(self) -> List[Referrable]:
        """
        Gets the list of elements in this collection.

        Returns:
            List of Referrable instances
        """
        return self.referrableElements

    def addReferrableElement(self, element: Referrable) -> None:
        """
        Adds an element to this collection.

        Args:
            element: The element to add
        """
        short_name = element.getShortName()
        if not self.IsReferrableElementExists(short_name, type(element)):
            self.referrableElements.append(element)
            if short_name not in self.referrableElementMappings:
                self.referrableElementMappings[short_name] = []
            self.referrableElementMappings[short_name].append(element)

    def getReferrableElement(self, short_name: str, type=None) -> Optional[Referrable]:
        """
        Gets an element from this collection by short name and type.

        Args:
            short_name: The short name of the element to find
            type: The type of element to find (optional)

        Returns:
            The found Referrable instance, or None if not found
        """
        if short_name not in self.referrableElementMappings:
            return None
        if type is not None:
            result = list(filter(lambda a: isinstance(a, type), self.referrableElementMappings[short_name]))
            if len(result) == 0:
                return None
            return result[0]
        return self.referrableElementMappings[short_name][0]

    def IsReferrableElementExists(self, short_name: str, type=None) -> bool:
        """
        Checks if an element with the specified short name and type exists in this collection.

        Args:
            short_name: The short name of the element to check
            type: The type of element to check (optional)

        Returns:
            True if the element exists, False otherwise
        """
        if type is None:
            return short_name in self.referrableElementMappings
        if short_name in self.referrableElementMappings:
            return any(isinstance(a, type) for a in self.referrableElementMappings[short_name])
        return False


class DiagnosticConnectedIndicator(Identifiable):
    """Description of indicators that are defined per DiagnosticEvent."""

    # DiagnosticConnectedIndicator method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.152, p.167
    # Spec verified: R23-11
    # Base: ARObject, Identifiable, MultilanguageReferrable, Referrable
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                                   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBehavior                                [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] setBehavior                                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getHealingCycleRef                         [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] setHealingCycleRef                         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getHealingCycleCounterThreshold            [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] setHealingCycleCounterThreshold            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIndicatorRef                            [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] setIndicatorRef                            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIndicatorFailureCycleCounterThreshold   [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] setIndicatorFailureCycleCounterThreshold   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Behavior of the linked indicator.
        self.behavior: Optional[DiagnosticConnectedIndicatorBehaviorEnum] = None

        # The deactivation of indicators per event is defined as healing of a diagnostic event. The operation cycle in which the warning indicator will be switched off is defined here.
        self.healingCycleRef: Optional[RefType] = None

        # This attribute defines the number of healing cycles for the WarningIndicatorOffCriteria Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime
        self.healingCycleCounterThreshold: Optional[PositiveInteger] = None

        # Reference to the used indicator.
        self.indicatorRef: Optional[RefType] = None

        # This attribute defines the number of failure cycles for the WarningIndicatorOnCriteria. Please note that this attribute is not relevant for the Adaptive Platform.
        self.indicatorFailureCycleCounterThreshold: Optional[PositiveInteger] = None

    def getBehavior(self) -> Optional[DiagnosticConnectedIndicatorBehaviorEnum]:
        """
        Behavior of the linked indicator.
        """
        return self.behavior

    def setBehavior(self, value: Optional[DiagnosticConnectedIndicatorBehaviorEnum]) -> DiagnosticConnectedIndicator:
        """
        Behavior of the linked indicator.

        A None value is a no-op and does not overwrite an existing behavior.
        """
        if value is not None:
            self.behavior = value
        return self

    def getHealingCycleRef(self) -> Optional[RefType]:
        """
        The deactivation of indicators per event is defined as healing of a diagnostic event. The operation cycle in which the warning indicator will be switched off is defined here.
        """
        return self.healingCycleRef

    def setHealingCycleRef(self, value: Optional[RefType]) -> DiagnosticConnectedIndicator:
        """
        The deactivation of indicators per event is defined as healing of a diagnostic event. The operation cycle in which the warning indicator will be switched off is defined here.

        A None value is a no-op and does not overwrite an existing healingCycleRef.
        """
        if value is not None:
            self.healingCycleRef = value
        return self

    def getHealingCycleCounterThreshold(self) -> Optional[PositiveInteger]:
        """
        This attribute defines the number of healing cycles for the WarningIndicatorOffCriteria Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime
        """
        return self.healingCycleCounterThreshold

    def setHealingCycleCounterThreshold(self, value: Optional[PositiveInteger]) -> DiagnosticConnectedIndicator:
        """
        This attribute defines the number of healing cycles for the WarningIndicatorOffCriteria Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime

        A None value is a no-op and does not overwrite an existing healingCycleCounterThreshold.
        """
        if value is not None:
            self.healingCycleCounterThreshold = value
        return self

    def getIndicatorRef(self) -> Optional[RefType]:
        """
        Reference to the used indicator.
        """
        return self.indicatorRef

    def setIndicatorRef(self, value: Optional[RefType]) -> DiagnosticConnectedIndicator:
        """
        Reference to the used indicator.

        A None value is a no-op and does not overwrite an existing indicatorRef.
        """
        if value is not None:
            self.indicatorRef = value
        return self

    def getIndicatorFailureCycleCounterThreshold(self) -> Optional[PositiveInteger]:
        """
        This attribute defines the number of failure cycles for the WarningIndicatorOnCriteria. Please note that this attribute is not relevant for the Adaptive Platform.
        """
        return self.indicatorFailureCycleCounterThreshold

    def setIndicatorFailureCycleCounterThreshold(self, value: Optional[PositiveInteger]) -> DiagnosticConnectedIndicator:
        """
        This attribute defines the number of failure cycles for the WarningIndicatorOnCriteria. Please note that this attribute is not relevant for the Adaptive Platform.

        A None value is a no-op and does not overwrite an existing indicatorFailureCycleCounterThreshold.
        """
        if value is not None:
            self.indicatorFailureCycleCounterThreshold = value
        return self


# Initialize the CommonStructure package before any import that transitively touches
# AbstractStructure: AbstractStructure's own import of AbstractBlueprintStructure requires
# the CommonStructure package to be present in sys.modules (Task 15 bootstrap-cycle fix).


class Describable(ARObject, ABC):
    """
    This meta-class represents the ability to add a descriptive documentation to non identifiable elements.
    """

    # Describable method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.25, p.438
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer
    # [x] getAdminData                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer
    # [x] setAdminData                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer
    # [x] removeAdminData              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer
    # [x] getCategory                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer
    # [x] setCategory                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer
    # [x] getDesc                      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer
    # [x] setDesc                      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer
    # [x] getIntroduction              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer
    # [x] setIntroduction              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer

    def __init__(self):
        if type(self) is Describable:
            raise TypeError("Describable is an abstract class.")

        super().__init__()

        # This represents the administrative data for the describable object. Stereotypes: atpSplitable Tags: atp.Splitkey=adminData xml.sequenceOffset=-20
        self.adminData: Optional[AdminData] = None

        # The category is a keyword that specializes the semantics of the Describable. It affects the expected existence of attributes and the applicability of constraints. Tags: xml.sequenceOffset=-50
        self.category: Optional[CategoryString] = None

        # This represents a general but brief (one paragraph) description what the object in question is about. It is only one paragraph! Desc is intended to be collected into overview tables. This property helps a human reader to identify the object in question. More elaborate documentation, (in particular how the object is built or used) should go to "introduction". Tags: xml.sequenceOffset=-60
        self.desc: Optional[MultiLanguageOverviewParagraph] = None

        # This represents more information about how the object in question is built or is used. Therefore it is a DocumentationBlock. Tags: xml.sequenceOffset=-30
        self.introduction: Optional[DocumentationBlock] = None

    def getAdminData(self) -> Optional[AdminData]:
        """
        This represents the administrative data for the describable object. Stereotypes: atpSplitable Tags: atp.Splitkey=adminData xml.sequenceOffset=-20
        """
        return self.adminData

    def setAdminData(self, value: Optional[AdminData]):
        """
        This represents the administrative data for the describable object. Stereotypes: atpSplitable Tags: atp.Splitkey=adminData xml.sequenceOffset=-20

        Args:
            value: The administrative data to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.adminData = value
        return self

    def removeAdminData(self):
        """
        Removes the administrative data for this describable element.
        """
        self.adminData = None

    def getCategory(self) -> Optional[CategoryString]:
        """
        The category is a keyword that specializes the semantics of the Describable. It affects the expected existence of attributes and the applicability of constraints. Tags: xml.sequenceOffset=-50
        """
        return self.category

    def setCategory(self, value: Optional[CategoryString]):
        """
        The category is a keyword that specializes the semantics of the Describable. It affects the expected existence of attributes and the applicability of constraints. Tags: xml.sequenceOffset=-50

        Args:
            value: The category to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.category = value
        return self

    def getDesc(self) -> Optional[MultiLanguageOverviewParagraph]:
        """
        This represents a general but brief (one paragraph) description what the object in question is about. It is only one paragraph! Desc is intended to be collected into overview tables. This property helps a human reader to identify the object in question. More elaborate documentation, (in particular how the object is built or used) should go to "introduction". Tags: xml.sequenceOffset=-60
        """
        return self.desc

    def setDesc(self, value: Optional[MultiLanguageOverviewParagraph]):
        """
        This represents a general but brief (one paragraph) description what the object in question is about. It is only one paragraph! Desc is intended to be collected into overview tables. This property helps a human reader to identify the object in question. More elaborate documentation, (in particular how the object is built or used) should go to "introduction". Tags: xml.sequenceOffset=-60

        Args:
            value: The description to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.desc = value
        return self

    def getIntroduction(self) -> Optional[DocumentationBlock]:
        """
        This represents more information about how the object in question is built or is used. Therefore it is a DocumentationBlock. Tags: xml.sequenceOffset=-30
        """
        return self.introduction

    def setIntroduction(self, value: Optional[DocumentationBlock]):
        """
        This represents more information about how the object in question is built or is used. Therefore it is a DocumentationBlock. Tags: xml.sequenceOffset=-30

        Args:
            value: The introduction documentation to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.introduction = value
        return self


class SpecElementReference(Identifiable, ABC):
    """
    This meta-class represents the ability to reference a specification element. Tags: atp.Recommendation=FOR_STANDARDIZATION
    """

    # SpecElementReference method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.4, p.82
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is SpecElementReference:
            raise TypeError("SpecElementReference is an abstract class.")

        super().__init__(parent, short_name)


class DataFormatElementReference(SpecElementReference, ABC):
    """
    This meta-class represents the ability to reference an element of the data format. Tags: atp.Recommendation=FOR_STANDARDIZATION
    """

    # DataFormatElementReference method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.15, p.91
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is DataFormatElementReference:
            raise TypeError("DataFormatElementReference is an abstract class.")

        super().__init__(parent, short_name)


class AbstractClassTailoring(Identifiable):
    """
    This meta-class represents the ability to tailor an abstract class and its subclasses. Tags: atp.Recommendation=FOR_STANDARDIZATION
    """

    # AbstractClassTailoring method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.20, p.101
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createClassContent          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getClassContents            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getMultiplicityRestriction  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMultiplicityRestriction  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getVariationRestriction     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setVariationRestriction     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Specifies the accepted / not accepted content of the class. All rules apply that fullfill the condition of the Class ContentConditional. Tags: xml.sequenceOffset=30
        self.classContents: List[ClassContentConditional] = []

        # Specifies the multiplicity of the class in the current context. Tags: xml.sequenceOffset=10
        self.multiplicityRestriction: Optional[MultiplicityRestrictionWithSeverity] = None

        # Specifies restrictions on the usage of variant handling. Tags: xml.sequenceOffset=20
        self.variationRestriction: Optional[VariationRestrictionWithSeverity] = None

    def createClassContent(self, short_name: str) -> ClassContentConditional:
        """
        Specifies the accepted / not accepted content of the class. All rules apply that fullfill the condition of the Class ContentConditional. Tags: xml.sequenceOffset=30

        Args:
            short_name: The short name of the ClassContentConditional

        Returns:
            The created (or existing) ClassContentConditional
        """
        for item in self.classContents:
            if item.getShortName() == short_name:
                return item
        item = ClassContentConditional(self, short_name)
        self.classContents.append(item)
        return item

    def getClassContents(self) -> List[ClassContentConditional]:
        """
        Specifies the accepted / not accepted content of the class. All rules apply that fullfill the condition of the Class ContentConditional. Tags: xml.sequenceOffset=30
        """
        return self.classContents

    def getMultiplicityRestriction(self) -> Optional[MultiplicityRestrictionWithSeverity]:
        """
        Specifies the multiplicity of the class in the current context. Tags: xml.sequenceOffset=10
        """
        return self.multiplicityRestriction

    def setMultiplicityRestriction(self, value: Optional[MultiplicityRestrictionWithSeverity]) -> AbstractClassTailoring:
        """
        Specifies the multiplicity of the class in the current context. Tags: xml.sequenceOffset=10

        A None value is a no-op and does not overwrite an existing multiplicityRestriction.
        """
        if value is not None:
            self.multiplicityRestriction = value
        return self

    def getVariationRestriction(self) -> Optional[VariationRestrictionWithSeverity]:
        """
        Specifies restrictions on the usage of variant handling. Tags: xml.sequenceOffset=20
        """
        return self.variationRestriction

    def setVariationRestriction(self, value: Optional[VariationRestrictionWithSeverity]) -> AbstractClassTailoring:
        """
        Specifies restrictions on the usage of variant handling. Tags: xml.sequenceOffset=20

        A None value is a no-op and does not overwrite an existing variationRestriction.
        """
        if value is not None:
            self.variationRestriction = value
        return self


class DataFormatElementScope(DataFormatElementReference, ABC):
    """
    This meta-class represents the ability to define the scope within the data format that is subject of a tailoring. Tags: atp.Recommendation=FOR_STANDARDIZATION
    """

    # DataFormatElementScope method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.16, p.91
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is DataFormatElementScope:
            raise TypeError("DataFormatElementScope is an abstract class.")

        super().__init__(parent, short_name)


class AttributeTailoring(DataFormatElementScope, ABC):
    """
    This meta-class represents the ability to tailor attributes. Tags: atp.Recommendation=FOR_STANDARDIZATION
    """

    # AttributeTailoring method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.31, p.109
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is AttributeTailoring:
            raise TypeError("AttributeTailoring is an abstract class.")

        super().__init__(parent, short_name)


class AggregationTailoring(AttributeTailoring):
    """
    This meta-class represents the ability to tailor an aggregation of a class. Tags: atp.Recommendation=FOR_STANDARDIZATION
    """

    # AggregationTailoring method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.34, p.113
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createAbstractClassTailoring [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createConcreteClassTailoring [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTypeTailorings         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Local class tailoring which is applied if the content is contained by this aggregation.
        self.typeTailorings: List[ClassTailoring] = []

    def createAbstractClassTailoring(self, short_name: str) -> AbstractClassTailoring:
        """
        Local class tailoring which is applied if the content is contained by this aggregation.

        Args:
            short_name: The short name of the AbstractClassTailoring

        Returns:
            The created (or existing) AbstractClassTailoring
        """
        for existing in self.typeTailorings:
            if isinstance(existing, AbstractClassTailoring) and existing.getShortName() == short_name:
                return existing
        tailoring = AbstractClassTailoring(self, short_name)
        self.typeTailorings.append(cast(ClassTailoring, tailoring))
        return tailoring

    def createConcreteClassTailoring(self, short_name: str) -> ConcreteClassTailoring:
        """
        Local class tailoring which is applied if the content is contained by this aggregation.

        Args:
            short_name: The short name of the ConcreteClassTailoring

        Returns:
            The created (or existing) ConcreteClassTailoring
        """
        for existing in self.typeTailorings:
            if isinstance(existing, ConcreteClassTailoring) and existing.getShortName() == short_name:
                return existing
        tailoring = ConcreteClassTailoring(self, short_name)
        self.typeTailorings.append(cast(ClassTailoring, tailoring))
        return tailoring

    def getTypeTailorings(self) -> List[ClassTailoring]:
        """
        Local class tailoring which is applied if the content is contained by this aggregation.
        """
        return self.typeTailorings


class ClassContentConditional(Identifiable):
    """
    This meta-class specifies the condition and the tailorings of the content of a class.
    """

    # ClassContentConditional method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.25, p.103
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCondition                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCondition                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createAggregationTailoring     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createPrimitiveAttributeTailoring [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createReferenceTailoring      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getAttributeTailorings       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createConstraintTailoring    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getConstraintTailorings      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createSdgTailoring           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSdgTailorings             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The rules on the content of this class are enabled if the condition validates to true. Tags: xml.sequenceOffset=10
        self.condition: Optional[AbstractCondition] = None

        # Tailorings of the owned and inherited attributes of this Meta Classes Tags: xml.sequenceOffset=20
        self.attributeTailorings: List[AttributeTailoring] = []

        # Specification of tailorings of Constraints of that are owned by this Meta Classes Tags: xml.sequenceOffset=30
        self.constraintTailorings: List[ConstraintTailoring] = []

        # Specification of the applicable Special Data Group Tags: xml.sequenceOffset=40
        self.sdgTailorings: List[SdgTailoring] = []

    def getCondition(self) -> Optional[AbstractCondition]:
        """
        The rules on the content of this class are enabled if the condition validates to true. Tags: xml.sequenceOffset=10
        """
        return self.condition

    def setCondition(self, value: Optional[AbstractCondition]) -> ClassContentConditional:
        """
        The rules on the content of this class are enabled if the condition validates to true. Tags: xml.sequenceOffset=10

        A None value is a no-op and does not overwrite an existing condition.
        """
        if value is not None:
            self.condition = value
        return self

    def createAggregationTailoring(self, short_name: str) -> AggregationTailoring:
        """
        Tailorings of the owned and inherited attributes of this Meta Classes Tags: xml.sequenceOffset=20

        Args:
            short_name: The short name of the AggregationTailoring

        Returns:
            The created (or existing) AggregationTailoring
        """
        for item in self.attributeTailorings:
            if isinstance(item, AggregationTailoring) and item.getShortName() == short_name:
                return item
        item = AggregationTailoring(self, short_name)
        self.attributeTailorings.append(item)
        return item

    def createPrimitiveAttributeTailoring(self, short_name: str) -> PrimitiveAttributeTailoring:
        """
        Tailorings of the owned and inherited attributes of this Meta Classes Tags: xml.sequenceOffset=20

        Args:
            short_name: The short name of the PrimitiveAttributeTailoring

        Returns:
            The created (or existing) PrimitiveAttributeTailoring
        """
        for item in self.attributeTailorings:
            if isinstance(item, PrimitiveAttributeTailoring) and item.getShortName() == short_name:
                return item
        item = PrimitiveAttributeTailoring(self, short_name)
        self.attributeTailorings.append(item)
        return item

    def createReferenceTailoring(self, short_name: str) -> ReferenceTailoring:
        """
        Tailorings of the owned and inherited attributes of this Meta Classes Tags: xml.sequenceOffset=20

        Args:
            short_name: The short name of the ReferenceTailoring

        Returns:
            The created (or existing) ReferenceTailoring
        """
        for item in self.attributeTailorings:
            if isinstance(item, ReferenceTailoring) and item.getShortName() == short_name:
                return item
        item = ReferenceTailoring(self, short_name)
        self.attributeTailorings.append(item)
        return item

    def getAttributeTailorings(self) -> List[AttributeTailoring]:
        """
        Tailorings of the owned and inherited attributes of this Meta Classes Tags: xml.sequenceOffset=20
        """
        return self.attributeTailorings

    def createConstraintTailoring(self, short_name: str) -> ConstraintTailoring:
        """
        Specification of tailorings of Constraints of that are owned by this Meta Classes Tags: xml.sequenceOffset=30

        Args:
            short_name: The short name of the ConstraintTailoring

        Returns:
            The created (or existing) ConstraintTailoring
        """
        for item in self.constraintTailorings:
            if item.getShortName() == short_name:
                return item
        item = ConstraintTailoring(self, short_name)
        self.constraintTailorings.append(item)
        return item

    def getConstraintTailorings(self) -> List[ConstraintTailoring]:
        """
        Specification of tailorings of Constraints of that are owned by this Meta Classes Tags: xml.sequenceOffset=30
        """
        return self.constraintTailorings

    def createSdgTailoring(self, short_name: str) -> SdgTailoring:
        """
        Specification of the applicable Special Data Group Tags: xml.sequenceOffset=40

        Args:
            short_name: The short name of the SdgTailoring

        Returns:
            The created (or existing) SdgTailoring
        """
        for item in self.sdgTailorings:
            if item.getShortName() == short_name:
                return item
        item = SdgTailoring(self, short_name)
        self.sdgTailorings.append(item)
        return item

    def getSdgTailorings(self) -> List[SdgTailoring]:
        """
        Specification of the applicable Special Data Group Tags: xml.sequenceOffset=40
        """
        return self.sdgTailorings


class ConcreteClassTailoring(Identifiable):
    """
    This meta-class represents the ability to tailor a concrete class. Tags: atp.Recommendation=FOR_STANDARDIZATION
    """

    # ConcreteClassTailoring method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.26, p.104
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createClassContent          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getClassContents            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getMultiplicityRestriction  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMultiplicityRestriction  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getVariationRestriction     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setVariationRestriction     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Specifies the accepted / not accepted content of the class. All rules apply that fullfill the condition of the Class ContentConditional. Tags: xml.sequenceOffset=30
        self.classContents: List[ClassContentConditional] = []

        # Specifies the multiplicity of the class in the current context. Tags: xml.sequenceOffset=10
        self.multiplicityRestriction: Optional[MultiplicityRestrictionWithSeverity] = None

        # Specifies restrictions on the usage of variant handling. Tags: xml.sequenceOffset=20
        self.variationRestriction: Optional[VariationRestrictionWithSeverity] = None

    def createClassContent(self, short_name: str) -> ClassContentConditional:
        """
        Specifies the accepted / not accepted content of the class. All rules apply that fullfill the condition of the Class ContentConditional. Tags: xml.sequenceOffset=30

        Args:
            short_name: The short name of the ClassContentConditional

        Returns:
            The created (or existing) ClassContentConditional
        """
        for item in self.classContents:
            if item.getShortName() == short_name:
                return item
        item = ClassContentConditional(self, short_name)
        self.classContents.append(item)
        return item

    def getClassContents(self) -> List[ClassContentConditional]:
        """
        Specifies the accepted / not accepted content of the class. All rules apply that fullfill the condition of the Class ContentConditional. Tags: xml.sequenceOffset=30
        """
        return self.classContents

    def getMultiplicityRestriction(self) -> Optional[MultiplicityRestrictionWithSeverity]:
        """
        Specifies the multiplicity of the class in the current context. Tags: xml.sequenceOffset=10
        """
        return self.multiplicityRestriction

    def setMultiplicityRestriction(self, value: Optional[MultiplicityRestrictionWithSeverity]) -> ConcreteClassTailoring:
        """
        Specifies the multiplicity of the class in the current context. Tags: xml.sequenceOffset=10

        A None value is a no-op and does not overwrite an existing multiplicityRestriction.
        """
        if value is not None:
            self.multiplicityRestriction = value
        return self

    def getVariationRestriction(self) -> Optional[VariationRestrictionWithSeverity]:
        """
        Specifies restrictions on the usage of variant handling. Tags: xml.sequenceOffset=20
        """
        return self.variationRestriction

    def setVariationRestriction(self, value: Optional[VariationRestrictionWithSeverity]) -> ConcreteClassTailoring:
        """
        Specifies restrictions on the usage of variant handling. Tags: xml.sequenceOffset=20

        A None value is a no-op and does not overwrite an existing variationRestriction.
        """
        if value is not None:
            self.variationRestriction = value
        return self


class ConstraintTailoring(DataFormatElementScope):
    """
    This meta-class represents the ability to tailor constraints. Tags: atp.Recommendation=FOR_STANDARDIZATION
    """

    # ConstraintTailoring method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.36, p.117
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class CpSoftwareClusterResource(Identifiable):
    """Represents a single resource required or provided by a CP Software Cluster. Tags: atp.recommendedPackage=Resources"""

    # CpSoftwareClusterResource method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 5.44, p.271
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addDependentResource      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDependentResources     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getGlobalResourceId       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setGlobalResourceId       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIsMandatory            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIsMandatory            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Link to a resource which depends on this resource to implement them.
        self.dependentResources: List[RoleBasedResourceDependency] = []

        # A unique identifiers per resource used for the connection process. The identifier is required to be unique in the scope of a single machine. If software clusters are designed to be reused on multiple machines the uniqueness requirements applies for all the intended machines.
        self.globalResourceId: Optional[PositiveInteger] = None

        # This attribute indicates, that the resource is mandatory to operate the Software Cluster. If the resource is not provided on the machine the connection process of any Software Cluster requiring this resource gets aborted.
        self.isMandatory: Optional[Boolean] = None

    def addDependentResource(self, value: Optional[RoleBasedResourceDependency]) -> CpSoftwareClusterResource:
        """
        Link to a resource which depends on this resource to implement them.
        A None value is a no-op and does not append a dependentResource.
        """
        if value is not None:
            self.dependentResources.append(value)
        return self

    def getDependentResources(self) -> List[RoleBasedResourceDependency]:
        """
        Link to a resource which depends on this resource to implement them.
        """
        return self.dependentResources

    def getGlobalResourceId(self) -> Optional[PositiveInteger]:
        """
        A unique identifiers per resource used for the connection process. The identifier is required to be unique in the scope of a single machine. If software clusters are designed to be reused on multiple machines the uniqueness requirements applies for all the intended machines.
        """
        return self.globalResourceId

    def setGlobalResourceId(self, value: Optional[PositiveInteger]) -> CpSoftwareClusterResource:
        """
        A unique identifiers per resource used for the connection process. The identifier is required to be unique in the scope of a single machine. If software clusters are designed to be reused on multiple machines the uniqueness requirements applies for all the intended machines.
        A None value is a no-op and does not overwrite an existing globalResourceId.
        """
        if value is not None:
            self.globalResourceId = value
        return self

    def getIsMandatory(self) -> Optional[Boolean]:
        """
        This attribute indicates, that the resource is mandatory to operate the Software Cluster. If the resource is not provided on the machine the connection process of any Software Cluster requiring this resource gets aborted.
        """
        return self.isMandatory

    def setIsMandatory(self, value: Optional[Boolean]) -> CpSoftwareClusterResource:
        """
        This attribute indicates, that the resource is mandatory to operate the Software Cluster. If the resource is not provided on the machine the connection process of any Software Cluster requiring this resource gets aborted.
        A None value is a no-op and does not overwrite an existing isMandatory.
        """
        if value is not None:
            self.isMandatory = value
        return self


class CpSoftwareClusterCommunicationResource(CpSoftwareClusterResource):
    """Represents a single resource required or provided by a CP Software Cluster which relates to the port based communication on VFB level."""

    # CpSoftwareClusterCommunicationResource method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.8, p.902
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCommunicationResourceProps  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCommunicationResourceProps  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # The XSD CP-SOFTWARE-CLUSTER-COMMUNICATION-RESOURCE group (AUTOSAR_00052.xsd l.24239) orders
    # COM-PROPS then COMMUNICATION-RESOURCE-PROPS. COM-PROPS carries atp.Status="removed" and has
    # no Table 11.8 Attribute row (Rule 0015) — not modeled. COMMUNICATION-RESOURCE-PROPS is a 0..1
    # wrapper whose inner choice dispatches to the concrete CpSoftwareClusterCommunicationResourceProps
    # subclasses; the reader/writer call the CpSoftwareClusterResource base helpers exactly once and the
    # aggregator dispatch from CpSoftwareClusterResourcePool.resource is pending (unsynced later-wave class).

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This aggregation supports the further qualification of the enclosing CpSoftwareClusterCommunicationRecource by means of additional attributes depending on the nature of the CpSoftwareClusterCommunicationRecource.
        self.communicationResourceProps: Optional[CpSoftwareClusterCommunicationResourceProps] = None

    def getCommunicationResourceProps(self) -> Optional[CpSoftwareClusterCommunicationResourceProps]:
        """
        This aggregation supports the further qualification of the enclosing CpSoftwareClusterCommunicationRecource by means of additional attributes depending on the nature of the CpSoftwareClusterCommunicationRecource.
        """
        return self.communicationResourceProps

    def setCommunicationResourceProps(self, value: Optional[CpSoftwareClusterCommunicationResourceProps]) -> CpSoftwareClusterCommunicationResource:
        """
        This aggregation supports the further qualification of the enclosing CpSoftwareClusterCommunicationRecource by means of additional attributes depending on the nature of the CpSoftwareClusterCommunicationRecource.
        A None value is a no-op and does not overwrite an existing communicationResourceProps.
        """
        if value is not None:
            self.communicationResourceProps = value
        return self


class CpSoftwareClusterServiceResource(CpSoftwareClusterResource):
    """Represents a single resource required or provided by a CP Software Cluster which relates to the BSW."""

    # CpSoftwareClusterServiceResource method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.14, p.904 (R23-11)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addResourceNeedsRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getResourceNeedsRefs  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    #
    # The Table 11.14 attribute resourceNeeds (kind ref, mult *) is modeled as resourceNeedsRefs
    # per the ref-kind naming rule (sibling ecuScope -> ecuScopeRefs); the XSD group
    # (AUTOSAR_00052.xsd l.24595) wraps the unbounded RESOURCE-NEEDS-REF choice in a 0..1
    # RESOURCE-NEEDS-REFS wrapper, emitted only when non-empty. [constr_5181] applies to the
    # inherited Identifiable.category attribute — no own member to model here.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Refernce(s) to one or multiple EcucContainerValue(s) qualifying the characteristics of the resource.
        self.resourceNeedsRefs: List[RefType] = []

    def addResourceNeedsRef(self, value: Optional[RefType]) -> CpSoftwareClusterServiceResource:
        """
        Refernce(s) to one or multiple EcucContainerValue(s) qualifying the characteristics of the resource.

        A None value is a no-op and does not append to resourceNeedsRefs.
        """
        if value is not None:
            self.resourceNeedsRefs.append(value)
        return self

    def getResourceNeedsRefs(self) -> List[RefType]:
        """
        Refernce(s) to one or multiple EcucContainerValue(s) qualifying the characteristics of the resource.
        """
        return self.resourceNeedsRefs


class DiagnosticAuthTransmitCertificateEvaluation(Identifiable):
    """This meta-class represents the ability to configure a certificate evaluation in the context of a diagnostic authentication."""

    # DiagnosticAuthTransmitCertificateEvaluation method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.59, p.101
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEvaluationId    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEvaluationId    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getFunction        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setFunction        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This attributes represents the ID of the certificate evaluation.
        self.evaluationId: Optional[PositiveInteger] = None

        # This attribute represents the description of the actual semantics of the corresponding evaluation ID.
        self.function: Optional[String] = None

    def getEvaluationId(self) -> Optional[PositiveInteger]:
        """
        This attributes represents the ID of the certificate evaluation.
        """
        return self.evaluationId

    def setEvaluationId(self, value: Optional[PositiveInteger]) -> DiagnosticAuthTransmitCertificateEvaluation:
        """
        This attributes represents the ID of the certificate evaluation.

        A None value is a no-op and does not overwrite an existing evaluationId.
        """
        if value is not None:
            self.evaluationId = value
        return self

    def getFunction(self) -> Optional[String]:
        """
        This attribute represents the description of the actual semantics of the corresponding evaluation ID.
        """
        return self.function

    def setFunction(self, value: Optional[String]) -> DiagnosticAuthTransmitCertificateEvaluation:
        """
        This attribute represents the description of the actual semantics of the corresponding evaluation ID.

        A None value is a no-op and does not overwrite an existing function.
        """
        if value is not None:
            self.function = value
        return self


class DiagnosticDataElement(Identifiable, VariationPointCapable):
    """
    This meta-class represents the ability to describe a concrete piece of data to be taken into account for diagnostic purposes.

    [constr_1394] Value of DiagnosticDataElement.maxNumberOfElements depending on its existence: If the attribute DiagnosticDataElement.maxNumberOfElements exists then its value shall be greater than 0 at the time when the DEXT is complete.
    """

    # DiagnosticDataElement method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.9, p.41
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getArraySizeSemantics     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setArraySizeSemantics     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaxNumberOfElements    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxNumberOfElements    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getScalingInfoSize        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setScalingInfoSize        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwDataDefProps         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwDataDefProps         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # getVariationPoint / setVariationPoint provided by the VariationPointCapable base (mixin) — no spec row (stereotype-inherent)
    #
    # VP-capable per Rule 0020: XSD group DIAGNOSTIC-DATA-ELEMENT (AUTOSAR_00052.xsd
    # l.34124) carries VARIATION-POINT with "Applicable for:
    # DiagnosticAbstractParameter.dataElement", sequenceOffset=10000 → last.
    # swDataDefProps is a plain ARObject child (no Referrable) → set/get pair per
    # Rule 0001.6, serialized through the shared SW-DATA-DEF-PROPS helpers.
    # ArraySizeSemanticsEnum / SwDataDefProps are cross-package types imported back
    # into this package — TYPE_CHECKING annotation names per the file-wide pattern
    # (AdminData, Annotation, …); a bottom-of-module runtime import explodes the
    # CommonStructure hub mid-bootstrap (Rule 0005 deviation recorded), so nothing
    # pins those two annotations at runtime.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This attribute controls the meaning of the value of the array size.
        self.arraySizeSemantics: Optional[ArraySizeSemanticsEnum] = None

        # The existence of this attribute turns the data instance into an array of data. The attribute determines the size of the array in terms of how many elements the array can take.
        self.maxNumberOfElements: Optional[PositiveInteger] = None

        # Size in bytes of scaling information for the DiagnosticData Element if used with DiagnosticReadScalingDataBy Identifier
        self.scalingInfoSize: Optional[PositiveInteger] = None

        # This property allows to specify data definition properties in order to support the definition of e.g. computation formulae and data constraints.
        self.swDataDefProps: Optional[SwDataDefProps] = None

    def getArraySizeSemantics(self) -> Optional[ArraySizeSemanticsEnum]:
        """
        This attribute controls the meaning of the value of the array size.
        """
        return self.arraySizeSemantics

    def setArraySizeSemantics(self, value: Optional[ArraySizeSemanticsEnum]) -> DiagnosticDataElement:
        """
        This attribute controls the meaning of the value of the array size.
        A None value is a no-op and does not overwrite an existing arraySizeSemantics.
        """
        if value is not None:
            self.arraySizeSemantics = value
        return self

    def getMaxNumberOfElements(self) -> Optional[PositiveInteger]:
        """
        The existence of this attribute turns the data instance into an array of data. The attribute determines the size of the array in terms of how many elements the array can take.
        """
        return self.maxNumberOfElements

    def setMaxNumberOfElements(self, value: Optional[PositiveInteger]) -> DiagnosticDataElement:
        """
        The existence of this attribute turns the data instance into an array of data. The attribute determines the size of the array in terms of how many elements the array can take.
        A None value is a no-op and does not overwrite an existing maxNumberOfElements.
        """
        if value is not None:
            self.maxNumberOfElements = value
        return self

    def getScalingInfoSize(self) -> Optional[PositiveInteger]:
        """
        Size in bytes of scaling information for the DiagnosticData Element if used with DiagnosticReadScalingDataBy Identifier
        """
        return self.scalingInfoSize

    def setScalingInfoSize(self, value: Optional[PositiveInteger]) -> DiagnosticDataElement:
        """
        Size in bytes of scaling information for the DiagnosticData Element if used with DiagnosticReadScalingDataBy Identifier
        A None value is a no-op and does not overwrite an existing scalingInfoSize.
        """
        if value is not None:
            self.scalingInfoSize = value
        return self

    def getSwDataDefProps(self) -> Optional[SwDataDefProps]:
        """
        This property allows to specify data definition properties in order to support the definition of e.g. computation formulae and data constraints.
        """
        return self.swDataDefProps

    def setSwDataDefProps(self, value: Optional[SwDataDefProps]) -> DiagnosticDataElement:
        """
        This property allows to specify data definition properties in order to support the definition of e.g. computation formulae and data constraints.
        A None value is a no-op and does not overwrite an existing swDataDefProps.
        """
        if value is not None:
            self.swDataDefProps = value
        return self


class DiagnosticDebounceAlgorithmProps(Identifiable):
    """Defines properties for the debounce algorithm class."""

    # DiagnosticDebounceAlgorithmProps method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.187, p.196
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDebounceAlgorithm                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createDiagEventDebounceCounterBased    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createDiagEventDebounceMonitorInternal [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createDiagEventDebounceTimeBased       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDebounceBehavior                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDebounceBehavior                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDebounceCounterStorage              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDebounceCounterStorage              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents the actual debounce algorithm.
        self.debounceAlgorithm: Optional[DiagEventDebounceAlgorithm] = None

        # This attribute defines how the event debounce algorithm will behave, if a related enable condition is not fulfilled or ControlDTCSetting of the related event is disabled. Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime
        self.debounceBehavior: Optional[DiagnosticDebounceBehaviorEnum] = None

        # Switch to store the debounce counter value non-volatile or not. true: debounce counter value shall be stored non-volatile false: debounce counter value is volatile Please note that this attribute is not relevant for the adaptive platform.
        self.debounceCounterStorage: Optional[Boolean] = None

    def getDebounceAlgorithm(self) -> Optional[DiagEventDebounceAlgorithm]:
        """
        This represents the actual debounce algorithm.
        """
        return self.debounceAlgorithm

    def createDiagEventDebounceCounterBased(self, short_name: str) -> DiagEventDebounceCounterBased:
        """
        Creates and adds a counter-based debounce algorithm for this diagnostic event.

        Args:
            short_name: The short name for the new counter-based debounce algorithm

        Returns:
            The created DiagEventDebounceCounterBased instance
        """
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagEventDebounceCounterBased

        if not self.IsReferrableElementExists(short_name, DiagEventDebounceCounterBased):
            algorithm = DiagEventDebounceCounterBased(self, short_name)
            self.addReferrableElement(algorithm)
            self.debounceAlgorithm = algorithm
        return cast(DiagEventDebounceCounterBased, self.getReferrableElement(short_name, DiagEventDebounceCounterBased))

    def createDiagEventDebounceMonitorInternal(self, short_name: str) -> DiagEventDebounceMonitorInternal:
        """
        Creates and adds an internal monitor-based debounce algorithm for this diagnostic event.

        Args:
            short_name: The short name for the new internal monitor debounce algorithm

        Returns:
            The created DiagEventDebounceMonitorInternal instance
        """
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagEventDebounceMonitorInternal

        if not self.IsReferrableElementExists(short_name, DiagEventDebounceMonitorInternal):
            algorithm = DiagEventDebounceMonitorInternal(self, short_name)
            self.addReferrableElement(algorithm)
            self.debounceAlgorithm = algorithm
        return cast(DiagEventDebounceMonitorInternal, self.getReferrableElement(short_name, DiagEventDebounceMonitorInternal))

    def createDiagEventDebounceTimeBased(self, short_name: str) -> DiagEventDebounceTimeBased:
        """
        Creates and adds a time-based debounce algorithm for this diagnostic event.

        Args:
            short_name: The short name for the new time-based debounce algorithm

        Returns:
            The created DiagEventDebounceTimeBased instance
        """
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagEventDebounceTimeBased

        if not self.IsReferrableElementExists(short_name, DiagEventDebounceTimeBased):
            algorithm = DiagEventDebounceTimeBased(self, short_name)
            self.addReferrableElement(algorithm)
            self.debounceAlgorithm = algorithm
        return cast(DiagEventDebounceTimeBased, self.getReferrableElement(short_name, DiagEventDebounceTimeBased))

    def getDebounceBehavior(self) -> Optional[DiagnosticDebounceBehaviorEnum]:
        """
        This attribute defines how the event debounce algorithm will behave, if a related enable condition is not fulfilled or ControlDTCSetting of the related event is disabled.
        """
        return self.debounceBehavior

    def setDebounceBehavior(self, value: Optional[DiagnosticDebounceBehaviorEnum]) -> DiagnosticDebounceAlgorithmProps:
        """
        This attribute defines how the event debounce algorithm will behave, if a related enable condition is not fulfilled or ControlDTCSetting of the related event is disabled.
        A None value is a no-op and does not overwrite an existing debounceBehavior.
        """
        if value is not None:
            self.debounceBehavior = value
        return self

    def getDebounceCounterStorage(self) -> Optional[Boolean]:
        """
        Switch to store the debounce counter value non-volatile or not. true: debounce counter value shall be stored non-volatile false: debounce counter value is volatile Please note that this attribute is not relevant for the adaptive platform.
        """
        return self.debounceCounterStorage

    def setDebounceCounterStorage(self, value: Optional[Boolean]) -> DiagnosticDebounceAlgorithmProps:
        """
        Switch to store the debounce counter value non-volatile or not. true: debounce counter value shall be stored non-volatile false: debounce counter value is volatile Please note that this attribute is not relevant for the adaptive platform.
        A None value is a no-op and does not overwrite an existing debounceCounterStorage.
        """
        if value is not None:
            self.debounceCounterStorage = value
        return self


class DiagnosticFunctionInhibitSource(Identifiable):
    """This meta-class represents the ability to define an inhibition source in the context of the Fim configuration."""

    # DiagnosticFunctionInhibitSource method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.216, p.216
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEventRef        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setEventRef        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEventGroupRef   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setEventGroupRef   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    #
    # reader/writer [—] = Steps 5/6 N/A this pass — the XSD carries DIAGNOSTIC-FUNCTION-INHIBIT-SOURCE
    # only via the INHIBIT-SOURCES wrapper of DIAGNOSTIC-FUNCTION-IDENTIFIER-INHIBIT
    # (AUTOSAR_00052.xsd l.37933-37944), whose parent is itself reachable only via the not-yet-wired
    # AR-PACKAGE/ELEMENTS choice (cf. DiagnosticFunctionIdentifierInhibit, commit 27e01b079);
    # reader/writer coverage lands with the consumer pass.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents the alias event applicable for the referencing inhibition source.
        self.eventRef: Optional[RefType] = None

        # This represents the event group applicable for the referencing inhibition source.
        self.eventGroupRef: Optional[RefType] = None

    def getEventRef(self) -> Optional[RefType]:
        """
        This represents the alias event applicable for the referencing inhibition source.
        """
        return self.eventRef

    def setEventRef(self, value: Optional[RefType]) -> DiagnosticFunctionInhibitSource:
        """
        This represents the alias event applicable for the referencing inhibition source.
        A None value is a no-op and does not overwrite an existing eventRef.
        """
        if value is not None:
            self.eventRef = value
        return self

    def getEventGroupRef(self) -> Optional[RefType]:
        """
        This represents the event group applicable for the referencing inhibition source.
        """
        return self.eventGroupRef

    def setEventGroupRef(self, value: Optional[RefType]) -> DiagnosticFunctionInhibitSource:
        """
        This represents the event group applicable for the referencing inhibition source.
        A None value is a no-op and does not overwrite an existing eventGroupRef.
        """
        if value is not None:
            self.eventGroupRef = value
        return self


class DiagnosticParameterElement(DiagnosticAbstractParameter, Identifiable):
    """
    This meta-class represents an element of a DiagnosticParameter if the DiagnosticParameter represents a structure.

    [constr_10369] Existence of attributes of DiagnosticParameterElement depending on the value of attribute category: LEAF — arraySize No, subElement No, dataElement Yes; ARRAY — arraySize Yes, subElement Yes (if dataElement does not exist), dataElement Yes (if subElement does not exist); STRUCTURE — arraySize No, subElement Yes, dataElement No. This rule shall be imposed at the time when the DEXT is complete.
    """

    # DiagnosticParameterElement method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.6, p.36
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getArraySize      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setArraySize      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createSubElement  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSubElements    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    #
    # Inherited DiagnosticAbstractParameter attributes (bitOffset, dataElement,
    # parameterSize — Table 4.8) live on the base class queued within this batch.

    def __init__(self, parent: ARObject, short_name: str):
        DiagnosticAbstractParameter.__init__(self)
        Identifiable.__init__(self, parent, short_name)

        # This attribute indicates that the enclosing Diagnostic ParameterElement represents an array and configures the array size in terms of the number of elements of the array.
        self.arraySize: Optional[PositiveInteger] = None

        # This collection represents the sub-elements on the next lower level.
        self.subElements: List[DiagnosticParameterElement] = []

    def getArraySize(self) -> Optional[PositiveInteger]:
        """
        This attribute indicates that the enclosing Diagnostic ParameterElement represents an array and configures the array size in terms of the number of elements of the array.
        """
        return self.arraySize

    def setArraySize(self, value: Optional[PositiveInteger]) -> DiagnosticParameterElement:
        """
        This attribute indicates that the enclosing Diagnostic ParameterElement represents an array and configures the array size in terms of the number of elements of the array.
        A None value is a no-op and does not overwrite an existing arraySize.
        """
        if value is not None:
            self.arraySize = value
        return self

    def createSubElement(self, short_name: str) -> DiagnosticParameterElement:
        """
        This collection represents the sub-elements on the next lower level.
        The existing sub element is returned when the short name already exists (no duplicate creation).
        """
        if not self.IsReferrableElementExists(short_name, DiagnosticParameterElement):
            sub_element = DiagnosticParameterElement(self, short_name)
            self.addReferrableElement(sub_element)
            self.subElements.append(sub_element)
        return cast(DiagnosticParameterElement, self.getReferrableElement(short_name, DiagnosticParameterElement))

    def getSubElements(self) -> List[DiagnosticParameterElement]:
        """
        This collection represents the sub-elements on the next lower level.
        """
        return self.subElements


class DiagnosticRoutineSubfunction(Identifiable, ABC):
    """This meta-class acts as an abstract base class to routine subfunctions."""

    # DiagnosticRoutineSubfunction method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.84, p.121
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAccessPermission  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setAccessPermission  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is DiagnosticRoutineSubfunction:
            raise TypeError("DiagnosticRoutineSubfunction is an abstract class.")

        super().__init__(parent, short_name)

        # This reference represents the access permission of the owning routine subfunction.
        self.accessPermission: Optional[RefType] = None

    def getAccessPermission(self) -> Optional[RefType]:
        """
        This reference represents the access permission of the owning routine subfunction.
        """
        return self.accessPermission

    def setAccessPermission(self, value: Optional[RefType]) -> DiagnosticRoutineSubfunction:
        """
        This reference represents the access permission of the owning routine subfunction.

        A None value is a no-op and does not overwrite an existing accessPermission.
        """
        if value is not None:
            self.accessPermission = value
        return self


class DiagnosticRequestRoutineResults(DiagnosticRoutineSubfunction):
    """This meta-class represents the ability to define the result of a diagnostic routine execution."""

    # DiagnosticRequestRoutineResults method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.88, p.125
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addRequest    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRequest    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addResponse   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getResponse   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents the request parameters.
        self.request: List[DiagnosticParameter] = []

        # This represents the response parameters.
        self.response: List[DiagnosticParameter] = []

    def addRequest(self, value: Optional[DiagnosticParameter]) -> DiagnosticRequestRoutineResults:
        """
        This represents the request parameters.
        A None value is a no-op and does not append a request.
        """
        if value is not None:
            self.request.append(value)
        return self

    def getRequest(self) -> List[DiagnosticParameter]:
        """
        This represents the request parameters.
        """
        return self.request

    def addResponse(self, value: Optional[DiagnosticParameter]) -> DiagnosticRequestRoutineResults:
        """
        This represents the response parameters.
        A None value is a no-op and does not append a response.
        """
        if value is not None:
            self.response.append(value)
        return self

    def getResponse(self) -> List[DiagnosticParameter]:
        """
        This represents the response parameters.
        """
        return self.response


class DiagnosticStartRoutine(DiagnosticRoutineSubfunction):
    """This represents the ability to start a diagnostic routine."""

    # DiagnosticStartRoutine method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.86, p.124
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addRequest    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRequest    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addResponse   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getResponse   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents the request parameters.
        self.request: List[DiagnosticParameter] = []

        # This represents the response parameters.
        self.response: List[DiagnosticParameter] = []

    def addRequest(self, value: Optional[DiagnosticParameter]) -> DiagnosticStartRoutine:
        """
        This represents the request parameters.
        A None value is a no-op and does not append a request.
        """
        if value is not None:
            self.request.append(value)
        return self

    def getRequest(self) -> List[DiagnosticParameter]:
        """
        This represents the request parameters.
        """
        return self.request

    def addResponse(self, value: Optional[DiagnosticParameter]) -> DiagnosticStartRoutine:
        """
        This represents the response parameters.
        A None value is a no-op and does not append a response.
        """
        if value is not None:
            self.response.append(value)
        return self

    def getResponse(self) -> List[DiagnosticParameter]:
        """
        This represents the response parameters.
        """
        return self.response


class DiagnosticStopRoutine(DiagnosticRoutineSubfunction):
    """This represents the ability to stop a diagnostic routine."""

    # DiagnosticStopRoutine method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.87, p.125
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addRequest    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRequest    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addResponse   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getResponse   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents the request parameters.
        self.request: List[DiagnosticParameter] = []

        # This represents the response parameters.
        self.response: List[DiagnosticParameter] = []

    def addRequest(self, value: Optional[DiagnosticParameter]) -> DiagnosticStopRoutine:
        """
        This represents the request parameters.
        A None value is a no-op and does not append a request.
        """
        if value is not None:
            self.request.append(value)
        return self

    def getRequest(self) -> List[DiagnosticParameter]:
        """
        This represents the request parameters.
        """
        return self.request

    def addResponse(self, value: Optional[DiagnosticParameter]) -> DiagnosticStopRoutine:
        """
        This represents the response parameters.
        A None value is a no-op and does not append a response.
        """
        if value is not None:
            self.response.append(value)
        return self

    def getResponse(self) -> List[DiagnosticParameter]:
        """
        This represents the response parameters.
        """
        return self.response


class SpecElementScope(SpecElementReference, ABC):
    """
    This meta-class represents the ability to define the scope within a specification that is subject of a tailoring. Tags: atp.Recommendation=FOR_STANDARDIZATION
    """

    # SpecElementScope method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.5, p.84
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is SpecElementScope:
            raise TypeError("SpecElementScope is an abstract class.")

        super().__init__(parent, short_name)


class DocumentElementScope(SpecElementScope):
    """
    This meta-class represents the scope of an element within a specification document.
    """

    # DocumentElementScope method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.19, p.97
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCustomDocumentElementRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCustomDocumentElementRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addTailoringRef                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTailoringRefs               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Reference to a custom defined specification element.
        self.customDocumentElementRef: Optional[RefType] = None

        # Data Format Element that is implied by this element in the specification. Used to share one rationale for more tailorings.
        self.tailoringRefs: List[RefType] = []

    def getCustomDocumentElementRef(self) -> Optional[RefType]:
        """
        Reference to a custom defined specification element.
        """
        return self.customDocumentElementRef

    def setCustomDocumentElementRef(self, value: Optional[RefType]) -> DocumentElementScope:
        """
        Reference to a custom defined specification element.

        A None value is a no-op and does not overwrite an existing customDocumentElementRef.
        """
        if value is not None:
            self.customDocumentElementRef = value
        return self

    def addTailoringRef(self, ref: RefType) -> DocumentElementScope:
        """
        Data Format Element that is implied by this element in the specification. Used to share one rationale for more tailorings.
        """
        self.tailoringRefs.append(ref)
        return self

    def getTailoringRefs(self) -> List[RefType]:
        """
        Data Format Element that is implied by this element in the specification. Used to share one rationale for more tailorings.
        """
        return self.tailoringRefs


class FMAttributeDef(Identifiable):
    """
    This metaclass represents the ability to define attributes for a feature.
    """

    # FMAttributeDef method parity checklist:
    # Spec: AUTOSAR_FO_TPS_FeatureModelExchangeFormat.pdf, Table 4.3, p.26
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDefaultValue     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDefaultValue     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMax              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMax              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMin              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMin              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents the default value of the attribute.
        self.defaultValue: Optional[Numerical] = None

        # Maximum possible value for the value of this attribute
        self.max: Optional[Limit] = None

        # Minimum possible value for the value of this attribute
        self.min: Optional[Limit] = None

    def getDefaultValue(self) -> Optional[Numerical]:
        """
        This represents the default value of the attribute.
        """
        return self.defaultValue

    def setDefaultValue(self, value: Optional[Numerical]) -> FMAttributeDef:
        """
        This represents the default value of the attribute.

        A None value is a no-op and does not overwrite an existing defaultValue.
        """
        if value is not None:
            self.defaultValue = value
        return self

    def getMax(self) -> Optional[Limit]:
        """
        Maximum possible value for the value of this attribute
        """
        return self.max

    def setMax(self, value: Optional[Limit]) -> FMAttributeDef:
        """
        Maximum possible value for the value of this attribute

        A None value is a no-op and does not overwrite an existing max.
        """
        if value is not None:
            self.max = value
        return self

    def getMin(self) -> Optional[Limit]:
        """
        Minimum possible value for the value of this attribute
        """
        return self.min

    def setMin(self, value: Optional[Limit]) -> FMAttributeDef:
        """
        Minimum possible value for the value of this attribute

        A None value is a no-op and does not overwrite an existing min.
        """
        if value is not None:
            self.min = value
        return self


class FMFeatureMapAssertion(Identifiable):
    """
    Defines a boolean expression which shall evaluate to true for this mapping to become active. The expression is a formula that is based on features and system constants, and is defined by fmSyscond.
    """

    # FMFeatureMapAssertion method parity checklist:
    # Spec: AUTOSAR_FO_TPS_FeatureModelExchangeFormat.pdf, Table 6.4, p.56
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getFmSyscond   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setFmSyscond   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The formula that implements the assertion.
        self.fmSyscond: Optional[FMConditionByFeaturesAndSwSystemconsts] = None

    def getFmSyscond(self) -> Optional[FMConditionByFeaturesAndSwSystemconsts]:
        """
        The formula that implements the assertion.
        """
        return self.fmSyscond

    def setFmSyscond(self, value: Optional[FMConditionByFeaturesAndSwSystemconsts]) -> FMFeatureMapAssertion:
        """
        The formula that implements the assertion.

        A None value is a no-op and does not overwrite an existing fmSyscond.
        """
        if value is not None:
            self.fmSyscond = value
        return self


class FMFeatureMapCondition(Identifiable):
    """
    Defines a condition which needs to be fulfilled for this mapping to become active. The condition is implemented as formula that is based on features and attributes and is defined by fmCond.
    """

    # FMFeatureMapCondition method parity checklist:
    # Spec: AUTOSAR_FO_TPS_FeatureModelExchangeFormat.pdf, Table 6.3, p.55
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getFmCond     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setFmCond     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The formula that implements the condition.
        self.fmCond: Optional[FMConditionByFeaturesAndAttributes] = None

    def getFmCond(self) -> Optional[FMConditionByFeaturesAndAttributes]:
        """
        The formula that implements the condition.
        """
        return self.fmCond

    def setFmCond(self, value: Optional[FMConditionByFeaturesAndAttributes]) -> FMFeatureMapCondition:
        """
        The formula that implements the condition.

        A None value is a no-op and does not overwrite an existing fmCond.
        """
        if value is not None:
            self.fmCond = value
        return self


class FMFeatureMapElement(Identifiable):
    """
    Defines value sets for system constants and postbuild variant criterions that shall be chosen whenever a certain combination of features (and system constants) is encountered.
    """

    # FMFeatureMapElement method parity checklist:
    # Spec: AUTOSAR_FO_TPS_FeatureModelExchangeFormat.pdf, Table 6.2, p.53
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createAssertion                          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getAssertions                         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createCondition                          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getConditions                         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addPostBuildVariantCriterionValueSetRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getPostBuildVariantCriterionValueSetRefs [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addSwSystemconstantValueSetRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwSystemconstantValueSetRefs       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Defines a boolean expression based on features and system constants which needs to evaluate to true for this mapping to become active.
        self.assertions: List[FMFeatureMapAssertion] = []

        # Defines a condition which needs to be fulfilled for this mapping to become active.
        self.conditions: List[FMFeatureMapCondition] = []

        # Selects a set of values for postbuild variant criterions.
        self.postBuildVariantCriterionValueSetRefs: List[RefType] = []

        # Selects a set of values for system constants.
        self.swSystemconstantValueSetRefs: List[RefType] = []

    def createAssertion(self, short_name: str) -> FMFeatureMapAssertion:
        """
        Defines a boolean expression based on features and system constants which needs to evaluate to true for this mapping to become active.

        Args:
            short_name: The short name of the FMFeatureMapAssertion

        Returns:
            The created (or existing) FMFeatureMapAssertion
        """
        for item in self.assertions:
            if item.getShortName() == short_name:
                return item
        item = FMFeatureMapAssertion(self, short_name)
        self.assertions.append(item)
        return item

    def getAssertions(self) -> List[FMFeatureMapAssertion]:
        """
        Defines a boolean expression based on features and system constants which needs to evaluate to true for this mapping to become active.
        """
        return self.assertions

    def createCondition(self, short_name: str) -> FMFeatureMapCondition:
        """
        Defines a condition which needs to be fulfilled for this mapping to become active.

        Args:
            short_name: The short name of the FMFeatureMapCondition

        Returns:
            The created (or existing) FMFeatureMapCondition
        """
        for item in self.conditions:
            if item.getShortName() == short_name:
                return item
        item = FMFeatureMapCondition(self, short_name)
        self.conditions.append(item)
        return item

    def getConditions(self) -> List[FMFeatureMapCondition]:
        """
        Defines a condition which needs to be fulfilled for this mapping to become active.
        """
        return self.conditions

    def addPostBuildVariantCriterionValueSetRef(self, ref: RefType) -> FMFeatureMapElement:
        """
        Selects a set of values for postbuild variant criterions.
        """
        self.postBuildVariantCriterionValueSetRefs.append(ref)
        return self

    def getPostBuildVariantCriterionValueSetRefs(self) -> List[RefType]:
        """
        Selects a set of values for postbuild variant criterions.
        """
        return self.postBuildVariantCriterionValueSetRefs

    def addSwSystemconstantValueSetRef(self, ref: RefType) -> FMFeatureMapElement:
        """
        Selects a set of values for system constants.
        """
        self.swSystemconstantValueSetRefs.append(ref)
        return self

    def getSwSystemconstantValueSetRefs(self) -> List[RefType]:
        """
        Selects a set of values for system constants.
        """
        return self.swSystemconstantValueSetRefs


class FMFeatureRelation(Identifiable):
    """
    Defines relations for FMFeatures, for example dependencies on other FMFeatures, or conflicts with other FMFeatures. A FMFeature can only be part of a FMFeatureSelectionSet if all its relations are fulfilled.
    """

    # FMFeatureRelation method parity checklist:
    # Spec: AUTOSAR_FO_TPS_FeatureModelExchangeFormat.pdf, Table 4.6, p.34
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addFeatureRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getFeatureRefs    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getRestriction    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRestriction    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The FMFeature that is targeted by this FMFeature Relation.
        self.featureRefs: List[RefType] = []

        # If given, the condition shall evaluate to true, in order for the FMFeatureRelation to be active.
        self.restriction: Optional[FMConditionByFeaturesAndAttributes] = None

    def addFeatureRef(self, ref: RefType) -> FMFeatureRelation:
        """
        The FMFeature that is targeted by this FMFeature Relation.
        """
        self.featureRefs.append(ref)
        return self

    def getFeatureRefs(self) -> List[RefType]:
        """
        The FMFeature that is targeted by this FMFeature Relation.
        """
        return self.featureRefs

    def getRestriction(self) -> Optional[FMConditionByFeaturesAndAttributes]:
        """
        If given, the condition shall evaluate to true, in order for the FMFeatureRelation to be active.
        """
        return self.restriction

    def setRestriction(self, value: Optional[FMConditionByFeaturesAndAttributes]) -> FMFeatureRelation:
        """
        If given, the condition shall evaluate to true, in order for the FMFeatureRelation to be active.

        A None value is a no-op and does not overwrite an existing restriction.
        """
        if value is not None:
            self.restriction = value
        return self


class FMFeatureRestriction(Identifiable):
    """
    Defines restrictions for FMFeatures. A FMFeature can only be part of a FMFeatureSelectionSet if at least one of its restrictions evaluate to true.
    """

    # FMFeatureRestriction method parity checklist:
    # Spec: AUTOSAR_FO_TPS_FeatureModelExchangeFormat.pdf, Table 4.5, p.32
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getRestriction    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRestriction    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # A formula that contains the actual restriction.
        self.restriction: Optional[FMConditionByFeaturesAndAttributes] = None

    def getRestriction(self) -> Optional[FMConditionByFeaturesAndAttributes]:
        """
        A formula that contains the actual restriction.
        """
        return self.restriction

    def setRestriction(self, value: Optional[FMConditionByFeaturesAndAttributes]) -> FMFeatureRestriction:
        """
        A formula that contains the actual restriction.

        A None value is a no-op and does not overwrite an existing restriction.
        """
        if value is not None:
            self.restriction = value
        return self


class AbstractSecurityEventFilter(Identifiable, ABC):
    """
    This meta-class acts as a base class for security event filters. Tags: atp.Status=candidate
    """

    # AbstractSecurityEventFilter method parity checklist:
    # Spec: AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf, Table 4.4, p.21
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is AbstractSecurityEventFilter:
            raise TypeError("AbstractSecurityEventFilter is an abstract class.")

        super().__init__(parent, short_name)


class SecurityEventStateFilter(AbstractSecurityEventFilter):
    """
    This meta-class represents the configuration of a state filter for security events. The referenced states represent a block list, i.e. the security events are dropped if the referenced state is the active state in the relevant state machine (which depends on the platform). Tags: atp.Status=candidate
    """

    # SecurityEventStateFilter method parity checklist:
    # Spec: AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf, Table 4.5, p.23
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addBlockIfStateActiveApIref  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBlockIfStateActiveApIrefs [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addBlockIfStateActiveCpRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBlockIfStateActiveCpRefs  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # For the AP, this reference defines the machine states of the block list. That means, if a security event (mapped to the filter chain to which the SecurityEventStateFilter belongs to) is reported when the referenced state is active, the security event is dropped. Tags: atp.Status=candidate
        self.blockIfStateActiveApIrefs: List[FunctionGroupStateInFunctionGroupSetInstanceRef] = []

        # For the CP, this reference defines the states of the block list. That means, if a security event (mapped to the filter chain to which the SecurityEventStateFilter belongs to) is reported when the currently active state is referenced in this list, the security event is dropped. Tags: atp.Status=candidate
        self.blockIfStateActiveCpRefs: List[RefType] = []

    def addBlockIfStateActiveApIref(self, value: FunctionGroupStateInFunctionGroupSetInstanceRef) -> SecurityEventStateFilter:
        """
        For the AP, this reference defines the machine states of the block list. That means, if a security event (mapped to the filter chain to which the SecurityEventStateFilter belongs to) is reported when the referenced state is active, the security event is dropped. Tags: atp.Status=candidate
        """
        self.blockIfStateActiveApIrefs.append(value)
        return self

    def getBlockIfStateActiveApIrefs(self) -> List[FunctionGroupStateInFunctionGroupSetInstanceRef]:
        """
        For the AP, this reference defines the machine states of the block list. That means, if a security event (mapped to the filter chain to which the SecurityEventStateFilter belongs to) is reported when the referenced state is active, the security event is dropped. Tags: atp.Status=candidate
        """
        return self.blockIfStateActiveApIrefs

    def addBlockIfStateActiveCpRef(self, ref: RefType) -> SecurityEventStateFilter:
        """
        For the CP, this reference defines the states of the block list. That means, if a security event (mapped to the filter chain to which the SecurityEventStateFilter belongs to) is reported when the currently active state is referenced in this list, the security event is dropped. Tags: atp.Status=candidate
        """
        self.blockIfStateActiveCpRefs.append(ref)
        return self

    def getBlockIfStateActiveCpRefs(self) -> List[RefType]:
        """
        For the CP, this reference defines the states of the block list. That means, if a security event (mapped to the filter chain to which the SecurityEventStateFilter belongs to) is reported when the currently active state is referenced in this list, the security event is dropped. Tags: atp.Status=candidate
        """
        return self.blockIfStateActiveCpRefs


class BlockState(Identifiable):
    """
    This meta-class defines a block state that is part of the collection of block states belonging to a specific IdsmInstance. The IdsM shall discard any reported security event that is mapped to a filter chain containing a SecurityEventStateFilter that references the block state which is currently active. Tags: atp.Status=candidate
    """

    # BlockState method parity checklist:
    # Spec: AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf, Table 4.20, p.52
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # (the table declares no attribute rows — BLOCK-STATE is an empty XSD group)

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class SecurityEventOneEveryNFilter(AbstractSecurityEventFilter):
    """
    This meta-class represents the configuration of a sampling (i.e. every n-th event is sampled) filter for security events. Tags: atp.Status=candidate
    """

    # SecurityEventOneEveryNFilter method parity checklist:
    # Spec: AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf, Table 4.6, p.24
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getN         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setN         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This attribute represents the configuration of the sampling filter, i.e. it configures the parameter "n" that controls how many events (n-1) shall be dropped after a sampled event until a new sample is created. Tags: atp.Status=candidate
        self.n: Optional[PositiveInteger] = None

    def getN(self) -> Optional[PositiveInteger]:
        """
        This attribute represents the configuration of the sampling filter, i.e. it configures the parameter "n" that controls how many events (n-1) shall be dropped after a sampled event until a new sample is created. Tags: atp.Status=candidate
        """
        return self.n

    def setN(self, value: Optional[PositiveInteger]) -> SecurityEventOneEveryNFilter:
        """
        This attribute represents the configuration of the sampling filter, i.e. it configures the parameter "n" that controls how many events (n-1) shall be dropped after a sampled event until a new sample is created. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing n.
        """
        if value is not None:
            self.n = value
        return self


class SecurityEventAggregationFilter(AbstractSecurityEventFilter):
    """
    This meta-class represents the aggregation filter that aggregates all security events occurring within configured time frame into one (i.e. the last reported) security event. Tags: atp.Status=candidate
    """

    # SecurityEventAggregationFilter method parity checklist:
    # Spec: AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf, Table 4.7, p.25
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getContextDataSource         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setContextDataSource         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMinimumIntervalLength     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMinimumIntervalLength     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This attributes defines whether the context data of the first or last time-aggregated security event shall be used for the resulting qualified security event.
        self.contextDataSource: Optional[SecurityEventContextDataSourceEnum] = None

        # This attribute represents the configuration of the minimum time window in seconds for the aggregation filter. Tags: atp.Status=candidate
        self.minimumIntervalLength: Optional[TimeValue] = None

    def getContextDataSource(self) -> Optional[SecurityEventContextDataSourceEnum]:
        """
        This attributes defines whether the context data of the first or last time-aggregated security event shall be used for the resulting qualified security event.
        """
        return self.contextDataSource

    def setContextDataSource(self, value: Optional[SecurityEventContextDataSourceEnum]) -> SecurityEventAggregationFilter:
        """
        This attributes defines whether the context data of the first or last time-aggregated security event shall be used for the resulting qualified security event.

        A None value is a no-op and does not overwrite an existing contextDataSource.
        """
        if value is not None:
            self.contextDataSource = value
        return self

    def getMinimumIntervalLength(self) -> Optional[TimeValue]:
        """
        This attribute represents the configuration of the minimum time window in seconds for the aggregation filter. Tags: atp.Status=candidate
        """
        return self.minimumIntervalLength

    def setMinimumIntervalLength(self, value: Optional[TimeValue]) -> SecurityEventAggregationFilter:
        """
        This attribute represents the configuration of the minimum time window in seconds for the aggregation filter. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing minimumIntervalLength.
        """
        if value is not None:
            self.minimumIntervalLength = value
        return self


class SecurityEventThresholdFilter(AbstractSecurityEventFilter):
    """
    This meta-class represents the threshold filter that drops (repeatedly at each beginning of a configurable time interval) a configurable number of security events . All subsequently arriving security events (within the configured time interval) pass the filter. Tags: atp.Status=candidate
    """

    # SecurityEventThresholdFilter method parity checklist:
    # Spec: AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf, Table 4.9, p.26
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getIntervalLength         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIntervalLength         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getThresholdNumber        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setThresholdNumber        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This attribute configures the time interval in seconds for one threshold filter operation. Tags: atp.Status=candidate
        self.intervalLength: Optional[TimeValue] = None

        # This attribute configures the threshold number, i.e. how many security events in the configured time frame are dropped before subsequent events start to pass the filter. Tags: atp.Status=candidate
        self.thresholdNumber: Optional[PositiveInteger] = None

    def getIntervalLength(self) -> Optional[TimeValue]:
        """
        This attribute configures the time interval in seconds for one threshold filter operation. Tags: atp.Status=candidate
        """
        return self.intervalLength

    def setIntervalLength(self, value: Optional[TimeValue]) -> SecurityEventThresholdFilter:
        """
        This attribute configures the time interval in seconds for one threshold filter operation. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing intervalLength.
        """
        if value is not None:
            self.intervalLength = value
        return self

    def getThresholdNumber(self) -> Optional[PositiveInteger]:
        """
        This attribute configures the threshold number, i.e. how many security events in the configured time frame are dropped before subsequent events start to pass the filter. Tags: atp.Status=candidate
        """
        return self.thresholdNumber

    def setThresholdNumber(self, value: Optional[PositiveInteger]) -> SecurityEventThresholdFilter:
        """
        This attribute configures the threshold number, i.e. how many security events in the configured time frame are dropped before subsequent events start to pass the filter. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing thresholdNumber.
        """
        if value is not None:
            self.thresholdNumber = value
        return self


class SecurityEventContextProps(Identifiable):
    """
    This meta-class specifies the SecurityEventDefinition to be mapped to an IdsmInstance and adds mapping-dependent properties of this security event valid only for this specific mapping. Tags: atp.Status=candidate
    """

    # SecurityEventContextProps method parity checklist:
    # Spec: AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf, Table 4.13, p.34
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getContextData              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setContextData              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDefaultReportingMode     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDefaultReportingMode     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getPersistentStorage        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setPersistentStorage        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSecurityEventRef         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSecurityEventRef         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSensorInstanceId         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSensorInstanceId         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSeverity                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSeverity                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This aggregation represents the definition of optional context data for security events. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=contextData, contextData.variationPoint.shortLabel atp.Status=candidate
        self.contextData: Optional[SecurityEventContextData] = None

        # This attribute defines the default reporting mode for the referenced security event. Tags: atp.Status=candidate
        self.defaultReportingMode: Optional[SecurityEventReportingModeEnum] = None

        # This attribute controls whether qualified reportings of the referenced security event shall be stored persistently by the mapped IdsmInstance or not. Tags: atp.Status=candidate
        self.persistentStorage: Optional[Boolean] = None

        # This reference defines the security event that is mapped and enriched by SecurityEventMappingProps with mapping dependent properties. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=securityEvent.securityEventDefinition, securityEvent.variationPoint.shortLabel atp.Status=candidate
        self.securityEventRef: Optional[RefType] = None

        # This attribute defines the ID of the security sensor that detects the referenced security event. Tags: atp.Status=candidate
        self.sensorInstanceId: Optional[PositiveInteger] = None

        # This attribute defines how critical/severe the referenced security event is. Please note that currently, the severity level meanings of specific integer values is not specified by AUTOSAR but left to the party responsible for the security event definition. Tags: atp.Status=candidate
        self.severity: Optional[PositiveInteger] = None

    def getContextData(self) -> Optional[SecurityEventContextData]:
        """
        This aggregation represents the definition of optional context data for security events. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=contextData, contextData.variationPoint.shortLabel atp.Status=candidate
        """
        return self.contextData

    def setContextData(self, value: Optional[SecurityEventContextData]) -> SecurityEventContextProps:
        """
        This aggregation represents the definition of optional context data for security events. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=contextData, contextData.variationPoint.shortLabel atp.Status=candidate

        A None value is a no-op and does not overwrite an existing contextData.
        """
        if value is not None:
            self.contextData = value
        return self

    def getDefaultReportingMode(self) -> Optional[SecurityEventReportingModeEnum]:
        """
        This attribute defines the default reporting mode for the referenced security event. Tags: atp.Status=candidate
        """
        return self.defaultReportingMode

    def setDefaultReportingMode(self, value: Optional[SecurityEventReportingModeEnum]) -> SecurityEventContextProps:
        """
        This attribute defines the default reporting mode for the referenced security event. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing defaultReportingMode.
        """
        if value is not None:
            self.defaultReportingMode = value
        return self

    def getPersistentStorage(self) -> Optional[Boolean]:
        """
        This attribute controls whether qualified reportings of the referenced security event shall be stored persistently by the mapped IdsmInstance or not. Tags: atp.Status=candidate
        """
        return self.persistentStorage

    def setPersistentStorage(self, value: Optional[Boolean]) -> SecurityEventContextProps:
        """
        This attribute controls whether qualified reportings of the referenced security event shall be stored persistently by the mapped IdsmInstance or not. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing persistentStorage.
        """
        if value is not None:
            self.persistentStorage = value
        return self

    def getSecurityEventRef(self) -> Optional[RefType]:
        """
        This reference defines the security event that is mapped and enriched by SecurityEventMappingProps with mapping dependent properties. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=securityEvent.securityEventDefinition, securityEvent.variationPoint.shortLabel atp.Status=candidate
        """
        return self.securityEventRef

    def setSecurityEventRef(self, value: Optional[RefType]) -> SecurityEventContextProps:
        """
        This reference defines the security event that is mapped and enriched by SecurityEventMappingProps with mapping dependent properties. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=securityEvent.securityEventDefinition, securityEvent.variationPoint.shortLabel atp.Status=candidate

        A None value is a no-op and does not overwrite an existing securityEventRef.
        """
        if value is not None:
            self.securityEventRef = value
        return self

    def getSensorInstanceId(self) -> Optional[PositiveInteger]:
        """
        This attribute defines the ID of the security sensor that detects the referenced security event. Tags: atp.Status=candidate
        """
        return self.sensorInstanceId

    def setSensorInstanceId(self, value: Optional[PositiveInteger]) -> SecurityEventContextProps:
        """
        This attribute defines the ID of the security sensor that detects the referenced security event. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing sensorInstanceId.
        """
        if value is not None:
            self.sensorInstanceId = value
        return self

    def getSeverity(self) -> Optional[PositiveInteger]:
        """
        This attribute defines how critical/severe the referenced security event is. Please note that currently, the severity level meanings of specific integer values is not specified by AUTOSAR but left to the party responsible for the security event definition. Tags: atp.Status=candidate
        """
        return self.severity

    def setSeverity(self, value: Optional[PositiveInteger]) -> SecurityEventContextProps:
        """
        This attribute defines how critical/severe the referenced security event is. Please note that currently, the severity level meanings of specific integer values is not specified by AUTOSAR but left to the party responsible for the security event definition. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing severity.
        """
        if value is not None:
            self.severity = value
        return self


class IdsmRateLimitation(Identifiable):
    """
    This meta-class represents the configuration of a rate limitation filter for security events. This means that security events are dropped if the number of events (of any type) processed within a configurable time window is greater than a configurable threshold. Tags: atp.Status=candidate
    """

    # IdsmRateLimitation method parity checklist:
    # Spec: AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf, Table 4.10, p.28
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getMaxEventsInInterval    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxEventsInInterval    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTimeInterval           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTimeInterval           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This attribute configures the threshold for dropping security events if the number of all processed security events exceeds the threshold in the respective time interval. Tags: atp.Status=candidate
        self.maxEventsInInterval: Optional[PositiveInteger] = None

        # This attribute configures the length of the time interval in seconds for dropping security events if the number of all processed security events exceeds the configurable threshold within the respective time interval. Tags: atp.Status=candidate
        self.timeInterval: Optional[Float] = None

    def getMaxEventsInInterval(self) -> Optional[PositiveInteger]:
        """
        This attribute configures the threshold for dropping security events if the number of all processed security events exceeds the threshold in the respective time interval. Tags: atp.Status=candidate
        """
        return self.maxEventsInInterval

    def setMaxEventsInInterval(self, value: Optional[PositiveInteger]) -> IdsmRateLimitation:
        """
        This attribute configures the threshold for dropping security events if the number of all processed security events exceeds the threshold in the respective time interval. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing maxEventsInInterval.
        """
        if value is not None:
            self.maxEventsInInterval = value
        return self

    def getTimeInterval(self) -> Optional[Float]:
        """
        This attribute configures the length of the time interval in seconds for dropping security events if the number of all processed security events exceeds the configurable threshold within the respective time interval. Tags: atp.Status=candidate
        """
        return self.timeInterval

    def setTimeInterval(self, value: Optional[Float]) -> IdsmRateLimitation:
        """
        This attribute configures the length of the time interval in seconds for dropping security events if the number of all processed security events exceeds the configurable threshold within the respective time interval. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing timeInterval.
        """
        if value is not None:
            self.timeInterval = value
        return self


class IdsmTrafficLimitation(Identifiable):
    """
    This meta-class represents the configuration of a traffic limitation filter for Security Events. This means that security events are dropped if the size (in terms of bandwidth) of security events (of any type) processed within a configurable time window is greater than a configurable threshold. Tags: atp.Status=candidate
    """

    # IdsmTrafficLimitation method parity checklist:
    # Spec: AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf, Table 4.11, p.29
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getMaxBytesInInterval     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxBytesInInterval     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTimeInterval           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTimeInterval           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This attribute configures the threshold for dropping security events if the size of all processed security events exceeds the threshold in the respective time interval. Tags: atp.Status=candidate
        self.maxBytesInInterval: Optional[PositiveInteger] = None

        # This attribute configures the length of the time interval in seconds for dropping security events if the size of all processed security events exceeds the configurable threshold within the respective time interval. Tags: atp.Status=candidate
        self.timeInterval: Optional[Float] = None

    def getMaxBytesInInterval(self) -> Optional[PositiveInteger]:
        """
        This attribute configures the threshold for dropping security events if the size of all processed security events exceeds the threshold in the respective time interval. Tags: atp.Status=candidate
        """
        return self.maxBytesInInterval

    def setMaxBytesInInterval(self, value: Optional[PositiveInteger]) -> IdsmTrafficLimitation:
        """
        This attribute configures the threshold for dropping security events if the size of all processed security events exceeds the threshold in the respective time interval. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing maxBytesInInterval.
        """
        if value is not None:
            self.maxBytesInInterval = value
        return self

    def getTimeInterval(self) -> Optional[Float]:
        """
        This attribute configures the length of the time interval in seconds for dropping security events if the size of all processed security events exceeds the configurable threshold within the respective time interval. Tags: atp.Status=candidate
        """
        return self.timeInterval

    def setTimeInterval(self, value: Optional[Float]) -> IdsmTrafficLimitation:
        """
        This attribute configures the length of the time interval in seconds for dropping security events if the size of all processed security events exceeds the configurable threshold within the respective time interval. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing timeInterval.
        """
        if value is not None:
            self.timeInterval = value
        return self


class FMFeatureSelection(Identifiable):
    """
    A FMFeatureSelection represents the state of a particular FMFeature within a FMFeatureSelectionSet.
    """

    # FMFeatureSelection method parity checklist:
    # Spec: AUTOSAR_FO_TPS_FeatureModelExchangeFormat.pdf, Table 5.2, p.40
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addAttributeValue              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getAttributeValues             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getFeatureRef                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setFeatureRef                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaximumSelectedBindingTime  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaximumSelectedBindingTime  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMinimumSelectedBindingTime  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMinimumSelectedBindingTime  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getState                       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setState                       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This defines a value for the attribute that is referred to in the role definition. Note that a FMFeatureSelection cannot include two FMAttributeValues that refer to the same FMAttributeDef in the role definition. Tags: xml.sequenceOffset=50
        self.attributeValues: List[FMAttributeValue] = []

        # The FMFeature whose state is defined by this FMFeature Selection. Tags: xml.sequenceOffset=10
        self.featureRef: Optional[RefType] = None

        # Defines an upper bound for the binding time of the variation points that are associated with the FMFeature, and refines its maximumIntendedBindingTime. This attribute is meant as a hint for the development process. Tags: xml.sequenceOffset=40
        self.maximumSelectedBindingTime: Optional[BindingTimeEnum] = None

        # Defines a lower bound for the binding time of the variation points that are associated with the FMFeature, and refines its minimumIntendedBindingTime. This attribute is meant as a hint for the development process. Tags: xml.sequenceOffset=30
        self.minimumSelectedBindingTime: Optional[BindingTimeEnum] = None

        # Defines how the FMFeature that is described by this FMFeatureSelection contributes to the FMFeature SelectionSet. A FMFeature may have the state selected, deselected or undecided. Tags: xml.sequenceOffset=20
        self.state: Optional[FMFeatureSelectionState] = None

    def addAttributeValue(self, value: FMAttributeValue) -> FMFeatureSelection:
        """
        This defines a value for the attribute that is referred to in the role definition. Note that a FMFeatureSelection cannot include two FMAttributeValues that refer to the same FMAttributeDef in the role definition. Tags: xml.sequenceOffset=50
        """
        self.attributeValues.append(value)
        return self

    def getAttributeValues(self) -> List[FMAttributeValue]:
        """
        This defines a value for the attribute that is referred to in the role definition. Note that a FMFeatureSelection cannot include two FMAttributeValues that refer to the same FMAttributeDef in the role definition. Tags: xml.sequenceOffset=50
        """
        return self.attributeValues

    def getFeatureRef(self) -> Optional[RefType]:
        """
        The FMFeature whose state is defined by this FMFeature Selection. Tags: xml.sequenceOffset=10
        """
        return self.featureRef

    def setFeatureRef(self, value: Optional[RefType]) -> FMFeatureSelection:
        """
        The FMFeature whose state is defined by this FMFeature Selection. Tags: xml.sequenceOffset=10

        A None value is a no-op and does not overwrite an existing featureRef.
        """
        if value is not None:
            self.featureRef = value
        return self

    def getMaximumSelectedBindingTime(self) -> Optional[BindingTimeEnum]:
        """
        Defines an upper bound for the binding time of the variation points that are associated with the FMFeature, and refines its maximumIntendedBindingTime. This attribute is meant as a hint for the development process. Tags: xml.sequenceOffset=40
        """
        return self.maximumSelectedBindingTime

    def setMaximumSelectedBindingTime(self, value: Optional[BindingTimeEnum]) -> FMFeatureSelection:
        """
        Defines an upper bound for the binding time of the variation points that are associated with the FMFeature, and refines its maximumIntendedBindingTime. This attribute is meant as a hint for the development process. Tags: xml.sequenceOffset=40

        A None value is a no-op and does not overwrite an existing maximumSelectedBindingTime.
        """
        if value is not None:
            self.maximumSelectedBindingTime = value
        return self

    def getMinimumSelectedBindingTime(self) -> Optional[BindingTimeEnum]:
        """
        Defines a lower bound for the binding time of the variation points that are associated with the FMFeature, and refines its minimumIntendedBindingTime. This attribute is meant as a hint for the development process. Tags: xml.sequenceOffset=30
        """
        return self.minimumSelectedBindingTime

    def setMinimumSelectedBindingTime(self, value: Optional[BindingTimeEnum]) -> FMFeatureSelection:
        """
        Defines a lower bound for the binding time of the variation points that are associated with the FMFeature, and refines its minimumIntendedBindingTime. This attribute is meant as a hint for the development process. Tags: xml.sequenceOffset=30

        A None value is a no-op and does not overwrite an existing minimumSelectedBindingTime.
        """
        if value is not None:
            self.minimumSelectedBindingTime = value
        return self

    def getState(self) -> Optional[FMFeatureSelectionState]:
        """
        Defines how the FMFeature that is described by this FMFeatureSelection contributes to the FMFeature SelectionSet. A FMFeature may have the state selected, deselected or undecided. Tags: xml.sequenceOffset=20
        """
        return self.state

    def setState(self, value: Optional[FMFeatureSelectionState]) -> FMFeatureSelection:
        """
        Defines how the FMFeature that is described by this FMFeatureSelection contributes to the FMFeature SelectionSet. A FMFeature may have the state selected, deselected or undecided. Tags: xml.sequenceOffset=20

        A None value is a no-op and does not overwrite an existing state.
        """
        if value is not None:
            self.state = value
        return self


class PrimitiveAttributeTailoring(AttributeTailoring):
    """
    This meta-class represents the ability to tailor a primitive attribute. Tags: atp.Recommendation=FOR_STANDARDIZATION
    """

    # PrimitiveAttributeTailoring method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.32, p.111
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDefaultValueHandling        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDefaultValueHandling        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createSubAttributeTailoring    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSubAttributeTailorings      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getValueRestriction            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setValueRestriction            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Specification of how to handle AUTOSAR defined default values.
        self.defaultValueHandling: Optional[DefaultValueApplicationStrategyEnum] = None

        # Tailors the attribute of a <<primitive>> data type.
        self.subAttributeTailorings: List[PrimitiveAttributeTailoring] = []

        # The restriction of the attribute value.
        self.valueRestriction: Optional[ValueRestrictionWithSeverity] = None

    def getDefaultValueHandling(self) -> Optional[DefaultValueApplicationStrategyEnum]:
        """
        Specification of how to handle AUTOSAR defined default values.
        """
        return self.defaultValueHandling

    def setDefaultValueHandling(self, value: Optional[DefaultValueApplicationStrategyEnum]) -> PrimitiveAttributeTailoring:
        """
        Specification of how to handle AUTOSAR defined default values.

        A None value is a no-op and does not overwrite an existing defaultValueHandling.
        """
        if value is not None:
            self.defaultValueHandling = value
        return self

    def createSubAttributeTailoring(self, short_name: str) -> PrimitiveAttributeTailoring:
        """
        Tailors the attribute of a <<primitive>> data type.

        Args:
            short_name: The short name of the PrimitiveAttributeTailoring

        Returns:
            The created (or existing) PrimitiveAttributeTailoring
        """
        for item in self.subAttributeTailorings:
            if item.getShortName() == short_name:
                return item
        item = PrimitiveAttributeTailoring(self, short_name)
        self.subAttributeTailorings.append(item)
        return item

    def getSubAttributeTailorings(self) -> List[PrimitiveAttributeTailoring]:
        """
        Tailors the attribute of a <<primitive>> data type.
        """
        return self.subAttributeTailorings

    def getValueRestriction(self) -> Optional[ValueRestrictionWithSeverity]:
        """
        The restriction of the attribute value.
        """
        return self.valueRestriction

    def setValueRestriction(self, value: Optional[ValueRestrictionWithSeverity]) -> PrimitiveAttributeTailoring:
        """
        The restriction of the attribute value.

        A None value is a no-op and does not overwrite an existing valueRestriction.
        """
        if value is not None:
            self.valueRestriction = value
        return self


class ReferenceTailoring(AttributeTailoring):
    """
    This meta-class represents the ability to tailor a reference of a class. Tags: atp.Recommendation=FOR_STANDARDIZATION
    """

    # ReferenceTailoring method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.35, p.115
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createAbstractClassTailoring [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createConcreteClassTailoring [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTypeTailorings         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Local class tailoring which is applied if the content is contained by this aggregation.
        self.typeTailorings: List[ClassTailoring] = []

    def createAbstractClassTailoring(self, short_name: str) -> AbstractClassTailoring:
        """
        Local class tailoring which is applied if the content is contained by this aggregation.

        Args:
            short_name: The short name of the AbstractClassTailoring

        Returns:
            The created (or existing) AbstractClassTailoring
        """
        for existing in self.typeTailorings:
            if isinstance(existing, AbstractClassTailoring) and existing.getShortName() == short_name:
                return existing
        tailoring = AbstractClassTailoring(self, short_name)
        self.typeTailorings.append(cast(ClassTailoring, tailoring))
        return tailoring

    def createConcreteClassTailoring(self, short_name: str) -> ConcreteClassTailoring:
        """
        Local class tailoring which is applied if the content is contained by this aggregation.

        Args:
            short_name: The short name of the ConcreteClassTailoring

        Returns:
            The created (or existing) ConcreteClassTailoring
        """
        for existing in self.typeTailorings:
            if isinstance(existing, ConcreteClassTailoring) and existing.getShortName() == short_name:
                return existing
        tailoring = ConcreteClassTailoring(self, short_name)
        self.typeTailorings.append(cast(ClassTailoring, tailoring))
        return tailoring

    def getTypeTailorings(self) -> List[ClassTailoring]:
        """
        Local class tailoring which is applied if the content is contained by this aggregation.
        """
        return self.typeTailorings


class SdgTailoring(DataFormatElementScope):
    """
    This meta-class represents the ability to tailor SpecialDataGroups. Tags: atp.Recommendation=FOR_STANDARDIZATION
    """

    # SdgTailoring method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.37, p.118
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class SpecificationDocumentScope(SpecElementScope):
    """
    This meta-class represents the scope of a whole specification document.
    """

    # SpecificationDocumentScope method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.18, p.97
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCustomDocumentationRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCustomDocumentationRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createDocumentElementScope   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDocumentElementScopes     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # reference to a custom defined specification.
        self.customDocumentationRef: Optional[RefType] = None

        # An element with a name or ID that is specified in the Specification Document.
        self.documentElementScopes: List[DocumentElementScope] = []

    def getCustomDocumentationRef(self) -> Optional[RefType]:
        """
        reference to a custom defined specification.
        """
        return self.customDocumentationRef

    def setCustomDocumentationRef(self, value: Optional[RefType]) -> SpecificationDocumentScope:
        """
        reference to a custom defined specification.

        A None value is a no-op and does not overwrite an existing customDocumentationRef.
        """
        if value is not None:
            self.customDocumentationRef = value
        return self

    def createDocumentElementScope(self, short_name: str) -> DocumentElementScope:
        """
        An element with a name or ID that is specified in the Specification Document.

        Args:
            short_name: The short name of the DocumentElementScope

        Returns:
            The created (or existing) DocumentElementScope
        """
        for item in self.documentElementScopes:
            if item.getShortName() == short_name:
                return item
        item = DocumentElementScope(self, short_name)
        self.documentElementScopes.append(item)
        return item

    def getDocumentElementScopes(self) -> List[DocumentElementScope]:
        """
        An element with a name or ID that is specified in the Specification Document.
        """
        return self.documentElementScopes


class BinaryManifestItemDefinition(Identifiable):
    """
    This meta-class provides the ability to define the handle definition or an auxiliary field of a binary manifest resource.
    """

    # BinaryManifestItemDefinition method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.23, p.920 (R23-11)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createAuxiliaryFieldDefinition [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getAuxiliaryFieldDefinitions   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getIsOptional                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIsOptional                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSize                        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSize                        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # The spec Base row and the XSD complexType BINARY-MANIFEST-ITEM-DEFINITION
    # (AUTOSAR_00052.xsd l.8680, which chains the AR-OBJECT, REFERRABLE, MULTILANGUAGE-REFERRABLE
    # and IDENTIFIABLE groups before BINARY-MANIFEST-ITEM-DEFINITION — no
    # BINARY-MANIFEST-ADDRESSABLE-OBJECT group, unlike the sibling BinaryManifestItem) make
    # Identifiable the most-derived base (Rule 0001.2). The XSD group (AUTOSAR_00052.xsd l.8647)
    # orders AUXILIARY-FIELD-DEFINITIONS, IS-OPTIONAL, SIZE after the Identifiable level;
    # AUXILIARY-FIELD-DEFINITIONS wraps the unbounded BINARY-MANIFEST-ITEM-DEFINITION
    # self-aggregation and the wrapper is written/read only when non-empty. The markdown table Note
    # cells wrap identifiers mid-token ("Binary ManifestItemDefinitions", "BinaryManifest
    # ResourceDefinition"); the docstrings use the continuous identifier forms confirmed by the XSD
    # documentation (l.8656 / l.8667). The auxiliaryFieldDefinition attribute (kind aggr, mult *) is
    # modeled as auxiliaryFieldDefinitions with createAuxiliaryFieldDefinition /
    # getAuxiliaryFieldDefinitions per the Referrable-aggregation shape (createAuxiliaryField
    # precedent). The readBinaryManifestItemDefinition / writeBinaryManifestItemDefinition helpers
    # are wired for the AUXILIARY-FIELD-DEFINITIONS self-recursion; the aggregator dispatch
    # (BinaryManifestResourceDefinition.itemDefinition, Table 11.21) is owned by the synced
    # readBinaryManifestResourceDefinition / writeBinaryManifestResourceDefinition pair, whose
    # ITEM-DEFINITIONS wrapper feeds the items through them.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This aggregation is used to define structured BinaryManifestItemDefinitions.
        self.auxiliaryFieldDefinitions: List[BinaryManifestItemDefinition] = []

        # If true, the handle definition or auxiliary field of a binary manifest resource is optional and may not be used in all BinaryManifestResources referring to this BinaryManifestResourceDefinition.
        self.isOptional: Optional[Boolean] = None

        # This attribute provides the ability to specify the size of the enclosing BinaryManifestResourceDefinition.
        self.size: Optional[PositiveInteger] = None

    def createAuxiliaryFieldDefinition(self, short_name: str) -> BinaryManifestItemDefinition:
        """
        This aggregation is used to define structured BinaryManifestItemDefinitions.
        """
        if not self.IsReferrableElementExists(short_name, BinaryManifestItemDefinition):
            auxiliary_field_definition = BinaryManifestItemDefinition(self, short_name)
            self.addReferrableElement(auxiliary_field_definition)
            self.auxiliaryFieldDefinitions.append(auxiliary_field_definition)
        return cast(BinaryManifestItemDefinition, self.getReferrableElement(short_name, BinaryManifestItemDefinition))

    def getAuxiliaryFieldDefinitions(self) -> List[BinaryManifestItemDefinition]:
        """
        This aggregation is used to define structured BinaryManifestItemDefinitions.
        """
        return self.auxiliaryFieldDefinitions

    def getIsOptional(self) -> Optional[Boolean]:
        """
        If true, the handle definition or auxiliary field of a binary manifest resource is optional and may not be used in all BinaryManifestResources referring to this BinaryManifestResourceDefinition.
        """
        return self.isOptional

    def setIsOptional(self, value: Optional[Boolean]) -> BinaryManifestItemDefinition:
        """
        If true, the handle definition or auxiliary field of a binary manifest resource is optional and may not be used in all BinaryManifestResources referring to this BinaryManifestResourceDefinition.

        A None value is a no-op and does not overwrite an existing isOptional.
        """
        if value is not None:
            self.isOptional = value
        return self

    def getSize(self) -> Optional[PositiveInteger]:
        """
        This attribute provides the ability to specify the size of the enclosing BinaryManifestResourceDefinition.
        """
        return self.size

    def setSize(self, value: Optional[PositiveInteger]) -> BinaryManifestItemDefinition:
        """
        This attribute provides the ability to specify the size of the enclosing BinaryManifestResourceDefinition.

        A None value is a no-op and does not overwrite an existing size.
        """
        if value is not None:
            self.size = value
        return self


class BinaryManifestAddressableObject(Identifiable, ABC):
    """
    This meta-class acts as an abstract base class for addressable objects in the context of the binary manifest of a CP software cluster.
    """

    # BinaryManifestAddressableObject method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.24, p.921
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAddress  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setAddress  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSymbol   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSymbol   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # The XSD BINARY-MANIFEST-ADDRESSABLE-OBJECT group (AUTOSAR_00052.xsd l.8552) orders ADDRESS,
    # SYMBOL after the Identifiable level. The reusable readBinaryManifestAddressableObject /
    # writeBinaryManifestAddressableObject helpers own that group for the concrete subclass element
    # (BINARY-MANIFEST-ITEM / BINARY-MANIFEST-META-DATA-FIELD); the subclass dispatch is wired for
    # BINARY-MANIFEST-ITEM by the BinaryManifestItem sync (Table 11.22) via
    # readBinaryManifestItem / writeBinaryManifestItem, while the BinaryManifestMetaDataField
    # aggregator (CpSoftwareClusterBinaryManifestDescriptor.metaDataField) is a later-wave class.
    # The address attribute's spec Type Address is a referenced primitive implemented from
    # AUTOSAR_FO_TPS_GenericStructureTemplate.pdf Table 4.40, p.107 (Rule 0001.10).

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is BinaryManifestAddressableObject:
            raise TypeError("BinaryManifestAddressableObject is an abstract class.")

        super().__init__(parent, short_name)

        # This attribute specifies the address of the enclosing addressable object.
        self.address: Optional[Address] = None

        # This attribute specifies the symbol of the addressable object.
        self.symbol: Optional[SymbolString] = None

    def getAddress(self) -> Optional[Address]:
        """
        This attribute specifies the address of the enclosing addressable object.
        """
        return self.address

    def setAddress(self, value: Optional[Address]) -> BinaryManifestAddressableObject:
        """
        This attribute specifies the address of the enclosing addressable object.

        A None value is a no-op and does not overwrite an existing address.
        """
        if value is not None:
            self.address = value
        return self

    def getSymbol(self) -> Optional[SymbolString]:
        """
        This attribute specifies the symbol of the addressable object.
        """
        return self.symbol

    def setSymbol(self, value: Optional[SymbolString]) -> BinaryManifestAddressableObject:
        """
        This attribute specifies the symbol of the addressable object.

        A None value is a no-op and does not overwrite an existing symbol.
        """
        if value is not None:
            self.symbol = value
        return self


class BinaryManifestItem(BinaryManifestAddressableObject):
    """
    This meta-class represents the ability to describe a specific handle or auxiliary field in the context of binary manifest resource.
    """

    # BinaryManifestItem method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.22, p.919 (R23-11)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createAuxiliaryField  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getAuxiliaryFields    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getDefaultValue       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDefaultValue       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIsUnused           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIsUnused           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getValue              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setValue              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # The spec Base row and the XSD complexType BINARY-MANIFEST-ITEM (AUTOSAR_00052.xsd l.8629,
    # which chains the AR-OBJECT, REFERRABLE, MULTILANGUAGE-REFERRABLE, IDENTIFIABLE and
    # BINARY-MANIFEST-ADDRESSABLE-OBJECT groups before BINARY-MANIFEST-ITEM) make
    # BinaryManifestAddressableObject the most-derived base (Rule 0001.2). The XSD group
    # (AUTOSAR_00052.xsd l.8574) orders IS-UNUSED, VALUE, DEFAULT-VALUE (sequenceOffset=10),
    # AUXILIARY-FIELDS (sequenceOffset=20) after the BinaryManifestAddressableObject level; VALUE /
    # DEFAULT-VALUE wrap a 0..1 choice of BINARY-MANIFEST-ITEM-NUMERICAL-VALUE /
    # BINARY-MANIFEST-ITEM-POINTER-VALUE, AUXILIARY-FIELDS wraps the unbounded BINARY-MANIFEST-ITEM
    # self-aggregation; the wrappers are written/read only when non-empty. The markdown table Note
    # cells wrap identifiers mid-token ("Binary ManifestItems", "BinaryManifest ItemDefinition",
    # "BinaryManifestItem Value"); the docstrings use the continuous identifier forms confirmed by
    # the XSD documentation (l.8583 / l.8617 / l.8589). The auxiliaryField attribute (kind aggr,
    # mult *) is modeled as auxiliaryFields with createAuxiliaryField/getAuxiliaryFields per the
    # Referrable-aggregation shape (createItem precedent); the BinaryManifestItemValue 0..1
    # aggregations use plain setters (not Referrable children). The aggregator wiring of this sync
    # also upgraded the readBinaryManifestResource / writeBinaryManifestResource ITEMS dispatch
    # from the identity-only placeholder (Rule 0001.7 debt resolved, cf. DdsCpDomain /
    # DdsCpPartition) and the BinaryManifestItemValue note's pending aggregator dispatch.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This aggregation is used to define structured BinaryManifestItems. Tags: xml.sequenceOffset=20
        self.auxiliaryFields: List[BinaryManifestItem] = []

        # This aggregation represents the definition of a default value for a binary manifest handle or an auxiliaryField. This value shall be taken if no connection for this resource is possible. Tags: xml.sequenceOffset=10
        self.defaultValue: Optional[BinaryManifestItemValue] = None

        # If true, the handle or auxiliary field in the context of binary manifest resource relates to an optional BinaryManifestItemDefinition and is not used.
        self.isUnused: Optional[Boolean] = None

        # This aggregation represents the definition of a value for a binary manifest handle or an auxiliaryField. This value shall be taken to establish a connection.
        self.value: Optional[BinaryManifestItemValue] = None

    def createAuxiliaryField(self, short_name: str) -> BinaryManifestItem:
        """
        This aggregation is used to define structured BinaryManifestItems. Tags: xml.sequenceOffset=20
        """
        if not self.IsReferrableElementExists(short_name, BinaryManifestItem):
            auxiliary_field = BinaryManifestItem(self, short_name)
            self.addReferrableElement(auxiliary_field)
            self.auxiliaryFields.append(auxiliary_field)
        return cast(BinaryManifestItem, self.getReferrableElement(short_name, BinaryManifestItem))

    def getAuxiliaryFields(self) -> List[BinaryManifestItem]:
        """
        This aggregation is used to define structured BinaryManifestItems. Tags: xml.sequenceOffset=20
        """
        return self.auxiliaryFields

    def getDefaultValue(self) -> Optional[BinaryManifestItemValue]:
        """
        This aggregation represents the definition of a default value for a binary manifest handle or an auxiliaryField. This value shall be taken if no connection for this resource is possible. Tags: xml.sequenceOffset=10
        """
        return self.defaultValue

    def setDefaultValue(self, value: Optional[BinaryManifestItemValue]) -> BinaryManifestItem:
        """
        This aggregation represents the definition of a default value for a binary manifest handle or an auxiliaryField. This value shall be taken if no connection for this resource is possible. Tags: xml.sequenceOffset=10

        A None value is a no-op and does not overwrite an existing defaultValue.
        """
        if value is not None:
            self.defaultValue = value
        return self

    def getIsUnused(self) -> Optional[Boolean]:
        """
        If true, the handle or auxiliary field in the context of binary manifest resource relates to an optional BinaryManifestItemDefinition and is not used.
        """
        return self.isUnused

    def setIsUnused(self, value: Optional[Boolean]) -> BinaryManifestItem:
        """
        If true, the handle or auxiliary field in the context of binary manifest resource relates to an optional BinaryManifestItemDefinition and is not used.

        A None value is a no-op and does not overwrite an existing isUnused.
        """
        if value is not None:
            self.isUnused = value
        return self

    def getValue(self) -> Optional[BinaryManifestItemValue]:
        """
        This aggregation represents the definition of a value for a binary manifest handle or an auxiliaryField. This value shall be taken to establish a connection.
        """
        return self.value

    def setValue(self, value: Optional[BinaryManifestItemValue]) -> BinaryManifestItem:
        """
        This aggregation represents the definition of a value for a binary manifest handle or an auxiliaryField. This value shall be taken to establish a connection.

        A None value is a no-op and does not overwrite an existing value.
        """
        if value is not None:
            self.value = value
        return self


class BinaryManifestMetaDataField(BinaryManifestAddressableObject):
    """
    This meta-class provides the ability to define a meta-data field for the binary manifest descriptor.
    """

    # BinaryManifestMetaDataField method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.28, p.923
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getSize     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSize     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getValue    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setValue    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The value of this attribute represents the size of the meta-data field in bytes.
        self.size: Optional[PositiveInteger] = None

        # This attribute specifies the value of the meta-data field.
        self.value: Optional[VerbatimString] = None

    def getSize(self) -> Optional[PositiveInteger]:
        """
        The value of this attribute represents the size of the meta-data field in bytes.
        """
        return self.size

    def setSize(self, value: Optional[PositiveInteger]) -> BinaryManifestMetaDataField:
        """
        The value of this attribute represents the size of the meta-data field in bytes.

        A None value is a no-op and does not overwrite an existing size.
        """
        if value is not None:
            self.size = value
        return self

    def getValue(self) -> Optional[VerbatimString]:
        """
        This attribute specifies the value of the meta-data field.
        """
        return self.value

    def setValue(self, value: Optional[VerbatimString]) -> BinaryManifestMetaDataField:
        """
        This attribute specifies the value of the meta-data field.

        A None value is a no-op and does not overwrite an existing value.
        """
        if value is not None:
            self.value = value
        return self


class BinaryManifestResource(Identifiable, ABC):
    """
    This meta-class acts as an abstract base class for specializations.
    """

    # BinaryManifestResource method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.19, p.916
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getGlobalResourceId  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setGlobalResourceId  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createItem           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getItems             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getResourceRef       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setResourceRef       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # The XSD BINARY-MANIFEST-RESOURCE group (AUTOSAR_00052.xsd l.8886) orders GLOBAL-RESOURCE-ID,
    # ITEMS, RESOURCE-REF (its RESOURCE-DEFINITION-REF / RESOURCE-GUARD-VALUE elements have no
    # Table 11.19 Attribute row and are not modeled, Rule 0015). The reusable
    # readBinaryManifestResource / writeBinaryManifestResource helpers own that group for the
    # concrete subclass element (BINARY-MANIFEST-PROVIDE-RESOURCE / BINARY-MANIFEST-REQUIRE-RESOURCE);
    # the subclass dispatch is pending — BinaryManifestProvideResource / BinaryManifestRequireResource
    # are unsynced later-wave stubs. ITEMS children are fully serialized via the synced
    # readBinaryManifestItem / writeBinaryManifestItem (Table 11.22) — the identity-only placeholder
    # debt was resolved by the BinaryManifestItem sync (cf. DdsCpDomain / DdsCpPartition).

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is BinaryManifestResource:
            raise TypeError("BinaryManifestResource is an abstract class.")

        super().__init__(parent, short_name)

        # A unique identifiers per resource used for the connection process. The identifier is required to be unique in the scope of a single machine. If software clusters are designed to be reused on multiple machines the uniqueness requirements applies for all the intended machines.
        self.globalResourceId: Optional[PositiveInteger] = None

        # This aggregation represents the collection of binary manifest handles owned by the enclosing binary manifest resource.
        self.items: List[BinaryManifestItem] = []

        # This reference identifies the CpSoftwareClusterResource (on design level) that corresponds to the BinaryManifest Resource (on integration level).
        self.resourceRef: Optional[RefType] = None

    def getGlobalResourceId(self) -> Optional[PositiveInteger]:
        """
        A unique identifiers per resource used for the connection process. The identifier is required to be unique in the scope of a single machine. If software clusters are designed to be reused on multiple machines the uniqueness requirements applies for all the intended machines.
        """
        return self.globalResourceId

    def setGlobalResourceId(self, value: Optional[PositiveInteger]) -> BinaryManifestResource:
        """
        A unique identifiers per resource used for the connection process. The identifier is required to be unique in the scope of a single machine. If software clusters are designed to be reused on multiple machines the uniqueness requirements applies for all the intended machines.

        A None value is a no-op and does not overwrite an existing globalResourceId.
        """
        if value is not None:
            self.globalResourceId = value
        return self

    def createItem(self, short_name: str) -> BinaryManifestItem:
        """
        This aggregation represents the collection of binary manifest handles owned by the enclosing binary manifest resource.
        """
        if not self.IsReferrableElementExists(short_name, BinaryManifestItem):
            item = BinaryManifestItem(self, short_name)
            self.addReferrableElement(item)
            self.items.append(item)
        return cast(BinaryManifestItem, self.getReferrableElement(short_name, BinaryManifestItem))

    def getItems(self) -> List[BinaryManifestItem]:
        """
        This aggregation represents the collection of binary manifest handles owned by the enclosing binary manifest resource.
        """
        return self.items

    def getResourceRef(self) -> Optional[RefType]:
        """
        This reference identifies the CpSoftwareClusterResource (on design level) that corresponds to the BinaryManifest Resource (on integration level).
        """
        return self.resourceRef

    def setResourceRef(self, value: Optional[RefType]) -> BinaryManifestResource:
        """
        This reference identifies the CpSoftwareClusterResource (on design level) that corresponds to the BinaryManifest Resource (on integration level).

        A None value is a no-op and does not overwrite an existing resourceRef.
        """
        if value is not None:
            self.resourceRef = value
        return self


class BinaryManifestProvideResource(BinaryManifestResource):
    """
    This meta-class represents a provided resource in the binary manifest.
    """

    # BinaryManifestProvideResource method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.18, p.914 (R23-11)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getNumberOfNotifierSets           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setNumberOfNotifierSets           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSupportsMultipleNotifierSets   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSupportsMultipleNotifierSets   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # The spec Base row and the XSD complexType BINARY-MANIFEST-PROVIDE-RESOURCE
    # (AUTOSAR_00052.xsd l.8834, which chains the BINARY-MANIFEST-RESOURCE group before
    # BINARY-MANIFEST-PROVIDE-RESOURCE) make BinaryManifestResource the most-derived base
    # (Rule 0001.2) — the stub's Identifiable base is superseded. The Table 11.18 Attribute
    # column holds only the two own rows; the inherited members (globalResourceId, items,
    # resourceRef) live on the abstract base's own table (Table 11.19, already synced) and are
    # not re-flattened here (Rule 0001.3). The readBinaryManifestProvideResource /
    # writeBinaryManifestProvideResource helpers call the readBinaryManifestResource /
    # writeBinaryManifestResource base pair (Rule 0025) and own the own-attribute group; the
    # aggregator dispatch (CpSoftwareClusterBinaryManifestDescriptor.provideResource, XSD
    # PROVIDE-RESOURCES, AUTOSAR_00052.xsd l.24176) is pending — the descriptor is an unsynced
    # stub whose call-site dispatch lands with its own sync.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This attribute provides an upper limit for the number of notifiers for this resource.
        self.numberOfNotifierSets: Optional[PositiveInteger] = None

        # This attribute indicates whether the enclosing BinaryManifestResource supports multiple notifiers sets.
        self.supportsMultipleNotifierSets: Optional[Boolean] = None

    def getNumberOfNotifierSets(self) -> Optional[PositiveInteger]:
        """
        This attribute provides an upper limit for the number of notifiers for this resource.
        """
        return self.numberOfNotifierSets

    def setNumberOfNotifierSets(self, value: Optional[PositiveInteger]) -> BinaryManifestProvideResource:
        """
        This attribute provides an upper limit for the number of notifiers for this resource.

        A None value is a no-op and does not overwrite an existing numberOfNotifierSets.
        """
        if value is not None:
            self.numberOfNotifierSets = value
        return self

    def getSupportsMultipleNotifierSets(self) -> Optional[Boolean]:
        """
        This attribute indicates whether the enclosing BinaryManifestResource supports multiple notifiers sets.
        """
        return self.supportsMultipleNotifierSets

    def setSupportsMultipleNotifierSets(self, value: Optional[Boolean]) -> BinaryManifestProvideResource:
        """
        This attribute indicates whether the enclosing BinaryManifestResource supports multiple notifiers sets.

        A None value is a no-op and does not overwrite an existing supportsMultipleNotifierSets.
        """
        if value is not None:
            self.supportsMultipleNotifierSets = value
        return self


class BinaryManifestRequireResource(BinaryManifestResource):
    """
    This meta-class represents a required resource in the binary manifest.
    """

    # BinaryManifestRequireResource method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.20, p.916 (R23-11)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getConnectionIsMandatory  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setConnectionIsMandatory  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # The spec Base row and the XSD complexType BINARY-MANIFEST-REQUIRE-RESOURCE
    # (AUTOSAR_00052.xsd l.8868, which chains the BINARY-MANIFEST-RESOURCE group before
    # BINARY-MANIFEST-REQUIRE-RESOURCE) make BinaryManifestResource the most-derived base
    # (Rule 0001.2) — the stub's Identifiable base and the todo row hint are superseded. The
    # Table 11.20 Attribute column holds only the one own row; the inherited members
    # (globalResourceId, items, resourceRef) live on the abstract base's own table
    # (Table 11.19, already synced) and are not re-flattened here (Rule 0001.3). The
    # readBinaryManifestRequireResource / writeBinaryManifestRequireResource helpers call the
    # readBinaryManifestResource / writeBinaryManifestResource base pair (Rule 0025) and own
    # the own-attribute group; the aggregator dispatch (CpSoftwareClusterBinaryManifestDescriptor
    # .requireResource, XSD REQUIRE-RESOURCES, AUTOSAR_00052.xsd l.24187) is pending — the
    # descriptor is an unsynced stub whose call-site dispatch lands with its own sync.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This attribute indicates whether the connection of the enclosing BinaryManifestResource is mandatory.
        self.connectionIsMandatory: Optional[Boolean] = None

    def getConnectionIsMandatory(self) -> Optional[Boolean]:
        """
        This attribute indicates whether the connection of the enclosing BinaryManifestResource is mandatory.
        """
        return self.connectionIsMandatory

    def setConnectionIsMandatory(self, value: Optional[Boolean]) -> BinaryManifestRequireResource:
        """
        This attribute indicates whether the connection of the enclosing BinaryManifestResource is mandatory.

        A None value is a no-op and does not overwrite an existing connectionIsMandatory.
        """
        if value is not None:
            self.connectionIsMandatory = value
        return self


class BinaryManifestResourceDefinition(Identifiable):
    """
    This meta-class represents the ability to specify a resource definition that provides information that can be shared by all resources that refer to the respective resource definition.
    """

    # BinaryManifestResourceDefinition method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.21, p.917 (R23-11)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createItemDefinition  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getItemDefinitions    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    #
    # The spec Base row and the XSD complexType BINARY-MANIFEST-RESOURCE-DEFINITION
    # (AUTOSAR_00052.xsd l.8968, which chains the AR-OBJECT, REFERRABLE, MULTILANGUAGE-REFERRABLE
    # and IDENTIFIABLE groups before BINARY-MANIFEST-RESOURCE-DEFINITION — no complexContent
    # extension) make Identifiable the most-derived base (Rule 0001.2). The XSD group
    # (AUTOSAR_00052.xsd l.8947) wraps the unbounded BINARY-MANIFEST-ITEM-DEFINITION aggregation
    # (pureMM.isOrdered="true") in the ITEM-DEFINITIONS element, which is read whenever present and
    # written only when non-empty. The markdown table Type cell wraps the member type mid-token
    # ("BinaryManifestItem Definition"); the docstrings use the continuous form confirmed by the
    # XSD element (l.8961). The itemDefinition attribute (kind aggr, mult *, ordered) is modeled as
    # itemDefinitions with createItemDefinition / getItemDefinitions per the
    # BinaryManifestItemDefinition.auxiliaryFieldDefinitions shape (Referrable-aggregation). The
    # readBinaryManifestResourceDefinition / writeBinaryManifestResourceDefinition helpers dispatch
    # the ITEM-DEFINITIONS items through the synced readBinaryManifestItemDefinition /
    # writeBinaryManifestItemDefinition pair; the spec Aggregated-by row names
    # CpSoftwareClusterBinaryManifestDescriptor.resourceDefinition (XSD RESOURCE-DEFINITIONS,
    # AUTOSAR_00052.xsd l.24198), an unsynced stub whose call-site dispatch lands with its own sync.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This aggregation specifies the collection of handle definitions in the context of the enclosing binary manifest resource definitions.
        self.itemDefinitions: List[BinaryManifestItemDefinition] = []

    def createItemDefinition(self, short_name: str) -> BinaryManifestItemDefinition:
        """
        This aggregation specifies the collection of handle definitions in the context of the enclosing binary manifest resource definitions.
        """
        if not self.IsReferrableElementExists(short_name, BinaryManifestItemDefinition):
            item_definition = BinaryManifestItemDefinition(self, short_name)
            self.addReferrableElement(item_definition)
            self.itemDefinitions.append(item_definition)
        return cast(BinaryManifestItemDefinition, self.getReferrableElement(short_name, BinaryManifestItemDefinition))

    def getItemDefinitions(self) -> List[BinaryManifestItemDefinition]:
        """
        This aggregation specifies the collection of handle definitions in the context of the enclosing binary manifest resource definitions.
        """
        return self.itemDefinitions


class CpSoftwareClusterToResourceMapping(Identifiable):
    """
    This meta class maps a service resource to CP Software Clusters. By this mapping it's specified whether the Software Cluster has to provide or to require the resource.
    """

    # CpSoftwareClusterToResourceMapping method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.16, p.907 (R23-11)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getProviderRef         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setProviderRef         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addRequesterRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRequesterRefs       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getServiceResourceRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setServiceResourceRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # The Table 11.16 attribute requester (kind ref, mult *) is modeled as requesterRefs
    # per the ref-kind naming rule (sibling resourceNeeds -> resourceNeedsRefs); the XSD
    # group (AUTOSAR_00052.xsd l.24782) wraps the unbounded REQUESTER-REF choice in a 0..1
    # REQUESTER-REFS wrapper, emitted only when non-empty. The XSD group additionally
    # carries a VARIATION-POINT element (l.24834) with no Table 11.16 attribute row — not
    # modeled (the PDF/markdown table wins, Rule 0015). The spec attribute types
    # CpSoftwareCluster / CpSoftwareClusterServiceResource travel in the DEST attribute;
    # the REF-kind members are modeled as RefType like every sibling mapping
    # (softwareClusterRef, communicationResourceRef precedents).

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # CP Software Cluster providing the resource
        self.providerRef: Optional[RefType] = None

        # CP Software Cluster requesting the resource
        self.requesterRefs: List[RefType] = []

        # Service resource for which the mapping applies.
        self.serviceResourceRef: Optional[RefType] = None

    def getProviderRef(self) -> Optional[RefType]:
        """
        CP Software Cluster providing the resource
        """
        return self.providerRef

    def setProviderRef(self, value: Optional[RefType]) -> CpSoftwareClusterToResourceMapping:
        """
        CP Software Cluster providing the resource

        A None value is a no-op and does not overwrite an existing providerRef.
        """
        if value is not None:
            self.providerRef = value
        return self

    def addRequesterRef(self, value: Optional[RefType]) -> CpSoftwareClusterToResourceMapping:
        """
        CP Software Cluster requesting the resource

        A None value is a no-op and does not add to requesterRefs.
        """
        if value is not None:
            self.requesterRefs.append(value)
        return self

    def getRequesterRefs(self) -> List[RefType]:
        """
        CP Software Cluster requesting the resource
        """
        return self.requesterRefs

    def getServiceResourceRef(self) -> Optional[RefType]:
        """
        Service resource for which the mapping applies.
        """
        return self.serviceResourceRef

    def setServiceResourceRef(self, value: Optional[RefType]) -> CpSoftwareClusterToResourceMapping:
        """
        Service resource for which the mapping applies.

        A None value is a no-op and does not overwrite an existing serviceResourceRef.
        """
        if value is not None:
            self.serviceResourceRef = value
        return self


class DdsCpDomain(Identifiable):
    """
    Definition of a DDS Domain. Tags: atp.Status=candidate
    """

    # DdsCpDomain method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.176, p.526
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createDdsPartition   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDdsPartitions     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createDdsTopic       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDdsTopics         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getDomainId          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDomainId          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # Identity-only child serialization debt (Rule 0001.7): ddsPartition aggregated the then-unsynced
    # DdsCpPartition stub — RESOLVED by the DdsCpPartition sync (Table 6.178), which replaced the
    # identity-only reader/writer placeholder with real read/writeDdsCpPartition calls and upgraded the
    # round-trip tests to assert partition field values. ddsTopic is fully serialized via the synced
    # read/writeDdsCpTopic (Table 6.177).

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Collection of DDS Partition definitions. Tags: atp.Status=candidate
        self.ddsPartitions: List[DdsCpPartition] = []

        # Collection of DDS Topics. Tags: atp.Status=candidate
        self.ddsTopics: List[DdsCpTopic] = []

        # Definition of the DDS Domain Id. Tags: atp.Status=candidate
        self.domainId: Optional[PositiveInteger] = None

    def createDdsPartition(self, short_name: str) -> DdsCpPartition:
        """
        Collection of DDS Partition definitions. Tags: atp.Status=candidate
        """
        if not self.IsReferrableElementExists(short_name, DdsCpPartition):
            partition = DdsCpPartition(self, short_name)
            self.addReferrableElement(partition)
            self.ddsPartitions.append(partition)
        return cast(DdsCpPartition, self.getReferrableElement(short_name, DdsCpPartition))

    def getDdsPartitions(self) -> List[DdsCpPartition]:
        """
        Collection of DDS Partition definitions. Tags: atp.Status=candidate
        """
        return self.ddsPartitions

    def createDdsTopic(self, short_name: str) -> DdsCpTopic:
        """
        Collection of DDS Topics. Tags: atp.Status=candidate
        """
        if not self.IsReferrableElementExists(short_name, DdsCpTopic):
            topic = DdsCpTopic(self, short_name)
            self.addReferrableElement(topic)
            self.ddsTopics.append(topic)
        return cast(DdsCpTopic, self.getReferrableElement(short_name, DdsCpTopic))

    def getDdsTopics(self) -> List[DdsCpTopic]:
        """
        Collection of DDS Topics. Tags: atp.Status=candidate
        """
        return self.ddsTopics

    def getDomainId(self) -> Optional[PositiveInteger]:
        """
        Definition of the DDS Domain Id. Tags: atp.Status=candidate
        """
        return self.domainId

    def setDomainId(self, value: Optional[PositiveInteger]) -> DdsCpDomain:
        """
        Definition of the DDS Domain Id. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing domainId.
        """
        if value is not None:
            self.domainId = value
        return self


class DdsCpPartition(Identifiable):
    """
    Definition of a DDS Partition. Tags: atp.Status=candidate
    """

    # DdsCpPartition method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.178, p.527
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getPartitionName     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setPartitionName     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Definition of the DDS Partition Name. '*' may be used to define the default partition. Tags: atp.Status=candidate
        self.partitionName: Optional[String] = None

    def getPartitionName(self) -> Optional[String]:
        """
        Definition of the DDS Partition Name. '*' may be used to define the default partition. Tags: atp.Status=candidate
        """
        return self.partitionName

    def setPartitionName(self, value: Optional[String]) -> DdsCpPartition:
        """
        Definition of the DDS Partition Name. '*' may be used to define the default partition. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing partitionName.
        """
        if value is not None:
            self.partitionName = value
        return self


class DdsCpServiceInstance(Identifiable, ABC):
    """
    Provided and Consumed Dds Service Instances that are available at the ApplicationEndpoint. Tags: atp.Status=candidate
    """

    # DdsCpServiceInstance method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.152, p.472
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDdsFieldReplyTopicRef     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDdsFieldReplyTopicRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDdsFieldRequestTopicRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDdsFieldRequestTopicRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDdsMethodReplyTopicRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDdsMethodReplyTopicRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDdsMethodRequestTopicRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] setDdsMethodRequestTopicRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDdsServiceQosProfileRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDdsServiceQosProfileRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getServiceInstanceId         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setServiceInstanceId         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getServiceInterfaceId        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setServiceInterfaceId        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is DdsCpServiceInstance:
            raise TypeError("DdsCpServiceInstance is an abstract class.")

        super().__init__(parent, short_name)

        # Reference to the DdsTopic used as fragment for the topic name of field setters. Tags: atp.Status=candidate
        self.ddsFieldReplyTopicRef: Optional[RefType] = None

        # Reference to the DdsTopic used as fragment for the topic name of field getters. Tags: atp.Status=candidate
        self.ddsFieldRequestTopicRef: Optional[RefType] = None

        # Reference to the DdsTopic used as fragment for the topic name of method replies. Tags: atp.Status=candidate
        self.ddsMethodReplyTopicRef: Optional[RefType] = None

        # Reference to the DdsTopic used as fragment for the topic name of method requests. Tags: atp.Status=candidate
        self.ddsMethodRequestTopicRef: Optional[RefType] = None

        # Reference to the QOS Profile used for the service. Tags: atp.Status=candidate
        self.ddsServiceQosProfileRef: Optional[RefType] = None

        # Identification number that is used by DDS to identify DomainParticipants associated with an instance of the service. Tags: atp.Status=candidate
        self.serviceInstanceId: Optional[PositiveInteger] = None

        # Unique Identifier that identifies the ServiceInterface in DDS. This Identifier is encoded in the USER_DATA QoS of the DomainParticipant associated with the Service Instance and its value is propagated by DDS Discovery messages. Tags: atp.Status=candidate
        self.serviceInterfaceId: Optional[String] = None

    def getDdsFieldReplyTopicRef(self) -> Optional[RefType]:
        """
        Reference to the DdsTopic used as fragment for the topic name of field setters. Tags: atp.Status=candidate
        """
        return self.ddsFieldReplyTopicRef

    def setDdsFieldReplyTopicRef(self, value: Optional[RefType]) -> DdsCpServiceInstance:
        """
        Reference to the DdsTopic used as fragment for the topic name of field setters. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing ddsFieldReplyTopicRef.
        """
        if value is not None:
            self.ddsFieldReplyTopicRef = value
        return self

    def getDdsFieldRequestTopicRef(self) -> Optional[RefType]:
        """
        Reference to the DdsTopic used as fragment for the topic name of field getters. Tags: atp.Status=candidate
        """
        return self.ddsFieldRequestTopicRef

    def setDdsFieldRequestTopicRef(self, value: Optional[RefType]) -> DdsCpServiceInstance:
        """
        Reference to the DdsTopic used as fragment for the topic name of field getters. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing ddsFieldRequestTopicRef.
        """
        if value is not None:
            self.ddsFieldRequestTopicRef = value
        return self

    def getDdsMethodReplyTopicRef(self) -> Optional[RefType]:
        """
        Reference to the DdsTopic used as fragment for the topic name of method replies. Tags: atp.Status=candidate
        """
        return self.ddsMethodReplyTopicRef

    def setDdsMethodReplyTopicRef(self, value: Optional[RefType]) -> DdsCpServiceInstance:
        """
        Reference to the DdsTopic used as fragment for the topic name of method replies. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing ddsMethodReplyTopicRef.
        """
        if value is not None:
            self.ddsMethodReplyTopicRef = value
        return self

    def getDdsMethodRequestTopicRef(self) -> Optional[RefType]:
        """
        Reference to the DdsTopic used as fragment for the topic name of method requests. Tags: atp.Status=candidate
        """
        return self.ddsMethodRequestTopicRef

    def setDdsMethodRequestTopicRef(self, value: Optional[RefType]) -> DdsCpServiceInstance:
        """
        Reference to the DdsTopic used as fragment for the topic name of method requests. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing ddsMethodRequestTopicRef.
        """
        if value is not None:
            self.ddsMethodRequestTopicRef = value
        return self

    def getDdsServiceQosProfileRef(self) -> Optional[RefType]:
        """
        Reference to the QOS Profile used for the service. Tags: atp.Status=candidate
        """
        return self.ddsServiceQosProfileRef

    def setDdsServiceQosProfileRef(self, value: Optional[RefType]) -> DdsCpServiceInstance:
        """
        Reference to the QOS Profile used for the service. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing ddsServiceQosProfileRef.
        """
        if value is not None:
            self.ddsServiceQosProfileRef = value
        return self

    def getServiceInstanceId(self) -> Optional[PositiveInteger]:
        """
        Identification number that is used by DDS to identify DomainParticipants associated with an instance of the service. Tags: atp.Status=candidate
        """
        return self.serviceInstanceId

    def setServiceInstanceId(self, value: Optional[PositiveInteger]) -> DdsCpServiceInstance:
        """
        Identification number that is used by DDS to identify DomainParticipants associated with an instance of the service. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing serviceInstanceId.
        """
        if value is not None:
            self.serviceInstanceId = value
        return self

    def getServiceInterfaceId(self) -> Optional[String]:
        """
        Unique Identifier that identifies the ServiceInterface in DDS. This Identifier is encoded in the USER_DATA QoS of the DomainParticipant associated with the Service Instance and its value is propagated by DDS Discovery messages. Tags: atp.Status=candidate
        """
        return self.serviceInterfaceId

    def setServiceInterfaceId(self, value: Optional[String]) -> DdsCpServiceInstance:
        """
        Unique Identifier that identifies the ServiceInterface in DDS. This Identifier is encoded in the USER_DATA QoS of the DomainParticipant associated with the Service Instance and its value is propagated by DDS Discovery messages. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing serviceInterfaceId.
        """
        if value is not None:
            self.serviceInterfaceId = value
        return self


class DdsCpTopic(Identifiable):
    """
    Definition of a DDS Partition. Tags: atp.Status=candidate
    """

    # DdsCpTopic method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.177, p.527
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDdsPartitionRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDdsPartitionRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTopicName          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTopicName          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Reference to the DDS Partition this topic is communicated. Tags: atp.Status=candidate
        self.ddsPartitionRef: Optional[RefType] = None

        # Definition of the DDS Topic Name. Tags: atp.Status=candidate
        self.topicName: Optional[String] = None

    def getDdsPartitionRef(self) -> Optional[RefType]:
        """
        Reference to the DDS Partition this topic is communicated. Tags: atp.Status=candidate
        """
        return self.ddsPartitionRef

    def setDdsPartitionRef(self, value: Optional[RefType]) -> DdsCpTopic:
        """
        Reference to the DDS Partition this topic is communicated. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing ddsPartitionRef.
        """
        if value is not None:
            self.ddsPartitionRef = value
        return self

    def getTopicName(self) -> Optional[String]:
        """
        Definition of the DDS Topic Name. Tags: atp.Status=candidate
        """
        return self.topicName

    def setTopicName(self, value: Optional[String]) -> DdsCpTopic:
        """
        Definition of the DDS Topic Name. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing topicName.
        """
        if value is not None:
            self.topicName = value
        return self


class DdsCpQosProfile(Identifiable):
    """
    Definition of a DDS QOS Profile. Tags: atp.Status=candidate
    """

    # DdsCpQosProfile method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.179, p.529
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDeadline               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDeadline               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDestinationOrder       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDestinationOrder       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDurability             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDurability             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDurabilityService      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDurabilityService      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getHistory                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setHistory                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getLatencyBudget          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setLatencyBudget          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getLifespan               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setLifespan               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getLiveliness             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setLiveliness             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getOwnership              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setOwnership              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getOwnershipStrength      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setOwnershipStrength      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getReliability            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setReliability            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getResourceLimits         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setResourceLimits         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTopicData              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTopicData              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTransportPriority      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTransportPriority      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # Identity-only child serialization debt (Rule 0001.7): RESOLVED — destinationOrder, history,
    # lifespan, reliability, resourceLimits and transportPriority originally aggregated still-unsynced
    # Dds* QoS policy classes; every child's own sync (Tables 6.180-6.200, last: DdsResourceLimits
    # Table 6.200) replaced the identity-only reader/writer placeholder with real read/write calls, so
    # all 14 children now serialize fully with their field values.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Defines the DDS DEADLINE QoS policy. Tags: atp.Status=candidate
        self.deadline: Optional[DdsDeadline] = None

        # Defines the DDS DESTINATION_ORDER QoS policy.
        self.destinationOrder: Optional[DdsDestinationOrder] = None

        # Defines the DDS DURABILITY QoS policy. Tags: atp.Status=candidate
        self.durability: Optional[DdsDurability] = None

        # Defines the DDS DURABILITY_SERVICE QoS policy. Tags: atp.Status=candidate
        self.durabilityService: Optional[DdsDurabilityService] = None

        # Defines the DDS HISTORY QoS policy.
        self.history: Optional[DdsHistory] = None

        # Defines the DDS LATENCY_BUDGET QoS policy. Tags: atp.Status=candidate
        self.latencyBudget: Optional[DdsLatencyBudget] = None

        # Defines the DDS LIFESPAN QoS policy.
        self.lifespan: Optional[DdsLifespan] = None

        # Defines the DDS LIVELINESS QoS policy. Tags: atp.Status=candidate
        self.liveliness: Optional[DdsLiveliness] = None

        # Defines the DDS OWNERSHIP QoS policy. Tags: atp.Status=candidate
        self.ownership: Optional[DdsOwnership] = None

        # Defines the DDS OWNERSHIP_STRENGTH QoS policy. Tags: atp.Status=candidate
        self.ownershipStrength: Optional[DdsOwnershipStrength] = None

        # Defines the DDS RELIABILITY QoS policy.
        self.reliability: Optional[DdsReliability] = None

        # Defines the DDS RESOURCE_LIMITS QoS policy.
        self.resourceLimits: Optional[DdsResourceLimits] = None

        # Defines the DDS TOPIC_DATA QoS policy.
        self.topicData: Optional[DdsTopicData] = None

        # Defines the DDS TRANSPORT_PRIORITY QoS policy.
        self.transportPriority: Optional[DdsTransportPriority] = None

    def getDeadline(self) -> Optional[DdsDeadline]:
        """
        Defines the DDS DEADLINE QoS policy. Tags: atp.Status=candidate
        """
        return self.deadline

    def setDeadline(self, value: Optional[DdsDeadline]) -> DdsCpQosProfile:
        """
        Defines the DDS DEADLINE QoS policy. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing deadline.
        """
        if value is not None:
            self.deadline = value
        return self

    def getDestinationOrder(self) -> Optional[DdsDestinationOrder]:
        """
        Defines the DDS DESTINATION_ORDER QoS policy.
        """
        return self.destinationOrder

    def setDestinationOrder(self, value: Optional[DdsDestinationOrder]) -> DdsCpQosProfile:
        """
        Defines the DDS DESTINATION_ORDER QoS policy.

        A None value is a no-op and does not overwrite an existing destinationOrder.
        """
        if value is not None:
            self.destinationOrder = value
        return self

    def getDurability(self) -> Optional[DdsDurability]:
        """
        Defines the DDS DURABILITY QoS policy. Tags: atp.Status=candidate
        """
        return self.durability

    def setDurability(self, value: Optional[DdsDurability]) -> DdsCpQosProfile:
        """
        Defines the DDS DURABILITY QoS policy. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing durability.
        """
        if value is not None:
            self.durability = value
        return self

    def getDurabilityService(self) -> Optional[DdsDurabilityService]:
        """
        Defines the DDS DURABILITY_SERVICE QoS policy. Tags: atp.Status=candidate
        """
        return self.durabilityService

    def setDurabilityService(self, value: Optional[DdsDurabilityService]) -> DdsCpQosProfile:
        """
        Defines the DDS DURABILITY_SERVICE QoS policy. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing durabilityService.
        """
        if value is not None:
            self.durabilityService = value
        return self

    def getHistory(self) -> Optional[DdsHistory]:
        """
        Defines the DDS HISTORY QoS policy.
        """
        return self.history

    def setHistory(self, value: Optional[DdsHistory]) -> DdsCpQosProfile:
        """
        Defines the DDS HISTORY QoS policy.

        A None value is a no-op and does not overwrite an existing history.
        """
        if value is not None:
            self.history = value
        return self

    def getLatencyBudget(self) -> Optional[DdsLatencyBudget]:
        """
        Defines the DDS LATENCY_BUDGET QoS policy. Tags: atp.Status=candidate
        """
        return self.latencyBudget

    def setLatencyBudget(self, value: Optional[DdsLatencyBudget]) -> DdsCpQosProfile:
        """
        Defines the DDS LATENCY_BUDGET QoS policy. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing latencyBudget.
        """
        if value is not None:
            self.latencyBudget = value
        return self

    def getLifespan(self) -> Optional[DdsLifespan]:
        """
        Defines the DDS LIFESPAN QoS policy.
        """
        return self.lifespan

    def setLifespan(self, value: Optional[DdsLifespan]) -> DdsCpQosProfile:
        """
        Defines the DDS LIFESPAN QoS policy.

        A None value is a no-op and does not overwrite an existing lifespan.
        """
        if value is not None:
            self.lifespan = value
        return self

    def getLiveliness(self) -> Optional[DdsLiveliness]:
        """
        Defines the DDS LIVELINESS QoS policy. Tags: atp.Status=candidate
        """
        return self.liveliness

    def setLiveliness(self, value: Optional[DdsLiveliness]) -> DdsCpQosProfile:
        """
        Defines the DDS LIVELINESS QoS policy. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing liveliness.
        """
        if value is not None:
            self.liveliness = value
        return self

    def getOwnership(self) -> Optional[DdsOwnership]:
        """
        Defines the DDS OWNERSHIP QoS policy. Tags: atp.Status=candidate
        """
        return self.ownership

    def setOwnership(self, value: Optional[DdsOwnership]) -> DdsCpQosProfile:
        """
        Defines the DDS OWNERSHIP QoS policy. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing ownership.
        """
        if value is not None:
            self.ownership = value
        return self

    def getOwnershipStrength(self) -> Optional[DdsOwnershipStrength]:
        """
        Defines the DDS OWNERSHIP_STRENGTH QoS policy. Tags: atp.Status=candidate
        """
        return self.ownershipStrength

    def setOwnershipStrength(self, value: Optional[DdsOwnershipStrength]) -> DdsCpQosProfile:
        """
        Defines the DDS OWNERSHIP_STRENGTH QoS policy. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing ownershipStrength.
        """
        if value is not None:
            self.ownershipStrength = value
        return self

    def getReliability(self) -> Optional[DdsReliability]:
        """
        Defines the DDS RELIABILITY QoS policy.
        """
        return self.reliability

    def setReliability(self, value: Optional[DdsReliability]) -> DdsCpQosProfile:
        """
        Defines the DDS RELIABILITY QoS policy.

        A None value is a no-op and does not overwrite an existing reliability.
        """
        if value is not None:
            self.reliability = value
        return self

    def getResourceLimits(self) -> Optional[DdsResourceLimits]:
        """
        Defines the DDS RESOURCE_LIMITS QoS policy.
        """
        return self.resourceLimits

    def setResourceLimits(self, value: Optional[DdsResourceLimits]) -> DdsCpQosProfile:
        """
        Defines the DDS RESOURCE_LIMITS QoS policy.

        A None value is a no-op and does not overwrite an existing resourceLimits.
        """
        if value is not None:
            self.resourceLimits = value
        return self

    def getTopicData(self) -> Optional[DdsTopicData]:
        """
        Defines the DDS TOPIC_DATA QoS policy.
        """
        return self.topicData

    def setTopicData(self, value: Optional[DdsTopicData]) -> DdsCpQosProfile:
        """
        Defines the DDS TOPIC_DATA QoS policy.

        A None value is a no-op and does not overwrite an existing topicData.
        """
        if value is not None:
            self.topicData = value
        return self

    def getTransportPriority(self) -> Optional[DdsTransportPriority]:
        """
        Defines the DDS TRANSPORT_PRIORITY QoS policy.
        """
        return self.transportPriority

    def setTransportPriority(self, value: Optional[DdsTransportPriority]) -> DdsCpQosProfile:
        """
        Defines the DDS TRANSPORT_PRIORITY QoS policy.

        A None value is a no-op and does not overwrite an existing transportPriority.
        """
        if value is not None:
            self.transportPriority = value
        return self


class GlobalTimeGateway(Identifiable, VariationPointCapable):
    """
    This represents the ability to define a time gateway for establishing a global time domain over several communication clusters.
    """

    # GlobalTimeGateway method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.6, p.861
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__         [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getHostRef       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setHostRef       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMasterRef     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMasterRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSlaveRef      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSlaveRef      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # getVariationPoint / setVariationPoint provided by the VariationPointCapable base (mixin) — no spec row
    # (stereotype-inherent). VARIATION-POINT is the last element of the XSD GLOBAL-TIME-GATEWAY group
    # (AUTOSAR_00052.xsd l.64849, xml.sequenceOffset=10000, "Applicable for: GlobalTimeDomain.gateway"):
    # the reader reads it inside readIdentifiable, the writer emits it as the tail after the class's
    # own elements (writeIdentifiable is called with write_variation_point=False). Aggregator dispatch
    # (GlobalTimeDomain.gateway) is pending — GlobalTimeDomain is a later-wave class.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The GlobalTimeGateway is hosted by the referenced Ecu Instance.
        self.hostRef: Optional[RefType] = None

        # This represents the master of the global time gateway.
        self.masterRef: Optional[RefType] = None

        # This represents the slave of the GlobalTimeGateway.
        self.slaveRef: Optional[RefType] = None

    def getHostRef(self) -> Optional[RefType]:
        """
        The GlobalTimeGateway is hosted by the referenced Ecu Instance.
        """
        return self.hostRef

    def setHostRef(self, value: Optional[RefType]) -> GlobalTimeGateway:
        """
        The GlobalTimeGateway is hosted by the referenced Ecu Instance.

        A None value is a no-op and does not overwrite an existing hostRef.
        """
        if value is not None:
            self.hostRef = value
        return self

    def getMasterRef(self) -> Optional[RefType]:
        """
        This represents the master of the global time gateway.
        """
        return self.masterRef

    def setMasterRef(self, value: Optional[RefType]) -> GlobalTimeGateway:
        """
        This represents the master of the global time gateway.

        A None value is a no-op and does not overwrite an existing masterRef.
        """
        if value is not None:
            self.masterRef = value
        return self

    def getSlaveRef(self) -> Optional[RefType]:
        """
        This represents the slave of the GlobalTimeGateway.
        """
        return self.slaveRef

    def setSlaveRef(self, value: Optional[RefType]) -> GlobalTimeGateway:
        """
        This represents the slave of the GlobalTimeGateway.

        A None value is a no-op and does not overwrite an existing slaveRef.
        """
        if value is not None:
            self.slaveRef = value
        return self


class GlobalTimeMaster(Identifiable, VariationPointCapable, ABC):
    """
    This represents the generic concept of a global time master.
    """

    # GlobalTimeMaster method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.4, p.860
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                         [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCommunicationConnectorRef     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCommunicationConnectorRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIcvSecured                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIcvSecured                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getImmediateResumeTime           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setImmediateResumeTime           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIsSystemWideGlobalTimeMaster  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIsSystemWideGlobalTimeMaster  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSyncPeriod                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSyncPeriod                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # getVariationPoint / setVariationPoint provided by the VariationPointCapable base (mixin) — no spec row
    # (stereotype-inherent). VARIATION-POINT is the last element of the XSD GLOBAL-TIME-MASTER group
    # (AUTOSAR_00052.xsd l.64923, xml.sequenceOffset=10000, "Applicable for:
    # GlobalTimeDomain.globalTimeMaster"): the reader reads it inside readIdentifiable, the writer
    # emits it as the tail after the class's own elements (writeIdentifiable is called with
    # write_variation_point=False). Abstract XML-bearing base: the reusable readGlobalTimeMaster /
    # writeGlobalTimeMaster helpers own the five group elements and are called by the concrete
    # master subclasses. Aggregator dispatch (GlobalTimeDomain.globalTimeMaster) is pending —
    # GlobalTimeDomain is a later-wave class.

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is GlobalTimeMaster:
            raise TypeError("GlobalTimeMaster is an abstract class.")

        super().__init__(parent, short_name)

        # The GlobalTimeMaster is bound to the Communication Connector.
        self.communicationConnectorRef: Optional[RefType] = None

        # Defines whether an Integrity Check Value (ICV) shall be added to the sent time sync messages. Tags: atp.Status=candidate
        self.icvSecured: Optional[GlobalTimeIcvSupportEnum] = None

        # Defines the minimum time between an "immediate" message and the next periodic message.
        self.immediateResumeTime: Optional[TimeValue] = None

        # If set to TRUE, the GlobalTimeMaster is supposed to act as the root of global time information.
        self.isSystemWideGlobalTimeMaster: Optional[Boolean] = None

        # This represents the period. Unit: seconds
        self.syncPeriod: Optional[TimeValue] = None

    def getCommunicationConnectorRef(self) -> Optional[RefType]:
        """
        The GlobalTimeMaster is bound to the Communication Connector.
        """
        return self.communicationConnectorRef

    def setCommunicationConnectorRef(self, value: Optional[RefType]) -> GlobalTimeMaster:
        """
        The GlobalTimeMaster is bound to the Communication Connector.

        A None value is a no-op and does not overwrite an existing communicationConnectorRef.
        """
        if value is not None:
            self.communicationConnectorRef = value
        return self

    def getIcvSecured(self) -> Optional[GlobalTimeIcvSupportEnum]:
        """
        Defines whether an Integrity Check Value (ICV) shall be added to the sent time sync messages. Tags: atp.Status=candidate
        """
        return self.icvSecured

    def setIcvSecured(self, value: Optional[GlobalTimeIcvSupportEnum]) -> GlobalTimeMaster:
        """
        Defines whether an Integrity Check Value (ICV) shall be added to the sent time sync messages. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing icvSecured.
        """
        if value is not None:
            self.icvSecured = value
        return self

    def getImmediateResumeTime(self) -> Optional[TimeValue]:
        """
        Defines the minimum time between an "immediate" message and the next periodic message.
        """
        return self.immediateResumeTime

    def setImmediateResumeTime(self, value: Optional[TimeValue]) -> GlobalTimeMaster:
        """
        Defines the minimum time between an "immediate" message and the next periodic message.

        A None value is a no-op and does not overwrite an existing immediateResumeTime.
        """
        if value is not None:
            self.immediateResumeTime = value
        return self

    def getIsSystemWideGlobalTimeMaster(self) -> Optional[Boolean]:
        """
        If set to TRUE, the GlobalTimeMaster is supposed to act as the root of global time information.
        """
        return self.isSystemWideGlobalTimeMaster

    def setIsSystemWideGlobalTimeMaster(self, value: Optional[Boolean]) -> GlobalTimeMaster:
        """
        If set to TRUE, the GlobalTimeMaster is supposed to act as the root of global time information.

        A None value is a no-op and does not overwrite an existing isSystemWideGlobalTimeMaster.
        """
        if value is not None:
            self.isSystemWideGlobalTimeMaster = value
        return self

    def getSyncPeriod(self) -> Optional[TimeValue]:
        """
        This represents the period. Unit: seconds
        """
        return self.syncPeriod

    def setSyncPeriod(self, value: Optional[TimeValue]) -> GlobalTimeMaster:
        """
        This represents the period. Unit: seconds

        A None value is a no-op and does not overwrite an existing syncPeriod.
        """
        if value is not None:
            self.syncPeriod = value
        return self


class GlobalTimeSlave(Identifiable, VariationPointCapable, ABC):
    """
    This represents the generic concept of a global time slave.
    """

    # GlobalTimeSlave method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.5, p.861
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCommunicationConnectorRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCommunicationConnectorRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getFollowUpTimeoutValue        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setFollowUpTimeoutValue        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIcvVerification             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIcvVerification             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTimeLeapFutureThreshold     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTimeLeapFutureThreshold     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTimeLeapHealingCounter      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTimeLeapHealingCounter      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTimeLeapPastThreshold       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTimeLeapPastThreshold       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # getVariationPoint / setVariationPoint provided by the VariationPointCapable base (mixin) — no spec row
    # (stereotype-inherent). VARIATION-POINT is the last element of the XSD GLOBAL-TIME-SLAVE group
    # (AUTOSAR_00052.xsd l.64988, xml.sequenceOffset=10000, "Applicable for: GlobalTimeDomain.slave"):
    # the reader reads it inside readIdentifiable, the writer emits it as the tail after the class's
    # own elements (writeIdentifiable is called with write_variation_point=False). Aggregator dispatch
    # (GlobalTimeDomain.slave) is pending — GlobalTimeDomain is a later-wave class.

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is GlobalTimeSlave:
            raise TypeError("GlobalTimeSlave is an abstract class.")

        super().__init__(parent, short_name)

        # The GlobalTimeSlave is bound to the Communication Connector.
        self.communicationConnectorRef: Optional[RefType] = None

        # Rx timeout for the follow-up message.
        self.followUpTimeoutValue: Optional[TimeValue] = None

        # Defines how an Integrity Check Value (ICV) shall be handled at the receiver. Tags: atp.Status=candidate
        self.icvVerification: Optional[GlobalTimeIcvVerificationEnum] = None

        # Defines the maximum allowed positive difference between the current Local Time Base value and a newly received Global Time Base value.
        self.timeLeapFutureThreshold: Optional[TimeValue] = None

        # Defines the required number of updates to the Time Base where the time difference to the previous received value has to remain within the bounds of timeLeapFutureThreshold and timeLeapPastThreshold until that Time Base is considered healed.
        self.timeLeapHealingCounter: Optional[PositiveInteger] = None

        # Defines the maximum allowed negative difference between the current Local Time Base value and a newly received Global Time Base value.
        self.timeLeapPastThreshold: Optional[TimeValue] = None

    def getCommunicationConnectorRef(self) -> Optional[RefType]:
        """
        The GlobalTimeSlave is bound to the Communication Connector.
        """
        return self.communicationConnectorRef

    def setCommunicationConnectorRef(self, value: Optional[RefType]) -> GlobalTimeSlave:
        """
        The GlobalTimeSlave is bound to the Communication Connector.

        A None value is a no-op and does not overwrite an existing communicationConnectorRef.
        """
        if value is not None:
            self.communicationConnectorRef = value
        return self

    def getFollowUpTimeoutValue(self) -> Optional[TimeValue]:
        """
        Rx timeout for the follow-up message.
        """
        return self.followUpTimeoutValue

    def setFollowUpTimeoutValue(self, value: Optional[TimeValue]) -> GlobalTimeSlave:
        """
        Rx timeout for the follow-up message.

        A None value is a no-op and does not overwrite an existing followUpTimeoutValue.
        """
        if value is not None:
            self.followUpTimeoutValue = value
        return self

    def getIcvVerification(self) -> Optional[GlobalTimeIcvVerificationEnum]:
        """
        Defines how an Integrity Check Value (ICV) shall be handled at the receiver. Tags: atp.Status=candidate
        """
        return self.icvVerification

    def setIcvVerification(self, value: Optional[GlobalTimeIcvVerificationEnum]) -> GlobalTimeSlave:
        """
        Defines how an Integrity Check Value (ICV) shall be handled at the receiver. Tags: atp.Status=candidate

        A None value is a no-op and does not overwrite an existing icvVerification.
        """
        if value is not None:
            self.icvVerification = value
        return self

    def getTimeLeapFutureThreshold(self) -> Optional[TimeValue]:
        """
        Defines the maximum allowed positive difference between the current Local Time Base value and a newly received Global Time Base value.
        """
        return self.timeLeapFutureThreshold

    def setTimeLeapFutureThreshold(self, value: Optional[TimeValue]) -> GlobalTimeSlave:
        """
        Defines the maximum allowed positive difference between the current Local Time Base value and a newly received Global Time Base value.

        A None value is a no-op and does not overwrite an existing timeLeapFutureThreshold.
        """
        if value is not None:
            self.timeLeapFutureThreshold = value
        return self

    def getTimeLeapHealingCounter(self) -> Optional[PositiveInteger]:
        """
        Defines the required number of updates to the Time Base where the time difference to the previous received value has to remain within the bounds of timeLeapFutureThreshold and timeLeapPastThreshold until that Time Base is considered healed.
        """
        return self.timeLeapHealingCounter

    def setTimeLeapHealingCounter(self, value: Optional[PositiveInteger]) -> GlobalTimeSlave:
        """
        Defines the required number of updates to the Time Base where the time difference to the previous received value has to remain within the bounds of timeLeapFutureThreshold and timeLeapPastThreshold until that Time Base is considered healed.

        A None value is a no-op and does not overwrite an existing timeLeapHealingCounter.
        """
        if value is not None:
            self.timeLeapHealingCounter = value
        return self

    def getTimeLeapPastThreshold(self) -> Optional[TimeValue]:
        """
        Defines the maximum allowed negative difference between the current Local Time Base value and a newly received Global Time Base value.
        """
        return self.timeLeapPastThreshold

    def setTimeLeapPastThreshold(self, value: Optional[TimeValue]) -> GlobalTimeSlave:
        """
        Defines the maximum allowed negative difference between the current Local Time Base value and a newly received Global Time Base value.

        A None value is a no-op and does not overwrite an existing timeLeapPastThreshold.
        """
        if value is not None:
            self.timeLeapPastThreshold = value
        return self


class GlobalTimeCanSlave(GlobalTimeSlave):
    """
    This represents the specialization of the GlobalTimeSlave for the CAN communication.
    """

    # GlobalTimeCanSlave method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.9, p.864
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCrcValidated               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCrcValidated               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSequenceCounterJumpWidth   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSequenceCounterJumpWidth   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # Re-parented from the Identifiable stub base to GlobalTimeSlave per the Table 9.9 Base row
    # (most-derived base GlobalTimeSlave); the class definition moved below GlobalTimeSlave so
    # the Python name resolves. The reader/writer call the Table 9.5 base helpers
    # (readGlobalTimeSlave / writeGlobalTimeSlave, which transitively own the Identifiable
    # level) exactly once; the XSD GLOBAL-TIME-CAN-SLAVE group (AUTOSAR_00052.xsd l.64256)
    # element order is CRC-VALIDATED then SEQUENCE-COUNTER-JUMP-WIDTH. Aggregator dispatch
    # (GlobalTimeDomain.slave) is pending — GlobalTimeDomain is a later-wave class.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Definition of whether or not validation of the CRC is supported.
        self.crcValidated: Optional[GlobalTimeCrcValidationEnum] = None

        # Specifies the maximum allowed gap of the sequence counter between two SYNC resp. two OFS messages.
        self.sequenceCounterJumpWidth: Optional[PositiveInteger] = None

    def getCrcValidated(self) -> Optional[GlobalTimeCrcValidationEnum]:
        """
        Definition of whether or not validation of the CRC is supported.
        """
        return self.crcValidated

    def setCrcValidated(self, value: Optional[GlobalTimeCrcValidationEnum]) -> GlobalTimeCanSlave:
        """
        Definition of whether or not validation of the CRC is supported.

        A None value is a no-op and does not overwrite an existing crcValidated.
        """
        if value is not None:
            self.crcValidated = value
        return self

    def getSequenceCounterJumpWidth(self) -> Optional[PositiveInteger]:
        """
        Specifies the maximum allowed gap of the sequence counter between two SYNC resp. two OFS messages.
        """
        return self.sequenceCounterJumpWidth

    def setSequenceCounterJumpWidth(self, value: Optional[PositiveInteger]) -> GlobalTimeCanSlave:
        """
        Specifies the maximum allowed gap of the sequence counter between two SYNC resp. two OFS messages.

        A None value is a no-op and does not overwrite an existing sequenceCounterJumpWidth.
        """
        if value is not None:
            self.sequenceCounterJumpWidth = value
        return self


class GlobalTimeEthSlave(GlobalTimeSlave):
    """
    This represents the specialization of the GlobalTimeSlave for Ethernet communication.
    """

    # GlobalTimeEthSlave method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.13, p.867
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCrcValidated   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCrcValidated   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # Re-parented from the Identifiable stub base to GlobalTimeSlave per the Table 9.13 Base row
    # (most-derived base GlobalTimeSlave); the class definition moved below GlobalTimeSlave so
    # the Python name resolves. The reader/writer call the Table 9.5 base helpers
    # (readGlobalTimeSlave / writeGlobalTimeSlave, which transitively own the Identifiable
    # level) exactly once; the XSD GLOBAL-TIME-ETH-SLAVE group (AUTOSAR_00052.xsd l.64735)
    # carries only the CRC-VALIDATED element. TIME-HARDWARE-CORRECTION-THRESHOLD is absent from
    # Table 9.13 and carries atp.Status="removed" in the XSD — deprecated, not implemented.
    # Aggregator dispatch (GlobalTimeDomain.slave) is pending — GlobalTimeDomain is a
    # later-wave class.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Definition of whether or not validation of the CRC is supported.
        self.crcValidated: Optional[GlobalTimeCrcValidationEnum] = None

    def getCrcValidated(self) -> Optional[GlobalTimeCrcValidationEnum]:
        """
        Definition of whether or not validation of the CRC is supported.
        """
        return self.crcValidated

    def setCrcValidated(self, value: Optional[GlobalTimeCrcValidationEnum]) -> GlobalTimeEthSlave:
        """
        Definition of whether or not validation of the CRC is supported.

        A None value is a no-op and does not overwrite an existing crcValidated.
        """
        if value is not None:
            self.crcValidated = value
        return self


class GlobalTimeFrSlave(GlobalTimeSlave):
    """
    This represents the specialization of the GlobalTimeSlave for Flexray communication.
    """

    # GlobalTimeFrSlave method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.21, p.878
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCrcValidated               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCrcValidated               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSequenceCounterJumpWidth   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSequenceCounterJumpWidth   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # Re-parented from the Identifiable stub base to GlobalTimeSlave per the Table 9.21 Base row
    # (most-derived base GlobalTimeSlave); the class definition moved below GlobalTimeSlave so
    # the Python name resolves. The reader/writer call the Table 9.5 base helpers
    # (readGlobalTimeSlave / writeGlobalTimeSlave, which transitively own the Identifiable
    # level) exactly once; the XSD GLOBAL-TIME-FR-SLAVE group (AUTOSAR_00052.xsd l.64809)
    # element order is CRC-VALIDATED then SEQUENCE-COUNTER-JUMP-WIDTH. Aggregator dispatch
    # (GlobalTimeDomain.slave) is pending — GlobalTimeDomain is a later-wave class.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Definition of whether or not validation of the CRC is supported.
        self.crcValidated: Optional[GlobalTimeCrcValidationEnum] = None

        # Specifies the maximum allowed gap of the sequence counter between two SYNC resp. two OFS messages.
        self.sequenceCounterJumpWidth: Optional[PositiveInteger] = None

    def getCrcValidated(self) -> Optional[GlobalTimeCrcValidationEnum]:
        """
        Definition of whether or not validation of the CRC is supported.
        """
        return self.crcValidated

    def setCrcValidated(self, value: Optional[GlobalTimeCrcValidationEnum]) -> GlobalTimeFrSlave:
        """
        Definition of whether or not validation of the CRC is supported.

        A None value is a no-op and does not overwrite an existing crcValidated.
        """
        if value is not None:
            self.crcValidated = value
        return self

    def getSequenceCounterJumpWidth(self) -> Optional[PositiveInteger]:
        """
        Specifies the maximum allowed gap of the sequence counter between two SYNC resp. two OFS messages.
        """
        return self.sequenceCounterJumpWidth

    def setSequenceCounterJumpWidth(self, value: Optional[PositiveInteger]) -> GlobalTimeFrSlave:
        """
        Specifies the maximum allowed gap of the sequence counter between two SYNC resp. two OFS messages.

        A None value is a no-op and does not overwrite an existing sequenceCounterJumpWidth.
        """
        if value is not None:
            self.sequenceCounterJumpWidth = value
        return self


class PortElementToCommunicationResourceMapping(Identifiable):
    """
    This meta class maps a communication resource to CP Software Clusters. In this case the kind of Port Prototype specified whether the Software Cluster has to provide or to require the resource.
    """

    # PortElementToCommunicationResourceMapping method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.15, p.905 (R23-11)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getClientServerOperationIRef        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setClientServerOperationIRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getCommunicationResourceRef         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCommunicationResourceRef         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getModeDeclarationGroupPrototypeIRef [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setModeDeclarationGroupPrototypeIRef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getParameterDataPrototypeIRef       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setParameterDataPrototypeIRef       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTriggerIRef                      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTriggerIRef                      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getVariableDataPrototypeIRef        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setVariableDataPrototypeIRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # The Table 11.15 iref-kind rows are modeled with the IRef suffix per the ref-kind
    # naming rule (sibling TriggerToSignalMapping.triggerIRef); member types
    # OperationInSystemInstanceRef / ModeDeclarationGroupPrototypeInSystemInstanceRef /
    # ParameterDataPrototypeInSystemInstanceRef / TriggerInSystemInstanceRef /
    # VariableDataPrototypeInSystemInstanceRef are the InstanceRef implementations named
    # by the spec rows. The XSD group (AUTOSAR_00052.xsd l.92033) additionally carries a
    # VARIATION-POINT element (l.92083) with no Table 11.15 attribute row — not modeled
    # (the PDF/markdown table wins, Rule 0015).

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # ClientServerOperation instance qualifying the communication resource InstanceRef implemented by: OperationInSystemInstanceRef
        self.clientServerOperationIRef: Optional[OperationInSystemInstanceRef] = None

        # Communication resource for which the mapping applies.
        self.communicationResourceRef: Optional[RefType] = None

        # ModeDeclarationGroupPrototype instance qualifying the communication resource InstanceRef implemented by: ModeDeclarationGroupPrototypeInSystemInstanceRef
        self.modeDeclarationGroupPrototypeIRef: Optional[ModeDeclarationGroupPrototypeInSystemInstanceRef] = None

        # ParameterDataPrototype instance qualifying the communication resource. InstanceRef implemented by: ParameterDataPrototypeInSystemInstanceRef
        self.parameterDataPrototypeIRef: Optional[ParameterDataPrototypeInSystemInstanceRef] = None

        # Trigger instance qualifying the communication resource. InstanceRef implemented by: TriggerInSystemInstanceRef
        self.triggerIRef: Optional[TriggerInSystemInstanceRef] = None

        # VariableDataPrototype instance qualifying the communication resource InstanceRef implemented by: VariableDataPrototypeInSystemInstanceRef
        self.variableDataPrototypeIRef: Optional[VariableDataPrototypeInSystemInstanceRef] = None

    def getClientServerOperationIRef(self) -> Optional[OperationInSystemInstanceRef]:
        """
        ClientServerOperation instance qualifying the communication resource InstanceRef implemented by: OperationInSystemInstanceRef
        """
        return self.clientServerOperationIRef

    def setClientServerOperationIRef(self, value: Optional[OperationInSystemInstanceRef]) -> PortElementToCommunicationResourceMapping:
        """
        ClientServerOperation instance qualifying the communication resource InstanceRef implemented by: OperationInSystemInstanceRef

        A None value is a no-op and does not overwrite an existing clientServerOperationIRef.
        """
        if value is not None:
            self.clientServerOperationIRef = value
        return self

    def getCommunicationResourceRef(self) -> Optional[RefType]:
        """
        Communication resource for which the mapping applies.
        """
        return self.communicationResourceRef

    def setCommunicationResourceRef(self, value: Optional[RefType]) -> PortElementToCommunicationResourceMapping:
        """
        Communication resource for which the mapping applies.

        A None value is a no-op and does not overwrite an existing communicationResourceRef.
        """
        if value is not None:
            self.communicationResourceRef = value
        return self

    def getModeDeclarationGroupPrototypeIRef(self) -> Optional[ModeDeclarationGroupPrototypeInSystemInstanceRef]:
        """
        ModeDeclarationGroupPrototype instance qualifying the communication resource InstanceRef implemented by: ModeDeclarationGroupPrototypeInSystemInstanceRef
        """
        return self.modeDeclarationGroupPrototypeIRef

    def setModeDeclarationGroupPrototypeIRef(self, value: Optional[ModeDeclarationGroupPrototypeInSystemInstanceRef]) -> PortElementToCommunicationResourceMapping:
        """
        ModeDeclarationGroupPrototype instance qualifying the communication resource InstanceRef implemented by: ModeDeclarationGroupPrototypeInSystemInstanceRef

        A None value is a no-op and does not overwrite an existing modeDeclarationGroupPrototypeIRef.
        """
        if value is not None:
            self.modeDeclarationGroupPrototypeIRef = value
        return self

    def getParameterDataPrototypeIRef(self) -> Optional[ParameterDataPrototypeInSystemInstanceRef]:
        """
        ParameterDataPrototype instance qualifying the communication resource. InstanceRef implemented by: ParameterDataPrototypeInSystemInstanceRef
        """
        return self.parameterDataPrototypeIRef

    def setParameterDataPrototypeIRef(self, value: Optional[ParameterDataPrototypeInSystemInstanceRef]) -> PortElementToCommunicationResourceMapping:
        """
        ParameterDataPrototype instance qualifying the communication resource. InstanceRef implemented by: ParameterDataPrototypeInSystemInstanceRef

        A None value is a no-op and does not overwrite an existing parameterDataPrototypeIRef.
        """
        if value is not None:
            self.parameterDataPrototypeIRef = value
        return self

    def getTriggerIRef(self) -> Optional[TriggerInSystemInstanceRef]:
        """
        Trigger instance qualifying the communication resource. InstanceRef implemented by: TriggerInSystemInstanceRef
        """
        return self.triggerIRef

    def setTriggerIRef(self, value: Optional[TriggerInSystemInstanceRef]) -> PortElementToCommunicationResourceMapping:
        """
        Trigger instance qualifying the communication resource. InstanceRef implemented by: TriggerInSystemInstanceRef

        A None value is a no-op and does not overwrite an existing triggerIRef.
        """
        if value is not None:
            self.triggerIRef = value
        return self

    def getVariableDataPrototypeIRef(self) -> Optional[VariableDataPrototypeInSystemInstanceRef]:
        """
        VariableDataPrototype instance qualifying the communication resource InstanceRef implemented by: VariableDataPrototypeInSystemInstanceRef
        """
        return self.variableDataPrototypeIRef

    def setVariableDataPrototypeIRef(self, value: Optional[VariableDataPrototypeInSystemInstanceRef]) -> PortElementToCommunicationResourceMapping:
        """
        VariableDataPrototype instance qualifying the communication resource InstanceRef implemented by: VariableDataPrototypeInSystemInstanceRef

        A None value is a no-op and does not overwrite an existing variableDataPrototypeIRef.
        """
        if value is not None:
            self.variableDataPrototypeIRef = value
        return self


class UserDefinedGlobalTimeSlave(GlobalTimeSlave):
    """
    This represents the specialization of the GlobalTimeSlave for user defined communication.
    """

    # UserDefinedGlobalTimeSlave method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.24, p.879
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    #
    # Re-parented from the Identifiable stub base to GlobalTimeSlave per the Table 9.24 Base
    # row (most-derived base GlobalTimeSlave); the stub already sat below the base's
    # definition, so the class definition stays in place. Table 9.24 has no own Attribute rows
    # and the XSD USER-DEFINED-GLOBAL-TIME-SLAVE group (AUTOSAR_00052.xsd l.128845) has an
    # empty sequence: the reader/writer call the Table 9.5 base helpers (readGlobalTimeSlave /
    # writeGlobalTimeSlave, which transitively own the Identifiable level) exactly once.
    # Aggregator dispatch (GlobalTimeDomain.slave) is pending — GlobalTimeDomain is a
    # later-wave class.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class DdsCpConsumedServiceInstance(DdsCpServiceInstance):
    """
    This meta-class represents the ability to describe the existence and configuration of a consumed (required) service instance in a concrete implementation on top of DDS. Tags: atp.Status=candidate
    """

    # DdsCpConsumedServiceInstance method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.154, p.475
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addConsumedDdsOperation             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getConsumedDdsOperations            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addConsumedDdsServiceEvent          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getConsumedDdsServiceEvents         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getLocalUnicastAddressRef           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setLocalUnicastAddressRef           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMinorVersion                     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMinorVersion                     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getStaticRemoteMulticastAddressRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setStaticRemoteMulticastAddressRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getStaticRemoteUnicastAddressRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setStaticRemoteUnicastAddressRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Collection of consumed operations. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=consumedDdsOperation, consumedDds Operation.variationPoint.shortLabel atp.Status=candidate
        self.consumedDdsOperations: List[DdsCpServiceInstanceOperation] = []

        # Collection of consumed events. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=consumedDdsServiceEvent, consumedDds ServiceEvent.variationPoint.shortLabel atp.Status=candidate vh.latestBindingTime=systemDesignTime
        self.consumedDdsServiceEvents: List[DdsCpServiceInstanceEvent] = []

        # The local address over which the Service is consumed. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=localUnicastAddress.applicationEndpoint, localUnicastAddress.variationPoint.shortLabel atp.Status=candidate vh.latestBindingTime=systemDesignTime xml.namePlural=LOCAL-UNICAST-ADDRESSES
        self.localUnicastAddressRef: Optional[RefType] = None

        # Minor Version of the ServiceInterface. Value can be set to a number that represents the Minor Version of the searched service or to ANY.
        self.minorVersion: Optional[AnyVersionString] = None

        # This reference defines the remote multicast address of the Service provider. This reference shall ONLY be used if the remote multicast address of the server is determined from the configuration and not at runtime. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=staticRemoteMulticastAddress.application Endpoint, staticRemoteMulticastAddress.variation Point.shortLabel atp.Status=candidate vh.latestBindingTime=systemDesignTime xml.namePlural=STATIC-REMOTE-MULTICAST-ADDRESSES
        self.staticRemoteMulticastAddressRef: Optional[RefType] = None

        # This reference defines the remote unicast address of the Service provider. This reference shall ONLY be used if the remote unicast address of the server is determined from the configuration and not at runtime. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=staticRemoteUnicastAddress.application Endpoint, staticRemoteUnicastAddress.variation Point.shortLabel atp.Status=candidate vh.latestBindingTime=systemDesignTime xml.namePlural=STATIC-REMOTE-UNICAST-ADDRESSES
        self.staticRemoteUnicastAddressRef: Optional[RefType] = None

    def addConsumedDdsOperation(self, value: Optional[DdsCpServiceInstanceOperation]) -> DdsCpConsumedServiceInstance:
        """
        Collection of consumed operations. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=consumedDdsOperation, consumedDds Operation.variationPoint.shortLabel atp.Status=candidate

        A None value is a no-op and does not extend the consumedDdsOperations list.
        """
        if value is not None:
            self.consumedDdsOperations.append(value)
        return self

    def getConsumedDdsOperations(self) -> List[DdsCpServiceInstanceOperation]:
        """
        Collection of consumed operations. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=consumedDdsOperation, consumedDds Operation.variationPoint.shortLabel atp.Status=candidate
        """
        return self.consumedDdsOperations

    def addConsumedDdsServiceEvent(self, value: Optional[DdsCpServiceInstanceEvent]) -> DdsCpConsumedServiceInstance:
        """
        Collection of consumed events. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=consumedDdsServiceEvent, consumedDds ServiceEvent.variationPoint.shortLabel atp.Status=candidate vh.latestBindingTime=systemDesignTime

        A None value is a no-op and does not extend the consumedDdsServiceEvents list.
        """
        if value is not None:
            self.consumedDdsServiceEvents.append(value)
        return self

    def getConsumedDdsServiceEvents(self) -> List[DdsCpServiceInstanceEvent]:
        """
        Collection of consumed events. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=consumedDdsServiceEvent, consumedDds ServiceEvent.variationPoint.shortLabel atp.Status=candidate vh.latestBindingTime=systemDesignTime
        """
        return self.consumedDdsServiceEvents

    def getLocalUnicastAddressRef(self) -> Optional[RefType]:
        """
        The local address over which the Service is consumed. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=localUnicastAddress.applicationEndpoint, localUnicastAddress.variationPoint.shortLabel atp.Status=candidate vh.latestBindingTime=systemDesignTime xml.namePlural=LOCAL-UNICAST-ADDRESSES
        """
        return self.localUnicastAddressRef

    def setLocalUnicastAddressRef(self, value: Optional[RefType]) -> DdsCpConsumedServiceInstance:
        """
        The local address over which the Service is consumed. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=localUnicastAddress.applicationEndpoint, localUnicastAddress.variationPoint.shortLabel atp.Status=candidate vh.latestBindingTime=systemDesignTime xml.namePlural=LOCAL-UNICAST-ADDRESSES

        A None value is a no-op and does not overwrite an existing localUnicastAddressRef.
        """
        if value is not None:
            self.localUnicastAddressRef = value
        return self

    def getMinorVersion(self) -> Optional[AnyVersionString]:
        """
        Minor Version of the ServiceInterface. Value can be set to a number that represents the Minor Version of the searched service or to ANY.
        """
        return self.minorVersion

    def setMinorVersion(self, value: Optional[AnyVersionString]) -> DdsCpConsumedServiceInstance:
        """
        Minor Version of the ServiceInterface. Value can be set to a number that represents the Minor Version of the searched service or to ANY.

        A None value is a no-op and does not overwrite an existing minorVersion.
        """
        if value is not None:
            self.minorVersion = value
        return self

    def getStaticRemoteMulticastAddressRef(self) -> Optional[RefType]:
        """
        This reference defines the remote multicast address of the Service provider. This reference shall ONLY be used if the remote multicast address of the server is determined from the configuration and not at runtime. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=staticRemoteMulticastAddress.application Endpoint, staticRemoteMulticastAddress.variation Point.shortLabel atp.Status=candidate vh.latestBindingTime=systemDesignTime xml.namePlural=STATIC-REMOTE-MULTICAST-ADDRESSES
        """
        return self.staticRemoteMulticastAddressRef

    def setStaticRemoteMulticastAddressRef(self, value: Optional[RefType]) -> DdsCpConsumedServiceInstance:
        """
        This reference defines the remote multicast address of the Service provider. This reference shall ONLY be used if the remote multicast address of the server is determined from the configuration and not at runtime. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=staticRemoteMulticastAddress.application Endpoint, staticRemoteMulticastAddress.variation Point.shortLabel atp.Status=candidate vh.latestBindingTime=systemDesignTime xml.namePlural=STATIC-REMOTE-MULTICAST-ADDRESSES

        A None value is a no-op and does not overwrite an existing staticRemoteMulticastAddressRef.
        """
        if value is not None:
            self.staticRemoteMulticastAddressRef = value
        return self

    def getStaticRemoteUnicastAddressRef(self) -> Optional[RefType]:
        """
        This reference defines the remote unicast address of the Service provider. This reference shall ONLY be used if the remote unicast address of the server is determined from the configuration and not at runtime. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=staticRemoteUnicastAddress.application Endpoint, staticRemoteUnicastAddress.variation Point.shortLabel atp.Status=candidate vh.latestBindingTime=systemDesignTime xml.namePlural=STATIC-REMOTE-UNICAST-ADDRESSES
        """
        return self.staticRemoteUnicastAddressRef

    def setStaticRemoteUnicastAddressRef(self, value: Optional[RefType]) -> DdsCpConsumedServiceInstance:
        """
        This reference defines the remote unicast address of the Service provider. This reference shall ONLY be used if the remote unicast address of the server is determined from the configuration and not at runtime. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=staticRemoteUnicastAddress.application Endpoint, staticRemoteUnicastAddress.variation Point.shortLabel atp.Status=candidate vh.latestBindingTime=systemDesignTime xml.namePlural=STATIC-REMOTE-UNICAST-ADDRESSES

        A None value is a no-op and does not overwrite an existing staticRemoteUnicastAddressRef.
        """
        if value is not None:
            self.staticRemoteUnicastAddressRef = value
        return self


class GlobalTimeCanMaster(GlobalTimeMaster):
    """
    This represents the specialization of the GlobalTimeMaster for the CAN communication.
    """

    # GlobalTimeCanMaster method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.8, p.864
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCrcSecured               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCrcSecured               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSyncConfirmationTimeout  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSyncConfirmationTimeout  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # The reader/writer call the Table 9.4 base helpers (readGlobalTimeMaster /
    # writeGlobalTimeMaster) exactly once; the XSD GLOBAL-TIME-CAN-MASTER group
    # (AUTOSAR_00052.xsd l.64210) element order is CRC-SECURED then SYNC-CONFIRMATION-TIMEOUT.
    # FOLLOW-UP-OFFSET is absent from Table 9.8 and carries atp.Status="removed" in the XSD —
    # deprecated, not implemented. Aggregator dispatch (GlobalTimeDomain.globalTimeMaster) is
    # pending — GlobalTimeDomain is a later-wave class.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Definition of whether or not CRC is supported. This is only relevant for selected bus systems.
        self.crcSecured: Optional[GlobalTimeCrcSupportEnum] = None

        # This represents the value for the confirmation timeout. Unit: seconds.
        self.syncConfirmationTimeout: Optional[TimeValue] = None

    def getCrcSecured(self) -> Optional[GlobalTimeCrcSupportEnum]:
        """
        Definition of whether or not CRC is supported. This is only relevant for selected bus systems.
        """
        return self.crcSecured

    def setCrcSecured(self, value: Optional[GlobalTimeCrcSupportEnum]) -> GlobalTimeCanMaster:
        """
        Definition of whether or not CRC is supported. This is only relevant for selected bus systems.

        A None value is a no-op and does not overwrite an existing crcSecured.
        """
        if value is not None:
            self.crcSecured = value
        return self

    def getSyncConfirmationTimeout(self) -> Optional[TimeValue]:
        """
        This represents the value for the confirmation timeout. Unit: seconds.
        """
        return self.syncConfirmationTimeout

    def setSyncConfirmationTimeout(self, value: Optional[TimeValue]) -> GlobalTimeCanMaster:
        """
        This represents the value for the confirmation timeout. Unit: seconds.

        A None value is a no-op and does not overwrite an existing syncConfirmationTimeout.
        """
        if value is not None:
            self.syncConfirmationTimeout = value
        return self


class GlobalTimeEthMaster(GlobalTimeMaster):
    """
    This represents the specialization of the GlobalTimeMaster for Ethernet communication.
    """

    # GlobalTimeEthMaster method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.11, p.866
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCrcSecured         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCrcSecured         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getHoldOverTime       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setHoldOverTime       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSubTlvConfig       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSubTlvConfig       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # The reader/writer call the Table 9.4 base helpers (readGlobalTimeMaster /
    # writeGlobalTimeMaster) exactly once; the XSD GLOBAL-TIME-ETH-MASTER group
    # (AUTOSAR_00052.xsd l.64689) element order is CRC-SECURED, HOLD-OVER-TIME then
    # SUB-TLV-CONFIG. The aggregated EthTSynSubTlvConfig (Table 9.12, synced) rides in the
    # <SUB-TLV-CONFIG> element named by the group and dispatches to the reusable
    # readEthTSynSubTlvConfig / writeEthTSynSubTlvConfig helpers (emitted field by field under
    # the group-named element, not the type's own tag) — the aggregator dispatch this class
    # carried as pending is now wired. Aggregator dispatch (GlobalTimeDomain.globalTimeMaster)
    # is still pending — GlobalTimeDomain is a later-wave class.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Definition of whether or not CRC is supported. This is only relevant for selected bus systems.
        self.crcSecured: Optional[GlobalTimeCrcSupportEnum] = None

        # This attribute defines the timeout for transmission of Sync and Follow_Up messages on Master ports in absence of reception of Sync and Follow_Up messages on Slave port.
        self.holdOverTime: Optional[TimeValue] = None

        # Defines the subTLV fields which shall be included in the time sync message.
        self.subTlvConfig: Optional[EthTSynSubTlvConfig] = None

    def getCrcSecured(self) -> Optional[GlobalTimeCrcSupportEnum]:
        """
        Definition of whether or not CRC is supported. This is only relevant for selected bus systems.
        """
        return self.crcSecured

    def setCrcSecured(self, value: Optional[GlobalTimeCrcSupportEnum]) -> GlobalTimeEthMaster:
        """
        Definition of whether or not CRC is supported. This is only relevant for selected bus systems.

        A None value is a no-op and does not overwrite an existing crcSecured.
        """
        if value is not None:
            self.crcSecured = value
        return self

    def getHoldOverTime(self) -> Optional[TimeValue]:
        """
        This attribute defines the timeout for transmission of Sync and Follow_Up messages on Master ports in absence of reception of Sync and Follow_Up messages on Slave port.
        """
        return self.holdOverTime

    def setHoldOverTime(self, value: Optional[TimeValue]) -> GlobalTimeEthMaster:
        """
        This attribute defines the timeout for transmission of Sync and Follow_Up messages on Master ports in absence of reception of Sync and Follow_Up messages on Slave port.

        A None value is a no-op and does not overwrite an existing holdOverTime.
        """
        if value is not None:
            self.holdOverTime = value
        return self

    def getSubTlvConfig(self) -> Optional[EthTSynSubTlvConfig]:
        """
        Defines the subTLV fields which shall be included in the time sync message.
        """
        return self.subTlvConfig

    def setSubTlvConfig(self, value: Optional[EthTSynSubTlvConfig]) -> GlobalTimeEthMaster:
        """
        Defines the subTLV fields which shall be included in the time sync message.

        A None value is a no-op and does not overwrite an existing subTlvConfig.
        """
        if value is not None:
            self.subTlvConfig = value
        return self


class GlobalTimeFrMaster(GlobalTimeMaster):
    """
    This represents the specialization of the GlobalTimeMaster for Flexray communication.
    """

    # GlobalTimeFrMaster method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.20, p.877
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCrcSecured   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCrcSecured   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # The reader/writer call the Table 9.4 base helpers (readGlobalTimeMaster /
    # writeGlobalTimeMaster) exactly once; the XSD GLOBAL-TIME-FR-MASTER group
    # (AUTOSAR_00052.xsd l.64775) carries only the CRC-SECURED element. Aggregator dispatch
    # (GlobalTimeDomain.globalTimeMaster) is pending — GlobalTimeDomain is a later-wave class.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Definition of whether or not CRC is supported. This is only relevant for selected bus systems.
        self.crcSecured: Optional[GlobalTimeCrcSupportEnum] = None

    def getCrcSecured(self) -> Optional[GlobalTimeCrcSupportEnum]:
        """
        Definition of whether or not CRC is supported. This is only relevant for selected bus systems.
        """
        return self.crcSecured

    def setCrcSecured(self, value: Optional[GlobalTimeCrcSupportEnum]) -> GlobalTimeFrMaster:
        """
        Definition of whether or not CRC is supported. This is only relevant for selected bus systems.

        A None value is a no-op and does not overwrite an existing crcSecured.
        """
        if value is not None:
            self.crcSecured = value
        return self


class UserDefinedGlobalTimeMaster(GlobalTimeMaster):
    """
    This represents the specialization of the GlobalTimeMaster for user defined communication.
    """

    # UserDefinedGlobalTimeMaster method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.23, p.879
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    #
    # Table 9.23 has no own Attribute rows and the XSD USER-DEFINED-GLOBAL-TIME-MASTER group
    # (AUTOSAR_00052.xsd l.128818) has an empty sequence: the reader/writer call the Table 9.4
    # base helpers (readGlobalTimeMaster / writeGlobalTimeMaster) exactly once and own only the
    # base level. Aggregator dispatch (GlobalTimeDomain.globalTimeMaster) is pending —
    # GlobalTimeDomain is a later-wave class.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)
