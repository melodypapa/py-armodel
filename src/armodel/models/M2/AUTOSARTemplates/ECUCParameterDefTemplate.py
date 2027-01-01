from __future__ import annotations
from abc import ABC
from typing import List, Optional, cast

from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import AtpBlueprintable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum, Boolean, CIdentifier, Float, Identifier, Limit
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger, RefType, UnlimitedInteger
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RegularExpression, String, VerbatimString
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.FormulaLanguage import FormulaExpression
from armodel.models.M2.MSR.Documentation.BlockElements.Formula import MlFormula


class EcucConditionSpecification(ARObject):
    """
    Allows to define existence dependencies based on the value of parameter values.
    """

    # EcucConditionSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.42, p.100
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getConditionFormula  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setConditionFormula  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucQuery      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getEcucQueries       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getInformalFormula   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setInformalFormula   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Definition of the formula used to define existence dependencies.
        self.conditionFormula: Optional[EcucConditionFormula] = None

        # Query to the ECU Configuration Description.
        self.ecucQueries: List[EcucQuery] = []

        # Informal description of the condition used to to define existence dependencies.
        self.informalFormula: Optional[MlFormula] = None

    def getConditionFormula(self) -> Optional[EcucConditionFormula]:
        """
        Definition of the formula used to define existence dependencies.
        """
        return self.conditionFormula

    def setConditionFormula(self, value: Optional[EcucConditionFormula]) -> EcucConditionSpecification:
        """
        Definition of the formula used to define existence dependencies.
        A None value is a no-op and does not overwrite an existing conditionFormula.
        """
        if value is not None:
            self.conditionFormula = value
        return self

    def createEcucQuery(self, short_name: str) -> EcucQuery:
        """
        Query to the ECU Configuration Description.
        """
        for query in self.ecucQueries:
            if query.getShortName() == short_name:
                return query
        query = EcucQuery(self, short_name)
        self.ecucQueries.append(query)
        return query

    def getEcucQueries(self) -> List[EcucQuery]:
        """
        Query to the ECU Configuration Description.
        """
        return self.ecucQueries

    def getInformalFormula(self) -> Optional[MlFormula]:
        """
        Informal description of the condition used to to define existence dependencies.
        """
        return self.informalFormula

    def setInformalFormula(self, value: Optional[MlFormula]) -> EcucConditionSpecification:
        """
        Informal description of the condition used to to define existence dependencies.
        A None value is a no-op and does not overwrite an existing informalFormula.
        """
        if value is not None:
            self.informalFormula = value
        return self


class EcucValidationCondition(Identifiable):
    """
    Validation condition to perform a formula calculation based on EcucQueries.
    """

    # EcucValidationCondition method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.44, p.103
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createEcucQuery       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getEcucQueries        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getValidationFormula  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setValidationFormula  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Query to the ECU Configuration Description.
        self.ecucQueries: List[EcucQuery] = []

        # Definition of the formula used to define validation condition.
        self.validationFormula: Optional[EcucConditionFormula] = None

    def createEcucQuery(self, short_name: str) -> EcucQuery:
        """
        Query to the ECU Configuration Description.
        """
        if not self.IsReferrableElementExists(short_name, EcucQuery):
            query = EcucQuery(self, short_name)
            self.addReferrableElement(query)
            self.ecucQueries.append(query)
        return cast(EcucQuery, self.getReferrableElement(short_name, EcucQuery))

    def getEcucQueries(self) -> List[EcucQuery]:
        """
        Query to the ECU Configuration Description.
        """
        return self.ecucQueries

    def getValidationFormula(self) -> Optional[EcucConditionFormula]:
        """
        Definition of the formula used to define validation condition.
        """
        return self.validationFormula

    def setValidationFormula(self, value: Optional[EcucConditionFormula]) -> EcucValidationCondition:
        """
        Definition of the formula used to define validation condition.
        A None value is a no-op and does not overwrite an existing validationFormula.
        """
        if value is not None:
            self.validationFormula = value
        return self


class EcucScopeEnum(AREnum):
    """
    Possible scope settings for a configuration element.
    """

    # EcucScopeEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.7, p.46
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on consuming classes (Rules 0010-0011)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # An element may be shared with other modules. Tags: atp.EnumerationLiteralIndex=0
    ECU = "ECU"

    # An element is only be applicable for the module it is defined in. Tags: atp.EnumerationLiteralIndex=1
    LOCAL = "LOCAL"

    def __init__(self):
        super().__init__(
            [
                EcucScopeEnum.ECU,
                EcucScopeEnum.LOCAL,
            ]
        )


class EcucDefinitionElement(Identifiable, ABC):
    """Common class used to express the commonalities of configuration parameters, references and containers. If not stated otherwise the default multiplicity is exactly one mandatory occurrence of the specified element."""

    # EcucDefinitionElement method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.6, p.46
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEcucCond                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEcucCond                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getEcucValidationConds       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createEcucValidationCond     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getLowerMultiplicity         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setLowerMultiplicity         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRelatedTraceItemRef       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRelatedTraceItemRef       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getScope                     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setScope                     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getUpperMultiplicity         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setUpperMultiplicity         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getUpperMultiplicityInfinite [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setUpperMultiplicityInfinite [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is EcucDefinitionElement:
            raise TypeError("EcucDefinitionElement is an abstract class.")
        super().__init__(parent, short_name)

        # If it evaluates to true the Ecu Parameter definition shall be processed as specified. Otherwise the parameter definition shall be ignored. Tags: xml.sequenceOffset=100
        self.ecucCond: Optional[EcucConditionSpecification] = None

        # Collection of validation conditions which all need to evaluate to true in order to indicate a valid validation condition of the EcucDefinitionElement.
        self.ecucValidationConds: List[EcucValidationCondition] = []

        # The lower multiplicity of the specified element. 0: optional 1: at least one occurrence n: at least n occurrences atpVariation: [RS_ECUC_00082] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime xml.sequenceOffset=110
        self.lowerMultiplicity: Optional[PositiveInteger] = None

        # This contains a sloppy reference to the Autosar compatible identifier of the element (EcucId). Stereotypes: atpUriDef Tags: xml.sequenceOffset=-10
        self.relatedTraceItemRef: Optional[RefType] = None

        # Specifies the scope of this configuration element. Tags: xml.sequenceOffset=150
        self.scope: Optional[EcucScopeEnum] = None

        # The upper multiplicity of the specified element. 0: no occurrence (used for VSMD) 1: at most one occurrence m: at most m occurrences If upperMultiplicity is set than upperMultiplicityInfinite shall not be used. atpVariation: [RS_ECUC_00082] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime xml.sequenceOffset=120
        self.upperMultiplicity: Optional[PositiveInteger] = None

        # To express an infinite number of occurrences of this element this attribute has to be set to true. If upperMultiplicityInfinite is set than upperMultiplicity shall not be used. atpVariation: [RS_ECUC_00082] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime xml.sequenceOffset=130
        self.upperMultiplicityInfinite: Optional[Boolean] = None

    def getEcucCond(self) -> Optional[EcucConditionSpecification]:
        """
        If it evaluates to true the Ecu Parameter definition shall be processed as specified. Otherwise the parameter definition shall be ignored. Tags: xml.sequenceOffset=100
        """
        return self.ecucCond

    def setEcucCond(self, value: Optional[EcucConditionSpecification]) -> EcucDefinitionElement:
        """
        If it evaluates to true the Ecu Parameter definition shall be processed as specified. Otherwise the parameter definition shall be ignored. Tags: xml.sequenceOffset=100
        A None value is a no-op and does not overwrite an existing ecucCond.
        """
        if value is not None:
            self.ecucCond = value
        return self

    def getEcucValidationConds(self) -> List[EcucValidationCondition]:
        """
        Collection of validation conditions which all need to evaluate to true in order to indicate a valid validation condition of the EcucDefinitionElement.
        """
        return self.ecucValidationConds

    def createEcucValidationCond(self, short_name: str) -> EcucValidationCondition:
        """
        Collection of validation conditions which all need to evaluate to true in order to indicate a valid validation condition of the EcucDefinitionElement.
        """
        for item in self.ecucValidationConds:
            if item.getShortName() == short_name:
                return item
        item = EcucValidationCondition(self, short_name)
        self.ecucValidationConds.append(item)
        return item

    def getLowerMultiplicity(self) -> Optional[PositiveInteger]:
        """
        The lower multiplicity of the specified element. 0: optional 1: at least one occurrence n: at least n occurrences atpVariation: [RS_ECUC_00082] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime xml.sequenceOffset=110
        """
        return self.lowerMultiplicity

    def setLowerMultiplicity(self, value: Optional[PositiveInteger]) -> EcucDefinitionElement:
        """
        The lower multiplicity of the specified element. 0: optional 1: at least one occurrence n: at least n occurrences atpVariation: [RS_ECUC_00082] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime xml.sequenceOffset=110
        A None value is a no-op and does not overwrite an existing lowerMultiplicity.
        """
        if value is not None:
            self.lowerMultiplicity = value
        return self

    def getRelatedTraceItemRef(self) -> Optional[RefType]:
        """
        This contains a sloppy reference to the Autosar compatible identifier of the element (EcucId). Stereotypes: atpUriDef Tags: xml.sequenceOffset=-10
        """
        return self.relatedTraceItemRef

    def setRelatedTraceItemRef(self, value: Optional[RefType]) -> EcucDefinitionElement:
        """
        This contains a sloppy reference to the Autosar compatible identifier of the element (EcucId). Stereotypes: atpUriDef Tags: xml.sequenceOffset=-10
        A None value is a no-op and does not overwrite an existing relatedTraceItemRef.
        """
        if value is not None:
            self.relatedTraceItemRef = value
        return self

    def getScope(self) -> Optional[EcucScopeEnum]:
        """
        Specifies the scope of this configuration element. Tags: xml.sequenceOffset=150
        """
        return self.scope

    def setScope(self, value: Optional[EcucScopeEnum]) -> EcucDefinitionElement:
        """
        Specifies the scope of this configuration element. Tags: xml.sequenceOffset=150
        A None value is a no-op and does not overwrite an existing scope.
        """
        if value is not None:
            self.scope = value
        return self

    def getUpperMultiplicity(self) -> Optional[PositiveInteger]:
        """
        The upper multiplicity of the specified element. 0: no occurrence (used for VSMD) 1: at most one occurrence m: at most m occurrences If upperMultiplicity is set than upperMultiplicityInfinite shall not be used. atpVariation: [RS_ECUC_00082] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime xml.sequenceOffset=120
        """
        return self.upperMultiplicity

    def setUpperMultiplicity(self, value: Optional[PositiveInteger]) -> EcucDefinitionElement:
        """
        The upper multiplicity of the specified element. 0: no occurrence (used for VSMD) 1: at most one occurrence m: at most m occurrences If upperMultiplicity is set than upperMultiplicityInfinite shall not be used. atpVariation: [RS_ECUC_00082] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime xml.sequenceOffset=120
        A None value is a no-op and does not overwrite an existing upperMultiplicity.
        """
        if value is not None:
            self.upperMultiplicity = value
        return self

    def getUpperMultiplicityInfinite(self) -> Optional[Boolean]:
        """
        To express an infinite number of occurrences of this element this attribute has to be set to true. If upperMultiplicityInfinite is set than upperMultiplicity shall not be used. atpVariation: [RS_ECUC_00082] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime xml.sequenceOffset=130
        """
        return self.upperMultiplicityInfinite

    def setUpperMultiplicityInfinite(self, value: Optional[Boolean]) -> EcucDefinitionElement:
        """
        To express an infinite number of occurrences of this element this attribute has to be set to true. If upperMultiplicityInfinite is set than upperMultiplicity shall not be used. atpVariation: [RS_ECUC_00082] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime xml.sequenceOffset=130
        A None value is a no-op and does not overwrite an existing upperMultiplicityInfinite.
        """
        if value is not None:
            self.upperMultiplicityInfinite = value
        return self


class EcucDestinationUriDefRefType(RefType):
    """Typed reference to an EcucDestinationUriDef, modeled after the anonymous DESTINATION-URI-REF nested complexType (simpleContent extension of AR:REF with a required DEST attribute of ECUC-DESTINATION-URI-DEF--SUBTYPES-ENUM) inside the DESTINATION-URI-REFS wrapper of the XSD group ECUC-CONTAINER-DEF. Aggregated by EcucContainerDef.destinationUri (0..*)."""

    # EcucDestinationUriDefRefType method parity checklist:
    # Spec: R23-11/AUTOSAR_00052.xsd, DESTINATION-URI-REF nested type (group ECUC-CONTAINER-DEF), line 51614 (XSD-only; no own table in repo corpus)
    # XSD verified: AUTOSAR_00052.xsd
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # (no own accessors — the DESTINATION-URI-REF element round-trips via the consuming class EcucContainerDef.destinationUriRefs reader/writer helpers)

    def __init__(self):
        super().__init__()


class EcucConfigurationClassEnum(AREnum):
    """
    Possible configuration classes for the AUTOSAR configuration parameters.
    """

    # EcucConfigurationClassEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.12, p.52
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on consuming classes (Rules 0010-0011)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Link Time: parts of configuration are delivered from another object code file Tags: atp.EnumerationLiteralIndex=0
    LINK = "LINK"

    # PostBuildTime: after compilation a configuration parameter can be changed. Tags: atp.EnumerationLiteralIndex=1
    POST_BUILD = "POST-BUILD"

    # PreCompile Time: after compilation a configuration parameter can not be changed any more. Tags: atp.EnumerationLiteralIndex=2
    PRE_COMPILE = "PRE-COMPILE"

    # PublishedInformation is used to specify the fact that certain information is fixed even before the pre-compile stage. Tags: atp.EnumerationLiteralIndex=3
    PUBLISHED_INFORMATION = "PUBLISHED-INFORMATION"

    def __init__(self):
        super().__init__(
            [
                EcucConfigurationClassEnum.LINK,
                EcucConfigurationClassEnum.POST_BUILD,
                EcucConfigurationClassEnum.PRE_COMPILE,
                EcucConfigurationClassEnum.PUBLISHED_INFORMATION,
            ]
        )


class EcucConfigurationVariantEnum(AREnum):
    """Specifies the possible Configuration Variants used for AUTOSAR BSW Modules."""

    # EcucConfigurationVariantEnum method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.13, p.53 (R23-11)
    # Spec: R4.3.1/AUTOSAR_TPS_ECUConfiguration.pdf, Table 2.14, p.55 (R4.3.1)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # Enum value form is serialized on consuming classes (Rules 0010-0011)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] validateEnumValue    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # AUTOSAR releases: R4.3.1, R23-11 (active PDF literal).
    # Preconfigured (i.e. fixed) configuration which cannot be changed. Tags: atp.EnumerationLiteralIndex=0
    PRECONFIGURED_CONFIGURATION = "PRECONFIGURED-CONFIGURATION"

    # AUTOSAR releases: R4.3.1, R23-11 (active PDF literal).
    # Recommended configuration for a module. Tags: atp.EnumerationLiteralIndex=1
    RECOMMENDED_CONFIGURATION = "RECOMMENDED-CONFIGURATION"

    # AUTOSAR releases: R4.3.1, R23-11 (active PDF literal).
    # Specifies that the BSW Module implementation may use PreCompileTime and LinkTime configuration parameters. Tags: atp.EnumerationLiteralIndex=2
    VARIANT_LINK_TIME = "VARIANT-LINK-TIME"

    # AUTOSAR releases: R4.3.1, R23-11 (active PDF literal).
    # Specifies that the BSW Module implementation may use PreCompileTime, LinkTime and PostBuild configuration parameters. Tags: atp.EnumerationLiteralIndex=3
    VARIANT_POST_BUILD = "VARIANT-POST-BUILD"

    # AUTOSAR releases: R4.3.1, R19-03, R23-11 (XSD-declared; atp.Status=removed).
    # Specifies that the BSW Module implementation may use PreCompileTime, LinkTime and PostBuild loadable configuration parameters (supported in the VSMD).
    # This attribute is removed from the specifications and shall not be used. Tags: atp.EnumerationValue=4; atp.Status=removed
    VARIANT_POST_BUILD_LOADABLE = "VARIANT-POST-BUILD-LOADABLE"

    # AUTOSAR releases: R4.3.1, R19-03, R23-11 (XSD-declared; atp.Status=removed).
    # Specifies that the BSW Module implementation may use PreCompileTime, LinkTime and PostBuild selectable configuration parameters (supported in the VSMD).
    # This attribute is removed from the specifications and shall not be used. Tags: atp.EnumerationValue=5; atp.Status=removed
    VARIANT_POST_BUILD_SELECTABLE = "VARIANT-POST-BUILD-SELECTABLE"

    # AUTOSAR releases: R4.3.1, R23-11 (active PDF literal).
    # Specifies that the BSW Module implementation uses only PreCompileTime configuration parameters. Tags: atp.EnumerationLiteralIndex=6
    VARIANT_PRE_COMPILE = "VARIANT-PRE-COMPILE"

    def __init__(self):
        super().__init__(
            [
                EcucConfigurationVariantEnum.PRECONFIGURED_CONFIGURATION,
                EcucConfigurationVariantEnum.RECOMMENDED_CONFIGURATION,
                EcucConfigurationVariantEnum.VARIANT_LINK_TIME,
                EcucConfigurationVariantEnum.VARIANT_POST_BUILD,
                EcucConfigurationVariantEnum.VARIANT_PRE_COMPILE,
            ]
        )

    def validateEnumValue(self, value: str) -> bool:
        """Accept current specification values and removed XSD values for round-trip compatibility."""
        return super().validateEnumValue(value) or value in (
            self.VARIANT_POST_BUILD_LOADABLE,
            self.VARIANT_POST_BUILD_SELECTABLE,
        )


class EcucAffectionEnum(AREnum):
    """Possible affections used by the EcucConfigurationClassAffection."""

    # EcucAffectionEnum method parity checklist:
    # Spec: R4.1.3/AUTOSAR_TPS_ECUConfiguration.pdf, Table E.9, p.241 (R4.1.3)
    # Spec verified: R4.1.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on consuming classes (Rules 0010-0011)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3

    # A link time parameter affecting one or several post-build time parameter(s). Tags: atp.EnumerationLiteralIndex=0
    LT_AFFECTS_PB = "LT-AFFECTS-PB"

    # no affect on any other parameter. Tags: atp.EnumerationLiteralIndex=1
    NO_AFFECT = "NO-AFFECT"

    # A pre-compile time parameter affecting one or several link time parameter(s). Tags: atp.EnumerationLiteralIndex=2
    PC_AFFECTS_LT = "PC-AFFECTS-LT"

    # A pre-compile time parameter affecting one or several link time and post-build time parameter(s)). Tags: atp.EnumerationLiteralIndex=3
    PC_AFFECTS_LT_AND_PB = "PC-AFFECTS-LT-AND-PB"

    # A pre-compile time parameter affecting one or several post build time parameter(s). Tags: atp.EnumerationLiteralIndex=4
    PC_AFFECTS_PB = "PC-AFFECTS-PB"

    def __init__(self):
        super().__init__(
            [
                EcucAffectionEnum.LT_AFFECTS_PB,
                EcucAffectionEnum.NO_AFFECT,
                EcucAffectionEnum.PC_AFFECTS_LT,
                EcucAffectionEnum.PC_AFFECTS_LT_AND_PB,
                EcucAffectionEnum.PC_AFFECTS_PB,
            ]
        )


class EcucAbstractConfigurationClass(ARObject, ABC):
    """Specifies the ValueConfigurationClass of a parameter/reference or the MultiplicityConfigurationClass of a parameter/reference or a container for each ConfigurationVariant of the EcucModuleDef."""

    # EcucAbstractConfigurationClass method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.9, p.51
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getConfigClass    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setConfigClass    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getConfigVariant  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setConfigVariant  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        if type(self) is EcucAbstractConfigurationClass:
            raise TypeError("EcucAbstractConfigurationClass is an abstract class.")
        super().__init__()

        # Specifies the ConfigurationClass for the given ConfigurationVariant.
        self.configClass: Optional[EcucConfigurationClassEnum] = None

        # Specifies the ConfigurationVariant the ConfigurationClass is specified for.
        self.configVariant: Optional[EcucConfigurationVariantEnum] = None

    def getConfigClass(self) -> Optional[EcucConfigurationClassEnum]:
        """
        Specifies the ConfigurationClass for the given ConfigurationVariant.
        """
        return self.configClass

    def setConfigClass(self, value: Optional[EcucConfigurationClassEnum]) -> EcucAbstractConfigurationClass:
        """
        Specifies the ConfigurationClass for the given ConfigurationVariant.
        A None value is a no-op and does not overwrite an existing configClass.
        """
        if value is not None:
            self.configClass = value
        return self

    def getConfigVariant(self) -> Optional[EcucConfigurationVariantEnum]:
        """
        Specifies the ConfigurationVariant the ConfigurationClass is specified for.
        """
        return self.configVariant

    def setConfigVariant(self, value: Optional[EcucConfigurationVariantEnum]) -> EcucAbstractConfigurationClass:
        """
        Specifies the ConfigurationVariant the ConfigurationClass is specified for.
        A None value is a no-op and does not overwrite an existing configVariant.
        """
        if value is not None:
            self.configVariant = value
        return self


class EcucMultiplicityConfigurationClass(EcucAbstractConfigurationClass):
    """Specifies the MultiplicityConfigurationClass of a parameter/reference or a container for each ConfigurationVariant of the EcucModuleDef."""

    # EcucMultiplicityConfigurationClass method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.11, p.52
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class EcucImplementationConfigurationClass(ARObject):
    """Specifies which ConfigurationClass this parameter has in the individual ConfigurationVariants."""

    # EcucImplementationConfigurationClass method parity checklist:
    # Spec: AUTOSAR_TPS_ECUConfiguration.pdf (R4.1.3), Table 2.10, p.50
    # Spec verified: R4.1.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3
    # [x] getConfigClass    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setConfigClass    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getConfigVariant  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setConfigVariant  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3

    def __init__(self):
        super().__init__()

        # Specifies the ConfigurationClass for the given ConfigurationVariant.
        self.configClass: Optional[EcucConfigurationClassEnum] = None

        # Specifies the ConfigurationVariant the ConfigurationClass is specified for.
        self.configVariant: Optional[EcucConfigurationVariantEnum] = None

    def getConfigClass(self) -> Optional[EcucConfigurationClassEnum]:
        """
        Specifies the ConfigurationClass for the given ConfigurationVariant.
        """
        return self.configClass

    def setConfigClass(self, value: Optional[EcucConfigurationClassEnum]):
        """
        Specifies the ConfigurationClass for the given ConfigurationVariant.
        A None value is a no-op and does not overwrite an existing configClass.
        """
        if value is not None:
            self.configClass = value
        return self

    def getConfigVariant(self) -> Optional[EcucConfigurationVariantEnum]:
        """
        Specifies the ConfigurationVariant the ConfigurationClass is specified for.
        """
        return self.configVariant

    def setConfigVariant(self, value: Optional[EcucConfigurationVariantEnum]):
        """
        Specifies the ConfigurationVariant the ConfigurationClass is specified for.
        A None value is a no-op and does not overwrite an existing configVariant.
        """
        if value is not None:
            self.configVariant = value
        return self


class EcucConfigurationClassAffection(ARObject):
    """Specifies in the "VendorSpecificModuleDefinition" whether changes on this parameter do affect other parameters in a later configuration step."""

    # EcucConfigurationClassAffection method parity checklist:
    # Spec: AUTOSAR_TPS_ECUConfiguration.pdf (R4.1.3), Table 2.13, p.53
    # Spec verified: R4.1.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3
    # [x] getAffectedRefs   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] addAffectedRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getAffectionKind  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setAffectionKind  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3

    def __init__(self):
        super().__init__()

        # Optional reference to parameters or references which are affected by the ConfigurationClassAffection.
        self.affectedRefs: List[RefType] = []

        # Specifies which affect do changes in this parameter have on other parameters. This attribute is deprecated and will be removed in future versions. Tags: atp.Status=obsolete
        self.affectionKind: Optional[EcucAffectionEnum] = None

    def getAffectedRefs(self) -> List[RefType]:
        """
        Optional reference to parameters or references which are affected by the ConfigurationClassAffection.
        """
        return self.affectedRefs

    def addAffectedRef(self, value: RefType) -> EcucConfigurationClassAffection:
        """
        Optional reference to parameters or references which are affected by the ConfigurationClassAffection.
        A None value is a no-op.
        """
        if value is not None:
            self.affectedRefs.append(value)
        return self

    def getAffectionKind(self) -> Optional[EcucAffectionEnum]:
        """
        Specifies which affect do changes in this parameter have on other parameters. This attribute is deprecated and will be removed in future versions. Tags: atp.Status=obsolete
        """
        return self.affectionKind

    def setAffectionKind(self, value: Optional[EcucAffectionEnum]) -> EcucConfigurationClassAffection:
        """
        Specifies which affect do changes in this parameter have on other parameters. This attribute is deprecated and will be removed in future versions. Tags: atp.Status=obsolete
        A None value is a no-op and does not overwrite an existing affectionKind.
        """
        if value is not None:
            self.affectionKind = value
        return self


class EcucContainerDef(EcucDefinitionElement, ABC):
    """Base class used to gather common attributes of configuration container definitions."""

    # EcucContainerDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.3, p.37
    # Spec: R4.1.3/AUTOSAR_TPS_ECUConfiguration.pdf, Table 2.4, pp.36-37 (R4.1.3)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                         [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDestinationUriRefs            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addDestinationUriRef             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMultiplicityConfigClasses     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addMultiplicityConfigClass       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getOrigin                        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setOrigin                        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getPostBuildChangeable           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setPostBuildChangeable           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getPostBuildVariantMultiplicity  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setPostBuildVariantMultiplicity  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRequiresIndex                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRequiresIndex                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is EcucContainerDef:
            raise TypeError("EcucContainerDef is an abstract class.")
        super().__init__(parent, short_name)

        # Several destinationUris can be defined for an EcucContainerDef. With such destinationUris an EcucContainerDef is applicable for several EcucUriReferenceDefs. Stereotypes: atpUriDef
        self.destinationUriRefs: List[EcucDestinationUriDefRefType] = []

        # Specifies which MultiplicityConfigurationClass this container is available for which ConfigurationVariant. This aggregation is optional if the surrounding EcucModuleDef has the Category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION and if the upperMultiplicity is greater than the lowerMultiplicity then this aggregation is mandatory. Tags: xml.namePlural=MULTIPLICITY-CONFIG-CLASSES
        self.multiplicityConfigClasses: List[EcucMultiplicityConfigurationClass] = []

        # This attribute specifies whether this configuration container is an AUTOSAR standardized container or whether it is vendor-specific.
        self.origin: Optional[String] = None

        # Specifies if the number of instances of this container may be changed in post-build selectable and post-build loadable time in the ECU Configuration Value Description. This attribute is only applicable to containers which may appear multiple times in the configuration set, i.e. their upperMultiplicity is greater than lowerMultiplicity and their upperMultiplicity is greater than 1. If a value of this attribute is not defined in the EcucModuleDef with category STANDARDIZED_MODULE_DEFINITION, it shall be defined in the EcucModuleDef with category VENDOR_SPECIFIC_MODULE_DEFINITION for all containers with upperMultiplicity greater than lowerMultiplicity and upperMultiplicity greater than 1.
        self.postBuildChangeable: Optional[Boolean] = None

        # Indicates if a container may have different number of instances in different post-build variants (previously known as post-build selectable configuration sets). TRUE means yes, FALSE means no.
        self.postBuildVariantMultiplicity: Optional[Boolean] = None

        # Used to define whether the value element for this definition shall be provided with an index.
        self.requiresIndex: Optional[Boolean] = None

    def getDestinationUriRefs(self) -> List[EcucDestinationUriDefRefType]:
        """
        Several destinationUris can be defined for an EcucContainerDef. With such destinationUris an EcucContainerDef is applicable for several EcucUriReferenceDefs. Stereotypes: atpUriDef
        """
        return self.destinationUriRefs

    def addDestinationUriRef(self, value: EcucDestinationUriDefRefType) -> EcucContainerDef:
        """
        Several destinationUris can be defined for an EcucContainerDef. With such destinationUris an EcucContainerDef is applicable for several EcucUriReferenceDefs. Stereotypes: atpUriDef
        A None value is a no-op.
        """
        if value is not None:
            self.destinationUriRefs.append(value)
        return self

    def getMultiplicityConfigClasses(self) -> List[EcucMultiplicityConfigurationClass]:
        """
        Specifies which MultiplicityConfigurationClass this container is available for which ConfigurationVariant. This aggregation is optional if the surrounding EcucModuleDef has the Category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION and if the upperMultiplicity is greater than the lowerMultiplicity then this aggregation is mandatory. Tags: xml.namePlural=MULTIPLICITY-CONFIG-CLASSES
        """
        return self.multiplicityConfigClasses

    def addMultiplicityConfigClass(self, value: EcucMultiplicityConfigurationClass) -> EcucContainerDef:
        """
        Specifies which MultiplicityConfigurationClass this container is available for which ConfigurationVariant. This aggregation is optional if the surrounding EcucModuleDef has the Category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION and if the upperMultiplicity is greater than the lowerMultiplicity then this aggregation is mandatory. Tags: xml.namePlural=MULTIPLICITY-CONFIG-CLASSES
        A None value is a no-op.
        """
        if value is not None:
            self.multiplicityConfigClasses.append(value)
        return self

    def getOrigin(self) -> Optional[String]:
        """
        This attribute specifies whether this configuration container is an AUTOSAR standardized container or whether it is vendor-specific.
        """
        return self.origin

    def setOrigin(self, value: Optional[String]) -> EcucContainerDef:
        """
        This attribute specifies whether this configuration container is an AUTOSAR standardized container or whether it is vendor-specific.
        A None value is a no-op and does not overwrite an existing origin.
        """
        if value is not None:
            self.origin = value
        return self

    def getPostBuildChangeable(self) -> Optional[Boolean]:
        """
        Specifies if the number of instances of this container may be changed in post-build selectable and post-build loadable time in the ECU Configuration Value Description. This attribute is only applicable to containers which may appear multiple times in the configuration set, i.e. their upperMultiplicity is greater than lowerMultiplicity and their upperMultiplicity is greater than 1. If a value of this attribute is not defined in the EcucModuleDef with category STANDARDIZED_MODULE_DEFINITION, it shall be defined in the EcucModuleDef with category VENDOR_SPECIFIC_MODULE_DEFINITION for all containers with upperMultiplicity greater than lowerMultiplicity and upperMultiplicity greater than 1.
        """
        return self.postBuildChangeable

    def setPostBuildChangeable(self, value: Optional[Boolean]) -> EcucContainerDef:
        """
        Specifies if the number of instances of this container may be changed in post-build selectable and post-build loadable time in the ECU Configuration Value Description. This attribute is only applicable to containers which may appear multiple times in the configuration set, i.e. their upperMultiplicity is greater than lowerMultiplicity and their upperMultiplicity is greater than 1. If a value of this attribute is not defined in the EcucModuleDef with category STANDARDIZED_MODULE_DEFINITION, it shall be defined in the EcucModuleDef with category VENDOR_SPECIFIC_MODULE_DEFINITION for all containers with upperMultiplicity greater than lowerMultiplicity and upperMultiplicity greater than 1.
        A None value is a no-op and does not overwrite an existing postBuildChangeable.
        """
        if value is not None:
            self.postBuildChangeable = value
        return self

    def getPostBuildVariantMultiplicity(self) -> Optional[Boolean]:
        """
        Indicates if a container may have different number of instances in different post-build variants (previously known as post-build selectable configuration sets). TRUE means yes, FALSE means no.
        """
        return self.postBuildVariantMultiplicity

    def setPostBuildVariantMultiplicity(self, value: Optional[Boolean]) -> EcucContainerDef:
        """
        Indicates if a container may have different number of instances in different post-build variants (previously known as post-build selectable configuration sets). TRUE means yes, FALSE means no.
        A None value is a no-op and does not overwrite an existing postBuildVariantMultiplicity.
        """
        if value is not None:
            self.postBuildVariantMultiplicity = value
        return self

    def getRequiresIndex(self) -> Optional[Boolean]:
        """
        Used to define whether the value element for this definition shall be provided with an index.
        """
        return self.requiresIndex

    def setRequiresIndex(self, value: Optional[Boolean]) -> EcucContainerDef:
        """
        Used to define whether the value element for this definition shall be provided with an index.
        A None value is a no-op and does not overwrite an existing requiresIndex.
        """
        if value is not None:
            self.requiresIndex = value
        return self


class EcucValueConfigurationClass(EcucAbstractConfigurationClass):
    """Specifies the ValueConfigurationClass of a parameter/reference for each ConfigurationVariant of the EcucModuleDef."""

    # EcucValueConfigurationClass method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.10, p.52
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class EcucCommonAttributes(EcucDefinitionElement, ABC):
    """Attributes used by Configuration Parameters as well as References."""

    # EcucCommonAttributes method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.8, p.49
    # Spec: R4.1.3/AUTOSAR_TPS_ECUConfiguration.pdf, Table 2.9, pp.47-48 (R4.1.3)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                         [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getConfigurationClassAffection   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setConfigurationClassAffection   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getImplementationConfigClasses   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] addImplementationConfigClass     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getMultiplicityConfigClasses     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addMultiplicityConfigClass       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getOrigin                        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setOrigin                        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getPostBuildVariantMultiplicity  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setPostBuildVariantMultiplicity  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getPostBuildVariantValue         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setPostBuildVariantValue         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRequiresIndex                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRequiresIndex                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getValueConfigClasses            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addValueConfigClass              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is EcucCommonAttributes:
            raise TypeError("Cannot instantiate abstract class EcucCommonAttributes")

        super().__init__(parent, short_name)

        # Specifies whether changes on this parameter have some affection on other parameters.
        self.configurationClassAffection: Optional[EcucConfigurationClassAffection] = None

        # Specifies in which ConfigurationClass this parameter or reference is available for which ConfigurationVariant. This aggregation is optional if the surrounding EcucModuleDef has the category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION then this aggregation is mandatory. Tags: xml.namePlural=IMPLEMENTATION-CONFIG-CLASSES
        self.implementationConfigClasses: List[EcucImplementationConfigurationClass] = []

        # Specifies in which MultiplicityConfigurationClass this parameter or reference is available in a particular ConfigurationVariant. This aggregation is optional if the surrounding EcucModuleDef has the Category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION, then this aggregation is mandatory. Tags: xml.namePlural=MULTIPLICITY-CONFIG-CLASSES
        self.multiplicityConfigClasses: List[EcucMultiplicityConfigurationClass] = []

        # String specifying if this configuration parameter is an AUTOSAR standardized configuration parameter or if the parameter is hardware- or vendor-specific.
        self.origin: Optional[String] = None

        # Indicates if a parameter or a reference may have different number of instances in different post-build variants (previously known as post-build selectable configuration sets). TRUE means yes, FALSE means no.
        self.postBuildVariantMultiplicity: Optional[Boolean] = None

        # Indicates if a parameter or a reference may have different value in different post-build variants (previously known as post-build selectable configuration sets). TRUE means yes, FALSE means no.
        self.postBuildVariantValue: Optional[Boolean] = None

        # Used to define whether the value element for this definition shall be provided with an index.
        self.requiresIndex: Optional[Boolean] = None

        # Specifies in which ValueConfigurationClass this parameter or reference is available in a particular ConfigurationVariant. This aggregation is optional if the surrounding EcucModuleDef has the Category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION, then this aggregation is mandatory. Tags: xml.namePlural=VALUE-CONFIG-CLASSES
        self.valueConfigClasses: List[EcucValueConfigurationClass] = []

    def getConfigurationClassAffection(self) -> Optional[EcucConfigurationClassAffection]:
        """
        Specifies whether changes on this parameter have some affection on other parameters.
        """
        return self.configurationClassAffection

    def setConfigurationClassAffection(self, value: Optional[EcucConfigurationClassAffection]) -> EcucCommonAttributes:
        """
        Specifies whether changes on this parameter have some affection on other parameters.
        A None value is a no-op and does not overwrite an existing configurationClassAffection.
        """
        if value is not None:
            self.configurationClassAffection = value
        return self

    def getImplementationConfigClasses(self) -> List[EcucImplementationConfigurationClass]:
        """
        Specifies in which ConfigurationClass this parameter or reference is available for which ConfigurationVariant. This aggregation is optional if the surrounding EcucModuleDef has the category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION then this aggregation is mandatory. Tags: xml.namePlural=IMPLEMENTATION-CONFIG-CLASSES
        """
        return self.implementationConfigClasses

    def addImplementationConfigClass(self, value: EcucImplementationConfigurationClass) -> EcucCommonAttributes:
        """
        Specifies in which ConfigurationClass this parameter or reference is available for which ConfigurationVariant. This aggregation is optional if the surrounding EcucModuleDef has the category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION then this aggregation is mandatory. Tags: xml.namePlural=IMPLEMENTATION-CONFIG-CLASSES
        A None value is a no-op.
        """
        if value is not None:
            self.implementationConfigClasses.append(value)
        return self

    def getMultiplicityConfigClasses(self) -> List[EcucMultiplicityConfigurationClass]:
        """
        Specifies in which MultiplicityConfigurationClass this parameter or reference is available in a particular ConfigurationVariant. This aggregation is optional if the surrounding EcucModuleDef has the Category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION, then this aggregation is mandatory. Tags: xml.namePlural=MULTIPLICITY-CONFIG-CLASSES
        """
        return self.multiplicityConfigClasses

    def addMultiplicityConfigClass(self, value: EcucMultiplicityConfigurationClass) -> EcucCommonAttributes:
        """
        Specifies in which MultiplicityConfigurationClass this parameter or reference is available in a particular ConfigurationVariant. This aggregation is optional if the surrounding EcucModuleDef has the Category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION, then this aggregation is mandatory. Tags: xml.namePlural=MULTIPLICITY-CONFIG-CLASSES
        A None value is a no-op.
        """
        if value is not None:
            self.multiplicityConfigClasses.append(value)
        return self

    def getOrigin(self) -> Optional[String]:
        """
        String specifying if this configuration parameter is an AUTOSAR standardized configuration parameter or if the parameter is hardware- or vendor-specific.
        """
        return self.origin

    def setOrigin(self, value: Optional[String]) -> EcucCommonAttributes:
        """
        String specifying if this configuration parameter is an AUTOSAR standardized configuration parameter or if the parameter is hardware- or vendor-specific.
        A None value is a no-op and does not overwrite an existing origin.
        """
        if value is not None:
            self.origin = value
        return self

    def getPostBuildVariantMultiplicity(self) -> Optional[Boolean]:
        """
        Indicates if a parameter or a reference may have different number of instances in different post-build variants (previously known as post-build selectable configuration sets). TRUE means yes, FALSE means no.
        """
        return self.postBuildVariantMultiplicity

    def setPostBuildVariantMultiplicity(self, value: Optional[Boolean]) -> EcucCommonAttributes:
        """
        Indicates if a parameter or a reference may have different number of instances in different post-build variants (previously known as post-build selectable configuration sets). TRUE means yes, FALSE means no.
        A None value is a no-op and does not overwrite an existing postBuildVariantMultiplicity.
        """
        if value is not None:
            self.postBuildVariantMultiplicity = value
        return self

    def getPostBuildVariantValue(self) -> Optional[Boolean]:
        """
        Indicates if a parameter or a reference may have different value in different post-build variants (previously known as post-build selectable configuration sets). TRUE means yes, FALSE means no.
        """
        return self.postBuildVariantValue

    def setPostBuildVariantValue(self, value: Optional[Boolean]) -> EcucCommonAttributes:
        """
        Indicates if a parameter or a reference may have different value in different post-build variants (previously known as post-build selectable configuration sets). TRUE means yes, FALSE means no.
        A None value is a no-op and does not overwrite an existing postBuildVariantValue.
        """
        if value is not None:
            self.postBuildVariantValue = value
        return self

    def getRequiresIndex(self) -> Optional[Boolean]:
        """
        Used to define whether the value element for this definition shall be provided with an index.
        """
        return self.requiresIndex

    def setRequiresIndex(self, value: Optional[Boolean]) -> EcucCommonAttributes:
        """
        Used to define whether the value element for this definition shall be provided with an index.
        A None value is a no-op and does not overwrite an existing requiresIndex.
        """
        if value is not None:
            self.requiresIndex = value
        return self

    def getValueConfigClasses(self) -> List[EcucValueConfigurationClass]:
        """
        Specifies in which ValueConfigurationClass this parameter or reference is available in a particular ConfigurationVariant. This aggregation is optional if the surrounding EcucModuleDef has the Category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION, then this aggregation is mandatory. Tags: xml.namePlural=VALUE-CONFIG-CLASSES
        """
        return self.valueConfigClasses

    def addValueConfigClass(self, value: EcucValueConfigurationClass) -> EcucCommonAttributes:
        """
        Specifies in which ValueConfigurationClass this parameter or reference is available in a particular ConfigurationVariant. This aggregation is optional if the surrounding EcucModuleDef has the Category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION, then this aggregation is mandatory. Tags: xml.namePlural=VALUE-CONFIG-CLASSES
        A None value is a no-op.
        """
        if value is not None:
            self.valueConfigClasses.append(value)
        return self


class EcucDerivationSpecification(ARObject):
    """Allows to define configuration items that are calculated based on the value of • other parameter values • elements (attributes/classes) defined in other AUTOSAR templates such as System template and SW component template"""

    # EcucDerivationSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.38, p.87
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCalculationFormula        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCalculationFormula        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getEcucQueries               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createEcucQuery              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getEcucQuery                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getInformalFormula           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setInformalFormula           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Definition of the formula used to calculate the value of the configuration element.
        self.calculationFormula: Optional[EcucParameterDerivationFormula] = None

        # Query to the ECU Configuration Description.
        self.ecucQueries: List[EcucQuery] = []

        # Informal description of the derivation used to calculate the value of the configuration element.
        self.informalFormula: Optional[MlFormula] = None

    def getCalculationFormula(self) -> Optional[EcucParameterDerivationFormula]:
        """
        Definition of the formula used to calculate the value of the configuration element.
        """
        return self.calculationFormula

    def setCalculationFormula(self, value: Optional[EcucParameterDerivationFormula]) -> EcucDerivationSpecification:
        """
        Definition of the formula used to calculate the value of the configuration element.
        A None value is a no-op.
        """
        if value is not None:
            self.calculationFormula = value
        return self

    def getEcucQueries(self) -> List[EcucQuery]:
        """
        Query to the ECU Configuration Description.
        """
        return self.ecucQueries

    def createEcucQuery(self, short_name: str) -> Optional[EcucQuery]:
        """
        Query to the ECU Configuration Description.
        """
        if short_name is None:
            return None
        for query in self.ecucQueries:
            if query.getShortName() == short_name:
                return query
        query = EcucQuery(self, short_name)
        self.ecucQueries.append(query)
        return query

    def getEcucQuery(self, short_name: str) -> Optional[EcucQuery]:
        """
        Gets the EcucQuery with the given short name, or None if not present.
        """
        for query in self.ecucQueries:
            if query.getShortName() == short_name:
                return query
        return None

    def getInformalFormula(self) -> Optional[MlFormula]:
        """
        Informal description of the derivation used to calculate the value of the configuration element.
        """
        return self.informalFormula

    def setInformalFormula(self, value: Optional[MlFormula]) -> EcucDerivationSpecification:
        """
        Informal description of the derivation used to calculate the value of the configuration element.
        A None value is a no-op.
        """
        if value is not None:
            self.informalFormula = value
        return self


class EcucParameterDef(EcucCommonAttributes, ABC):
    """Abstract class used to define the similarities of all ECU Configuration Parameter types defined as subclasses."""

    # EcucParameterDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.14, p.57
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDerivation         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDerivation         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSymbolicNameValue  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSymbolicNameValue  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getWithAuto           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setWithAuto           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is EcucParameterDef:
            raise TypeError("EcucParameterDef is an abstract class.")
        super().__init__(parent, short_name)

        # A derivation of a Configuration Parameter value can be specified by an informal Calculation Formula or by a formal language that can be used to specify the computational rules.
        self.derivation: Optional[EcucDerivationSpecification] = None

        # Specifies that this parameter's value is used, together with the aggregating container, to derive a symbolic name definition. See chapter "Representation of Symbolic Names" in Ecuc specification for more details.
        self.symbolicNameValue: Optional[Boolean] = None

        # Specifies whether it shall be allowed on the value side to specify this parameter value as "AUTO". If withAuto is "true" it shall be possible to set the "isAuto Value" attribute of the respective parameter to "true". This means that the actual value will not be considered during ECU Configuration but will be (re-)calculated by the code generator and stored in the value attribute afterwards. These implicit updated values might require a re-generation of other modules which reference these values. If withAuto is "false" it shall not be possible to set the "is AutoValue" attribute of the respective parameter to "true". If withAuto is not present the default is "false".
        self.withAuto: Optional[Boolean] = None

    def getDerivation(self) -> Optional[EcucDerivationSpecification]:
        """
        A derivation of a Configuration Parameter value can be specified by an informal Calculation Formula or by a formal language that can be used to specify the computational rules.
        """
        return self.derivation

    def setDerivation(self, value: Optional[EcucDerivationSpecification]) -> EcucParameterDef:
        """
        A derivation of a Configuration Parameter value can be specified by an informal Calculation Formula or by a formal language that can be used to specify the computational rules.
        A None value is a no-op and does not overwrite an existing derivation.
        """
        if value is not None:
            self.derivation = value
        return self

    def getSymbolicNameValue(self) -> Optional[Boolean]:
        """
        Specifies that this parameter's value is used, together with the aggregating container, to derive a symbolic name definition. See chapter "Representation of Symbolic Names" in Ecuc specification for more details.
        """
        return self.symbolicNameValue

    def setSymbolicNameValue(self, value: Optional[Boolean]) -> EcucParameterDef:
        """
        Specifies that this parameter's value is used, together with the aggregating container, to derive a symbolic name definition. See chapter "Representation of Symbolic Names" in Ecuc specification for more details.
        A None value is a no-op and does not overwrite an existing symbolicNameValue.
        """
        if value is not None:
            self.symbolicNameValue = value
        return self

    def getWithAuto(self) -> Optional[Boolean]:
        """
        Specifies whether it shall be allowed on the value side to specify this parameter value as "AUTO". If withAuto is "true" it shall be possible to set the "isAuto Value" attribute of the respective parameter to "true". This means that the actual value will not be considered during ECU Configuration but will be (re-)calculated by the code generator and stored in the value attribute afterwards. These implicit updated values might require a re-generation of other modules which reference these values. If withAuto is "false" it shall not be possible to set the "is AutoValue" attribute of the respective parameter to "true". If withAuto is not present the default is "false".
        """
        return self.withAuto

    def setWithAuto(self, value: Optional[Boolean]) -> EcucParameterDef:
        """
        Specifies whether it shall be allowed on the value side to specify this parameter value as "AUTO". If withAuto is "true" it shall be possible to set the "isAuto Value" attribute of the respective parameter to "true". This means that the actual value will not be considered during ECU Configuration but will be (re-)calculated by the code generator and stored in the value attribute afterwards. These implicit updated values might require a re-generation of other modules which reference these values. If withAuto is "false" it shall not be possible to set the "is AutoValue" attribute of the respective parameter to "true". If withAuto is not present the default is "false".
        A None value is a no-op and does not overwrite an existing withAuto.
        """
        if value is not None:
            self.withAuto = value
        return self


class EcucBooleanParamDef(EcucParameterDef):
    """
    Configuration parameter type for Boolean. Allowed values are true and false.
    """

    # EcucBooleanParamDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.15, p.58
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDefaultValue [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDefaultValue [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Default value of the boolean configuration parameter. atpVariation: [RS_ECUC_00083] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        self.defaultValue: Optional[Boolean] = None

    def getDefaultValue(self) -> Optional[Boolean]:
        """
        Default value of the boolean configuration parameter. atpVariation: [RS_ECUC_00083] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        """
        return self.defaultValue

    def setDefaultValue(self, value: Optional[Boolean]) -> EcucBooleanParamDef:
        """
        Default value of the boolean configuration parameter. atpVariation: [RS_ECUC_00083] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        A None value is a no-op and does not overwrite an existing defaultValue.
        """
        if value is not None:
            self.defaultValue = value
        return self


class EcucAbstractReferenceDef(EcucCommonAttributes, ABC):
    """Common class to gather the attributes for the definition of references."""

    # EcucAbstractReferenceDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.26, p.71
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getWithAuto                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setWithAuto                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is EcucAbstractReferenceDef:
            raise TypeError("Cannot instantiate abstract class EcucAbstractReferenceDef")

        super().__init__(parent, short_name)

        # Specifies whether it shall be allowed on the value side to specify this reference value as "AUTO". If withAuto is "true" it shall be possible to set the "isAuto Value" attribute of the respective reference to "true". This means that the actual value will not be considered during ECU Configuration but will be (re-)calculated by the code generator and stored in the value attribute afterwards. These implicit updated values might require a re-generation of other modules which reference these values. If withAuto is "false" it shall not be possible to set the "is AutoValue" attribute of the respective reference to "true". If withAuto is not present the default is "false".
        self.withAuto: Optional[Boolean] = None

    def getWithAuto(self) -> Optional[Boolean]:
        """
        Specifies whether it shall be allowed on the value side to specify this reference value as "AUTO". If withAuto is "true" it shall be possible to set the "isAuto Value" attribute of the respective reference to "true". This means that the actual value will not be considered during ECU Configuration but will be (re-)calculated by the code generator and stored in the value attribute afterwards. These implicit updated values might require a re-generation of other modules which reference these values. If withAuto is "false" it shall not be possible to set the "is AutoValue" attribute of the respective reference to "true". If withAuto is not present the default is "false".
        """
        return self.withAuto

    def setWithAuto(self, value: Optional[Boolean]) -> EcucAbstractReferenceDef:
        """
        Specifies whether it shall be allowed on the value side to specify this reference value as "AUTO". If withAuto is "true" it shall be possible to set the "isAuto Value" attribute of the respective reference to "true". This means that the actual value will not be considered during ECU Configuration but will be (re-)calculated by the code generator and stored in the value attribute afterwards. These implicit updated values might require a re-generation of other modules which reference these values. If withAuto is "false" it shall not be possible to set the "is AutoValue" attribute of the respective reference to "true". If withAuto is not present the default is "false".
        A None value is a no-op and does not overwrite an existing withAuto.
        """
        if value is not None:
            self.withAuto = value
        return self


class EcucAbstractInternalReferenceDef(EcucAbstractReferenceDef, ABC):
    """Common abstract class to gather attributes for internal references (where the destination is located in the Ecu Configuration Description)."""

    # EcucAbstractInternalReferenceDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.27, p.72
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getRequiresSymbolicNameValue [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRequiresSymbolicNameValue [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is EcucAbstractInternalReferenceDef:
            raise TypeError("Cannot instantiate abstract class EcucAbstractInternalReferenceDef")
        super().__init__(parent, short_name)

        # If this attribute is set to true the implementation of the reference is done using a Symbolic Name defined by the referenced container according to TPS_ECUC_02108.
        self.requiresSymbolicNameValue: Optional[Boolean] = None

    def getRequiresSymbolicNameValue(self) -> Optional[Boolean]:
        """
        If this attribute is set to true the implementation of the reference is done using a Symbolic Name defined by the referenced container according to TPS_ECUC_02108.
        """
        return self.requiresSymbolicNameValue

    def setRequiresSymbolicNameValue(self, value: Optional[Boolean]) -> EcucAbstractInternalReferenceDef:
        """
        If this attribute is set to true the implementation of the reference is done using a Symbolic Name defined by the referenced container according to TPS_ECUC_02108.
        A None value is a no-op and does not overwrite an existing requiresSymbolicNameValue.
        """
        if value is not None:
            self.requiresSymbolicNameValue = value
        return self


class EcucAbstractExternalReferenceDef(EcucAbstractReferenceDef, ABC):
    """Common abstract class to gather attributes for external references (where the destination is not located in the ECU Configuration Description but in an another AUTOSAR Template)."""

    # EcucAbstractExternalReferenceDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.28, p.72
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is EcucAbstractExternalReferenceDef:
            raise TypeError("Cannot instantiate abstract class EcucAbstractExternalReferenceDef")

        super().__init__(parent, short_name)


class EcucSymbolicNameReferenceDef(EcucAbstractInternalReferenceDef):
    """
    This meta-class specifies that the implementation of the reference is done using a symbolic name defined by the referenced Container's shortName.
    """

    # EcucSymbolicNameReferenceDef method parity checklist:
    # Spec: R4.3.1/AUTOSAR_TPS_ECUConfiguration.pdf, Table 2.34, p.83
    # Spec verified: R4.3.1
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1
    # [x] getDestinationRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
    # [x] setDestinationRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Exactly one reference to a parameter container is allowed as destination. Stereotypes: atpUriDef
        self.destinationRef: Optional[RefType] = None

    def getDestinationRef(self) -> Optional[RefType]:
        """
        Exactly one reference to a parameter container is allowed as destination. Stereotypes: atpUriDef

        Returns:
            The destination reference, or None if not set
        """
        return self.destinationRef

    def setDestinationRef(self, value: Optional[RefType]) -> EcucSymbolicNameReferenceDef:
        """
        Exactly one reference to a parameter container is allowed as destination. Stereotypes: atpUriDef

        Args:
            value: The destination reference to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.destinationRef = value
        return self


class EcucChoiceReferenceDef(EcucAbstractInternalReferenceDef):
    """Specify alternative references where in the ECU Configuration description only one of the specified references will actually be used."""

    # EcucChoiceReferenceDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.30, p.74
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDestinationRefs           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addDestinationRef            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # All the possible parameter containers for the reference are specified. Stereotypes: atpUriDef
        self.destinationRefs: List[RefType] = []

    def getDestinationRefs(self) -> List[RefType]:
        """
        All the possible parameter containers for the reference are specified. Stereotypes: atpUriDef
        """
        return self.destinationRefs

    def addDestinationRef(self, value: RefType) -> EcucChoiceReferenceDef:
        """
        All the possible parameter containers for the reference are specified. Stereotypes: atpUriDef
        A None value is a no-op and does not overwrite an existing destinationRefs.
        """
        if value is not None:
            self.destinationRefs.append(value)
        return self


class EcucReferenceDef(EcucAbstractInternalReferenceDef):
    """
    Specify references within the ECU Configuration Description between parameter containers.
    """

    # EcucReferenceDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.29, p.73
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDestinationRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDestinationRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Exactly one reference to a parameter container is allowed as destination. Stereotypes: atpUriDef
        self.destinationRef: Optional[RefType] = None

    def getDestinationRef(self) -> Optional[RefType]:
        """
        Exactly one reference to a parameter container is allowed as destination. Stereotypes: atpUriDef

        Returns:
            The destination reference, or None if not set
        """
        return self.destinationRef

    def setDestinationRef(self, value: Optional[RefType]) -> EcucReferenceDef:
        """
        Exactly one reference to a parameter container is allowed as destination. Stereotypes: atpUriDef

        Args:
            value: The destination reference to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.destinationRef = value
        return self


class EcucUriReferenceDef(EcucAbstractInternalReferenceDef):
    """
    Definition of reference with a destination that is specified via a destinationUri. With such a reference it is possible to define a reference to a EcucContainerDef in a different module independent from the concrete definition of the target container.
    """

    # EcucUriReferenceDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.33, p.81
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDestinationUriRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDestinationUriRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # Aggregated by dispatch: reader readEcucContainerDefReferences +
    # readEcucDestinationUriPolicyReferences ECUC-URI-REFERENCE-DEF branches +
    # writer isinstance branches both present; createEcucUriReferenceDef
    # factory added on EcucParamConfContainerDef.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Any EcucContainerDef with a destinationUri that is identical to the destinationUri that is referenced here defines a valid target. Stereotypes: atpUriDef
        self.destinationUriRef: Optional[RefType] = None

    def getDestinationUriRef(self) -> Optional[RefType]:
        """
        Any EcucContainerDef with a destinationUri that is identical to the destinationUri that is referenced here defines a valid target. Stereotypes: atpUriDef

        Returns:
            The destination URI reference, or None if not set
        """
        return self.destinationUriRef

    def setDestinationUriRef(self, value: Optional[RefType]) -> EcucUriReferenceDef:
        """
        Any EcucContainerDef with a destinationUri that is identical to the destinationUri that is referenced here defines a valid target. Stereotypes: atpUriDef

        Args:
            value: The destination URI reference to set

        Returns:
            self for method chaining
        """
        if value is not None:
            self.destinationUriRef = value
        return self


class EcucForeignReferenceDef(EcucAbstractExternalReferenceDef):
    """
    Specify a reference to an XML description of an entity described in another AUTOSAR template.

    [TPS_ECUC_02041] EcucForeignReferenceDef properties To be able to reference to descriptions of other AUTOSAR templates the parameter definition EcucForeignReferenceDef is used. With the attribute destinationType the type of the referenced entity has to be specified.

    [TPS_ECUC_02042] Specification of the destinationType in a EcucForeignReferenceDef Since the AUTOSAR Schema generator rules require the class names of all Referrables to be unique within the AUTOSAR 'M2:: AUTOSAR Templates' metamodel, it is sufficient to provide only the actual class name of the referenced class in the destinationType, as shown in example 2.20.

    [TPS_ECUC_06088] Specification of the destinationType format in a EcucForeignReferenceDef The string entered as destinationType shall have the name of a M2 class defined in the metamodel [8] under 'M2:: AUTOSAR Templates' as it is represented in the XML-Schema [10] and the referenced class needs to be derived (directly or indirectly) from Referrable. In the generated Parameter Definition XML file [7] the XML-Schema name shall be used.
    """

    # EcucForeignReferenceDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.31, p.75
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDestinationType  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDestinationType  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # Aggregated by dispatch: reader ECUC-FOREIGN-REFERENCE-DEF branches
    # (EcucParamConfContainerDef REFERENCES + EcucDestinationUriPolicy
    # REFERENCES) + writer isinstance branches both present;
    # createEcucForeignReferenceDef factory added on EcucParamConfContainerDef.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The type in the AUTOSAR Metamodel to which instance this reference is allowed to point to.
        self.destinationType: Optional[String] = None

    def getDestinationType(self) -> Optional[String]:
        """
        The type in the AUTOSAR Metamodel to which instance this reference is allowed to point to.
        """
        return self.destinationType

    def setDestinationType(self, value: Optional[String]) -> EcucForeignReferenceDef:
        """
        The type in the AUTOSAR Metamodel to which instance this reference is allowed to point to.
        A None value is a no-op and does not overwrite an existing destinationType.
        """
        if value is not None:
            self.destinationType = value
        return self


class EcucInstanceReferenceDef(EcucAbstractExternalReferenceDef):
    """Specify a reference to an XML description of an entity described in another AUTOSAR template using the INSTANCE REFERENCE semantics."""

    # EcucInstanceReferenceDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.32, p.77
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDestinationContext        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDestinationContext        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDestinationType           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDestinationType           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The context in the AUTOSAR Metamodel to which' this reference is allowed to point to.
        self.destinationContext: Optional[String] = None

        # The type in the AUTOSAR Metamodel to which' instance this reference is allowed to point to.
        self.destinationType: Optional[String] = None

    def getDestinationContext(self) -> Optional[String]:
        """
        The context in the AUTOSAR Metamodel to which' this reference is allowed to point to.
        """
        return self.destinationContext

    def setDestinationContext(self, value: Optional[String]) -> EcucInstanceReferenceDef:
        """
        The context in the AUTOSAR Metamodel to which' this reference is allowed to point to.
        A None value is a no-op and does not overwrite an existing destinationContext.
        """
        if value is not None:
            self.destinationContext = value
        return self

    def getDestinationType(self) -> Optional[String]:
        """
        The type in the AUTOSAR Metamodel to which' instance this reference is allowed to point to.
        """
        return self.destinationType

    def setDestinationType(self, value: Optional[String]) -> EcucInstanceReferenceDef:
        """
        The type in the AUTOSAR Metamodel to which' instance this reference is allowed to point to.
        A None value is a no-op and does not overwrite an existing destinationType.
        """
        if value is not None:
            self.destinationType = value
        return self


class EcucAbstractStringParamDef(EcucParameterDef, ABC):
    """
    Abstract class that is used to collect the common properties for StringParamDefs, LinkerSymbolDef, FunctionNameDef and MultilineStringParamDefs. atpVariation: [RS_ECUC_00083] Tags: vh.latestBindingTime=codeGenerationTime
    """

    # EcucAbstractStringParamDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.18, p.63
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDefaultValue      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDefaultValue      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaxLength         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxLength         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMinLength         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMinLength         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRegularExpression [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRegularExpression [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is EcucAbstractStringParamDef:
            raise TypeError("Cannot instantiate abstract class EcucAbstractStringParamDef")

        super().__init__(parent, short_name)

        # Default value of the string configuration parameter.
        self.defaultValue: Optional[VerbatimString] = None

        # Max length allowed for this string.
        self.maxLength: Optional[PositiveInteger] = None

        # Min length allowed for this string.
        self.minLength: Optional[PositiveInteger] = None

        # This represents the regular expression which shall be used to validate the string parameter value.
        self.regularExpression: Optional[RegularExpression] = None

    def getDefaultValue(self) -> Optional[VerbatimString]:
        """
        Default value of the string configuration parameter.
        """
        return self.defaultValue

    def setDefaultValue(self, value: Optional[VerbatimString]) -> EcucAbstractStringParamDef:
        """
        Default value of the string configuration parameter.

        A None value is a no-op and does not overwrite an existing defaultValue.
        """
        if value is not None:
            self.defaultValue = value
        return self

    def getMaxLength(self) -> Optional[PositiveInteger]:
        """
        Max length allowed for this string.
        """
        return self.maxLength

    def setMaxLength(self, value: Optional[PositiveInteger]) -> EcucAbstractStringParamDef:
        """
        Max length allowed for this string.

        A None value is a no-op and does not overwrite an existing maxLength.
        """
        if value is not None:
            self.maxLength = value
        return self

    def getMinLength(self) -> Optional[PositiveInteger]:
        """
        Min length allowed for this string.
        """
        return self.minLength

    def setMinLength(self, value: Optional[PositiveInteger]) -> EcucAbstractStringParamDef:
        """
        Min length allowed for this string.

        A None value is a no-op and does not overwrite an existing minLength.
        """
        if value is not None:
            self.minLength = value
        return self

    def getRegularExpression(self) -> Optional[RegularExpression]:
        """
        This represents the regular expression which shall be used to validate the string parameter value.
        """
        return self.regularExpression

    def setRegularExpression(self, value: Optional[RegularExpression]) -> EcucAbstractStringParamDef:
        """
        This represents the regular expression which shall be used to validate the string parameter value.

        A None value is a no-op and does not overwrite an existing regularExpression.
        """
        if value is not None:
            self.regularExpression = value
        return self


class EcucStringParamDef(EcucAbstractStringParamDef):
    """Configuration parameter type for String."""

    # EcucStringParamDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.19, p.64
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class EcucFunctionNameDef(EcucAbstractStringParamDef):
    """Configuration parameter type for Function Names like those used to specify callback functions."""

    # EcucFunctionNameDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.22, p.65
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class EcucIntegerParamDef(EcucParameterDef):
    """Configuration parameter type for Integer."""

    # EcucIntegerParamDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.16, p.60
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDefaultValue [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDefaultValue [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMax          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMax          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMin          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMin          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Default value of the integer configuration parameter. atpVariation: [RS_ECUC_00083] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        self.defaultValue: Optional[UnlimitedInteger] = None

        # Max value allowed for the parameter defined. atpVariation: [RS_ECUC_00084] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        self.max: Optional[UnlimitedInteger] = None

        # Min value allowed for the parameter defined. atpVariation: [RS_ECUC_00084] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        self.min: Optional[UnlimitedInteger] = None

    def getDefaultValue(self) -> Optional[UnlimitedInteger]:
        """Default value of the integer configuration parameter. atpVariation: [RS_ECUC_00083] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime"""
        return self.defaultValue

    def setDefaultValue(self, value: Optional[UnlimitedInteger]) -> EcucIntegerParamDef:
        """
        Default value of the integer configuration parameter. atpVariation: [RS_ECUC_00083] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        A None value is a no-op and does not overwrite an existing defaultValue.
        """
        if value is not None:
            self.defaultValue = value
        return self

    def getMax(self) -> Optional[UnlimitedInteger]:
        """Max value allowed for the parameter defined. atpVariation: [RS_ECUC_00084] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime"""
        return self.max

    def setMax(self, value: Optional[UnlimitedInteger]) -> EcucIntegerParamDef:
        """
        Max value allowed for the parameter defined. atpVariation: [RS_ECUC_00084] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        A None value is a no-op and does not overwrite an existing max.
        """
        if value is not None:
            self.max = value
        return self

    def getMin(self) -> Optional[UnlimitedInteger]:
        """Min value allowed for the parameter defined. atpVariation: [RS_ECUC_00084] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime"""
        return self.min

    def setMin(self, value: Optional[UnlimitedInteger]) -> EcucIntegerParamDef:
        """
        Min value allowed for the parameter defined. atpVariation: [RS_ECUC_00084] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        A None value is a no-op and does not overwrite an existing min.
        """
        if value is not None:
            self.min = value
        return self


class EcucEnumerationLiteralDef(Identifiable):
    """Configuration parameter type for enumeration literals definition."""

    # EcucEnumerationLiteralDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.24, p.67
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEcucCond                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEcucCond                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getOrigin                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setOrigin                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # If it evaluates to true the literal definition shall be processed as specified. Otherwise the literal definition shall be ignored.
        self.ecucCond: Optional[EcucConditionSpecification] = None

        # String specifying if this literal is an AUTOSAR standardized literal or if the literal is vendor-specific.
        self.origin: Optional[String] = None

    def getEcucCond(self) -> Optional[EcucConditionSpecification]:
        """If it evaluates to true the literal definition shall be processed as specified. Otherwise the literal definition shall be ignored."""
        return self.ecucCond

    def setEcucCond(self, value: Optional[EcucConditionSpecification]) -> EcucEnumerationLiteralDef:
        """
        If it evaluates to true the literal definition shall be processed as specified. Otherwise the literal definition shall be ignored.
        A None value is a no-op and does not overwrite an existing ecucCond.
        """
        if value is not None:
            self.ecucCond = value
        return self

    def getOrigin(self) -> Optional[String]:
        """String specifying if this literal is an AUTOSAR standardized literal or if the literal is vendor-specific."""
        return self.origin

    def setOrigin(self, value: Optional[String]) -> EcucEnumerationLiteralDef:
        """
        String specifying if this literal is an AUTOSAR standardized literal or if the literal is vendor-specific.
        A None value is a no-op and does not overwrite an existing origin.
        """
        if value is not None:
            self.origin = value
        return self


class EcucEnumerationParamDef(EcucParameterDef):
    """Configuration parameter type for Enumeration."""

    # EcucEnumerationParamDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.23, p.66
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDefaultValue              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDefaultValue              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getLiterals                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createLiteral                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Default value of the enumeration configuration parameter. This string needs to be one of the literals specified for this enumeration.
        self.defaultValue: Optional[Identifier] = None

        # Aggregation on the literals used to define this enumeration parameter. This aggregation is optional if the surrounding EcucModuleDef has the category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION then this aggregation is mandatory. Stereotypes: atpSplitable Tags: atp.Splitkey=literal.shortName
        self.literals: List[EcucEnumerationLiteralDef] = []

    def getDefaultValue(self) -> Optional[Identifier]:
        """
        Default value of the enumeration configuration parameter. This string needs to be one of the literals specified for this enumeration.
        """
        return self.defaultValue

    def setDefaultValue(self, value: Optional[Identifier]) -> EcucEnumerationParamDef:
        """
        Default value of the enumeration configuration parameter. This string needs to be one of the literals specified for this enumeration.
        A None value is a no-op and does not overwrite an existing defaultValue.
        """
        if value is not None:
            self.defaultValue = value
        return self

    def getLiterals(self) -> List[EcucEnumerationLiteralDef]:
        """
        Aggregation on the literals used to define this enumeration parameter. This aggregation is optional if the surrounding EcucModuleDef has the category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION then this aggregation is mandatory. Stereotypes: atpSplitable Tags: atp.Splitkey=literal.shortName
        """
        return self.literals

    def createLiteral(self, short_name: str) -> EcucEnumerationLiteralDef:
        """
        Aggregation on the literals used to define this enumeration parameter. This aggregation is optional if the surrounding EcucModuleDef has the category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION then this aggregation is mandatory. Stereotypes: atpSplitable Tags: atp.Splitkey=literal.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucEnumerationLiteralDef):
            literal = EcucEnumerationLiteralDef(self, short_name)
            self.addReferrableElement(literal)
            self.literals.append(literal)
        return cast(EcucEnumerationLiteralDef, self.getReferrableElement(short_name, EcucEnumerationLiteralDef))


class EcucFloatParamDef(EcucParameterDef):
    """
    Configuration parameter type for Float.
    """

    # EcucFloatParamDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.17, p.62
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDefaultValue [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDefaultValue [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMax          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMax          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMin          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMin          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Default value of the float configuration parameter. atpVariation: [RS_ECUC_00083] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        self.defaultValue: Optional[Float] = None

        # Max value allowed for the parameter defined. atpVariation: [RS_ECUC_00084] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        self.max: Optional[Limit] = None

        # Min value allowed for the parameter defined. atpVariation: [RS_ECUC_00084] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        self.min: Optional[Limit] = None

    def getDefaultValue(self) -> Optional[Float]:
        """
        Default value of the float configuration parameter. atpVariation: [RS_ECUC_00083] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        """
        return self.defaultValue

    def setDefaultValue(self, value: Optional[Float]) -> EcucFloatParamDef:
        """
        Default value of the float configuration parameter. atpVariation: [RS_ECUC_00083] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        A None value is a no-op and does not overwrite an existing defaultValue.
        """
        if value is not None:
            self.defaultValue = value
        return self

    def getMax(self) -> Optional[Limit]:
        """
        Max value allowed for the parameter defined. atpVariation: [RS_ECUC_00084] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        """
        return self.max

    def setMax(self, value: Optional[Limit]) -> EcucFloatParamDef:
        """
        Max value allowed for the parameter defined. atpVariation: [RS_ECUC_00084] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        A None value is a no-op and does not overwrite an existing max.
        """
        if value is not None:
            self.max = value
        return self

    def getMin(self) -> Optional[Limit]:
        """
        Min value allowed for the parameter defined. atpVariation: [RS_ECUC_00084] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        """
        return self.min

    def setMin(self, value: Optional[Limit]) -> EcucFloatParamDef:
        """
        Min value allowed for the parameter defined. atpVariation: [RS_ECUC_00084] Stereotypes: atpVariation Tags: vh.latestBindingTime=codeGenerationTime
        A None value is a no-op and does not overwrite an existing min.
        """
        if value is not None:
            self.min = value
        return self


class EcucChoiceContainerDef(EcucContainerDef):
    """Used to define configuration containers that provide a choice between several EcucParamConfContainerDef. But in the actual ECU Configuration Values only one instance from the choice list will be present."""

    # EcucChoiceContainerDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.5, p.41
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                         [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getChoices                       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createEcucParamConfContainerDef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # The choices available in a EcucChoiceContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=choice.shortName
        self.choices: List[EcucParamConfContainerDef] = []

    def getChoices(self) -> List[EcucParamConfContainerDef]:
        """
        The choices available in a EcucChoiceContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=choice.shortName
        """
        return self.choices

    def createEcucParamConfContainerDef(self, short_name: str) -> EcucParamConfContainerDef:
        """
        The choices available in a EcucChoiceContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=choice.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucParamConfContainerDef):
            choice = EcucParamConfContainerDef(self, short_name)
            self.addReferrableElement(choice)
            self.choices.append(choice)
        return cast(EcucParamConfContainerDef, self.getReferrableElement(short_name, EcucParamConfContainerDef))


class EcucParamConfContainerDef(EcucContainerDef):
    """Used to define configuration containers that can hierarchically contain other containers and/or parameter definitions."""

    # EcucParamConfContainerDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.4, p.39
    # Spec: R4.1.3/AUTOSAR_TPS_ECUConfiguration.pdf, Table 2.5, p.38 (R4.1.3)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getMultipleConfigurationContainer  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setMultipleConfigurationContainer  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getParameters                      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createEcucAddInfoParamDef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucBooleanParamDef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucStringParamDef           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucIntegerParamDef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucFloatParamDef            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucEnumerationParamDef      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucFunctionNameDef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucMultilineStringParamDef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucLinkerSymbolDef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getReferences                      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createEcucSymbolicNameReferenceDef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucReferenceDef             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucUriReferenceDef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucChoiceReferenceDef       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucInstanceReferenceDef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucForeignReferenceDef      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSubContainers                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createEcucChoiceContainerDef       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucParamConfContainerDef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Specifies whether this container is used to define multiple configuration sets. Only one container in the whole EcucModuleDef shall have this enabled.
        self.multipleConfigurationContainer: Optional[Boolean] = None

        # The parameters defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=parameter.shortName
        self.parameters: List[EcucParameterDef] = []

        # The references defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=reference.shortName
        self.references: List[EcucAbstractReferenceDef] = []

        # The containers defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=subContainer.shortName
        self.subContainers: List[EcucContainerDef] = []

    def getMultipleConfigurationContainer(self) -> Optional[Boolean]:
        """
        Specifies whether this container is used to define multiple configuration sets. Only one container in the whole EcucModuleDef shall have this enabled.
        """
        return self.multipleConfigurationContainer

    def setMultipleConfigurationContainer(self, value: Optional[Boolean]) -> EcucParamConfContainerDef:
        """
        Specifies whether this container is used to define multiple configuration sets. Only one container in the whole EcucModuleDef shall have this enabled.
        A None value is a no-op and does not overwrite an existing multipleConfigurationContainer.
        """
        if value is not None:
            self.multipleConfigurationContainer = value
        return self

    def getParameters(self) -> List[EcucParameterDef]:
        """
        The parameters defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=parameter.shortName
        """
        return self.parameters

    def createEcucAddInfoParamDef(self, short_name: str) -> EcucAddInfoParamDef:
        """
        The parameters defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=parameter.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucAddInfoParamDef):
            param = EcucAddInfoParamDef(self, short_name)
            self.addReferrableElement(param)
            self.parameters.append(param)
        return cast(EcucAddInfoParamDef, self.getReferrableElement(short_name, EcucAddInfoParamDef))

    def createEcucBooleanParamDef(self, short_name: str) -> EcucBooleanParamDef:
        """
        The parameters defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=parameter.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucBooleanParamDef):
            param = EcucBooleanParamDef(self, short_name)
            self.addReferrableElement(param)
            self.parameters.append(param)
        return cast(EcucBooleanParamDef, self.getReferrableElement(short_name, EcucBooleanParamDef))

    def createEcucStringParamDef(self, short_name: str) -> EcucStringParamDef:
        """
        The parameters defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=parameter.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucStringParamDef):
            param = EcucStringParamDef(self, short_name)
            self.addReferrableElement(param)
            self.parameters.append(param)
        return cast(EcucStringParamDef, self.getReferrableElement(short_name, EcucStringParamDef))

    def createEcucIntegerParamDef(self, short_name: str) -> EcucIntegerParamDef:
        """
        The parameters defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=parameter.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucIntegerParamDef):
            param = EcucIntegerParamDef(self, short_name)
            self.addReferrableElement(param)
            self.parameters.append(param)
        return cast(EcucIntegerParamDef, self.getReferrableElement(short_name, EcucIntegerParamDef))

    def createEcucFloatParamDef(self, short_name: str) -> EcucFloatParamDef:
        """
        The parameters defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=parameter.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucFloatParamDef):
            param = EcucFloatParamDef(self, short_name)
            self.addReferrableElement(param)
            self.parameters.append(param)
        return cast(EcucFloatParamDef, self.getReferrableElement(short_name, EcucFloatParamDef))

    def createEcucEnumerationParamDef(self, short_name: str) -> EcucEnumerationParamDef:
        """
        The parameters defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=parameter.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucEnumerationParamDef):
            param = EcucEnumerationParamDef(self, short_name)
            self.addReferrableElement(param)
            self.parameters.append(param)
        return cast(EcucEnumerationParamDef, self.getReferrableElement(short_name, EcucEnumerationParamDef))

    def createEcucFunctionNameDef(self, short_name: str) -> EcucFunctionNameDef:
        """
        The parameters defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=parameter.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucFunctionNameDef):
            ref = EcucFunctionNameDef(self, short_name)
            self.addReferrableElement(ref)
            self.parameters.append(ref)
        return cast(EcucFunctionNameDef, self.getReferrableElement(short_name, EcucFunctionNameDef))

    def createEcucMultilineStringParamDef(self, short_name: str) -> EcucMultilineStringParamDef:
        """
        The parameters defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=parameter.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucMultilineStringParamDef):
            param = EcucMultilineStringParamDef(self, short_name)
            self.addReferrableElement(param)
            self.parameters.append(param)
        return cast(EcucMultilineStringParamDef, self.getReferrableElement(short_name, EcucMultilineStringParamDef))

    def createEcucLinkerSymbolDef(self, short_name: str) -> EcucLinkerSymbolDef:
        """
        The parameters defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=parameter.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucLinkerSymbolDef):
            param = EcucLinkerSymbolDef(self, short_name)
            self.addReferrableElement(param)
            self.parameters.append(param)
        return cast(EcucLinkerSymbolDef, self.getReferrableElement(short_name, EcucLinkerSymbolDef))

    def getReferences(self) -> List[EcucAbstractReferenceDef]:
        """
        The references defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=reference.shortName
        """
        return self.references

    def createEcucSymbolicNameReferenceDef(self, short_name: str) -> EcucSymbolicNameReferenceDef:
        """
        The references defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=reference.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucSymbolicNameReferenceDef):
            ref = EcucSymbolicNameReferenceDef(self, short_name)
            self.addReferrableElement(ref)
            self.references.append(ref)
        return cast(EcucSymbolicNameReferenceDef, self.getReferrableElement(short_name, EcucSymbolicNameReferenceDef))

    def createEcucReferenceDef(self, short_name: str) -> EcucReferenceDef:
        """
        The references defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=reference.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucReferenceDef):
            ref = EcucReferenceDef(self, short_name)
            self.addReferrableElement(ref)
            self.references.append(ref)
        return cast(EcucReferenceDef, self.getReferrableElement(short_name, EcucReferenceDef))

    def createEcucUriReferenceDef(self, short_name: str) -> EcucUriReferenceDef:
        """
        The references defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=reference.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucUriReferenceDef):
            ref = EcucUriReferenceDef(self, short_name)
            self.addReferrableElement(ref)
            self.references.append(ref)
        return cast(EcucUriReferenceDef, self.getReferrableElement(short_name, EcucUriReferenceDef))

    def createEcucChoiceReferenceDef(self, short_name: str) -> EcucChoiceReferenceDef:
        """
        The references defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=reference.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucChoiceReferenceDef):
            ref = EcucChoiceReferenceDef(self, short_name)
            self.addReferrableElement(ref)
            self.references.append(ref)
        return cast(EcucChoiceReferenceDef, self.getReferrableElement(short_name, EcucChoiceReferenceDef))

    def createEcucInstanceReferenceDef(self, short_name: str) -> EcucInstanceReferenceDef:
        """
        The references defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=reference.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucInstanceReferenceDef):
            ref = EcucInstanceReferenceDef(self, short_name)
            self.addReferrableElement(ref)
            self.references.append(ref)
        return cast(EcucInstanceReferenceDef, self.getReferrableElement(short_name, EcucInstanceReferenceDef))

    def createEcucForeignReferenceDef(self, short_name: str) -> EcucForeignReferenceDef:
        """
        The references defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=reference.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucForeignReferenceDef):
            ref = EcucForeignReferenceDef(self, short_name)
            self.addReferrableElement(ref)
            self.references.append(ref)
        return cast(EcucForeignReferenceDef, self.getReferrableElement(short_name, EcucForeignReferenceDef))

    def getSubContainers(self) -> List[EcucContainerDef]:
        """
        The containers defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=subContainer.shortName
        """
        return self.subContainers

    def createEcucChoiceContainerDef(self, short_name: str) -> EcucChoiceContainerDef:
        """
        The containers defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=subContainer.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucChoiceContainerDef):
            container = EcucChoiceContainerDef(self, short_name)
            self.addReferrableElement(container)
            self.subContainers.append(container)
        return cast(EcucChoiceContainerDef, self.getReferrableElement(short_name, EcucChoiceContainerDef))

    def createEcucParamConfContainerDef(self, short_name: str) -> EcucParamConfContainerDef:
        """
        The containers defined within the EcucParamConfContainerDef. Stereotypes: atpSplitable Tags: atp.Splitkey=subContainer.shortName
        """
        if not self.IsReferrableElementExists(short_name, EcucParamConfContainerDef):
            container = EcucParamConfContainerDef(self, short_name)
            self.addReferrableElement(container)
            self.subContainers.append(container)
        return cast(EcucParamConfContainerDef, self.getReferrableElement(short_name, EcucParamConfContainerDef))


class EcucAddInfoParamDef(EcucParameterDef):
    """Configuration Parameter Definition for the specification of formatted text in the ECU Configuration Parameter Description."""

    # EcucAddInfoParamDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.25, p.68
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class EcucConditionFormula(FormulaExpression):
    """
    This formula shall yield a boolean expression depending on ecuc queries. Note that the EcucCondition Formula is a mixed string. Therefore, the properties have the upper multiplicity 1.
    """

    # EcucConditionFormula method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.43, p.100
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEcucQueryRef              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEcucQueryRef              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getEcucQueryStringRef        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEcucQueryStringRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # The EcucQuery serves as a argument for the formula.
        self.ecucQueryRef: Optional[RefType] = None

        # This indicates that the referenced query shall return a string.
        self.ecucQueryStringRef: Optional[RefType] = None

    def getEcucQueryRef(self) -> Optional[RefType]:
        """
        The EcucQuery serves as a argument for the formula.
        """
        return self.ecucQueryRef

    def setEcucQueryRef(self, value: Optional[RefType]) -> EcucConditionFormula:
        """
        The EcucQuery serves as a argument for the formula.
        A None value is a no-op.
        """
        if value is not None:
            self.ecucQueryRef = value
        return self

    def getEcucQueryStringRef(self) -> Optional[RefType]:
        """
        This indicates that the referenced query shall return a string.
        """
        return self.ecucQueryStringRef

    def setEcucQueryStringRef(self, value: Optional[RefType]) -> EcucConditionFormula:
        """
        This indicates that the referenced query shall return a string.
        A None value is a no-op.
        """
        if value is not None:
            self.ecucQueryStringRef = value
        return self


class EcucDefinitionCollection(AtpBlueprintable):
    """This represents the anchor point of an ECU Configuration Parameter Definition within the AUTOSAR templates structure. Tags: atp.recommendedPackage=EcucDefinitionCollections"""

    # EcucDefinitionCollection method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.1, p.25
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getModuleRefs [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addModuleRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # References to the module definitions of individual software modules.
        self.moduleRefs: List[RefType] = []

    def getModuleRefs(self) -> List[RefType]:
        """
        References to the module definitions of individual software modules.
        """
        return self.moduleRefs

    def addModuleRef(self, value: Optional[RefType]) -> EcucDefinitionCollection:
        """
        References to the module definitions of individual software modules.
        A None value is a no-op.
        """
        if value is not None:
            self.moduleRefs.append(value)
        return self


class EcucDestinationUriDef(Identifiable):
    """Description of an EcucDestinationUriDef that is used as target of EcucUriReferenceDefs."""

    # EcucDestinationUriDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.35, p.82
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDestinationUriPolicy      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDestinationUriPolicy      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Description of the targeted EcucContainerDef.
        self.destinationUriPolicy: Optional[EcucDestinationUriPolicy] = None

    def getDestinationUriPolicy(self) -> Optional[EcucDestinationUriPolicy]:
        """
        Description of the targeted EcucContainerDef.
        """
        return self.destinationUriPolicy

    def setDestinationUriPolicy(self, value: Optional[EcucDestinationUriPolicy]) -> EcucDestinationUriDef:
        """
        Description of the targeted EcucContainerDef.
        A None value is a no-op and does not overwrite an existing destinationUriPolicy.
        """
        if value is not None:
            self.destinationUriPolicy = value
        return self


class EcucDestinationUriDefSet(AtpBlueprintable):
    """This class represents a list of EcucDestinationUriDefs. Tags: atp.recommendedPackage=EcucDestinationUriDefSets"""

    # EcucDestinationUriDefSet method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.34, p.82
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDestinationUriDefs        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createEcucDestinationUriDef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This is one particular EcucDestinationUriDef.
        self.destinationUriDefs: List[EcucDestinationUriDef] = []

    def getDestinationUriDefs(self) -> List[EcucDestinationUriDef]:
        """
        This is one particular EcucDestinationUriDef.
        """
        return self.destinationUriDefs

    def createEcucDestinationUriDef(self, short_name: str) -> EcucDestinationUriDef:
        """
        This is one particular EcucDestinationUriDef.
        """
        if not self.IsReferrableElementExists(short_name, EcucDestinationUriDef):
            uri_def = EcucDestinationUriDef(self, short_name)
            self.addReferrableElement(uri_def)
            self.destinationUriDefs.append(uri_def)
        return cast(EcucDestinationUriDef, self.getReferrableElement(short_name, EcucDestinationUriDef))


class EcucDestinationUriPolicy(ARObject):
    """The EcucDestinationUriPolicy describes the EcucContainerDef that will be targeted by EcucUriReferenceDefs. The type of the description is dependent of the destinationUriNestingContract attribute."""

    # EcucDestinationUriPolicy method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.36, p.83
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createEcucChoiceContainerDef      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucParamConfContainerDef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getContainers                     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getDestinationUriNestingContract  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDestinationUriNestingContract  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucAddInfoParamDef         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucBooleanParamDef         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucEnumerationParamDef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucFloatParamDef           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucFunctionNameDef         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucIntegerParamDef         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucLinkerSymbolDef         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucMultilineStringParamDef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucStringParamDef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getParameters                     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createEcucChoiceReferenceDef      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucForeignReferenceDef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucInstanceReferenceDef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucReferenceDef            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucSymbolicNameReferenceDef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucUriReferenceDef         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getReferences                     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()

        # Description of the targetContainer in case that the destinationUriNestingPolicy is set to targetContainer. In all other cases the subContainers of the target container are defined here.
        self.containers: List[EcucContainerDef] = []

        # This attribute defines how the referenced target EcucContainerDef is described.
        self.destinationUriNestingContract: Optional[EcucDestinationUriNestingContractEnum] = None

        # Description of parameters that are contained in the target container.
        self.parameters: List[EcucParameterDef] = []

        # Description of references that are contained in the target container.
        self.references: List[EcucAbstractReferenceDef] = []

    def createEcucChoiceContainerDef(self, short_name: str) -> EcucChoiceContainerDef:
        """
        Description of the targetContainer in case that the destinationUriNestingPolicy is set to targetContainer. In all other cases the subContainers of the target container are defined here.
        """
        for container in self.containers:
            if type(container) is EcucChoiceContainerDef and container.getShortName() == short_name:
                return container
        container = EcucChoiceContainerDef(self, short_name)
        self.containers.append(container)
        return container

    def createEcucParamConfContainerDef(self, short_name: str) -> EcucParamConfContainerDef:
        """
        Description of the targetContainer in case that the destinationUriNestingPolicy is set to targetContainer. In all other cases the subContainers of the target container are defined here.
        """
        for container in self.containers:
            if type(container) is EcucParamConfContainerDef and container.getShortName() == short_name:
                return container
        container = EcucParamConfContainerDef(self, short_name)
        self.containers.append(container)
        return container

    def getContainers(self) -> List[EcucContainerDef]:
        """
        Description of the targetContainer in case that the destinationUriNestingPolicy is set to targetContainer. In all other cases the subContainers of the target container are defined here.
        """
        return self.containers

    def getDestinationUriNestingContract(self) -> Optional[EcucDestinationUriNestingContractEnum]:
        """
        This attribute defines how the referenced target EcucContainerDef is described.
        """
        return self.destinationUriNestingContract

    def setDestinationUriNestingContract(self, value: Optional[EcucDestinationUriNestingContractEnum]) -> EcucDestinationUriPolicy:
        """
        This attribute defines how the referenced target EcucContainerDef is described.
        A None value is a no-op and does not overwrite an existing destinationUriNestingContract.
        """
        if value is not None:
            self.destinationUriNestingContract = value
        return self

    def createEcucAddInfoParamDef(self, short_name: str) -> EcucAddInfoParamDef:
        """
        Description of parameters that are contained in the target container.
        """
        for parameter in self.parameters:
            if type(parameter) is EcucAddInfoParamDef and parameter.getShortName() == short_name:
                return parameter
        parameter = EcucAddInfoParamDef(self, short_name)
        self.parameters.append(parameter)
        return parameter

    def createEcucBooleanParamDef(self, short_name: str) -> EcucBooleanParamDef:
        """
        Description of parameters that are contained in the target container.
        """
        for parameter in self.parameters:
            if type(parameter) is EcucBooleanParamDef and parameter.getShortName() == short_name:
                return parameter
        parameter = EcucBooleanParamDef(self, short_name)
        self.parameters.append(parameter)
        return parameter

    def createEcucEnumerationParamDef(self, short_name: str) -> EcucEnumerationParamDef:
        """
        Description of parameters that are contained in the target container.
        """
        for parameter in self.parameters:
            if type(parameter) is EcucEnumerationParamDef and parameter.getShortName() == short_name:
                return parameter
        parameter = EcucEnumerationParamDef(self, short_name)
        self.parameters.append(parameter)
        return parameter

    def createEcucFloatParamDef(self, short_name: str) -> EcucFloatParamDef:
        """
        Description of parameters that are contained in the target container.
        """
        for parameter in self.parameters:
            if type(parameter) is EcucFloatParamDef and parameter.getShortName() == short_name:
                return parameter
        parameter = EcucFloatParamDef(self, short_name)
        self.parameters.append(parameter)
        return parameter

    def createEcucFunctionNameDef(self, short_name: str) -> EcucFunctionNameDef:
        """
        Description of parameters that are contained in the target container.
        """
        for parameter in self.parameters:
            if type(parameter) is EcucFunctionNameDef and parameter.getShortName() == short_name:
                return parameter
        parameter = EcucFunctionNameDef(self, short_name)
        self.parameters.append(parameter)
        return parameter

    def createEcucIntegerParamDef(self, short_name: str) -> EcucIntegerParamDef:
        """
        Description of parameters that are contained in the target container.
        """
        for parameter in self.parameters:
            if type(parameter) is EcucIntegerParamDef and parameter.getShortName() == short_name:
                return parameter
        parameter = EcucIntegerParamDef(self, short_name)
        self.parameters.append(parameter)
        return parameter

    def createEcucLinkerSymbolDef(self, short_name: str) -> EcucLinkerSymbolDef:
        """
        Description of parameters that are contained in the target container.
        """
        for parameter in self.parameters:
            if type(parameter) is EcucLinkerSymbolDef and parameter.getShortName() == short_name:
                return parameter
        parameter = EcucLinkerSymbolDef(self, short_name)
        self.parameters.append(parameter)
        return parameter

    def createEcucMultilineStringParamDef(self, short_name: str) -> EcucMultilineStringParamDef:
        """
        Description of parameters that are contained in the target container.
        """
        for parameter in self.parameters:
            if type(parameter) is EcucMultilineStringParamDef and parameter.getShortName() == short_name:
                return parameter
        parameter = EcucMultilineStringParamDef(self, short_name)
        self.parameters.append(parameter)
        return parameter

    def createEcucStringParamDef(self, short_name: str) -> EcucStringParamDef:
        """
        Description of parameters that are contained in the target container.
        """
        for parameter in self.parameters:
            if type(parameter) is EcucStringParamDef and parameter.getShortName() == short_name:
                return parameter
        parameter = EcucStringParamDef(self, short_name)
        self.parameters.append(parameter)
        return parameter

    def getParameters(self) -> List[EcucParameterDef]:
        """
        Description of parameters that are contained in the target container.
        """
        return self.parameters

    def createEcucChoiceReferenceDef(self, short_name: str) -> EcucChoiceReferenceDef:
        """
        Description of references that are contained in the target container.
        """
        for reference in self.references:
            if type(reference) is EcucChoiceReferenceDef and reference.getShortName() == short_name:
                return reference
        reference = EcucChoiceReferenceDef(self, short_name)
        self.references.append(reference)
        return reference

    def createEcucForeignReferenceDef(self, short_name: str) -> EcucForeignReferenceDef:
        """
        Description of references that are contained in the target container.
        """
        for reference in self.references:
            if type(reference) is EcucForeignReferenceDef and reference.getShortName() == short_name:
                return reference
        reference = EcucForeignReferenceDef(self, short_name)
        self.references.append(reference)
        return reference

    def createEcucInstanceReferenceDef(self, short_name: str) -> EcucInstanceReferenceDef:
        """
        Description of references that are contained in the target container.
        """
        for reference in self.references:
            if type(reference) is EcucInstanceReferenceDef and reference.getShortName() == short_name:
                return reference
        reference = EcucInstanceReferenceDef(self, short_name)
        self.references.append(reference)
        return reference

    def createEcucReferenceDef(self, short_name: str) -> EcucReferenceDef:
        """
        Description of references that are contained in the target container.
        """
        for reference in self.references:
            if type(reference) is EcucReferenceDef and reference.getShortName() == short_name:
                return reference
        reference = EcucReferenceDef(self, short_name)
        self.references.append(reference)
        return reference

    def createEcucSymbolicNameReferenceDef(self, short_name: str) -> EcucSymbolicNameReferenceDef:
        """
        Description of references that are contained in the target container.
        """
        for reference in self.references:
            if type(reference) is EcucSymbolicNameReferenceDef and reference.getShortName() == short_name:
                return reference
        reference = EcucSymbolicNameReferenceDef(self, short_name)
        self.references.append(reference)
        return reference

    def createEcucUriReferenceDef(self, short_name: str) -> EcucUriReferenceDef:
        """
        Description of references that are contained in the target container.
        """
        for reference in self.references:
            if type(reference) is EcucUriReferenceDef and reference.getShortName() == short_name:
                return reference
        reference = EcucUriReferenceDef(self, short_name)
        self.references.append(reference)
        return reference

    def getReferences(self) -> List[EcucAbstractReferenceDef]:
        """
        Description of references that are contained in the target container.
        """
        return self.references


class EcucDestinationUriNestingContractEnum(AREnum):
    """
    EcucDestinationUriNestingContractEnum is used to determine what is qualified by the EcucDestinationUriPolicy.
    """

    # EcucDestinationUriNestingContractEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.37, p.83
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on consuming classes (Rules 0010-0011)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # EcucDestinationUriPolicy describes elements (subContainers, Parameters, References) that are directly owned by the target container. Tags: atp.EnumerationLiteralIndex=0
    LEAF_OF_TARGET_CONTAINER = "LEAF-OF-TARGET-CONTAINER"

    # EcucDestinationUriPolicy describes the target container of EcucUriReferenceDef. Tags: atp.EnumerationLiteralIndex=1
    TARGET_CONTAINER = "TARGET-CONTAINER"

    # EcucDestinationUriPolicy describes elements (subContainers, Parameters, References) of the target container which can be defined in arbitrary nested subContainer structure. Tags: atp.EnumerationLiteralIndex=2
    VERTEX_OF_TARGET_CONTAINER = "VERTEX-OF-TARGET-CONTAINER"

    def __init__(self):
        super().__init__(
            [
                EcucDestinationUriNestingContractEnum.LEAF_OF_TARGET_CONTAINER,
                EcucDestinationUriNestingContractEnum.TARGET_CONTAINER,
                EcucDestinationUriNestingContractEnum.VERTEX_OF_TARGET_CONTAINER,
            ]
        )


class EcucLinkerSymbolDef(EcucAbstractStringParamDef):
    """
    Configuration parameter type for Linker Symbol Names like those used to specify memory locations of variables and constants.

    [TPS_ECUC_02031] Restriction on the length of EcucLinkerSymbolDef values and defaultValue The restriction on the length of the default value and the value of a EcucLinkerSymbolDef is set to 255 characters.
    """

    # EcucLinkerSymbolDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.21, p.65
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class EcucMultilineStringParamDef(EcucAbstractStringParamDef):
    """Configuration parameter type for multiline Strings (including "carriage return")."""

    # EcucMultilineStringParamDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.20, p.64
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class EcucParameterDerivationFormula(FormulaExpression):
    """
    This formula is intended to specify how an ecu parameter can be derived from other information in the Autosar Templates.
    """

    # EcucParameterDerivationFormula method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.39, p.88
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEcucQueryRef              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEcucQueryRef              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getEcucQueryStringRef        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEcucQueryStringRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This is one particular EcucQuery used in the calculation formula.
        self.ecucQueryRef: Optional[RefType] = None

        # This indicates that the referenced query shall return a string.
        self.ecucQueryStringRef: Optional[RefType] = None

    def getEcucQueryRef(self) -> Optional[RefType]:
        """
        This is one particular EcucQuery used in the calculation formula.
        """
        return self.ecucQueryRef

    def setEcucQueryRef(self, value: Optional[RefType]) -> EcucParameterDerivationFormula:
        """
        This is one particular EcucQuery used in the calculation formula.
        A None value is a no-op.
        """
        if value is not None:
            self.ecucQueryRef = value
        return self

    def getEcucQueryStringRef(self) -> Optional[RefType]:
        """
        This indicates that the referenced query shall return a string.
        """
        return self.ecucQueryStringRef

    def setEcucQueryStringRef(self, value: Optional[RefType]) -> EcucParameterDerivationFormula:
        """
        This indicates that the referenced query shall return a string.
        A None value is a no-op.
        """
        if value is not None:
            self.ecucQueryStringRef = value
        return self


class EcucQuery(Identifiable):
    """Defines a query to the ECUC Description."""

    # EcucQuery method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.40, p.89
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEcucQueryExpression       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEcucQueryExpression       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This is the EcucQuery used in the calculation formula or the condition formula.
        self.ecucQueryExpression: Optional[EcucQueryExpression] = None

    def getEcucQueryExpression(self) -> Optional[EcucQueryExpression]:
        """
        This is the EcucQuery used in the calculation formula or the condition formula.
        """
        return self.ecucQueryExpression

    def setEcucQueryExpression(self, value: Optional[EcucQueryExpression]) -> EcucQuery:
        """
        This is the EcucQuery used in the calculation formula or the condition formula.
        A None value is a no-op.
        """
        if value is not None:
            self.ecucQueryExpression = value
        return self


class EcucQueryExpression(ARObject):
    """
    Defines a query expression to the ECUC Description and output the result as an numerical value. Due to the "mixedString" nature of the formula there can be several EcuQueryExpressions used.
    """

    # EcucQueryExpression method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.41, p.90
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getConfigElementDefGlobalRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setConfigElementDefGlobalRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getConfigElementDefLocalRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setConfigElementDefLocalRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # The EcucQueryExpression points to an EcucDefinition Element that is used to find an element in the Ecuc Description. In order to find the right element in the Ecuc Description a search is necessary. If the complete Ecuc Description needs to be searched this global reference shall be used. Due to the "mixedString" nature of the EcucQueryExpression several references to Ecuc DefintionElements can be used in one EcucQuery Expression. Stereotypes: atpUriDef
        self.configElementDefGlobalRef: Optional[RefType] = None

        # The EcucQueryExpression points to an EcucDefinition Element that is used to find an element in the Ecuc Description. In order to find the right element in the Ecuc Description a search is necessary. If the search is executed inside of the same module that contains the EcucQuery this local reference shall be used. Due to the "mixedString" nature of the EcucQueryExpression several references to EcucDefintionElements can be used in one EcucQueryExpression. Stereotypes: atpUriDef
        self.configElementDefLocalRef: Optional[RefType] = None

    def getConfigElementDefGlobalRef(self) -> Optional[RefType]:
        """
        The EcucQueryExpression points to an EcucDefinition Element that is used to find an element in the Ecuc Description. In order to find the right element in the Ecuc Description a search is necessary. If the complete Ecuc Description needs to be searched this global reference shall be used. Due to the "mixedString" nature of the EcucQueryExpression several references to Ecuc DefintionElements can be used in one EcucQuery Expression. Stereotypes: atpUriDef
        """
        return self.configElementDefGlobalRef

    def setConfigElementDefGlobalRef(self, value: Optional[RefType]) -> EcucQueryExpression:
        """
        The EcucQueryExpression points to an EcucDefinition Element that is used to find an element in the Ecuc Description. In order to find the right element in the Ecuc Description a search is necessary. If the complete Ecuc Description needs to be searched this global reference shall be used. Due to the "mixedString" nature of the EcucQueryExpression several references to Ecuc DefintionElements can be used in one EcucQuery Expression. Stereotypes: atpUriDef
        A None value is a no-op.
        """
        if value is not None:
            self.configElementDefGlobalRef = value
        return self

    def getConfigElementDefLocalRef(self) -> Optional[RefType]:
        """
        The EcucQueryExpression points to an EcucDefinition Element that is used to find an element in the Ecuc Description. In order to find the right element in the Ecuc Description a search is necessary. If the search is executed inside of the same module that contains the EcucQuery this local reference shall be used. Due to the "mixedString" nature of the EcucQueryExpression several references to EcucDefintionElements can be used in one EcucQueryExpression. Stereotypes: atpUriDef
        """
        return self.configElementDefLocalRef

    def setConfigElementDefLocalRef(self, value: Optional[RefType]) -> EcucQueryExpression:
        """
        The EcucQueryExpression points to an EcucDefinition Element that is used to find an element in the Ecuc Description. In order to find the right element in the Ecuc Description a search is necessary. If the search is executed inside of the same module that contains the EcucQuery this local reference shall be used. Due to the "mixedString" nature of the EcucQueryExpression several references to EcucDefintionElements can be used in one EcucQueryExpression. Stereotypes: atpUriDef
        A None value is a no-op.
        """
        if value is not None:
            self.configElementDefLocalRef = value
        return self


class EcucModuleDef(EcucDefinitionElement, AtpBlueprintable):
    """Used as the top-level element for configuration definition for Software Modules, including BSW and RTE as well as ECU Infrastructure. Tags: atp.recommendedPackage=EcucModuleDefs"""

    # EcucModuleDef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_ECUConfiguration.pdf, Table 2.2, p.32
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getApiServicePrefix             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setApiServicePrefix             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getContainers                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createEcucParamConfContainerDef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createEcucChoiceContainerDef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getPostBuildVariantSupport      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setPostBuildVariantSupport      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRefinedModuleDefRef          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRefinedModuleDefRef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSupportedConfigVariants      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addSupportedConfigVariant       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # For modules where several instances of the VSMD can be defined the apiServicePrefix defines the API namespace of the derived instances, e.g. Cdd, Xfrm (ComXf, SomeIpXf, E2EXf).
        self.apiServicePrefix: Optional[CIdentifier] = None

        # Aggregates the top-level container definitions of this specific module definition. Stereotypes: atpSplitable Tags: atp.Splitkey=container.shortName xml.sequenceOffset=11
        self.containers: List[EcucContainerDef] = []

        # Indicates if a module supports different post-build variants (previously known as post-build selectable configuration sets). TRUE means yes, FALSE means no.
        self.postBuildVariantSupport: Optional[Boolean] = None

        # Optional reference from the Vendor Specific Module Definition to the Standardized Module Definition it refines. In case this EcucModuleDef has the category STANDARDIZED_MODULE_DEFINITION this reference shall not be provided. In case this EcucModuleDef has the category VENDOR_SPECIFIC_MODULE_DEFINITION this reference is mandatory. Stereotypes: atpUriDef
        self.refinedModuleDefRef: Optional[RefType] = None

        # Specifies which ConfigurationVariants are supported by this software module. This attribute is optional if the EcucModuleDef has the category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION then this attribute is mandatory.
        self.supportedConfigVariants: List[EcucConfigurationVariantEnum] = []

    def getApiServicePrefix(self) -> Optional[CIdentifier]:
        """
        For modules where several instances of the VSMD can be defined the apiServicePrefix defines the API namespace of the derived instances, e.g. Cdd, Xfrm (ComXf, SomeIpXf, E2EXf).
        """
        return self.apiServicePrefix

    def setApiServicePrefix(self, value: Optional[CIdentifier]) -> EcucModuleDef:
        """
        For modules where several instances of the VSMD can be defined the apiServicePrefix defines the API namespace of the derived instances, e.g. Cdd, Xfrm (ComXf, SomeIpXf, E2EXf).
        A None value is a no-op and does not overwrite an existing apiServicePrefix.
        """
        if value is not None:
            self.apiServicePrefix = value
        return self

    def getContainers(self) -> List[EcucContainerDef]:
        """
        Aggregates the top-level container definitions of this specific module definition. Stereotypes: atpSplitable Tags: atp.Splitkey=container.shortName xml.sequenceOffset=11
        """
        return self.containers

    def createEcucParamConfContainerDef(self, short_name: str) -> EcucParamConfContainerDef:
        """
        Aggregates the top-level container definitions of this specific module definition. Stereotypes: atpSplitable Tags: atp.Splitkey=container.shortName xml.sequenceOffset=11
        """
        if not self.IsReferrableElementExists(short_name, EcucParamConfContainerDef):
            container_def = EcucParamConfContainerDef(self, short_name)
            self.addReferrableElement(container_def)
            self.containers.append(container_def)
        return cast(EcucParamConfContainerDef, self.getReferrableElement(short_name, EcucParamConfContainerDef))

    def createEcucChoiceContainerDef(self, short_name: str) -> EcucChoiceContainerDef:
        """
        Aggregates the top-level container definitions of this specific module definition. Stereotypes: atpSplitable Tags: atp.Splitkey=container.shortName xml.sequenceOffset=11
        """
        if not self.IsReferrableElementExists(short_name, EcucChoiceContainerDef):
            container_def = EcucChoiceContainerDef(self, short_name)
            self.addReferrableElement(container_def)
            self.containers.append(container_def)
        return cast(EcucChoiceContainerDef, self.getReferrableElement(short_name, EcucChoiceContainerDef))

    def getPostBuildVariantSupport(self) -> Optional[Boolean]:
        """
        Indicates if a module supports different post-build variants (previously known as post-build selectable configuration sets). TRUE means yes, FALSE means no.
        """
        return self.postBuildVariantSupport

    def setPostBuildVariantSupport(self, value: Optional[Boolean]) -> EcucModuleDef:
        """
        Indicates if a module supports different post-build variants (previously known as post-build selectable configuration sets). TRUE means yes, FALSE means no.
        A None value is a no-op and does not overwrite an existing postBuildVariantSupport.
        """
        if value is not None:
            self.postBuildVariantSupport = value
        return self

    def getRefinedModuleDefRef(self) -> Optional[RefType]:
        """
        Optional reference from the Vendor Specific Module Definition to the Standardized Module Definition it refines. In case this EcucModuleDef has the category STANDARDIZED_MODULE_DEFINITION this reference shall not be provided. In case this EcucModuleDef has the category VENDOR_SPECIFIC_MODULE_DEFINITION this reference is mandatory. Stereotypes: atpUriDef
        """
        return self.refinedModuleDefRef

    def setRefinedModuleDefRef(self, value: Optional[RefType]) -> EcucModuleDef:
        """
        Optional reference from the Vendor Specific Module Definition to the Standardized Module Definition it refines. In case this EcucModuleDef has the category STANDARDIZED_MODULE_DEFINITION this reference shall not be provided. In case this EcucModuleDef has the category VENDOR_SPECIFIC_MODULE_DEFINITION this reference is mandatory. Stereotypes: atpUriDef
        A None value is a no-op and does not overwrite an existing refinedModuleDefRef.
        """
        if value is not None:
            self.refinedModuleDefRef = value
        return self

    def getSupportedConfigVariants(self) -> List[EcucConfigurationVariantEnum]:
        """
        Specifies which ConfigurationVariants are supported by this software module. This attribute is optional if the EcucModuleDef has the category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION then this attribute is mandatory.
        """
        return self.supportedConfigVariants

    def addSupportedConfigVariant(self, value: Optional[EcucConfigurationVariantEnum]) -> EcucModuleDef:
        """
        Specifies which ConfigurationVariants are supported by this software module. This attribute is optional if the EcucModuleDef has the category STANDARDIZED_MODULE_DEFINITION. If the category attribute of the EcucModuleDef is set to VENDOR_SPECIFIC_MODULE_DEFINITION then this attribute is mandatory.
        A None value is a no-op.
        """
        if value is not None:
            self.supportedConfigVariants.append(value)
        return self


class ConfigurationVariant(AREnum):
    """Specifies the possible Configuration Variants used for AUTOSAR BSW Modules."""

    # ConfigurationVariant method parity checklist:
    # Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.11, p.56
    # Spec verified: R3.2.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on the consuming class
    # (ModuleConfiguration.implementationConfigVariant; Rules 0010-0011/0031)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R3.2.3

    # Specifies that the BSW Module implementation may use PreCompileTime and LinkTime configuration parameters.
    VARIANT_LINK_TIME = "VARIANT-LINK-TIME"

    # Specifies that the BSW Module implementation may use PreCompileTime, LinkTime and PostBuild configuration parameters (supported in the StMD).
    VARIANT_POST_BUILD = "VARIANT-POST-BUILD"

    # Specifies that the BSW Module implementation may use PreCompileTime, LinkTime and PostBuild loadable configuration parameters (supported in the VSMD).
    VARIANT_POST_BUILD_LOADABLE = "VARIANT-POST-BUILD-LOADABLE"

    # Specifies that the BSW Module implementation may use PreCompileTime, LinkTime and PostBuild selectable configuration parameters (supported in the VSMD).
    VARIANT_POST_BUILD_SELECTABLE = "VARIANT-POST-BUILD-SELECTABLE"

    # Specifies that the BSW Module implementation uses only PreCompileTime configuration parameters.
    VARIANT_PRE_COMPILE = "VARIANT-PRE-COMPILE"

    def __init__(self):
        super().__init__(
            [
                ConfigurationVariant.VARIANT_LINK_TIME,
                ConfigurationVariant.VARIANT_POST_BUILD,
                ConfigurationVariant.VARIANT_POST_BUILD_LOADABLE,
                ConfigurationVariant.VARIANT_POST_BUILD_SELECTABLE,
                ConfigurationVariant.VARIANT_PRE_COMPILE,
            ]
        )
