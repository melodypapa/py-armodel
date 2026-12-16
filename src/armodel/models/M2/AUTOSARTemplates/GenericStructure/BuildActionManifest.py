from abc import ABC
from typing import List, Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.EngineeringObject import AutosarEngineeringObject, EngineeringObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Identifier, NameToken, Ref, RefType, RegularExpression, UriString, VerbatimString
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
from armodel.models.M2.MSR.AsamHdo.SpecialData import Sdg


class BuildActionInvocator(ARObject):
    """
    This meta-class represents the ability to specify the invocation of a task in a build action.
    """

    # BuildActionInvocator method parity checklist:
    # Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 10.6, p.372 (R23-11)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCommand   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCommand   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSdgs      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addSdg       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This represents the command to invocate the processor. Note that this is a generic string which can be interpreted properly in the processor environment. Note that it is optional due to the fact that some actions are hardwired in the environment and do not need an explicit command. On the other hand the properties of an invocator can be complex and not standardized.
        self.command: Optional[VerbatimString] = None

        # This represents a general data structure intended to denote parameters for the BuildAction.
        self.sdgs: List[Sdg] = []

    def getCommand(self) -> Optional[VerbatimString]:
        """This represents the command to invocate the processor. Note that this is a generic string which can be interpreted properly in the processor environment. Note that it is optional due to the fact that some actions are hardwired in the environment and do not need an explicit command. On the other hand the properties of an invocator can be complex and not standardized."""
        return self.command

    def setCommand(self, value: Optional[VerbatimString]) -> "BuildActionInvocator":
        """This represents the command to invocate the processor. Note that this is a generic string which can be interpreted properly in the processor environment. Note that it is optional due to the fact that some actions are hardwired in the environment and do not need an explicit command. On the other hand the properties of an invocator can be complex and not standardized. A None value is a no-op and does not overwrite an existing command."""
        if value is not None:
            self.command = value
        return self

    def getSdgs(self) -> List[Sdg]:
        """This represents a general data structure intended to denote parameters for the BuildAction."""
        return self.sdgs

    def addSdg(self, value: Optional[Sdg]) -> "BuildActionInvocator":
        """This represents a general data structure intended to denote parameters for the BuildAction. A None value is a no-op and does not append anything."""
        if value is not None:
            self.sdgs.append(value)
        return self


class BuildActionEntity(Identifiable, ABC):
    """
    This meta-class represents the ability to describe a build action entity which might be specialized to environments as well as to individual build actions.
    """

    # BuildActionEntity method parity checklist:
    # Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 10.5, p.371 (R23-11)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addDeliveryArtifact [x] impl  [x] docstring  [x] test  [x] reader  [ ] writer  R23-11
    # [x] getDeliveryArtifacts [x] impl  [x] docstring  [x] test  [ ] reader  [x] writer  R23-11
    # [x] getInvocation     [x] impl  [x] docstring  [x] test  [ ] reader  [x] writer  R23-11
    # [x] setInvocation     [x] impl  [x] docstring  [x] test  [x] reader  [ ] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is BuildActionEntity:
            raise TypeError("BuildActionEntity is an abstract class.")

        super().__init__(parent, short_name)

        # This denotes the delivery artifacts for the entity for reference purposes.
        self.deliveryArtifacts: List[AutosarEngineeringObject] = []

        # This specifies how to invoke a build action in the given environment.
        self.invocation: Optional[BuildActionInvocator] = None

    def addDeliveryArtifact(self, value: Optional[AutosarEngineeringObject]) -> "BuildActionEntity":
        """This denotes the delivery artifacts for the entity for reference purposes. A None value is a no-op and does not append anything."""
        if value is not None:
            self.deliveryArtifacts.append(value)
        return self

    def getDeliveryArtifacts(self) -> List[AutosarEngineeringObject]:
        """This denotes the delivery artifacts for the entity for reference purposes."""
        return self.deliveryArtifacts

    def getInvocation(self) -> Optional[BuildActionInvocator]:
        """This specifies how to invoke a build action in the given environment."""
        return self.invocation

    def setInvocation(self, value: Optional[BuildActionInvocator]) -> "BuildActionEntity":
        """This specifies how to invoke a build action in the given environment. A None value is a no-op and does not overwrite an existing invocation."""
        if value is not None:
            self.invocation = value
        return self


class BuildEngineeringObject(EngineeringObject):
    """
    This meta-class represents the ability to denote an artifact which is processed within a particular build action.
    """

    # BuildEngineeringObject method parity checklist:
    # Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 10.7, p.373 (R23-11)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getFileType           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setFileType           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getFileTypePattern    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setFileTypePattern    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIntendedFilename   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIntendedFilename   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getParentCategory     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setParentCategory     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getParentShortLabel   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setParentShortLabel   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getShortLabelPattern  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setShortLabelPattern  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This attribute indicates the file type which shall used for the engineering object. Note that an engineering object may deliver multiple representations of the same artifact. This attribute can select one of the provided representations.
        self.fileType: Optional[NameToken] = None

        # This attribute allows to define a set of engineering objects as pattern based search applied to the filetype of the individual Engineering objects.
        self.fileTypePattern: Optional[RegularExpression] = None

        # This attribute represents the name of the file if it is created newly. Note that engineering object resolves category + ShortLabel indicate mainly to refer to an existing file. If the file is created newly, the filename can either be determined by built in policy or predefined here. Note that extensions shall part of file name even if it could be derived from fileType.
        self.intendedFilename: Optional[UriString] = None

        # This represents the category of the parent object.
        self.parentCategory: Optional[NameToken] = None

        # This represents the shortLabel of the parent object. This allows to specify the output position in a hierarchically organized system.
        self.parentShortLabel: Optional[NameToken] = None

        # This attribute allows to define a set of engineering objects as pattern based search applied to the shortLabel of the individual Engineering objects.
        self.shortLabelPattern: Optional[RegularExpression] = None

    def getFileType(self) -> Optional[NameToken]:
        """This attribute indicates the file type which shall used for the engineering object. Note that an engineering object may deliver multiple representations of the same artifact. This attribute can select one of the provided representations."""
        return self.fileType

    def setFileType(self, value: Optional[NameToken]) -> "BuildEngineeringObject":
        """This attribute indicates the file type which shall used for the engineering object. Note that an engineering object may deliver multiple representations of the same artifact. This attribute can select one of the provided representations. A None value is a no-op and does not overwrite an existing fileType."""
        if value is not None:
            self.fileType = value
        return self

    def getFileTypePattern(self) -> Optional[RegularExpression]:
        """This attribute allows to define a set of engineering objects as pattern based search applied to the filetype of the individual Engineering objects."""
        return self.fileTypePattern

    def setFileTypePattern(self, value: Optional[RegularExpression]) -> "BuildEngineeringObject":
        """This attribute allows to define a set of engineering objects as pattern based search applied to the filetype of the individual Engineering objects. A None value is a no-op and does not overwrite an existing fileTypePattern."""
        if value is not None:
            self.fileTypePattern = value
        return self

    def getIntendedFilename(self) -> Optional[UriString]:
        """This attribute represents the name of the file if it is created newly. Note that engineering object resolves category + ShortLabel indicate mainly to refer to an existing file. If the file is created newly, the filename can either be determined by built in policy or predefined here. Note that extensions shall part of file name even if it could be derived from fileType."""
        return self.intendedFilename

    def setIntendedFilename(self, value: Optional[UriString]) -> "BuildEngineeringObject":
        """This attribute represents the name of the file if it is created newly. Note that engineering object resolves category + ShortLabel indicate mainly to refer to an existing file. If the file is created newly, the filename can either be determined by built in policy or predefined here. Note that extensions shall part of file name even if it could be derived from fileType. A None value is a no-op and does not overwrite an existing intendedFilename."""
        if value is not None:
            self.intendedFilename = value
        return self

    def getParentCategory(self) -> Optional[NameToken]:
        """This represents the category of the parent object."""
        return self.parentCategory

    def setParentCategory(self, value: Optional[NameToken]) -> "BuildEngineeringObject":
        """This represents the category of the parent object. A None value is a no-op and does not overwrite an existing parentCategory."""
        if value is not None:
            self.parentCategory = value
        return self

    def getParentShortLabel(self) -> Optional[NameToken]:
        """This represents the shortLabel of the parent object. This allows to specify the output position in a hierarchically organized system."""
        return self.parentShortLabel

    def setParentShortLabel(self, value: Optional[NameToken]) -> "BuildEngineeringObject":
        """This represents the shortLabel of the parent object. This allows to specify the output position in a hierarchically organized system. A None value is a no-op and does not overwrite an existing parentShortLabel."""
        if value is not None:
            self.parentShortLabel = value
        return self

    def getShortLabelPattern(self) -> Optional[RegularExpression]:
        """This attribute allows to define a set of engineering objects as pattern based search applied to the shortLabel of the individual Engineering objects."""
        return self.shortLabelPattern

    def setShortLabelPattern(self, value: Optional[RegularExpression]) -> "BuildEngineeringObject":
        """This attribute allows to define a set of engineering objects as pattern based search applied to the shortLabel of the individual Engineering objects. A None value is a no-op and does not overwrite an existing shortLabelPattern."""
        if value is not None:
            self.shortLabelPattern = value
        return self


class GenericModelReference(ARObject):
    """
    This meta-class represents the ability to express a late binding reference to a model element. The model element can be from every model. Even if it is modeled according to the association representation, it is not limited to refer to AUTOSAR model elements.
    """

    # GenericModelReference method parity checklist:
    # Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.46, p.449
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBase     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBase     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDest     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDest     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRef      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRef      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This establishes the reference base. Tags: xml.attribute=true
        self.base: Optional[NameToken] = None

        # This attribute represents the class of the referenced model element. It is a String, since the model element can be in any model. Therefore we cannot have any assumption here. Tags: xml.attribute=true
        self.dest: Optional[NameToken] = None

        # This is the full qualified name of the model element Tags: xml.roleElement=true xml.roleWrapperElement=false xml.typeElement=false xml.typeWrapperElement=false
        self.ref: Optional[Ref] = None

    def getBase(self) -> Optional[NameToken]:
        """This establishes the reference base. Tags: xml.attribute=true"""
        return self.base

    def setBase(self, value: Optional[NameToken]) -> "GenericModelReference":
        """This establishes the reference base. Tags: xml.attribute=true A None value is a no-op and does not overwrite an existing base."""
        if value is not None:
            self.base = value
        return self

    def getDest(self) -> Optional[NameToken]:
        """This attribute represents the class of the referenced model element. It is a String, since the model element can be in any model. Therefore we cannot have any assumption here. Tags: xml.attribute=true"""
        return self.dest

    def setDest(self, value: Optional[NameToken]) -> "GenericModelReference":
        """This attribute represents the class of the referenced model element. It is a String, since the model element can be in any model. Therefore we cannot have any assumption here. Tags: xml.attribute=true A None value is a no-op and does not overwrite an existing dest."""
        if value is not None:
            self.dest = value
        return self

    def getRef(self) -> Optional[Ref]:
        """This is the full qualified name of the model element Tags: xml.roleElement=true xml.roleWrapperElement=false xml.typeElement=false xml.typeWrapperElement=false"""
        return self.ref

    def setRef(self, value: Optional[Ref]) -> "GenericModelReference":
        """This is the full qualified name of the model element Tags: xml.roleElement=true xml.roleWrapperElement=false xml.typeElement=false xml.typeWrapperElement=false A None value is a no-op and does not overwrite an existing ref."""
        if value is not None:
            self.ref = value
        return self


class BuildActionIoElement(ARObject):
    """
    This meta-class represents the ability to specify the input/output entities of a BuildAction.
    """

    # BuildActionIoElement method parity checklist:
    # Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 10.3, p.369 (R23-11)
    # Spec: R4.1.3/AUTOSAR_TPS_GenericStructureTemplate.pdf, Table 9.3, p.295 (R4.1.3)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCategory         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCategory         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getEcucDefinitionRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEcucDefinitionRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getEngineeringObject [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEngineeringObject [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getModelObjectReference  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setModelObjectReference  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getRole             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRole             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSdgs             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addSdg              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This element assigns a category to the parent element. It is intended to specialize the usage and/or the content of the object. Such a specialization may also impose particular semantic constraints on the entire substructure. See also Identifiable.
        self.category: Optional[NameToken] = None

        # This association denotes an ECUC parameter definition. The such referenced parameters are subject of the build action input/output. Note that the reference to the definition denotes the right for a build action to read and/or write values for the given definition and all contained definitions.
        self.ecucDefinitionRef: Optional[RefType] = None

        # This represents an artifact applicable to the build action.
        self.engineeringObject: Optional[BuildEngineeringObject] = None

        # foreignModelReference (ForeignModelReference, 0..1, aggr) is intentionally unmodeled: the member class has no Class table in the R23-11 or R4.3.1 corpus (XSD-only, AUTOSAR_00052.xsd) and is not in the confirmed sync closure — tracked as a deviation in method_deviation_by_class.md.

        # This is a reference to a generic model element. Note that it is not modeled as an association because it should also be able to refer also to non AUTOSAR models. Tags: atp.Status=obsolete xml.sequenceOffset=20
        self.modelObjectReference: Optional[GenericModelReference] = None

        # This allows to denote a particular role of the collection. Note that the applicable semantics shall be mutually agreed between the two parties.
        self.role: Optional[Identifier] = None

        # This special data group allows to denote specific data. The structure is subject of mutual agreement.
        self.sdgs: List[Sdg] = []

    def getCategory(self) -> Optional[NameToken]:
        """This element assigns a category to the parent element. It is intended to specialize the usage and/or the content of the object. Such a specialization may also impose particular semantic constraints on the entire substructure. See also Identifiable."""
        return self.category

    def setCategory(self, value: Optional[NameToken]) -> "BuildActionIoElement":
        """This element assigns a category to the parent element. It is intended to specialize the usage and/or the content of the object. Such a specialization may also impose particular semantic constraints on the entire substructure. See also Identifiable. A None value is a no-op and does not overwrite an existing category."""
        if value is not None:
            self.category = value
        return self

    def getEcucDefinitionRef(self) -> Optional[RefType]:
        """This association denotes an ECUC parameter definition. The such referenced parameters are subject of the build action input/output. Note that the reference to the definition denotes the right for a build action to read and/or write values for the given definition and all contained definitions."""
        return self.ecucDefinitionRef

    def setEcucDefinitionRef(self, value: Optional[RefType]) -> "BuildActionIoElement":
        """This association denotes an ECUC parameter definition. The such referenced parameters are subject of the build action input/output. Note that the reference to the definition denotes the right for a build action to read and/or write values for the given definition and all contained definitions. A None value is a no-op and does not overwrite an existing ecucDefinitionRef."""
        if value is not None:
            self.ecucDefinitionRef = value
        return self

    def getEngineeringObject(self) -> Optional[BuildEngineeringObject]:
        """This represents an artifact applicable to the build action."""
        return self.engineeringObject

    def setEngineeringObject(self, value: Optional[BuildEngineeringObject]) -> "BuildActionIoElement":
        """This represents an artifact applicable to the build action. A None value is a no-op and does not overwrite an existing engineeringObject."""
        if value is not None:
            self.engineeringObject = value
        return self

    def getModelObjectReference(self) -> Optional[GenericModelReference]:
        """This is a reference to a generic model element. Note that it is not modeled as an association because it should also be able to refer also to non AUTOSAR models. Tags: atp.Status=obsolete xml.sequenceOffset=20"""
        return self.modelObjectReference

    def setModelObjectReference(self, value: Optional[GenericModelReference]) -> "BuildActionIoElement":
        """This is a reference to a generic model element. Note that it is not modeled as an association because it should also be able to refer also to non AUTOSAR models. Tags: atp.Status=obsolete xml.sequenceOffset=20 A None value is a no-op and does not overwrite an existing modelObjectReference."""
        if value is not None:
            self.modelObjectReference = value
        return self

    def getRole(self) -> Optional[Identifier]:
        """This allows to denote a particular role of the collection. Note that the applicable semantics shall be mutually agreed between the two parties."""
        return self.role

    def setRole(self, value: Optional[Identifier]) -> "BuildActionIoElement":
        """This allows to denote a particular role of the collection. Note that the applicable semantics shall be mutually agreed between the two parties. A None value is a no-op and does not overwrite an existing role."""
        if value is not None:
            self.role = value
        return self

    def getSdgs(self) -> List[Sdg]:
        """This special data group allows to denote specific data. The structure is subject of mutual agreement."""
        return self.sdgs

    def addSdg(self, value: Optional[Sdg]) -> "BuildActionIoElement":
        """This special data group allows to denote specific data. The structure is subject of mutual agreement. A None value is a no-op and does not append anything."""
        if value is not None:
            self.sdgs.append(value)
        return self


class BuildActionEnvironment(Identifiable, VariationPointCapable):
    """
    This meta-class represents the ability to specify a build action environment.
    """

    # BuildActionEnvironment method parity checklist:
    # Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 10.4, p.370
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getSdgs      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addSdg       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # Base chain (Rule 0001.2 / XSD-BASE, 2026-12-17 re-sync): the R23-11
    # BUILD-ACTION-ENVIRONMENT complexType (AUTOSAR_00052.xsd L13147) sequences
    # AR-OBJECT -> REFERRABLE -> MULTILANGUAGE-REFERRABLE -> IDENTIFIABLE ->
    # ATP-BLUEPRINT -> ATP-BLUEPRINTABLE -> own group, so the schema parent group
    # leads: (AtpBlueprintable, Identifiable, VariationPointCapable). Both
    # AtpBlueprintable and Identifiable are named in Table 10.4's Base row (a
    # parallel-branch diamond; AtpBlueprint is not added — its blueprintPolicy /
    # shortNamePattern belong to its own hierarchy, ARPackage/FlatMap precedent).
    # AtpBlueprintable is an empty R23-11 Table C.14 marker with no own attributes,
    # so no members move. MRO = BuildActionEnvironment -> AtpBlueprintable ->
    # Identifiable -> MultilanguageReferrable -> Referrable -> ARObject ->
    # VariationPointCapable -> ABC; every field initializes once via cooperative
    # super(). AtpBlueprintable is late-bound in ARPackage.py:5664: this module
    # loads first in the bootstrap (GenericStructure/__init__.py L1), so importing
    # CommonStructure here would re-order the Constants/ARPackage cycle and break
    # DataDefProperties' late ValueSpecification import.
    # Rule 0020: VARIATION-POINT is declared by the class's own XSD group
    # (L13136, sequenceOffset=10000) => VariationPointCapable mixin; the writer
    # holds it back from the Identifiable level and emits it after SDGS.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents a general data structure intended to denote parameters for the BuildActionEnvironment.
        self.sdgs: List[Sdg] = []

    def getSdgs(self) -> List[Sdg]:
        """This represents a general data structure intended to denote parameters for the BuildActionEnvironment."""
        return self.sdgs

    def addSdg(self, value: Optional[Sdg]) -> "BuildActionEnvironment":
        """This represents a general data structure intended to denote parameters for the BuildActionEnvironment. A None value is a no-op and does not append anything."""
        if value is not None:
            self.sdgs.append(value)
        return self


class BuildAction(BuildActionEntity):
    """
    This meta-class represents the ability to specify a build action.
    """

    # BuildAction method parity checklist:
    # Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 10.2, p.366 (R23-11)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addCreatedData             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getCreatedData             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addFollowUpActionRef       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getFollowUpActionRefs      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addInputData               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getInputData               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addModifiedData            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getModifiedData            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addPredecessorActionRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getPredecessorActionRefs   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getRequiredEnvironmentRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRequiredEnvironmentRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents the artifacts which are created by the processor.
        self.createdData: List[BuildActionIoElement] = []

        # This association specifies a set of follow up actions.
        self.followUpActionRefs: List[RefType] = []

        # This represents the artifacts which are read by the processor.
        self.inputData: List[BuildActionIoElement] = []

        # This denotes the data which are modified by the action.
        self.modifiedData: List[BuildActionIoElement] = []

        # This association specifies a set of predecessors. These actions shall be finished before but necessarily immediately after the given action.. These actions need to be performed in the specified order.
        self.predecessorActionRefs: List[RefType] = []

        # This represents the environment which is required to use the specified Processor.
        self.requiredEnvironmentRef: Optional[RefType] = None

    def addCreatedData(self, value: Optional[BuildActionIoElement]) -> "BuildAction":
        """This represents the artifacts which are created by the processor. A None value is a no-op and does not append anything."""
        if value is not None:
            self.createdData.append(value)
        return self

    def getCreatedData(self) -> List[BuildActionIoElement]:
        """This represents the artifacts which are created by the processor."""
        return self.createdData

    def addFollowUpActionRef(self, value: Optional[RefType]) -> "BuildAction":
        """This association specifies a set of follow up actions. A None value is a no-op and does not append anything."""
        if value is not None:
            self.followUpActionRefs.append(value)
        return self

    def getFollowUpActionRefs(self) -> List[RefType]:
        """This association specifies a set of follow up actions."""
        return self.followUpActionRefs

    def addInputData(self, value: Optional[BuildActionIoElement]) -> "BuildAction":
        """This represents the artifacts which are read by the processor. A None value is a no-op and does not append anything."""
        if value is not None:
            self.inputData.append(value)
        return self

    def getInputData(self) -> List[BuildActionIoElement]:
        """This represents the artifacts which are read by the processor."""
        return self.inputData

    def addModifiedData(self, value: Optional[BuildActionIoElement]) -> "BuildAction":
        """This denotes the data which are modified by the action. A None value is a no-op and does not append anything."""
        if value is not None:
            self.modifiedData.append(value)
        return self

    def getModifiedData(self) -> List[BuildActionIoElement]:
        """This denotes the data which are modified by the action."""
        return self.modifiedData

    def addPredecessorActionRef(self, value: Optional[RefType]) -> "BuildAction":
        """This association specifies a set of predecessors. These actions shall be finished before but necessarily immediately after the given action.. These actions need to be performed in the specified order. A None value is a no-op and does not append anything."""
        if value is not None:
            self.predecessorActionRefs.append(value)
        return self

    def getPredecessorActionRefs(self) -> List[RefType]:
        """This association specifies a set of predecessors. These actions shall be finished before but necessarily immediately after the given action.. These actions need to be performed in the specified order."""
        return self.predecessorActionRefs

    def getRequiredEnvironmentRef(self) -> Optional[RefType]:
        """This represents the environment which is required to use the specified Processor."""
        return self.requiredEnvironmentRef

    def setRequiredEnvironmentRef(self, value: Optional[RefType]) -> "BuildAction":
        """This represents the environment which is required to use the specified Processor. A None value is a no-op and does not overwrite an existing requiredEnvironmentRef."""
        if value is not None:
            self.requiredEnvironmentRef = value
        return self


class BuildActionManifest(Identifiable):
    """
    This meta-class represents the ability to specify a manifest for processing artifacts. An example use case is the processing of ECUC parameter values.
    """

    # BuildActionManifest method parity checklist:
    # Spec: R23-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 10.1, p.365
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createBuildAction           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBuildActions             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createBuildActionEnvironment [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBuildActionEnvironments  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addDynamicActionRef         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDynamicActionRefs        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addStartActionRef           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getStartActionRefs          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addTearDownActionRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTearDownActionRefs       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    #
    # Base chain (Rule 0001.2 / XSD-BASE, 2026-12-17 re-sync): the R23-11
    # BUILD-ACTION-MANIFEST complexType (AUTOSAR_00052.xsd L13389) sequences
    # AR-OBJECT -> REFERRABLE -> MULTILANGUAGE-REFERRABLE -> IDENTIFIABLE ->
    # COLLECTABLE-ELEMENT -> PACKAGEABLE-ELEMENT -> AR-ELEMENT -> ATP-BLUEPRINT
    # -> ATP-BLUEPRINTABLE -> own group, so the schema parent group leads:
    # (AtpBlueprintable, ARElement). Both are named in Table 10.1's Base row
    # (parallel-branch diamond; AtpBlueprint is not added — its
    # blueprintPolicy/shortNamePattern belong to its own hierarchy, ARPackage/
    # FlatMap precedent). AtpBlueprintable is an empty R23-11 Table C.14 marker
    # with no own attributes, so no members move; ARElement stays direct so the
    # PackageableElement -> CollectableElement -> Identifiable chain remains.
    # MRO = BuildActionManifest -> AtpBlueprintable -> ARElement ->
    # PackageableElement -> CollectableElement -> Identifiable ->
    # MultilanguageReferrable -> Referrable -> ARObject; every field initializes
    # once via cooperative super(). The base is late-bound in ARPackage.py:5678
    # (beside the existing BuildActionManifest.__bases__ assignment): this
    # module loads first in the bootstrap (GenericStructure/__init__.py L1), so
    # importing CommonStructure here would re-order the Constants/ARPackage
    # cycle and break DataDefProperties' late ValueSpecification import.
    # The own XSD group (L13298) declares no VARIATION-POINT, so no Rule 0020
    # mixin change. writer's dynamic tag construction emits the literal
    # START-ACTION-REF / TEAR-DOWN-ACTION-REF names (audit XSD-MEMBERS WARN is
    # a static-analysis false positive; writer test asserts both).

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents a particular action in the build chain.
        self.buildActions: List[BuildAction] = []

        # This represents a build action environment.
        self.buildActionEnvironments: List[BuildActionEnvironment] = []

        # This denotes an Action which is to be executed as part of the dynamic action set.
        self.dynamicActionRefs: List[RefType] = []

        # This specifies the list of actions to be performed at the beginning of the process.
        self.startActionRefs: List[RefType] = []

        # This specifies the set of action which shall be performed after all other actions in the manifest were performed.
        self.tearDownActionRefs: List[RefType] = []

    def createBuildAction(self, short_name: str) -> BuildAction:
        """This represents a particular action in the build chain."""
        for action in self.buildActions:
            if action.getShortName() == short_name:
                return action
        action = BuildAction(self, short_name)
        self.buildActions.append(action)
        return action

    def getBuildActions(self) -> List[BuildAction]:
        """This represents a particular action in the build chain."""
        return self.buildActions

    def createBuildActionEnvironment(self, short_name: str) -> BuildActionEnvironment:
        """This represents a build action environment."""
        for environment in self.buildActionEnvironments:
            if environment.getShortName() == short_name:
                return environment
        environment = BuildActionEnvironment(self, short_name)
        self.buildActionEnvironments.append(environment)
        return environment

    def getBuildActionEnvironments(self) -> List[BuildActionEnvironment]:
        """This represents a build action environment."""
        return self.buildActionEnvironments

    def addDynamicActionRef(self, value: Optional[RefType]) -> "BuildActionManifest":
        """This denotes an Action which is to be executed as part of the dynamic action set. A None value is a no-op and does not append anything."""
        if value is not None:
            self.dynamicActionRefs.append(value)
        return self

    def getDynamicActionRefs(self) -> List[RefType]:
        """This denotes an Action which is to be executed as part of the dynamic action set."""
        return self.dynamicActionRefs

    def addStartActionRef(self, value: Optional[RefType]) -> "BuildActionManifest":
        """This specifies the list of actions to be performed at the beginning of the process. A None value is a no-op and does not append anything."""
        if value is not None:
            self.startActionRefs.append(value)
        return self

    def getStartActionRefs(self) -> List[RefType]:
        """This specifies the list of actions to be performed at the beginning of the process."""
        return self.startActionRefs

    def addTearDownActionRef(self, value: Optional[RefType]) -> "BuildActionManifest":
        """This specifies the set of action which shall be performed after all other actions in the manifest were performed. A None value is a no-op and does not append anything."""
        if value is not None:
            self.tearDownActionRefs.append(value)
        return self

    def getTearDownActionRefs(self) -> List[RefType]:
        """This specifies the set of action which shall be performed after all other actions in the manifest were performed."""
        return self.tearDownActionRefs
