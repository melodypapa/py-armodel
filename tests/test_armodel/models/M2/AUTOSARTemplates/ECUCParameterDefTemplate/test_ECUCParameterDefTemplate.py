"""
Test cases for the ECUC Parameter Definition Template classes.
These tests ensure 100% code coverage for all ECUC parameter definition classes.
"""

import inspect
from typing import Optional, get_type_hints

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import AtpBlueprintable
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
    ConfigurationVariant,
    EcucAbstractConfigurationClass,
    EcucAbstractExternalReferenceDef,
    EcucAbstractInternalReferenceDef,
    EcucAbstractReferenceDef,
    EcucAbstractStringParamDef,
    EcucAddInfoParamDef,
    EcucAffectionEnum,
    EcucBooleanParamDef,
    EcucChoiceContainerDef,
    EcucChoiceReferenceDef,
    EcucCommonAttributes,
    EcucConditionFormula,
    EcucConditionSpecification,
    EcucConfigurationClassAffection,
    EcucConfigurationClassEnum,
    EcucConfigurationVariantEnum,
    EcucContainerDef,
    EcucDefinitionCollection,
    EcucDefinitionElement,
    EcucDerivationSpecification,
    EcucDestinationUriDef,
    EcucDestinationUriDefRefType,
    EcucDestinationUriDefSet,
    EcucDestinationUriNestingContractEnum,
    EcucDestinationUriPolicy,
    EcucEnumerationLiteralDef,
    EcucEnumerationParamDef,
    EcucFloatParamDef,
    EcucForeignReferenceDef,
    EcucFunctionNameDef,
    EcucImplementationConfigurationClass,
    EcucInstanceReferenceDef,
    EcucIntegerParamDef,
    EcucLinkerSymbolDef,
    EcucModuleDef,
    EcucMultilineStringParamDef,
    EcucMultiplicityConfigurationClass,
    EcucParamConfContainerDef,
    EcucParameterDef,
    EcucParameterDerivationFormula,
    EcucQuery,
    EcucQueryExpression,
    EcucReferenceDef,
    EcucScopeEnum,
    EcucStringParamDef,
    EcucSymbolicNameReferenceDef,
    EcucUriReferenceDef,
    EcucValidationCondition,
    EcucValueConfigurationClass,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum, Boolean, CIdentifier, Float, Limit, RefType, String
from armodel.models.M2.MSR.Documentation.BlockElements.Formula import MlFormula


class TestEcucConditionSpecification:
    """
    Test class for EcucConditionSpecification functionality against Table 2.42.
    """

    def _make_spec(self):
        return EcucConditionSpecification()

    def test_initialization(self):
        """
        Test EcucConditionSpecification __init__ defaults.
        """
        condition_spec = self._make_spec()
        assert condition_spec.getConditionFormula() is None
        assert condition_spec.getEcucQueries() == []
        assert condition_spec.getInformalFormula() is None

    def test_get_set_condition_formula(self):
        """
        Test setConditionFormula stores an EcucConditionFormula, returns self, and ignores None.
        """
        condition_spec = self._make_spec()
        formula = EcucConditionFormula()
        result = condition_spec.setConditionFormula(formula)
        assert result is condition_spec
        assert condition_spec.getConditionFormula() is formula
        condition_spec.setConditionFormula(None)
        assert condition_spec.getConditionFormula() is formula

    def test_get_set_informal_formula(self):
        """
        Test setInformalFormula stores an MlFormula, returns self, and ignores None.
        """
        condition_spec = self._make_spec()
        formula = MlFormula()
        result = condition_spec.setInformalFormula(formula)
        assert result is condition_spec
        assert condition_spec.getInformalFormula() is formula
        condition_spec.setInformalFormula(None)
        assert condition_spec.getInformalFormula() is formula

    def test_create_ecuc_query(self):
        """
        Test createEcucQuery appends an EcucQuery and returns the existing one for a duplicate short name.
        """
        condition_spec = self._make_spec()
        query = condition_spec.createEcucQuery("Q1")
        assert query.getShortName() == "Q1"
        assert condition_spec.getEcucQueries() == [query]
        assert condition_spec.createEcucQuery("Q1") is query
        assert len(condition_spec.getEcucQueries()) == 1

    def test_member_annotations(self):
        """
        Pin the member annotation forms against the Table 2.42 multiplicities.
        """
        import typing

        assert typing.get_type_hints(EcucConditionSpecification.getConditionFormula)["return"] == typing.Optional[EcucConditionFormula]
        assert typing.get_type_hints(EcucConditionSpecification.setConditionFormula)["value"] == typing.Optional[EcucConditionFormula]
        assert typing.get_type_hints(EcucConditionSpecification.getEcucQueries)["return"] == typing.List[EcucQuery]
        assert typing.get_type_hints(EcucConditionSpecification.createEcucQuery)["return"] is EcucQuery
        assert typing.get_type_hints(EcucConditionSpecification.getInformalFormula)["return"] == typing.Optional[MlFormula]
        assert typing.get_type_hints(EcucConditionSpecification.setInformalFormula)["value"] == typing.Optional[MlFormula]


class TestEcucValidationCondition:
    """
    Test class for EcucValidationCondition functionality against Table 2.44.
    """

    def _make_condition(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        return EcucValidationCondition(parent, "TestValidationCondition")

    def test_initialization(self):
        """
        Test EcucValidationCondition __init__ defaults.
        """
        validation_condition = self._make_condition()
        assert validation_condition is not None
        assert validation_condition.getShortName() == "TestValidationCondition"
        assert validation_condition.parent is not None
        assert validation_condition.getEcucQueries() == []
        assert validation_condition.getValidationFormula() is None

    def test_get_set_validation_formula(self):
        """
        Test setValidationFormula stores an EcucConditionFormula, returns self, and ignores None.
        """
        validation_condition = self._make_condition()
        formula = EcucConditionFormula()
        result = validation_condition.setValidationFormula(formula)
        assert result is validation_condition
        assert validation_condition.getValidationFormula() is formula
        validation_condition.setValidationFormula(None)
        assert validation_condition.getValidationFormula() is formula

    def test_create_ecuc_query(self):
        """
        Test createEcucQuery appends an EcucQuery and returns the existing one for a duplicate short name.
        """
        validation_condition = self._make_condition()
        query = validation_condition.createEcucQuery("Q1")
        assert query.getShortName() == "Q1"
        assert validation_condition.getEcucQueries() == [query]
        assert validation_condition.createEcucQuery("Q1") is query
        assert len(validation_condition.getEcucQueries()) == 1

    def test_member_annotations(self):
        """
        Pin the member annotation forms against the Table 2.44 multiplicities.
        """
        import typing

        assert typing.get_type_hints(EcucValidationCondition.getEcucQueries)["return"] == typing.List[EcucQuery]
        assert typing.get_type_hints(EcucValidationCondition.createEcucQuery)["return"] is EcucQuery
        assert typing.get_type_hints(EcucValidationCondition.getValidationFormula)["return"] == typing.Optional[EcucConditionFormula]
        assert typing.get_type_hints(EcucValidationCondition.setValidationFormula)["value"] == typing.Optional[EcucConditionFormula]


class TestEcucScopeEnum:
    """
    Test class for EcucScopeEnum functionality.
    Verifies the two spec literals of Table 2.7 and the registered enum values.
    """

    def test_initialization(self):
        """
        Test EcucScopeEnum class initialization.
        Verifies that the EcucScopeEnum can be properly instantiated
        and inherits from AREnum.
        """
        scope_enum = EcucScopeEnum()

        assert scope_enum is not None
        assert isinstance(scope_enum, AREnum)

    def test_literal_members(self):
        """
        Test that the two spec literals are defined with their Table 2.7 Literal values.
        """
        assert EcucScopeEnum.ECU == "ECU"
        assert EcucScopeEnum.LOCAL == "LOCAL"

    def test_enum_values(self):
        """
        Test that the registered enum values match the spec literals in order.
        """
        scope_enum = EcucScopeEnum()

        assert scope_enum.getEnumValues() == ["ECU", "LOCAL"]

    def test_set_value(self):
        """
        Test that a spec literal can be set as the enum value.
        """
        scope_enum = EcucScopeEnum()
        scope_enum.setValue(EcucScopeEnum.LOCAL)

        assert scope_enum.getValue() == EcucScopeEnum.LOCAL


class TestEcucDefinitionElement:
    """
    Test class for EcucDefinitionElement functionality.
    This class contains test methods for validating the behavior of
    the EcucDefinitionElement class, including that it is abstract.
    """

    def test_derives_identifiable(self):
        """
        Test that EcucDefinitionElement derives Identifiable per the Table 2.6 Base row.
        """
        assert EcucDefinitionElement.__mro__[1] is Identifiable

    def test_is_abstract(self):
        """
        Test that EcucDefinitionElement is abstract and cannot be instantiated directly.
        """
        import pytest

        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")

        with pytest.raises(TypeError, match="EcucDefinitionElement is an abstract class"):
            EcucDefinitionElement(parent, "TestDefinitionElement")

    def test_initialization(self):
        """
        Test EcucDefinitionElement subclass initialization.
        Verifies that a concrete subclass can be instantiated.
        """
        # Test with a concrete subclass like EcucContainerDef
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        container_def = EcucParamConfContainerDef(parent, "TestContainerDef")

        assert container_def is not None
        assert container_def.getShortName() == "TestContainerDef"

    def test_setter_methods(self):
        """
        Test EcucDefinitionElement setter methods on concrete subclass.
        Verifies that all setter methods work correctly and return self for method chaining.
        """
        # Test with a concrete subclass
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        container_def = EcucParamConfContainerDef(parent, "TestContainerDef")

        # Test setEcucCond
        condition_spec = EcucConditionSpecification()
        result = container_def.setEcucCond(condition_spec)
        assert result == container_def
        assert container_def.getEcucCond() == condition_spec

        # Test createEcucValidationCond
        validation_condition = container_def.createEcucValidationCond("TestValidation")
        assert validation_condition in container_def.getEcucValidationConds()
        assert container_def.createEcucValidationCond("TestValidation") is validation_condition

        # Test setLowerMultiplicity
        result = container_def.setLowerMultiplicity(1)
        assert result == container_def
        assert container_def.getLowerMultiplicity() == 1

        # Test setRelatedTraceItemRef
        ref = EcucDestinationUriDefRefType()
        result = container_def.setRelatedTraceItemRef(ref)
        assert result == container_def
        assert container_def.getRelatedTraceItemRef() == ref

        # Test setScope
        scope = EcucScopeEnum()
        result = container_def.setScope(scope)
        assert result == container_def
        assert container_def.getScope() == scope

        # Test setUpperMultiplicity
        result = container_def.setUpperMultiplicity(10)
        assert result == container_def
        assert container_def.getUpperMultiplicity() == 10

        # Test setUpperMultiplicityInfinite
        result = container_def.setUpperMultiplicityInfinite(True)
        assert result == container_def
        assert container_def.getUpperMultiplicityInfinite() is True

    def test_none_handling(self):
        """
        Test EcucDefinitionElement setter methods with None values.
        Verifies that setting None values doesn't change the stored values.
        """
        import pytest

        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")

        # EcucDefinitionElement is abstract, so it should raise TypeError
        with pytest.raises(TypeError, match="EcucDefinitionElement is an abstract class"):
            EcucDefinitionElement(parent, "TestDefinitionElement")


class TestEcucDestinationUriDefRefType:
    """
    Test class for EcucDestinationUriDefRefType functionality.
    This class contains test methods for validating the behavior of
    the EcucDestinationUriDefRefType class, including its initialization.
    """

    def test_initialization(self):
        """
        Test EcucDestinationUriDefRefType class initialization.
        Verifies that the EcucDestinationUriDefRefType can be properly instantiated
        and inherits from RefType.
        """
        uri_ref = EcucDestinationUriDefRefType()

        assert uri_ref is not None


class TestEcucDestinationUriDef:
    """
    Test class for EcucDestinationUriDef functionality.
    This class contains test methods for validating the behavior of
    the EcucDestinationUriDef class, including its initialization and methods.
    """

    def _make_uri_def(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        uri_def = EcucDestinationUriDef(parent, "TestDestinationUriDef")
        return parent, uri_def

    def test_initialization(self):
        """
        Test EcucDestinationUriDef class initialization.
        Verifies that the EcucDestinationUriDef can be properly instantiated.
        """
        parent, uri_def = self._make_uri_def()
        assert uri_def is not None
        assert uri_def.getShortName() == "TestDestinationUriDef"
        assert uri_def.getDestinationUriPolicy() is None

    def test_set_get_destination_uri_policy(self):
        """
        Test setDestinationUriPolicy stores an EcucDestinationUriPolicy and returns self.
        """
        parent, uri_def = self._make_uri_def()
        policy = EcucDestinationUriPolicy()
        result = uri_def.setDestinationUriPolicy(policy)
        assert result == uri_def
        assert uri_def.getDestinationUriPolicy() is policy


class TestEcucDestinationUriDefSet:
    """
    Test class for EcucDestinationUriDefSet functionality.
    This class contains test methods for validating the behavior of
    the EcucDestinationUriDefSet class, including its initialization and methods.
    """

    def _make_uri_def_set(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        uri_def_set = EcucDestinationUriDefSet(parent, "TestDestinationUriDefSet")
        return parent, uri_def_set

    def test_initialization(self):
        """
        Test EcucDestinationUriDefSet class initialization.
        Verifies that the EcucDestinationUriDefSet can be properly instantiated.
        """
        parent, uri_def_set = self._make_uri_def_set()
        assert uri_def_set is not None
        assert uri_def_set.getShortName() == "TestDestinationUriDefSet"
        assert uri_def_set.getDestinationUriDefs() == []

    def test_create_get_destination_uri_defs(self):
        """
        Test createEcucDestinationUriDef appends and dedupes by short name.
        """
        parent, uri_def_set = self._make_uri_def_set()
        uri_def = uri_def_set.createEcucDestinationUriDef("TestDestinationUriDef")
        assert isinstance(uri_def, EcucDestinationUriDef)
        assert len(uri_def_set.getDestinationUriDefs()) == 1
        assert uri_def_set.getDestinationUriDefs()[0] is uri_def
        assert uri_def_set.createEcucDestinationUriDef("TestDestinationUriDef") is uri_def


class TestEcucDestinationUriPolicy:
    """
    Test class for EcucDestinationUriPolicy functionality.
    This class contains test methods for validating the behavior of
    the EcucDestinationUriPolicy class, including its initialization and methods.
    """

    def _make_policy(self):
        return EcucDestinationUriPolicy()

    def test_initialization(self):
        """
        Test EcucDestinationUriPolicy class initialization.
        Verifies that the EcucDestinationUriPolicy can be properly instantiated.
        """
        policy = self._make_policy()
        assert policy is not None
        assert policy.getDestinationUriNestingContract() is None
        assert policy.getContainers() == []
        assert policy.getParameters() == []
        assert policy.getReferences() == []

    def test_set_get_destination_uri_nesting_contract(self):
        """
        Test setDestinationUriNestingContract stores the enum and returns self.
        """
        policy = self._make_policy()
        result = policy.setDestinationUriNestingContract(EcucDestinationUriNestingContractEnum.TARGET_CONTAINER)
        assert result == policy
        assert policy.getDestinationUriNestingContract() == EcucDestinationUriNestingContractEnum.TARGET_CONTAINER

    def test_create_container_appends_and_dedupes(self):
        """
        Test createEcucParamConfContainerDef appends and returns self-consistent state.
        """
        policy = self._make_policy()
        container = policy.createEcucParamConfContainerDef("TestContainerDef")
        assert isinstance(container, EcucParamConfContainerDef)
        assert len(policy.getContainers()) == 1
        assert policy.getContainers()[0] is container
        assert policy.createEcucParamConfContainerDef("TestContainerDef") is container

    def test_create_parameter_appends_and_dedupes(self):
        """
        Test createEcucBooleanParamDef appends an EcucParameterDef.
        """
        policy = self._make_policy()
        param = policy.createEcucBooleanParamDef("TestBooleanParamDef")
        assert isinstance(param, EcucBooleanParamDef)
        assert len(policy.getParameters()) == 1
        assert policy.getParameters()[0] is param
        assert policy.createEcucBooleanParamDef("TestBooleanParamDef") is param

    def test_create_reference_appends_and_dedupes(self):
        """
        Test createEcucReferenceDef appends an EcucAbstractReferenceDef.
        """
        policy = self._make_policy()
        reference = policy.createEcucReferenceDef("TestReferenceDef")
        assert isinstance(reference, EcucReferenceDef)
        assert len(policy.getReferences()) == 1
        assert policy.getReferences()[0] is reference
        assert policy.createEcucReferenceDef("TestReferenceDef") is reference


class TestEcucConfigurationClassEnum:
    """
    Test class for EcucConfigurationClassEnum functionality.
    Verifies the four spec literals of Table 2.12 and the registered enum values.
    """

    def test_initialization(self):
        """
        Test EcucConfigurationClassEnum class initialization.
        Verifies that the EcucConfigurationClassEnum can be properly instantiated
        and inherits from AREnum.
        """
        config_class_enum = EcucConfigurationClassEnum()

        assert config_class_enum is not None
        assert isinstance(config_class_enum, AREnum)

    def test_literal_members(self):
        """
        Test that the four spec literals are defined with their Table 2.12 Literal values.
        """
        assert EcucConfigurationClassEnum.LINK == "LINK"
        assert EcucConfigurationClassEnum.POST_BUILD == "POST-BUILD"
        assert EcucConfigurationClassEnum.PRE_COMPILE == "PRE-COMPILE"
        assert EcucConfigurationClassEnum.PUBLISHED_INFORMATION == "PUBLISHED-INFORMATION"

    def test_enum_values(self):
        """
        Test that the registered enum values match the spec literals in order.
        """
        config_class_enum = EcucConfigurationClassEnum()

        assert config_class_enum.getEnumValues() == [
            "LINK",
            "POST-BUILD",
            EcucConfigurationClassEnum.PRE_COMPILE,
            EcucConfigurationClassEnum.PUBLISHED_INFORMATION,
        ]

    def test_set_value(self):
        """
        Test that a spec literal can be set as the enum value.
        """
        config_class_enum = EcucConfigurationClassEnum()
        config_class_enum.setValue(EcucConfigurationClassEnum.PRE_COMPILE)

        assert config_class_enum.getValue() == EcucConfigurationClassEnum.PRE_COMPILE


class TestEcucDestinationUriNestingContractEnum:
    """
    Test class for EcucDestinationUriNestingContractEnum functionality.
    Verifies the three spec literals of Table 2.37 and the registered enum values.
    """

    def test_initialization(self):
        """
        Test EcucDestinationUriNestingContractEnum class initialization.
        Verifies that the EcucDestinationUriNestingContractEnum can be properly
        instantiated and inherits from AREnum.
        """
        contract_enum = EcucDestinationUriNestingContractEnum()

        assert contract_enum is not None
        assert isinstance(contract_enum, AREnum)

    def test_literal_members(self):
        """
        Test that the three spec literals are defined with their XSD value strings.
        """
        assert EcucDestinationUriNestingContractEnum.LEAF_OF_TARGET_CONTAINER == "LEAF-OF-TARGET-CONTAINER"
        assert EcucDestinationUriNestingContractEnum.TARGET_CONTAINER == "TARGET-CONTAINER"
        assert EcucDestinationUriNestingContractEnum.VERTEX_OF_TARGET_CONTAINER == "VERTEX-OF-TARGET-CONTAINER"

    def test_enum_values(self):
        """
        Test that the registered enum values match the spec literals in order.
        """
        contract_enum = EcucDestinationUriNestingContractEnum()

        assert contract_enum.getEnumValues() == [
            "LEAF-OF-TARGET-CONTAINER",
            "TARGET-CONTAINER",
            "VERTEX-OF-TARGET-CONTAINER",
        ]

    def test_set_value(self):
        """
        Test that a spec literal can be set as the enum value.
        """
        contract_enum = EcucDestinationUriNestingContractEnum()
        contract_enum.setValue(EcucDestinationUriNestingContractEnum.TARGET_CONTAINER)

        assert contract_enum.getValue() == "TARGET-CONTAINER"


class TestConfigurationVariant:
    CLASS_NOTE = "Specifies the possible Configuration Variants used for AUTOSAR BSW Modules."

    def test_instantiation(self):
        assert isinstance(ConfigurationVariant(), AREnum)

    def test_literals_and_wire_values(self):
        assert ConfigurationVariant.VARIANT_LINK_TIME == "VARIANT-LINK-TIME"
        assert ConfigurationVariant.VARIANT_POST_BUILD == "VARIANT-POST-BUILD"
        assert ConfigurationVariant.VARIANT_POST_BUILD_LOADABLE == "VARIANT-POST-BUILD-LOADABLE"
        assert ConfigurationVariant.VARIANT_POST_BUILD_SELECTABLE == "VARIANT-POST-BUILD-SELECTABLE"
        assert ConfigurationVariant.VARIANT_PRE_COMPILE == "VARIANT-PRE-COMPILE"

        enum = ConfigurationVariant()
        assert enum.validateEnumValue(ConfigurationVariant.VARIANT_LINK_TIME)
        assert enum.validateEnumValue(ConfigurationVariant.VARIANT_POST_BUILD)
        assert enum.validateEnumValue(ConfigurationVariant.VARIANT_POST_BUILD_LOADABLE)
        assert enum.validateEnumValue(ConfigurationVariant.VARIANT_POST_BUILD_SELECTABLE)
        assert enum.validateEnumValue(ConfigurationVariant.VARIANT_PRE_COMPILE)
        assert enum.validateEnumValue("invalid") is False

    def test_enum_values_in_display_order(self):
        assert list(ConfigurationVariant().getEnumValues()) == [
            ConfigurationVariant.VARIANT_LINK_TIME,
            ConfigurationVariant.VARIANT_POST_BUILD,
            ConfigurationVariant.VARIANT_POST_BUILD_LOADABLE,
            ConfigurationVariant.VARIANT_POST_BUILD_SELECTABLE,
            ConfigurationVariant.VARIANT_PRE_COMPILE,
        ]

    def test_set_value(self):
        enum = ConfigurationVariant()
        assert enum.setValue(ConfigurationVariant.VARIANT_POST_BUILD_SELECTABLE) is enum
        assert enum.getValue() == ConfigurationVariant.VARIANT_POST_BUILD_SELECTABLE

    def test_class_docstring_and_literal_comments_verbatim(self):
        source = inspect.getsource(ConfigurationVariant)

        assert inspect.cleandoc(ConfigurationVariant.__doc__) == self.CLASS_NOTE
        assert "# Specifies that the BSW Module implementation may use PreCompileTime and LinkTime configuration parameters." in source
        assert "# Specifies that the BSW Module implementation may use PreCompileTime, LinkTime and PostBuild configuration parameters (supported in the StMD)." in source
        assert "# Specifies that the BSW Module implementation may use PreCompileTime, LinkTime and PostBuild loadable configuration parameters (supported in the VSMD)." in source
        assert "# Specifies that the BSW Module implementation may use PreCompileTime, LinkTime and PostBuild selectable configuration parameters (supported in the VSMD)." in source
        assert "# Specifies that the BSW Module implementation uses only PreCompileTime configuration parameters." in source


class TestEcucConfigurationVariantEnum:
    """
    Test class for EcucConfigurationVariantEnum functionality.
    Verifies the five spec literals of Table 2.13 and the registered enum values.
    """

    def test_initialization(self):
        """
        Test EcucConfigurationVariantEnum class initialization.
        Verifies that the EcucConfigurationVariantEnum can be properly instantiated
        and inherits from AREnum.
        """
        config_variant_enum = EcucConfigurationVariantEnum()

        assert config_variant_enum is not None
        assert isinstance(config_variant_enum, AREnum)

    def test_literal_members(self):
        """
        Test that the five spec literals are defined with their XSD value strings.
        """
        assert EcucConfigurationVariantEnum.PRECONFIGURED_CONFIGURATION == "PRECONFIGURED-CONFIGURATION"
        assert EcucConfigurationVariantEnum.RECOMMENDED_CONFIGURATION == "RECOMMENDED-CONFIGURATION"
        assert EcucConfigurationVariantEnum.VARIANT_LINK_TIME == "VARIANT-LINK-TIME"
        assert EcucConfigurationVariantEnum.VARIANT_POST_BUILD == "VARIANT-POST-BUILD"
        assert EcucConfigurationVariantEnum.VARIANT_PRE_COMPILE == "VARIANT-PRE-COMPILE"

    def test_enum_values(self):
        """
        Test that the registered enum values match the spec literals in order.
        """
        config_variant_enum = EcucConfigurationVariantEnum()

        assert config_variant_enum.getEnumValues() == [
            "PRECONFIGURED-CONFIGURATION",
            "RECOMMENDED-CONFIGURATION",
            "VARIANT-LINK-TIME",
            "VARIANT-POST-BUILD",
            "VARIANT-PRE-COMPILE",
        ]

    def test_set_value(self):
        """
        Test that a spec literal can be set as the enum value.
        """
        config_variant_enum = EcucConfigurationVariantEnum()
        config_variant_enum.setValue(EcucConfigurationVariantEnum.VARIANT_PRE_COMPILE)

        assert config_variant_enum.getValue() == "VARIANT-PRE-COMPILE"


class TestEcucAbstractConfigurationClass:
    """
    Test class for EcucAbstractConfigurationClass functionality.
    This class contains test methods for validating the behavior of
    the EcucAbstractConfigurationClass class, including that it is abstract.
    """

    def test_is_abstract(self):
        """
        Test that EcucAbstractConfigurationClass is abstract and cannot be instantiated directly.
        """
        import pytest

        with pytest.raises(TypeError, match="EcucAbstractConfigurationClass is an abstract class"):
            EcucAbstractConfigurationClass()

    def test_derives_arobject(self):
        """
        Test that EcucAbstractConfigurationClass derives ARObject per the Table 2.9 Base row.
        """
        assert EcucAbstractConfigurationClass.__mro__[1] is ARObject

    def test_accessor_return_annotations(self):
        """
        Test that the EcucAbstractConfigurationClass setters declare their return type.
        """
        for accessor in (
            EcucAbstractConfigurationClass.setConfigClass,
            EcucAbstractConfigurationClass.setConfigVariant,
        ):
            assert get_type_hints(accessor)["return"] is EcucAbstractConfigurationClass

    def test_subclass_initialization(self):
        """
        Test that concrete subclasses share the EcucAbstractConfigurationClass accessors.
        EcucMultiplicityConfigurationClass and EcucValueConfigurationClass are the subclasses
        named by the Table 2.9 Subclasses row and inherit these methods.
        """
        mult_config = EcucMultiplicityConfigurationClass()
        assert isinstance(mult_config, EcucAbstractConfigurationClass)
        assert EcucMultiplicityConfigurationClass.__mro__[1] is EcucAbstractConfigurationClass

    def test_setter_methods(self):
        """
        Test EcucAbstractConfigurationClass setter methods on concrete subclass.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        # Use EcucMultiplicityConfigurationClass which is a concrete subclass
        config_class = EcucMultiplicityConfigurationClass()

        # Test setConfigClass
        config_enum = EcucConfigurationClassEnum()
        result = config_class.setConfigClass(config_enum)
        assert result == config_class
        assert config_class.getConfigClass() == config_enum

        # Test setConfigVariant
        variant_enum = EcucConfigurationVariantEnum()
        result = config_class.setConfigVariant(variant_enum)
        assert result == config_class
        assert config_class.getConfigVariant() == variant_enum


class TestEcucMultiplicityConfigurationClass:
    """
    Test class for EcucMultiplicityConfigurationClass functionality.
    This class contains test methods for validating the behavior of
    the EcucMultiplicityConfigurationClass class, including its initialization.
    """

    def test_derives_ecuc_abstract_configuration_class(self):
        """
        Test that EcucMultiplicityConfigurationClass derives EcucAbstractConfigurationClass per the Table 2.11 Base row.
        """
        assert EcucMultiplicityConfigurationClass.__mro__[1] is EcucAbstractConfigurationClass

    def test_initialization(self):
        """
        Test EcucMultiplicityConfigurationClass class initialization.
        Verifies that the EcucMultiplicityConfigurationClass can be properly instantiated
        and inherits from EcucAbstractConfigurationClass.
        """
        mult_config_class = EcucMultiplicityConfigurationClass()

        assert mult_config_class is not None
        assert mult_config_class.getConfigClass() is None
        assert mult_config_class.getConfigVariant() is None


class TestEcucContainerDef:
    """
    Test class for EcucContainerDef functionality.
    This class contains test methods for validating the behavior of
    the EcucContainerDef class, including its initialization and methods.
    """

    def test_derives_ecuc_definition_element(self):
        """
        Test that EcucContainerDef derives EcucDefinitionElement per the Table 2.3 Base row.
        """
        assert EcucContainerDef.__mro__[1] is EcucDefinitionElement

    def test_initialization(self):
        """
        Test EcucContainerDef subclass initialization.
        Verifies that a concrete subclass of EcucContainerDef can be properly instantiated.
        EcucContainerDef itself is abstract per AUTOSAR spec.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        # Use EcucParamConfContainerDef as it's a concrete subclass of EcucContainerDef
        container_def = EcucParamConfContainerDef(parent, "TestContainerDef")

        assert container_def is not None
        assert container_def.getShortName() == "TestContainerDef"
        assert container_def.getDestinationUriRefs() == []
        assert container_def.getMultiplicityConfigClasses() == []
        assert container_def.getOrigin() is None
        assert container_def.getPostBuildChangeable() is None
        assert container_def.getPostBuildVariantMultiplicity() is None
        assert container_def.getRequiresIndex() is None

    def test_setter_methods(self):
        """
        Test EcucContainerDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        # Use EcucParamConfContainerDef as it's a concrete subclass of EcucContainerDef
        container_def = EcucParamConfContainerDef(parent, "TestContainerDef")

        # Test addDestinationUriRef
        uri_ref = EcucDestinationUriDefRefType()
        uri_ref.setValue("/Dest/Uri")
        uri_ref.setDest("ECUC-DESTINATION-URI-DEF")
        result = container_def.addDestinationUriRef(uri_ref)
        assert result == container_def
        assert uri_ref in container_def.getDestinationUriRefs()

        # Test addMultiplicityConfigClass
        mult_config = EcucMultiplicityConfigurationClass()
        result = container_def.addMultiplicityConfigClass(mult_config)
        assert result == container_def
        assert mult_config in container_def.getMultiplicityConfigClasses()

        # Test setOrigin
        origin = String()
        origin.setValue("MANUFACTURER")
        result = container_def.setOrigin(origin)
        assert result == container_def
        assert container_def.getOrigin() == origin
        assert container_def.getOrigin().getValue() == "MANUFACTURER"

        # Test setPostBuildChangeable
        result = container_def.setPostBuildChangeable(True)
        assert result == container_def
        assert container_def.getPostBuildChangeable() is True

        # Test setPostBuildVariantMultiplicity
        result = container_def.setPostBuildVariantMultiplicity(True)
        assert result == container_def
        assert container_def.getPostBuildVariantMultiplicity() is True

        # Test setRequiresIndex
        result = container_def.setRequiresIndex(True)
        assert result == container_def
        assert container_def.getRequiresIndex() is True

    def test_setters_none_noop(self):
        """
        Test EcucContainerDef setters with None values.
        Verifies that setting None values doesn't change the stored values.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        container_def = EcucParamConfContainerDef(parent, "TestContainerDef")

        uri_ref = EcucDestinationUriDefRefType()
        container_def.addDestinationUriRef(uri_ref)
        result = container_def.addDestinationUriRef(None)
        assert result == container_def
        assert container_def.getDestinationUriRefs() == [uri_ref]

        result = container_def.setPostBuildVariantMultiplicity(None)
        assert result == container_def
        assert container_def.getPostBuildVariantMultiplicity() is None

        result = container_def.setPostBuildChangeable(None)
        assert result == container_def
        assert container_def.getPostBuildChangeable() is None

        result = container_def.setRequiresIndex(None)
        assert result == container_def
        assert container_def.getRequiresIndex() is None

        result = container_def.setOrigin(None)
        assert result == container_def
        assert container_def.getOrigin() is None


class TestEcucValueConfigurationClass:
    """
    Test class for EcucValueConfigurationClass functionality.
    This class contains test methods for validating the behavior of
    the EcucValueConfigurationClass class, including its initialization.
    """

    def test_derives_ecuc_abstract_configuration_class(self):
        """
        Test that EcucValueConfigurationClass derives EcucAbstractConfigurationClass per the Table 2.10 Base row.
        """
        assert EcucValueConfigurationClass.__mro__[1] is EcucAbstractConfigurationClass

    def test_initialization(self):
        """
        Test EcucValueConfigurationClass class initialization.
        Verifies that the EcucValueConfigurationClass can be properly instantiated
        and inherits from EcucAbstractConfigurationClass.
        """
        value_config_class = EcucValueConfigurationClass()

        assert value_config_class is not None
        assert value_config_class.getConfigClass() is None
        assert value_config_class.getConfigVariant() is None


class TestEcucCommonAttributes:
    """
    Test class for EcucCommonAttributes functionality.
    This class tests the abstract class behavior and verifies that attempting to
    instantiate it directly raises a TypeError.
    """

    def test_derives_ecuc_definition_element(self):
        """
        Test that EcucCommonAttributes derives EcucDefinitionElement per the Table 2.8 Base row.
        """
        assert EcucCommonAttributes.__mro__[1] is EcucDefinitionElement

    def test_accessor_return_annotations(self):
        """
        Test that the EcucCommonAttributes setter/add accessors declare their return type.
        """
        for accessor in (
            EcucCommonAttributes.setConfigurationClassAffection,
            EcucCommonAttributes.addImplementationConfigClass,
            EcucCommonAttributes.addMultiplicityConfigClass,
            EcucCommonAttributes.setOrigin,
            EcucCommonAttributes.setPostBuildVariantMultiplicity,
            EcucCommonAttributes.setPostBuildVariantValue,
            EcucCommonAttributes.setRequiresIndex,
            EcucCommonAttributes.addValueConfigClass,
        ):
            assert get_type_hints(accessor)["return"] is EcucCommonAttributes

    def test_abstract_instantiation_raises_error(self):
        """
        Test that EcucCommonAttributes cannot be directly instantiated.
        Verifies that attempting to instantiate the abstract class raises a TypeError.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")

        with pytest.raises(TypeError, match="Cannot instantiate abstract class EcucCommonAttributes"):
            EcucCommonAttributes(parent, "TestCommonAttributes")

    def test_subclass_instantiation(self):
        """
        Test that a subclass of EcucCommonAttributes can be instantiated.
        """

        # Since we don't have a concrete subclass in the same file, we'll test by subclassing
        class ConcreteCommonAttributes(EcucCommonAttributes):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        concrete = ConcreteCommonAttributes(parent, "TestConcrete")

        assert concrete is not None
        assert concrete.getShortName() == "TestConcrete"
        assert concrete.getConfigurationClassAffection() is None
        assert concrete.getImplementationConfigClasses() == []
        assert concrete.getMultiplicityConfigClasses() == []
        assert concrete.getOrigin() is None
        assert concrete.getPostBuildVariantMultiplicity() is None
        assert concrete.getPostBuildVariantValue() is None
        assert concrete.getRequiresIndex() is None
        assert concrete.getValueConfigClasses() == []

    def test_subclass_methods(self):
        """
        Test EcucCommonAttributes subclass setter and getter methods.
        """

        class ConcreteCommonAttributes(EcucCommonAttributes):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        concrete = ConcreteCommonAttributes(parent, "TestConcrete")

        # Test multiplicity config class methods
        mult_config = EcucMultiplicityConfigurationClass()
        result = concrete.addMultiplicityConfigClass(mult_config)
        assert result == concrete
        assert mult_config in concrete.getMultiplicityConfigClasses()

        # Test configuration class affection methods
        affection = EcucConfigurationClassAffection()
        result = concrete.setConfigurationClassAffection(affection)
        assert result == concrete
        assert concrete.getConfigurationClassAffection() is affection

        # Test implementation config class methods
        impl_config = EcucImplementationConfigurationClass()
        result = concrete.addImplementationConfigClass(impl_config)
        assert result == concrete
        assert impl_config in concrete.getImplementationConfigClasses()

        # Test origin methods
        result = concrete.setOrigin("TestOrigin")
        assert result == concrete
        assert concrete.getOrigin() == "TestOrigin"

        # Test post build variant multiplicity methods
        result = concrete.setPostBuildVariantMultiplicity(True)
        assert result == concrete
        assert concrete.getPostBuildVariantMultiplicity() is True

        # Test post build variant value methods
        result = concrete.setPostBuildVariantValue(True)
        assert result == concrete
        assert concrete.getPostBuildVariantValue() is True

        # Test requires index methods
        result = concrete.setRequiresIndex(True)
        assert result == concrete
        assert concrete.getRequiresIndex() is True

        # Test value config class methods
        value_config = EcucValueConfigurationClass()
        result = concrete.addValueConfigClass(value_config)
        assert result == concrete
        assert value_config in concrete.getValueConfigClasses()


class TestEcucAffectionEnum:
    """Test class for EcucAffectionEnum against R4.1.3 Table E.9."""

    def test_initialization(self):
        enum = EcucAffectionEnum()
        assert list(enum.getEnumValues()) == [
            EcucAffectionEnum.LT_AFFECTS_PB,
            EcucAffectionEnum.NO_AFFECT,
            EcucAffectionEnum.PC_AFFECTS_LT,
            EcucAffectionEnum.PC_AFFECTS_LT_AND_PB,
            EcucAffectionEnum.PC_AFFECTS_PB,
        ]

    def test_literals_are_xsd_tokens(self):
        assert EcucAffectionEnum.LT_AFFECTS_PB == "LT-AFFECTS-PB"
        assert EcucAffectionEnum.NO_AFFECT == "NO-AFFECT"
        assert EcucAffectionEnum.PC_AFFECTS_LT == "PC-AFFECTS-LT"
        assert EcucAffectionEnum.PC_AFFECTS_LT_AND_PB == "PC-AFFECTS-LT-AND-PB"
        assert EcucAffectionEnum.PC_AFFECTS_PB == "PC-AFFECTS-PB"


class TestEcucConfigurationClassAffection:
    """Test class for EcucConfigurationClassAffection against R4.1.3 Table 2.13."""

    def test_initialization_defaults(self):
        affection = EcucConfigurationClassAffection()
        assert affection.getAffectedRefs() == []
        assert affection.getAffectionKind() is None

    def test_base_is_arobject(self):
        """R4.1.3 Table 2.13 names ARObject as the Base row."""
        assert EcucConfigurationClassAffection.__mro__[1] is ARObject

    def test_add_affected_ref(self):
        affection = EcucConfigurationClassAffection()
        ref = RefType()
        ref.setValue("/Pkg/Cfg/Param1")
        assert affection.addAffectedRef(ref) is affection
        assert affection.getAffectedRefs() == [ref]
        affection.addAffectedRef(None)
        assert affection.getAffectedRefs() == [ref]

    def test_get_set_affection_kind(self):
        affection = EcucConfigurationClassAffection()
        kind = EcucAffectionEnum().setValue(EcucAffectionEnum.NO_AFFECT)
        assert affection.setAffectionKind(kind) is affection
        assert affection.getAffectionKind() is kind
        affection.setAffectionKind(None)
        assert affection.getAffectionKind() is kind


class TestEcucImplementationConfigurationClass:
    """Test class for EcucImplementationConfigurationClass against R4.1.3 Table 2.10."""

    def test_initialization_defaults(self):
        cfg_class = EcucImplementationConfigurationClass()
        assert cfg_class.getConfigClass() is None
        assert cfg_class.getConfigVariant() is None

    def test_get_set_config_class_and_variant(self):
        cfg_class = EcucImplementationConfigurationClass()
        config_class = EcucConfigurationClassEnum().setValue(EcucConfigurationClassEnum.LINK)
        config_variant = EcucConfigurationVariantEnum().setValue(EcucConfigurationVariantEnum.VARIANT_LINK_TIME)
        assert cfg_class.setConfigClass(config_class) is cfg_class
        assert cfg_class.setConfigVariant(config_variant) is cfg_class
        assert cfg_class.getConfigClass() is config_class
        assert cfg_class.getConfigVariant() is config_variant

    def test_base_is_arobject_and_members_are_own(self):
        """R4.1.3 Table 2.10 names ARObject as the Base row and lists configClass/configVariant on this class."""
        assert EcucImplementationConfigurationClass.__mro__[1] is ARObject
        assert not issubclass(EcucImplementationConfigurationClass, EcucAbstractConfigurationClass)
        assert "configClass" in EcucImplementationConfigurationClass.__init__.__code__.co_names
        assert "configVariant" in EcucImplementationConfigurationClass.__init__.__code__.co_names
        assert "getConfigClass" in EcucImplementationConfigurationClass.__dict__
        assert "setConfigClass" in EcucImplementationConfigurationClass.__dict__
        assert "getConfigVariant" in EcucImplementationConfigurationClass.__dict__
        assert "setConfigVariant" in EcucImplementationConfigurationClass.__dict__


class TestEcucDerivationSpecification:
    """
    Test class for EcucDerivationSpecification functionality against Table 2.38.
    """

    def _make_spec(self):
        return EcucDerivationSpecification()

    def test_initialization(self):
        """
        Test EcucDerivationSpecification __init__ defaults.
        """
        derivation_spec = self._make_spec()
        assert derivation_spec.getCalculationFormula() is None
        assert derivation_spec.getEcucQueries() == []
        assert derivation_spec.getInformalFormula() is None

    def test_set_get_calculation_formula(self):
        """
        Test setCalculationFormula stores a formula and returns self.
        """
        derivation_spec = self._make_spec()
        formula = EcucParameterDerivationFormula()
        result = derivation_spec.setCalculationFormula(formula)
        assert result is derivation_spec
        assert derivation_spec.getCalculationFormula() is formula

    def test_create_get_ecuc_queries(self):
        """
        Test createEcucQuery appends an EcucQuery and returns it for chaining.
        """
        derivation_spec = self._make_spec()
        query = derivation_spec.createEcucQuery("Q1")
        assert query is not None
        assert query.getShortName() == "Q1"
        assert derivation_spec.getEcucQueries() == [query]
        assert derivation_spec.getEcucQuery("Q1") is query

    def test_set_get_informal_formula(self):
        """
        Test setInformalFormula stores an MlFormula and returns self.
        """
        derivation_spec = self._make_spec()
        formula = MlFormula()
        result = derivation_spec.setInformalFormula(formula)
        assert result is derivation_spec
        assert derivation_spec.getInformalFormula() is formula


class TestEcucParameterDef:
    """
    Test class for EcucParameterDef functionality.
    This class contains test methods for validating the behavior of
    the EcucParameterDef class, including its initialization and methods.
    """

    def test_derives_ecuc_common_attributes(self):
        """
        Test that EcucParameterDef derives EcucCommonAttributes per the Table 2.14 Base row.
        """
        assert EcucParameterDef.__mro__[1] is EcucCommonAttributes

    def test_accessor_return_annotations(self):
        """
        Test that the EcucParameterDef setters declare their return type.
        """
        for accessor in (
            EcucParameterDef.setDerivation,
            EcucParameterDef.setSymbolicNameValue,
            EcucParameterDef.setWithAuto,
        ):
            assert get_type_hints(accessor)["return"] is EcucParameterDef

    def test_abstract_class_cannot_be_instantiated(self):
        """
        Test that EcucParameterDef abstract class cannot be instantiated directly.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        with pytest.raises(TypeError, match="EcucParameterDef is an abstract class"):
            EcucParameterDef(parent, "TestParameterDef")

    def test_concrete_subclass_initialization(self):
        """
        Test that a concrete subclass of EcucParameterDef can be instantiated.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        param_def = EcucBooleanParamDef(parent, "TestParameterDef")

        assert param_def is not None
        assert param_def.getShortName() == "TestParameterDef"
        assert param_def.getDerivation() is None
        assert param_def.getSymbolicNameValue() is None
        assert param_def.getWithAuto() is None

    def test_setter_methods(self):
        """
        Test EcucParameterDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        param_def = EcucBooleanParamDef(parent, "TestParameterDef")

        # Test setDerivation
        derivation = EcucDerivationSpecification()
        result = param_def.setDerivation(derivation)
        assert result == param_def
        assert param_def.getDerivation() == derivation

        # Test setSymbolicNameValue
        result = param_def.setSymbolicNameValue(True)
        assert result == param_def
        assert param_def.getSymbolicNameValue() is True

        # Test setWithAuto
        result = param_def.setWithAuto(True)
        assert result == param_def
        assert param_def.getWithAuto() is True


class TestEcucBooleanParamDef:
    """
    Test class for EcucBooleanParamDef functionality.
    This class contains test methods for validating the behavior of
    the EcucBooleanParamDef class, including its initialization and methods.
    """

    def test_initialization(self):
        """
        Test EcucBooleanParamDef class initialization.
        Verifies that the EcucBooleanParamDef can be properly instantiated.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        bool_param = EcucBooleanParamDef(parent, "TestBooleanParam")

        assert bool_param is not None
        assert bool_param.getShortName() == "TestBooleanParam"
        assert bool_param.getDefaultValue() is None

    def test_setter_methods(self):
        """
        Test EcucBooleanParamDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        bool_param = EcucBooleanParamDef(parent, "TestBooleanParam")

        # Test setDefaultValue
        result = bool_param.setDefaultValue(True)
        assert result == bool_param
        assert bool_param.getDefaultValue() is True

    def test_set_default_value_none_no_op(self):
        """
        Test that setDefaultValue(None) is a no-op and does not overwrite an existing defaultValue.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        bool_param = EcucBooleanParamDef(parent, "TestBooleanParam")

        assert bool_param.setDefaultValue(None) is bool_param
        assert bool_param.getDefaultValue() is None

        bool_param.setDefaultValue(Boolean().setValue(True))
        assert bool_param.setDefaultValue(None) is bool_param
        assert bool_param.getDefaultValue().getValue() is True

    def test_member_annotations(self):
        """
        getDefaultValue/setDefaultValue shall resolve to Optional[Boolean] / EcucBooleanParamDef
        (Rule 0003/0006 get_type_hints pin; spec Mult. 0..1 → Optional; the quoted self-return is
        this module's required forward-ref form, no PEP 563 here).
        """
        assert get_type_hints(EcucBooleanParamDef.getDefaultValue)["return"] == Optional[Boolean]
        assert get_type_hints(EcucBooleanParamDef.setDefaultValue)["value"] == Optional[Boolean]
        assert get_type_hints(EcucBooleanParamDef.setDefaultValue)["return"] is EcucBooleanParamDef


class TestEcucAbstractReferenceDef:
    """
    Test class for EcucAbstractReferenceDef functionality against Table 2.26.
    """

    def test_abstract_instantiation_raises_error(self):
        """
        Test that EcucAbstractReferenceDef cannot be directly instantiated.
        Verifies that attempting to instantiate the abstract class raises a TypeError.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")

        with pytest.raises(TypeError, match="Cannot instantiate abstract class EcucAbstractReferenceDef"):
            EcucAbstractReferenceDef(parent, "TestAbstractRefDef")

    def test_subclass_instantiation(self):
        """
        Test that a subclass of EcucAbstractReferenceDef can be instantiated.
        """

        class ConcreteAbstractReferenceDef(EcucAbstractReferenceDef):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        concrete = ConcreteAbstractReferenceDef(parent, "TestConcrete")

        assert concrete is not None
        assert concrete.getShortName() == "TestConcrete"

    def test_get_set_with_auto(self):
        """
        Test getWithAuto/setWithAuto against Table 2.26.
        Verifies the default is None and that a None value is a no-op.
        """

        class ConcreteAbstractReferenceDef(EcucAbstractReferenceDef):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        concrete = ConcreteAbstractReferenceDef(parent, "TestWithAuto")

        assert concrete.getWithAuto() is None

        result = concrete.setWithAuto(True)
        assert result == concrete
        assert concrete.getWithAuto() is True

        # None value is a no-op
        concrete.setWithAuto(False)
        concrete.setWithAuto(None)
        assert concrete.getWithAuto() is False


class TestEcucAbstractInternalReferenceDef:
    """
    Test class for EcucAbstractInternalReferenceDef functionality.
    This class tests the abstract class behavior and verifies that attempting to
    instantiate it directly raises a TypeError.
    """

    def test_abstract_instantiation_raises_error(self):
        """
        Test that EcucAbstractInternalReferenceDef cannot be directly instantiated.
        Verifies that attempting to instantiate the abstract class raises a TypeError.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")

        with pytest.raises(TypeError, match="Cannot instantiate abstract class EcucAbstractInternalReferenceDef"):
            EcucAbstractInternalReferenceDef(parent, "TestAbstractInternalRefDef")

    def test_subclass_instantiation(self):
        """
        Test that a subclass of EcucAbstractInternalReferenceDef can be instantiated.
        """

        class ConcreteAbstractInternalReferenceDef(EcucAbstractInternalReferenceDef):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        concrete = ConcreteAbstractInternalReferenceDef(parent, "TestConcrete")

        assert concrete is not None
        assert concrete.getShortName() == "TestConcrete"
        assert concrete.getRequiresSymbolicNameValue() is None

    def test_setter_methods(self):
        """
        Test EcucAbstractInternalReferenceDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """

        class ConcreteAbstractInternalReferenceDef(EcucAbstractInternalReferenceDef):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        concrete = ConcreteAbstractInternalReferenceDef(parent, "TestConcrete")

        result = concrete.setRequiresSymbolicNameValue(True)
        assert result == concrete
        assert concrete.getRequiresSymbolicNameValue() is True


class TestEcucAbstractExternalReferenceDef:
    """
    Test class for EcucAbstractExternalReferenceDef functionality.
    This class tests the abstract class behavior and verifies that attempting to
    instantiate it directly raises a TypeError.
    """

    def test_abstract_instantiation_raises_error(self):
        """
        Test that EcucAbstractExternalReferenceDef cannot be directly instantiated.
        Verifies that attempting to instantiate the abstract class raises a TypeError.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")

        with pytest.raises(TypeError, match="Cannot instantiate abstract class EcucAbstractExternalReferenceDef"):
            EcucAbstractExternalReferenceDef(parent, "TestAbstractExternalRefDef")


class TestEcucSymbolicNameReferenceDef:
    """
    Test class for EcucSymbolicNameReferenceDef functionality.
    This class contains test methods for validating the behavior of
    the EcucSymbolicNameReferenceDef class, including its initialization and methods.
    """

    def test_initialization(self):
        """
        Test EcucSymbolicNameReferenceDef class initialization.
        Verifies that the EcucSymbolicNameReferenceDef can be properly instantiated.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        symbolic_ref = EcucSymbolicNameReferenceDef(parent, "TestSymbolicNameRef")

        assert symbolic_ref is not None
        assert symbolic_ref.getShortName() == "TestSymbolicNameRef"
        assert symbolic_ref.getDestinationRef() is None

    def test_setter_methods(self):
        """
        Test EcucSymbolicNameReferenceDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        symbolic_ref = EcucSymbolicNameReferenceDef(parent, "TestSymbolicNameRef")

        ref = EcucDestinationUriDefRefType()
        result = symbolic_ref.setDestinationRef(ref)
        assert result == symbolic_ref
        assert symbolic_ref.getDestinationRef() == ref


class TestEcucChoiceReferenceDef:
    """
    Test class for EcucChoiceReferenceDef functionality against Table 2.30.
    """

    def test_initialization(self):
        """
        Test EcucChoiceReferenceDef __init__ defaults.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        choice_ref = EcucChoiceReferenceDef(parent, "TestChoiceRef")

        assert choice_ref is not None
        assert choice_ref.getShortName() == "TestChoiceRef"
        assert choice_ref.getDestinationRefs() == []

    def test_add_get_destination_refs(self):
        """
        Test addDestinationRef appends and returns self for chaining.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        choice_ref = EcucChoiceReferenceDef(parent, "TestChoiceRef")

        ref = RefType()
        ref.setValue("/AUTOSAR/Can/CanConfigSet")
        result = choice_ref.addDestinationRef(ref)
        assert result == choice_ref
        assert choice_ref.getDestinationRefs() == [ref]

    def test_add_destination_ref_none_is_noop(self):
        """
        Test adding a None destination ref is a no-op.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        choice_ref = EcucChoiceReferenceDef(parent, "TestChoiceRef")

        choice_ref.addDestinationRef(None)
        assert choice_ref.getDestinationRefs() == []


class TestEcucReferenceDef:
    """
    Test class for EcucReferenceDef functionality.
    This class contains test methods for validating the behavior of
    the EcucReferenceDef class, including its initialization and methods.
    """

    def test_initialization(self):
        """
        Test EcucReferenceDef class initialization.
        Verifies that the EcucReferenceDef can be properly instantiated.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        ref_def = EcucReferenceDef(parent, "TestRefDef")

        assert ref_def is not None
        assert ref_def.getShortName() == "TestRefDef"
        assert ref_def.getDestinationRef() is None

    def test_setter_methods(self):
        """
        Test EcucReferenceDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        ref_def = EcucReferenceDef(parent, "TestRefDef")

        ref = EcucDestinationUriDefRefType()
        result = ref_def.setDestinationRef(ref)
        assert result == ref_def
        assert ref_def.getDestinationRef() == ref


class TestEcucUriReferenceDef:
    """
    Test class for EcucUriReferenceDef functionality.
    This class contains test methods for validating the behavior of
    the EcucUriReferenceDef class, including its initialization and methods.
    """

    def test_initialization(self):
        """
        Test EcucUriReferenceDef class initialization.
        Verifies that the EcucUriReferenceDef can be properly instantiated.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        uri_ref_def = EcucUriReferenceDef(parent, "TestUriRefDef")

        assert uri_ref_def is not None
        assert uri_ref_def.getShortName() == "TestUriRefDef"
        assert uri_ref_def.getDestinationUriRef() is None

    def test_setter_methods(self):
        """
        Test EcucUriReferenceDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        uri_ref_def = EcucUriReferenceDef(parent, "TestUriRefDef")

        uri_ref = EcucDestinationUriDefRefType()
        result = uri_ref_def.setDestinationUriRef(uri_ref)
        assert result == uri_ref_def
        assert uri_ref_def.getDestinationUriRef() == uri_ref


class TestEcucForeignReferenceDef:
    """
    Test class for EcucForeignReferenceDef functionality.
    This class contains test methods for validating the behavior of
    the EcucForeignReferenceDef class, including its initialization and methods.
    """

    def test_initialization(self):
        """
        Test EcucForeignReferenceDef __init__ defaults.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        foreign_ref_def = EcucForeignReferenceDef(parent, "TestForeignRefDef")

        assert foreign_ref_def is not None
        assert foreign_ref_def.getShortName() == "TestForeignRefDef"
        assert foreign_ref_def.getDestinationType() is None

    def test_setter_methods(self):
        """
        Test EcucForeignReferenceDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        foreign_ref_def = EcucForeignReferenceDef(parent, "TestForeignRefDef")

        # Test setDestinationType
        result = foreign_ref_def.setDestinationType("TestType")
        assert result == foreign_ref_def
        assert foreign_ref_def.getDestinationType() == "TestType"

    def test_set_destination_type_none_no_op(self):
        """
        Test that setDestinationType(None) is a no-op and does not overwrite an existing destinationType.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        foreign_ref_def = EcucForeignReferenceDef(parent, "TestForeignRefDef")

        assert foreign_ref_def.setDestinationType(None) is foreign_ref_def
        assert foreign_ref_def.getDestinationType() is None

        foreign_ref_def.setDestinationType(String().setValue("Frame"))
        assert foreign_ref_def.setDestinationType(None) is foreign_ref_def
        assert foreign_ref_def.getDestinationType().getValue() == "Frame"

    def test_setter_returns_self(self):
        """
        Test that the setter returns self for method chaining (Rule 0004).
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        foreign_ref_def = EcucForeignReferenceDef(parent, "TestForeignRefDef")

        assert foreign_ref_def.setDestinationType(String().setValue("Frame")) is foreign_ref_def

    def test_member_annotations(self):
        """
        getDestinationType/setDestinationType shall resolve to Optional[String] / EcucForeignReferenceDef
        (Rule 0003/0006 get_type_hints pin; spec Mult. 0..1 → Optional; the quoted self-return is this
        module's required forward-ref form, no PEP 563 here).
        """
        assert get_type_hints(EcucForeignReferenceDef.getDestinationType)["return"] == Optional[String]
        assert get_type_hints(EcucForeignReferenceDef.setDestinationType)["value"] == Optional[String]
        assert get_type_hints(EcucForeignReferenceDef.setDestinationType)["return"] is EcucForeignReferenceDef

    def test_docstrings_verbatim(self):
        """
        Member docstrings must carry the Table 2.31 Notes verbatim (Rule 0001.4/0012).
        """
        assert EcucForeignReferenceDef.__doc__ is not None, "Class docstring must contain spec Note"
        assert "Specify a reference to an XML description of an entity described in another AUTOSAR template." in EcucForeignReferenceDef.__doc__, "Class docstring must contain spec Note verbatim"

        note = "The type in the AUTOSAR Metamodel to which instance this reference is allowed to point to."
        for method_name in ("getDestinationType", "setDestinationType"):
            method = getattr(EcucForeignReferenceDef, method_name)
            assert method.__doc__ is not None, "%s must have a docstring" % method_name
            assert note in method.__doc__, "%s docstring must contain the spec Note verbatim" % method_name


class TestEcucInstanceReferenceDef:
    """
    Test class for EcucInstanceReferenceDef functionality.
    This class contains test methods for validating the behavior of
    the EcucInstanceReferenceDef class, including its initialization and methods.
    """

    def test_initialization(self):
        """
        Test EcucInstanceReferenceDef __init__ defaults.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        instance_ref_def = EcucInstanceReferenceDef(parent, "TestInstanceRefDef")

        assert instance_ref_def is not None
        assert instance_ref_def.getShortName() == "TestInstanceRefDef"
        assert instance_ref_def.getDestinationContext() is None
        assert instance_ref_def.getDestinationType() is None

    def test_setter_methods(self):
        """
        Test EcucInstanceReferenceDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        instance_ref_def = EcucInstanceReferenceDef(parent, "TestInstanceRefDef")

        # Test setDestinationContext
        result = instance_ref_def.setDestinationContext("SW-COMPONENT-PROTOTYPE R-PORT-PROTOTYPE")
        assert result == instance_ref_def
        assert instance_ref_def.getDestinationContext() == "SW-COMPONENT-PROTOTYPE R-PORT-PROTOTYPE"

        # Test setDestinationType
        result = instance_ref_def.setDestinationType("VARIABLE-DATA-PROTOTYPE")
        assert result == instance_ref_def
        assert instance_ref_def.getDestinationType() == "VARIABLE-DATA-PROTOTYPE"


class TestEcucAbstractStringParamDef:
    """
    Test class for EcucAbstractStringParamDef functionality.
    This class tests the abstract class behavior and verifies that attempting to
    instantiate it directly raises a TypeError.
    """

    def test_abstract_instantiation_raises_error(self):
        """
        Test that EcucAbstractStringParamDef cannot be directly instantiated.
        Verifies that attempting to instantiate the abstract class raises a TypeError.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")

        with pytest.raises(TypeError, match="Cannot instantiate abstract class EcucAbstractStringParamDef"):
            EcucAbstractStringParamDef(parent, "TestAbstractStringParamDef")

    def test_derives_ecuc_parameter_def(self):
        """
        Test that EcucAbstractStringParamDef derives EcucParameterDef per the Table 2.18 Base row.
        """
        assert EcucAbstractStringParamDef.__mro__[1] is EcucParameterDef

    def test_accessor_return_annotations(self):
        """
        Test that the EcucAbstractStringParamDef setters declare their return type.
        """
        for accessor in (
            EcucAbstractStringParamDef.setDefaultValue,
            EcucAbstractStringParamDef.setMaxLength,
            EcucAbstractStringParamDef.setMinLength,
            EcucAbstractStringParamDef.setRegularExpression,
        ):
            assert get_type_hints(accessor)["return"] is EcucAbstractStringParamDef


class TestEcucStringParamDef:
    """
    Test class for EcucStringParamDef functionality.
    This class contains test methods for validating the behavior of
    the EcucStringParamDef class, including its initialization and methods.
    """

    def test_initialization(self):
        """
        Test EcucStringParamDef class initialization.
        Verifies that the EcucStringParamDef can be properly instantiated.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        string_param_def = EcucStringParamDef(parent, "TestStringParamDef")

        assert string_param_def is not None
        assert string_param_def.getShortName() == "TestStringParamDef"
        assert string_param_def.getDefaultValue() is None
        assert string_param_def.getMaxLength() is None
        assert string_param_def.getMinLength() is None
        assert string_param_def.getRegularExpression() is None

    def test_setter_methods(self):
        """
        Test EcucStringParamDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        string_param_def = EcucStringParamDef(parent, "TestStringParamDef")

        # Test setDefaultValue
        result = string_param_def.setDefaultValue("test value")
        assert result == string_param_def
        assert string_param_def.getDefaultValue() == "test value"

        # Test setMaxLength
        result = string_param_def.setMaxLength(20)
        assert result == string_param_def
        assert string_param_def.getMaxLength() == 20

        # Test setMinLength
        result = string_param_def.setMinLength(5)
        assert result == string_param_def
        assert string_param_def.getMinLength() == 5

        # Test setRegularExpression
        result = string_param_def.setRegularExpression(r"\w+")
        assert result == string_param_def
        assert string_param_def.getRegularExpression() == r"\w+"


class TestEcucFunctionNameDef:
    """
    Test class for EcucFunctionNameDef functionality.
    This class contains test methods for validating the behavior of
    the EcucFunctionNameDef class, including its initialization and methods.
    """

    def test_initialization(self):
        """
        Test EcucFunctionNameDef class initialization.
        Verifies that the EcucFunctionNameDef can be properly instantiated.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        func_name_def = EcucFunctionNameDef(parent, "TestFunctionNameDef")

        assert func_name_def is not None
        assert func_name_def.getShortName() == "TestFunctionNameDef"
        assert func_name_def.getDefaultValue() is None
        assert func_name_def.getMaxLength() is None
        assert func_name_def.getMinLength() is None
        assert func_name_def.getRegularExpression() is None


class TestEcucLinkerSymbolDef:
    """
    Test class for EcucLinkerSymbolDef functionality.
    This class contains test methods for validating the behavior of
    the EcucLinkerSymbolDef class, including its initialization and methods.
    """

    def _make_symbol(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        symbol = EcucLinkerSymbolDef(parent, "TestLinkerSymbolDef")
        return parent, symbol

    def test_initialization(self):
        """
        Test EcucLinkerSymbolDef class initialization.
        Verifies that the EcucLinkerSymbolDef can be properly instantiated.
        """
        parent, symbol = self._make_symbol()
        assert symbol is not None
        assert symbol.getShortName() == "TestLinkerSymbolDef"
        assert symbol.getDefaultValue() is None
        assert symbol.getMaxLength() is None
        assert symbol.getMinLength() is None
        assert symbol.getRegularExpression() is None

    def test_setter_methods(self):
        """
        Test EcucLinkerSymbolDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        parent, symbol = self._make_symbol()
        result = symbol.setDefaultValue("MySymbol")
        assert result == symbol
        assert symbol.getDefaultValue() == "MySymbol"
        result = symbol.setMaxLength(255)
        assert result == symbol
        assert symbol.getMaxLength() == 255
        result = symbol.setMinLength(1)
        assert result == symbol
        assert symbol.getMinLength() == 1
        result = symbol.setRegularExpression(r"\w+")
        assert result == symbol
        assert symbol.getRegularExpression() == r"\w+"

    def test_inheritance(self):
        """
        Test EcucLinkerSymbolDef derives from EcucAbstractStringParamDef (Table 2.21 Base, most-derived).
        """
        parent, symbol = self._make_symbol()
        assert isinstance(symbol, EcucAbstractStringParamDef)

    def test_docstrings_verbatim(self):
        """
        Test the class docstring carries the Table 2.21 Note verbatim + the class requirement [TPS_ECUC_02031].
        """
        expected = inspect.cleandoc("""
            Configuration parameter type for Linker Symbol Names like those used to specify memory locations of variables and constants.

            [TPS_ECUC_02031] Restriction on the length of EcucLinkerSymbolDef values and defaultValue The restriction on the length of the default value and the value of a EcucLinkerSymbolDef is set to 255 characters.
            """)
        assert inspect.cleandoc(EcucLinkerSymbolDef.__doc__) == expected


class TestEcucMultilineStringParamDef:
    """
    Test class for EcucMultilineStringParamDef functionality.
    This class contains test methods for validating the behavior of
    the EcucMultilineStringParamDef class, including its initialization and methods.
    """

    def _make_multiline(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        multiline = EcucMultilineStringParamDef(parent, "TestMultilineStringParamDef")
        return parent, multiline

    def test_initialization(self):
        """
        Test EcucMultilineStringParamDef class initialization.
        Verifies that the EcucMultilineStringParamDef can be properly instantiated.
        """
        parent, multiline = self._make_multiline()
        assert multiline is not None
        assert multiline.getShortName() == "TestMultilineStringParamDef"
        assert multiline.getDefaultValue() is None
        assert multiline.getMaxLength() is None
        assert multiline.getMinLength() is None
        assert multiline.getRegularExpression() is None

    def test_setter_methods(self):
        """
        Test EcucMultilineStringParamDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        parent, multiline = self._make_multiline()
        result = multiline.setDefaultValue("line1\nline2")
        assert result == multiline
        assert multiline.getDefaultValue() == "line1\nline2"
        result = multiline.setMaxLength(100)
        assert result == multiline
        assert multiline.getMaxLength() == 100
        result = multiline.setMinLength(2)
        assert result == multiline
        assert multiline.getMinLength() == 2
        result = multiline.setRegularExpression(r"\w+")
        assert result == multiline
        assert multiline.getRegularExpression() == r"\w+"


class TestEcucIntegerParamDef:
    """
    Test class for EcucIntegerParamDef functionality.
    This class contains test methods for validating the behavior of
    the EcucIntegerParamDef class, including its initialization and methods.
    """

    def test_derives_ecuc_parameter_def(self):
        """
        Test that EcucIntegerParamDef derives EcucParameterDef per the Table 2.16 Base row.
        """
        assert EcucIntegerParamDef.__mro__[1] is EcucParameterDef

    def test_initialization(self):
        """
        Test EcucIntegerParamDef class initialization.
        Verifies that the EcucIntegerParamDef can be properly instantiated.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        int_param_def = EcucIntegerParamDef(parent, "TestIntegerParamDef")

        assert int_param_def is not None
        assert int_param_def.getShortName() == "TestIntegerParamDef"
        assert int_param_def.getDefaultValue() is None
        assert int_param_def.getMax() is None
        assert int_param_def.getMin() is None

    def test_setter_methods(self):
        """
        Test EcucIntegerParamDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        int_param_def = EcucIntegerParamDef(parent, "TestIntegerParamDef")

        # Test setDefaultValue
        result = int_param_def.setDefaultValue(42)
        assert result == int_param_def
        assert int_param_def.getDefaultValue() == 42

        # Test setMax
        result = int_param_def.setMax(100)
        assert result == int_param_def
        assert int_param_def.getMax() == 100

        # Test setMin
        result = int_param_def.setMin(0)
        assert result == int_param_def
        assert int_param_def.getMin() == 0


class TestEcucEnumerationLiteralDef:
    """
    Test class for EcucEnumerationLiteralDef functionality.
    This class contains test methods for validating the behavior of
    the EcucEnumerationLiteralDef class, including its initialization.
    """

    def test_initialization(self):
        """
        Test EcucEnumerationLiteralDef class initialization.
        Verifies that the EcucEnumerationLiteralDef can be properly instantiated
        with a parent and short name.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        enum_literal_def = EcucEnumerationLiteralDef(parent, "TestEnumLiteralDef")

        assert enum_literal_def is not None
        assert enum_literal_def.getShortName() == "TestEnumLiteralDef"

    def test_setter_methods(self):
        """
        Test EcucEnumerationLiteralDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        enum_literal_def = EcucEnumerationLiteralDef(parent, "TestEnumLiteralDef")

        # Test setEcucCond
        condition_spec = EcucConditionSpecification()
        result = enum_literal_def.setEcucCond(condition_spec)
        assert result == enum_literal_def
        assert enum_literal_def.getEcucCond() == condition_spec

        # Test setOrigin
        result = enum_literal_def.setOrigin("TestOrigin")
        assert result == enum_literal_def
        assert enum_literal_def.getOrigin() == "TestOrigin"


class TestEcucEnumerationParamDef:
    """
    Test class for EcucEnumerationParamDef functionality.
    This class contains test methods for validating the behavior of
    the EcucEnumerationParamDef class, including its initialization and methods.
    """

    def test_initialization(self):
        """
        Test EcucEnumerationParamDef class initialization.
        Verifies that the EcucEnumerationParamDef can be properly instantiated.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        enum_param_def = EcucEnumerationParamDef(parent, "TestEnumerationParamDef")

        assert enum_param_def is not None
        assert enum_param_def.getShortName() == "TestEnumerationParamDef"
        assert enum_param_def.getDefaultValue() is None
        assert enum_param_def.getLiterals() == []

    def test_setter_methods(self):
        """
        Test EcucEnumerationParamDef setter methods.
        Verifies that setter methods work correctly and return self for method chaining.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        enum_param_def = EcucEnumerationParamDef(parent, "TestEnumerationParamDef")

        # Test setDefaultValue
        result = enum_param_def.setDefaultValue("test_value")
        assert result == enum_param_def
        assert enum_param_def.getDefaultValue() == "test_value"

    def test_createLiteral(self):
        """
        Test EcucEnumerationParamDef createLiteral method.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        enum_param_def = EcucEnumerationParamDef(parent, "TestEnumerationParamDef")

        literal = enum_param_def.createLiteral("TestLiteral")
        assert literal is not None
        assert literal.getShortName() == "TestLiteral"

        literals = enum_param_def.getLiterals()
        assert len(literals) == 1
        assert literals[0] == literal

    def test_createLiteral_duplicate(self):
        """
        Test EcucEnumerationParamDef createLiteral method with duplicate name.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        enum_param_def = EcucEnumerationParamDef(parent, "TestEnumerationParamDef")

        literal1 = enum_param_def.createLiteral("TestLiteral")
        assert literal1 is not None
        assert len(enum_param_def.getLiterals()) == 1

        # Try to create the same literal again
        literal2 = enum_param_def.createLiteral("TestLiteral")
        assert literal2 is not None
        assert literal1 == literal2  # Should return the same instance
        assert len(enum_param_def.getLiterals()) == 1  # Count should still be 1


class TestEcucAddInfoParamDef:
    """
    Test class for EcucAddInfoParamDef functionality.
    This class contains test methods for validating the behavior of
    the EcucAddInfoParamDef class, including its initialization and methods.
    """

    def _make_add_info(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        add_info = EcucAddInfoParamDef(parent, "TestAddInfoParamDef")
        return parent, add_info

    def test_initialization(self):
        """
        Test EcucAddInfoParamDef class initialization.
        Verifies that the EcucAddInfoParamDef can be properly instantiated.
        """
        parent, add_info = self._make_add_info()
        assert add_info is not None
        assert add_info.getShortName() == "TestAddInfoParamDef"


class TestEcucFloatParamDef:
    def test_initialization(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("AUTOSAR")
        short_name = "TestFloatParam"
        float_param = EcucFloatParamDef(parent, short_name)

        assert float_param.getShortName() == short_name
        assert float_param.getDefaultValue() is None
        assert float_param.getMax() is None
        assert float_param.getMin() is None

    def test_set_and_get_default_value(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("AUTOSAR")
        float_param = EcucFloatParamDef(parent, "TestFloatParam")

        default_value = 3.14
        float_param.setDefaultValue(default_value)

        assert float_param.getDefaultValue() == default_value

    def test_set_and_get_max_value(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("AUTOSAR")
        float_param = EcucFloatParamDef(parent, "TestFloatParam")

        max_value = 100.0
        float_param.setMax(max_value)

        assert float_param.getMax() == max_value

    def test_set_and_get_min_value(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("AUTOSAR")
        float_param = EcucFloatParamDef(parent, "TestFloatParam")

        min_value = 0.0
        float_param.setMin(min_value)

        assert float_param.getMin() == min_value

    def test_set_max_to_none(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("AUTOSAR")
        float_param = EcucFloatParamDef(parent, "TestFloatParam")

        float_param.setMax(None)

        assert float_param.getMax() is None

    def test_set_min_to_none(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("AUTOSAR")
        float_param = EcucFloatParamDef(parent, "TestFloatParam")

        float_param.setMin(None)

        assert float_param.getMin() is None

    def test_set_default_value_none_no_op(self):
        """
        Test that setDefaultValue(None) is a no-op and does not overwrite an existing defaultValue.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("AUTOSAR")
        float_param = EcucFloatParamDef(parent, "TestFloatParam")

        assert float_param.setDefaultValue(None) is float_param
        assert float_param.getDefaultValue() is None

        float_param.setDefaultValue(Float().setValue("3.14"))
        assert float_param.setDefaultValue(None) is float_param
        assert float_param.getDefaultValue().getValue() == 3.14

    def test_setter_returns_self(self):
        """
        Test that every setter returns self for method chaining (Rule 0004).
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("AUTOSAR")
        float_param = EcucFloatParamDef(parent, "TestFloatParam")

        assert float_param.setDefaultValue(Float().setValue("1.5")) is float_param
        assert float_param.setMax(Limit().setValue("99.5")) is float_param
        assert float_param.setMin(Limit().setValue("0.0")) is float_param

    def test_member_annotations(self):
        """
        getDefaultValue/setDefaultValue/getMax/setMax/getMin/setMin shall resolve to
        Optional[Float]/Optional[Limit] / EcucFloatParamDef (Rule 0003/0006 get_type_hints pin;
        spec Mult. 0..1 → Optional; the quoted self-return is this module's required forward-ref
        form, no PEP 563 here).
        """
        assert get_type_hints(EcucFloatParamDef.getDefaultValue)["return"] == Optional[Float]
        assert get_type_hints(EcucFloatParamDef.setDefaultValue)["value"] == Optional[Float]
        assert get_type_hints(EcucFloatParamDef.setDefaultValue)["return"] is EcucFloatParamDef
        assert get_type_hints(EcucFloatParamDef.getMax)["return"] == Optional[Limit]
        assert get_type_hints(EcucFloatParamDef.setMax)["value"] == Optional[Limit]
        assert get_type_hints(EcucFloatParamDef.setMax)["return"] is EcucFloatParamDef
        assert get_type_hints(EcucFloatParamDef.getMin)["return"] == Optional[Limit]
        assert get_type_hints(EcucFloatParamDef.setMin)["value"] == Optional[Limit]
        assert get_type_hints(EcucFloatParamDef.setMin)["return"] is EcucFloatParamDef


class TestEcucChoiceContainerDef:
    def test_derives_ecuc_container_def(self):
        """
        Test that EcucChoiceContainerDef derives EcucContainerDef per the Table 2.5 Base row.
        """
        assert EcucChoiceContainerDef.__mro__[1] is EcucContainerDef

    def test_initialization(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("AUTOSAR")
        short_name = "TestChoiceContainer"
        choice_container = EcucChoiceContainerDef(parent, short_name)

        assert choice_container.getShortName() == short_name
        assert choice_container.getChoices() == []

    def test_createEcucParamConfContainerDef(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("AUTOSAR")
        short_name = "TestChoiceContainer"
        choice_container = EcucChoiceContainerDef(parent, short_name)

        param_conf_container = choice_container.createEcucParamConfContainerDef("TestParamConfContainer")
        assert param_conf_container.getShortName() == "TestParamConfContainer"
        assert isinstance(param_conf_container, EcucParamConfContainerDef)
        assert param_conf_container in choice_container.getChoices()

    def test_createEcucParamConfContainerDef_duplicate(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("AUTOSAR")
        short_name = "TestChoiceContainer"
        choice_container = EcucChoiceContainerDef(parent, short_name)

        choice_container.createEcucParamConfContainerDef("TestParamConfContainer")
        param_conf_container_duplicate = choice_container.createEcucParamConfContainerDef("TestParamConfContainer")

        assert len(choice_container.getChoices()) == 1
        assert param_conf_container_duplicate.getShortName() == "TestParamConfContainer"

    def test_getChoices(self):
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("AUTOSAR")
        short_name = "TestChoiceContainer"
        choice_container = EcucChoiceContainerDef(parent, short_name)

        choice_container.createEcucParamConfContainerDef("Choice1")
        choice_container.createEcucParamConfContainerDef("Choice2")

        choices = choice_container.getChoices()
        assert len(choices) == 2
        assert choices[0].getShortName() == "Choice1"
        assert choices[1].getShortName() == "Choice2"


class TestEcucParamConfContainerDef:
    """
    Test class for EcucParamConfContainerDef functionality.
    This class contains test methods for validating the behavior of
    the EcucParamConfContainerDef class, including its initialization and methods.
    """

    def test_derives_ecuc_container_def(self):
        """
        Test that EcucParamConfContainerDef derives EcucContainerDef per the Table 2.4 Base row.
        """
        assert EcucParamConfContainerDef.__mro__[1] is EcucContainerDef

    def test_initialization(self):
        """
        Test EcucParamConfContainerDef class initialization.
        Verifies that the EcucParamConfContainerDef can be properly instantiated.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        param_conf_container = EcucParamConfContainerDef(parent, "TestParamConfContainerDef")

        assert param_conf_container is not None
        assert param_conf_container.getShortName() == "TestParamConfContainerDef"
        assert param_conf_container.getMultipleConfigurationContainer() is None
        assert param_conf_container.getParameters() == []
        assert param_conf_container.getReferences() == []
        assert param_conf_container.getSubContainers() == []

    def test_multiple_configuration_container_setter(self):
        """
        Test EcucParamConfContainerDef multipleConfigurationContainer getter/setter.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        param_conf_container = EcucParamConfContainerDef(parent, "TestParamConfContainerDef")

        result = param_conf_container.setMultipleConfigurationContainer(True)
        assert result == param_conf_container
        assert param_conf_container.getMultipleConfigurationContainer() is True

        result = param_conf_container.setMultipleConfigurationContainer(None)
        assert result == param_conf_container
        assert param_conf_container.getMultipleConfigurationContainer() is True

    def test_create_methods(self):
        """
        Test EcucParamConfContainerDef create methods.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        param_conf_container = EcucParamConfContainerDef(parent, "TestParamConfContainerDef")

        # Test createEcucBooleanParamDef
        bool_param = param_conf_container.createEcucBooleanParamDef("TestBoolParam")
        assert bool_param is not None
        assert bool_param.getShortName() == "TestBoolParam"
        assert len(param_conf_container.getParameters()) == 1

        # Test createEcucStringParamDef
        string_param = param_conf_container.createEcucStringParamDef("TestStringParam")
        assert string_param is not None
        assert string_param.getShortName() == "TestStringParam"
        assert len(param_conf_container.getParameters()) == 2

        # Test createEcucReferenceDef
        ref = param_conf_container.createEcucReferenceDef("TestRef")
        assert ref is not None
        assert ref.getShortName() == "TestRef"
        assert len(param_conf_container.getReferences()) == 1

        # Test createEcucChoiceReferenceDef
        choice_ref = param_conf_container.createEcucChoiceReferenceDef("TestChoiceRef")
        assert choice_ref is not None
        assert choice_ref.getShortName() == "TestChoiceRef"
        assert len(param_conf_container.getReferences()) == 2

        # Test createEcucInstanceReferenceDef
        instance_ref = param_conf_container.createEcucInstanceReferenceDef("TestInstanceRef")
        assert instance_ref is not None
        assert instance_ref.getShortName() == "TestInstanceRef"
        assert len(param_conf_container.getReferences()) == 3

        # Test createEcucChoiceContainerDef
        sub_container = param_conf_container.createEcucChoiceContainerDef("TestSubContainer")
        assert sub_container is not None
        assert sub_container.getShortName() == "TestSubContainer"
        assert len(param_conf_container.getSubContainers()) == 1

    def test_create_methods_duplicate(self):
        """
        Test EcucParamConfContainerDef create methods with duplicate names to test the IsElementExists branch.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        param_conf_container = EcucParamConfContainerDef(parent, "TestParamConfContainerDef")

        # Create an element first
        bool_param1 = param_conf_container.createEcucBooleanParamDef("TestBoolParam")
        assert bool_param1 is not None
        assert len(param_conf_container.getParameters()) == 1

        # Try to create with the same name again (this should return the existing element)
        bool_param2 = param_conf_container.createEcucBooleanParamDef("TestBoolParam")
        assert bool_param2 is not None
        assert bool_param1 == bool_param2  # Should return the same instance
        assert len(param_conf_container.getParameters()) == 1  # Count should still be 1

        # Test the same for other create methods
        string_param1 = param_conf_container.createEcucStringParamDef("TestStringParam")
        assert string_param1 is not None
        assert len(param_conf_container.getParameters()) == 2

        string_param2 = param_conf_container.createEcucStringParamDef("TestStringParam")
        assert string_param2 is not None
        assert string_param1 == string_param2  # Should return the same instance
        assert len(param_conf_container.getParameters()) == 2  # Count should still be 2

        # Test createEcucIntegerParamDef with duplicate
        int_param1 = param_conf_container.createEcucIntegerParamDef("TestIntParam")
        int_param2 = param_conf_container.createEcucIntegerParamDef("TestIntParam")
        assert int_param1 == int_param2
        assert len(param_conf_container.getParameters()) == 3

        # Test createEcucFloatParamDef with duplicate
        float_param1 = param_conf_container.createEcucFloatParamDef("TestFloatParam")
        float_param2 = param_conf_container.createEcucFloatParamDef("TestFloatParam")
        assert float_param1 == float_param2
        assert len(param_conf_container.getParameters()) == 4

        # Test createEcucEnumerationParamDef with duplicate
        enum_param1 = param_conf_container.createEcucEnumerationParamDef("TestEnumParam")
        enum_param2 = param_conf_container.createEcucEnumerationParamDef("TestEnumParam")
        assert enum_param1 == enum_param2
        assert len(param_conf_container.getParameters()) == 5

        # Test createEcucFunctionNameDef with duplicate
        func_param1 = param_conf_container.createEcucFunctionNameDef("TestFuncParam")
        func_param2 = param_conf_container.createEcucFunctionNameDef("TestFuncParam")
        assert func_param1 == func_param2
        assert len(param_conf_container.getParameters()) == 6

        # Test createEcucSymbolicNameReferenceDef with duplicate
        ref1 = param_conf_container.createEcucSymbolicNameReferenceDef("TestRef")
        ref2 = param_conf_container.createEcucSymbolicNameReferenceDef("TestRef")
        assert ref1 == ref2
        assert len(param_conf_container.getReferences()) == 1

        # Test createEcucParamConfContainerDef with duplicate
        container1 = param_conf_container.createEcucParamConfContainerDef("TestContainer")
        container2 = param_conf_container.createEcucParamConfContainerDef("TestContainer")
        assert container1 == container2
        assert len(param_conf_container.getSubContainers()) == 1

    def test_create_ecuc_linker_symbol_def(self):
        """
        Test createEcucLinkerSymbolDef appends a parameter and returns the existing element on duplicate (Table 2.21 aggregated by EcucParamConfContainerDef.parameter).
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        param_conf_container = EcucParamConfContainerDef(parent, "TestParamConfContainerDef")

        linker_symbol_def = param_conf_container.createEcucLinkerSymbolDef("TestLinkerSymbol")
        assert linker_symbol_def is not None
        assert isinstance(linker_symbol_def, EcucLinkerSymbolDef)
        assert linker_symbol_def.getShortName() == "TestLinkerSymbol"
        assert param_conf_container.getParameters() == [linker_symbol_def]

        duplicate = param_conf_container.createEcucLinkerSymbolDef("TestLinkerSymbol")
        assert duplicate is linker_symbol_def
        assert len(param_conf_container.getParameters()) == 1

    def test_create_ecuc_add_info_and_multiline_param_def(self):
        """
        Test createEcucAddInfoParamDef and createEcucMultilineStringParamDef append typed parameters (Table 2.4 parameter row).
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        param_conf_container = EcucParamConfContainerDef(parent, "TestParamConfContainerDef")

        add_info_def = param_conf_container.createEcucAddInfoParamDef("TestAddInfo")
        assert isinstance(add_info_def, EcucAddInfoParamDef)
        assert add_info_def.getShortName() == "TestAddInfo"
        assert param_conf_container.getParameters() == [add_info_def]
        assert param_conf_container.createEcucAddInfoParamDef("TestAddInfo") is add_info_def

        multiline_def = param_conf_container.createEcucMultilineStringParamDef("TestMultiline")
        assert isinstance(multiline_def, EcucMultilineStringParamDef)
        assert param_conf_container.getParameters() == [add_info_def, multiline_def]
        assert param_conf_container.createEcucMultilineStringParamDef("TestMultiline") is multiline_def

    def test_create_ecuc_uri_and_foreign_reference_def(self):
        """
        Test createEcucUriReferenceDef and createEcucForeignReferenceDef append typed references (Table 2.4 reference row).
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        param_conf_container = EcucParamConfContainerDef(parent, "TestParamConfContainerDef")

        uri_ref = param_conf_container.createEcucUriReferenceDef("TestUriRef")
        assert isinstance(uri_ref, EcucUriReferenceDef)
        assert uri_ref.getShortName() == "TestUriRef"
        assert param_conf_container.getReferences() == [uri_ref]
        assert param_conf_container.createEcucUriReferenceDef("TestUriRef") is uri_ref

        foreign_ref = param_conf_container.createEcucForeignReferenceDef("TestForeignRef")
        assert isinstance(foreign_ref, EcucForeignReferenceDef)
        assert param_conf_container.getReferences() == [uri_ref, foreign_ref]
        assert param_conf_container.createEcucForeignReferenceDef("TestForeignRef") is foreign_ref

    def test_get_methods(self):
        """
        Test EcucParamConfContainerDef getter methods.
        """
        document = AUTOSAR.getInstance()
        parent = document.createARPackage("TestPackage")
        param_conf_container = EcucParamConfContainerDef(parent, "TestParamConfContainerDef")

        # Initially all lists should be empty
        assert param_conf_container.getParameters() == []
        assert param_conf_container.getReferences() == []
        assert param_conf_container.getSubContainers() == []


class TestEcucModuleDef:
    """
    Test class for EcucModuleDef functionality against Table 2.2.
    """

    def _make_module(self):
        document = AUTOSAR.getInstance()
        pkg = document.createARPackage("PkgModuleDef")
        return EcucModuleDef(pkg, "Md")

    def test_derives_ecuc_definition_element(self):
        """
        Test that EcucModuleDef derives EcucDefinitionElement per the Table 2.2 Base row.
        """
        assert EcucModuleDef.__mro__[1] is EcucDefinitionElement
        assert EcucModuleDef.__mro__[2] is AtpBlueprintable

    def test_initialization(self):
        """
        Test EcucModuleDef __init__ defaults.
        """
        module_def = self._make_module()
        assert module_def.getShortName() == "Md"
        assert module_def.getApiServicePrefix() is None
        assert module_def.getContainers() == []
        assert module_def.getPostBuildVariantSupport() is None
        assert module_def.getRefinedModuleDefRef() is None
        assert module_def.getSupportedConfigVariants() == []

    def test_api_service_prefix_is_optional(self):
        """Test the optional apiServicePrefix type contract."""
        assert EcucModuleDef.__init__.__annotations__
        assert get_type_hints(EcucModuleDef.getApiServicePrefix)["return"] == Optional[CIdentifier]
        assert get_type_hints(EcucModuleDef.setApiServicePrefix)["value"] == Optional[CIdentifier]

    def test_set_get_api_service_prefix(self):
        """
        Test setApiServicePrefix returns self and getApiServicePrefix round-trips.
        """
        module_def = self._make_module()
        prefix = CIdentifier()
        prefix.setValue("Cdd")
        result = module_def.setApiServicePrefix(prefix)
        assert result is module_def
        assert module_def.getApiServicePrefix() is prefix

    def test_set_api_service_prefix_none_is_noop(self):
        """
        Test setting a None apiServicePrefix is a no-op.
        """
        module_def = self._make_module()
        prefix = CIdentifier()
        prefix.setValue("Cdd")
        module_def.setApiServicePrefix(prefix)
        module_def.setApiServicePrefix(None)
        assert module_def.getApiServicePrefix() is prefix

    def test_create_get_containers(self):
        """
        Test createEcucParamConfContainerDef appends to getContainers.
        """
        module_def = self._make_module()
        container = module_def.createEcucParamConfContainerDef("Ct")
        assert container.getShortName() == "Ct"
        assert module_def.getContainers() == [container]

    def test_create_choice_container(self):
        """
        Test createEcucChoiceContainerDef appends to getContainers.
        """
        module_def = self._make_module()
        container = module_def.createEcucChoiceContainerDef("Ct")
        assert container.getShortName() == "Ct"
        assert module_def.getContainers() == [container]

    def test_set_get_post_build_variant_support(self):
        """
        Test setPostBuildVariantSupport returns self and getPostBuildVariantSupport round-trips.
        """
        module_def = self._make_module()
        value = Boolean()
        value.setValue(True)
        result = module_def.setPostBuildVariantSupport(value)
        assert result is module_def
        assert module_def.getPostBuildVariantSupport() is value

    def test_set_get_refined_module_def_ref(self):
        """
        Test setRefinedModuleDefRef returns self and getRefinedModuleDefRef round-trips.
        """
        module_def = self._make_module()
        ref = RefType()
        ref.setValue("/PkgModuleDef/StMd")
        result = module_def.setRefinedModuleDefRef(ref)
        assert result is module_def
        assert module_def.getRefinedModuleDefRef() is ref

    def test_set_refined_module_def_ref_none_is_noop(self):
        """
        Test setting a None refinedModuleDefRef is a no-op.
        """
        module_def = self._make_module()
        ref = RefType()
        ref.setValue("/PkgModuleDef/StMd")
        module_def.setRefinedModuleDefRef(ref)
        module_def.setRefinedModuleDefRef(None)
        assert module_def.getRefinedModuleDefRef() is ref

    def test_add_get_supported_config_variants(self):
        """
        Test addSupportedConfigVariant appends and returns self for chaining.
        """
        module_def = self._make_module()
        variant = EcucConfigurationVariantEnum()
        variant.setValue(EcucConfigurationVariantEnum.VARIANT_PRE_COMPILE)
        result = module_def.addSupportedConfigVariant(variant)
        assert result is module_def
        assert module_def.getSupportedConfigVariants() == [variant]

    def test_add_supported_config_variant_none_is_noop(self):
        """
        Test adding a None supportedConfigVariant is a no-op.
        """
        module_def = self._make_module()
        module_def.addSupportedConfigVariant(None)
        assert module_def.getSupportedConfigVariants() == []


class TestEcucDefinitionCollection:
    """
    Test class for EcucDefinitionCollection functionality against Table 2.1.
    """

    def _make_collection(self):
        document = AUTOSAR.getInstance()
        pkg = document.createARPackage("PkgEcucDefinitionCollection")
        return EcucDefinitionCollection(pkg, "Coll")

    def test_initialization(self):
        """
        Test EcucDefinitionCollection __init__ defaults.
        """
        collection = self._make_collection()
        assert collection.getShortName() == "Coll"
        assert collection.getModuleRefs() == []

    def test_add_get_module_refs(self):
        """
        Test addModuleRef appends and returns self for chaining.
        """
        collection = self._make_collection()
        module_ref = RefType()
        module_ref.setValue("/PkgModuleDef/Md")
        result = collection.addModuleRef(module_ref)
        assert result is collection
        assert collection.getModuleRefs() == [module_ref]

    def test_add_module_ref_none_is_noop(self):
        """
        Test adding a None module ref is a no-op.
        """
        collection = self._make_collection()
        collection.addModuleRef(None)
        assert collection.getModuleRefs() == []

    def test_derives_atp_blueprintable(self):
        """R23-11 complexType sequences AR:ATP-BLUEPRINTABLE last; ARElement would cycle through ARPackage."""
        assert EcucDefinitionCollection.__mro__[1] is AtpBlueprintable


class TestEcucConditionFormula:
    """
    Test class for EcucConditionFormula functionality against Table 2.43.
    """

    def _make_formula(self):
        return EcucConditionFormula()

    def test_initialization(self):
        """
        Test EcucConditionFormula __init__ defaults.
        """
        formula = self._make_formula()
        assert formula.getEcucQueryRef() is None
        assert formula.getEcucQueryStringRef() is None

    def test_set_get_ecuc_query_ref(self):
        """
        Test setEcucQueryRef stores and returns self for chaining.
        """
        formula = self._make_formula()
        ref = RefType()
        ref.setValue("/PkgQuery/Q1")
        result = formula.setEcucQueryRef(ref)
        assert result is formula
        assert formula.getEcucQueryRef() is ref

    def test_set_get_ecuc_query_string_ref(self):
        """
        Test setEcucQueryStringRef stores and returns self for chaining.
        """
        formula = self._make_formula()
        ref = RefType()
        ref.setValue("/PkgQuery/Q2")
        result = formula.setEcucQueryStringRef(ref)
        assert result is formula
        assert formula.getEcucQueryStringRef() is ref


class TestEcucParameterDerivationFormula:
    """
    Test class for EcucParameterDerivationFormula functionality against Table 2.39.
    """

    def _make_formula(self):
        return EcucParameterDerivationFormula()

    def test_initialization(self):
        """
        Test EcucParameterDerivationFormula __init__ defaults.
        """
        formula = self._make_formula()
        assert formula.getEcucQueryRef() is None
        assert formula.getEcucQueryStringRef() is None

    def test_set_get_ecuc_query_ref(self):
        """
        Test setEcucQueryRef stores and returns self for chaining.
        """
        formula = self._make_formula()
        ref = RefType()
        ref.setValue("/PkgQuery/Q1")
        result = formula.setEcucQueryRef(ref)
        assert result is formula
        assert formula.getEcucQueryRef() is ref

    def test_set_get_ecuc_query_string_ref(self):
        """
        Test setEcucQueryStringRef stores and returns self for chaining.
        """
        formula = self._make_formula()
        ref = RefType()
        ref.setValue("/PkgQuery/Q2")
        result = formula.setEcucQueryStringRef(ref)
        assert result is formula
        assert formula.getEcucQueryStringRef() is ref


class TestEcucQueryExpression:
    """
    Test class for EcucQueryExpression functionality against Table 2.41.
    """

    def _make_expression(self):
        return EcucQueryExpression()

    def test_initialization(self):
        """
        Test EcucQueryExpression __init__ defaults.
        """
        expression = self._make_expression()
        assert expression.getConfigElementDefGlobalRef() is None
        assert expression.getConfigElementDefLocalRef() is None

    def test_set_get_config_element_def_global_ref(self):
        """
        Test setConfigElementDefGlobalRef stores and returns self for chaining.
        """
        expression = self._make_expression()
        ref = RefType()
        ref.setValue("/Pkg/Md/Md/N")
        result = expression.setConfigElementDefGlobalRef(ref)
        assert result is expression
        assert expression.getConfigElementDefGlobalRef() is ref

    def test_set_get_config_element_def_local_ref(self):
        """
        Test setConfigElementDefLocalRef stores and returns self for chaining.
        """
        expression = self._make_expression()
        ref = RefType()
        ref.setValue("/Pkg/Md/Md/N")
        result = expression.setConfigElementDefLocalRef(ref)
        assert result is expression
        assert expression.getConfigElementDefLocalRef() is ref


class TestEcucQuery:
    """
    Test class for EcucQuery functionality against Table 2.40.
    """

    def _make_query(self):
        document = AUTOSAR.getInstance()
        pkg = document.createARPackage("PkgEcucQuery")
        return EcucQuery(pkg, "Q1")

    def test_initialization(self):
        """
        Test EcucQuery __init__ defaults.
        """
        query = self._make_query()
        assert query.getShortName() == "Q1"
        assert query.getEcucQueryExpression() is None

    def test_set_get_ecuc_query_expression(self):
        """
        Test setEcucQueryExpression stores and returns self for chaining.
        """
        query = self._make_query()
        expression = EcucQueryExpression()
        result = query.setEcucQueryExpression(expression)
        assert result is query
        assert query.getEcucQueryExpression() is expression


class TestReferenceDefMemberAnnotations:
    """
    Pin the member annotation forms for the reference-def family (batch sync 2026-09-30).
    """

    def test_ecuc_reference_def_annotations(self):
        import typing

        assert typing.get_type_hints(EcucReferenceDef.getDestinationRef)["return"] == typing.Optional[RefType]
        assert typing.get_type_hints(EcucReferenceDef.setDestinationRef)["value"] == typing.Optional[RefType]
        obj = EcucReferenceDef(AUTOSAR.getInstance(), "RefDef")
        assert obj.destinationRef is None

    def test_ecuc_uri_reference_def_annotations(self):
        import typing

        assert typing.get_type_hints(EcucUriReferenceDef.getDestinationUriRef)["return"] == typing.Optional[RefType]
        assert typing.get_type_hints(EcucUriReferenceDef.setDestinationUriRef)["value"] == typing.Optional[RefType]
        obj = EcucUriReferenceDef(AUTOSAR.getInstance(), "UriRefDef")
        assert obj.destinationUriRef is None
        assert isinstance(obj.setDestinationUriRef(RefType().setValue("/X")), EcucUriReferenceDef)

    def test_ecuc_symbolic_name_reference_def_annotations(self):
        import typing

        assert typing.get_type_hints(EcucSymbolicNameReferenceDef.getDestinationRef)["return"] == typing.Optional[RefType]
        assert typing.get_type_hints(EcucSymbolicNameReferenceDef.setDestinationRef)["value"] == typing.Optional[RefType]
        obj = EcucSymbolicNameReferenceDef(AUTOSAR.getInstance(), "SymRefDef")
        assert obj.destinationRef is None

    def test_ecuc_container_def_destination_uri_refs_retyped(self):
        import typing

        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucContainerDef

        hints = typing.get_type_hints(EcucContainerDef.addDestinationUriRef)
        assert hints["value"] == typing.List[RefType] or hints["value"] == typing.Optional[typing.List[RefType]] or "RefType" in str(hints["value"])
