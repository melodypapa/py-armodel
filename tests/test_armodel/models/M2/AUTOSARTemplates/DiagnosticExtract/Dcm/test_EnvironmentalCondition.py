"""Model tests for DiagnosticExtract Dcm EnvironmentalCondition classes.

DiagnosticCompareTypeEnum (Table 4.40, p.83).
DiagnosticEnvDataCondition (Table 4.41, p.84).
DiagnosticEnvDataElementCondition (Table 4.42, p.85).
DiagnosticEnvModeCondition (Table 4.43, p.89).
DiagnosticEnvSwcModeElement (Table 4.45, p.89).
DiagnosticEnvBswModeElement (Table 4.46, p.90).
"""

import inspect

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswOverview.InstanceRefs import ModeInBswModuleDescriptionInstanceRef
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import TextValueSpecification
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dcm.EnvironmentalCondition import (
    DiagnosticCompareTypeEnum,
    DiagnosticEnvBswModeElement,
    DiagnosticEnvDataCondition,
    DiagnosticEnvDataElementCondition,
    DiagnosticEnvModeCondition,
    DiagnosticEnvSwcModeElement,
)
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.EnvironmentalCondition import DiagnosticEnvCompareCondition, DiagnosticEnvModeElement
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.InstanceRefs import DataPrototypeInSystemInstanceRef, PModeInSystemInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Referrable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ARLiteral, RefType
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps

COMPARE_TYPE_ENUM_NOTE = "Enumeration for the type of a comparison of values usually expressed by the following operators: ==, !=, <, <=, >, >="


def _ref(dest, value):
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


class Test_DiagnosticCompareTypeEnum:
    """Test cases for DiagnosticCompareTypeEnum (Table 4.40, p.83)."""

    def test_instantiation_and_displayed_order(self):
        enum = DiagnosticCompareTypeEnum()
        assert enum.getEnumValues() == (
            DiagnosticCompareTypeEnum.IS_EQUAL,
            DiagnosticCompareTypeEnum.IS_GREATER_OR_EQUAL,
            DiagnosticCompareTypeEnum.IS_GREATER_THAN,
            DiagnosticCompareTypeEnum.IS_LESS_OR_EQUAL,
            DiagnosticCompareTypeEnum.IS_LESS_THAN,
            DiagnosticCompareTypeEnum.IS_NOT_EQUAL,
        )

    def test_literal_members(self):
        assert DiagnosticCompareTypeEnum.IS_EQUAL == "IS-EQUAL"
        assert DiagnosticCompareTypeEnum.IS_GREATER_OR_EQUAL == "IS-GREATER-OR-EQUAL"
        assert DiagnosticCompareTypeEnum.IS_GREATER_THAN == "IS-GREATER-THAN"
        assert DiagnosticCompareTypeEnum.IS_LESS_OR_EQUAL == "IS-LESS-OR-EQUAL"
        assert DiagnosticCompareTypeEnum.IS_LESS_THAN == "IS-LESS-THAN"
        assert DiagnosticCompareTypeEnum.IS_NOT_EQUAL == "IS-NOT-EQUAL"

    def test_validate_enum_value(self):
        enum = DiagnosticCompareTypeEnum()
        assert enum.validateEnumValue("IS-EQUAL") is True
        assert enum.validateEnumValue("invalid") is False

    def test_instantiable_and_value_round_trip(self):
        enum = DiagnosticCompareTypeEnum()
        enum.setValue(DiagnosticCompareTypeEnum.IS_GREATER_THAN)
        assert enum.getValue() == DiagnosticCompareTypeEnum.IS_GREATER_THAN

    def test_class_docstring_is_spec_note_verbatim(self):
        assert DiagnosticCompareTypeEnum.__doc__ == COMPARE_TYPE_ENUM_NOTE


class TestDiagnosticEnvDataCondition:
    """Fresh spec-derived tests for DiagnosticEnvDataCondition (Table 4.41, p.84)."""

    @pytest.fixture(autouse=True)
    def parent(self):
        from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR

        document = AUTOSAR.getInstance()
        document.clear()
        return document.createARPackage("AUTOSAR")

    def _condition(self, parent):
        condition = DiagnosticEnvDataCondition()
        condition.parent = parent
        return condition

    def test_initialization(self, parent):
        condition = self._condition(parent)
        assert condition.getCompareValue() is None
        assert condition.getDataElementRef() is None
        assert isinstance(condition, DiagnosticEnvCompareCondition)

    def test_get_set_compare_value(self, parent):
        condition = self._condition(parent)
        value_spec = TextValueSpecification()
        literal = ARLiteral()
        literal.setValue("42")
        value_spec.setValue(literal)
        assert condition.setCompareValue(value_spec) is condition
        assert condition.getCompareValue() is value_spec
        condition.setCompareValue(None)
        assert condition.getCompareValue() is value_spec

    def test_get_set_data_element_ref(self, parent):
        condition = self._condition(parent)
        ref = RefType()
        ref.setDest("DIAGNOSTIC-DATA-ELEMENT")
        ref.setValue("/AUTOSAR/DiagDataElements/Dde1")
        assert condition.setDataElementRef(ref) is condition
        assert condition.getDataElementRef() is ref
        condition.setDataElementRef(None)
        assert condition.getDataElementRef() is ref


class TestDiagnosticEnvDataElementCondition:
    """Fresh spec-derived tests for DiagnosticEnvDataElementCondition (Table 4.42, p.85)."""

    def test_initialization(self):
        condition = DiagnosticEnvDataElementCondition()
        assert condition.getCompareValue() is None
        assert condition.getDataPrototypeIRef() is None
        assert condition.getSwDataDefProps() is None
        assert isinstance(condition, DiagnosticEnvCompareCondition)

    def test_get_set_compare_value(self):
        condition = DiagnosticEnvDataElementCondition()
        value_spec = TextValueSpecification()
        literal = ARLiteral()
        literal.setValue("42")
        value_spec.setValue(literal)
        assert condition.setCompareValue(value_spec) is condition
        assert condition.getCompareValue() is value_spec
        condition.setCompareValue(None)
        assert condition.getCompareValue() is value_spec

    def test_get_set_data_prototype_i_ref(self):
        condition = DiagnosticEnvDataElementCondition()
        iref = DataPrototypeInSystemInstanceRef()
        target_ref = RefType()
        target_ref.setDest("VARIABLE-DATA-PROTOTYPE")
        target_ref.setValue("/AUTOSAR/RootSwComposition/Comp1/Vdp1")
        iref.setTargetDataPrototypeRef(target_ref)
        assert condition.setDataPrototypeIRef(iref) is condition
        assert condition.getDataPrototypeIRef() is iref
        assert condition.getDataPrototypeIRef().getTargetDataPrototypeRef().getValue() == "/AUTOSAR/RootSwComposition/Comp1/Vdp1"
        condition.setDataPrototypeIRef(None)
        assert condition.getDataPrototypeIRef() is iref

    def test_get_set_sw_data_def_props(self):
        condition = DiagnosticEnvDataElementCondition()
        props = SwDataDefProps()
        base_type_ref = RefType()
        base_type_ref.setDest("SW-BASE-TYPE")
        base_type_ref.setValue("/DataTypes/BaseTypes/uint8")
        props.setBaseTypeRef(base_type_ref)
        assert condition.setSwDataDefProps(props) is condition
        assert condition.getSwDataDefProps() is props
        assert condition.getSwDataDefProps().getBaseTypeRef().getValue() == "/DataTypes/BaseTypes/uint8"
        condition.setSwDataDefProps(None)
        assert condition.getSwDataDefProps() is props


class TestDiagnosticEnvModeCondition:
    """Fresh spec-derived tests for DiagnosticEnvModeCondition (Table 4.43, p.89)."""

    def test_initialization(self):
        condition = DiagnosticEnvModeCondition()
        assert condition.getModeElementRef() is None
        assert isinstance(condition, DiagnosticEnvCompareCondition)

    def test_get_set_mode_element_ref(self):
        condition = DiagnosticEnvModeCondition()
        ref = RefType()
        ref.setDest("DIAGNOSTIC-ENV-BSW-MODE-ELEMENT")
        ref.setValue("/AUTOSAR/DiagEnvConditions/Env1/ModeElements/BswMode1")
        assert condition.setModeElementRef(ref) is condition
        assert condition.getModeElementRef() is ref
        assert condition.setModeElementRef(None) is condition
        assert condition.getModeElementRef() is ref


class Test_DiagnosticEnvSwcModeElement:
    """Test cases for DiagnosticEnvSwcModeElement (Table 4.45, p.89)."""

    CLASS_DOCSTRING = (
        "This meta-class represents the ability to refer to a ModeDeclaration in a concrete System context.\n"
        "\n"
        "[constr_1805] Existence of DiagnosticEnvSwcModeElement.mode: For each DiagnosticEnvSwcModeElement, that attribute mode shall exist at the time when the DEXT is complete."
    )
    MODE_NOTE = "This reference identifies both the ModeDeclarationGroupPrototype and the ModeDeclaration for the specific mode comparison. InstanceRef implemented by: PModeInSystemInstanceRef"

    def _create(self):
        document = AUTOSAR.getInstance()
        package = document.createARPackage("EnvConds")
        return package.createDiagnosticEnvironmentalCondition("Env1")

    def test_is_concrete(self):
        env_condition = self._create()
        mode_element = DiagnosticEnvSwcModeElement(env_condition, "SwcMode1")
        assert mode_element is not None

    def test_is_diagnostic_env_mode_element_subclass(self):
        assert issubclass(DiagnosticEnvSwcModeElement, DiagnosticEnvModeElement)
        assert issubclass(DiagnosticEnvSwcModeElement, Referrable)
        assert issubclass(DiagnosticEnvSwcModeElement, ARObject)

    def test_class_docstring_is_spec_note_verbatim(self):
        assert inspect.cleandoc(DiagnosticEnvSwcModeElement.__doc__) == self.CLASS_DOCSTRING

    def test_init_has_no_docstring(self):
        assert DiagnosticEnvSwcModeElement.__init__.__doc__ is None

    def test_short_name_and_parent(self):
        env_condition = self._create()
        mode_element = DiagnosticEnvSwcModeElement(env_condition, "SwcMode1")
        assert mode_element.getShortName() == "SwcMode1"
        assert mode_element.getParent() is env_condition

    def test_defaults(self):
        env_condition = self._create()
        mode_element = DiagnosticEnvSwcModeElement(env_condition, "SwcMode1")
        assert mode_element.getModeIRef() is None

    def test_get_set_mode_iref(self):
        env_condition = self._create()
        mode_element = DiagnosticEnvSwcModeElement(env_condition, "SwcMode1")
        iref = PModeInSystemInstanceRef()
        iref.setTargetModeRef(_ref("MODE-DECLARATION", "/AUTOSAR/ModeDcls/MDG1/Normal"))
        assert mode_element.setModeIRef(iref) is mode_element
        assert mode_element.getModeIRef() is iref
        mode_element.setModeIRef(None)
        assert mode_element.getModeIRef() is iref

    def test_accessor_docstrings_are_spec_notes_verbatim(self):
        assert inspect.cleandoc(DiagnosticEnvSwcModeElement.getModeIRef.__doc__) == self.MODE_NOTE
        assert inspect.cleandoc(DiagnosticEnvSwcModeElement.setModeIRef.__doc__) == (self.MODE_NOTE + "\n\nA None value is a no-op and does not overwrite an existing modeIRef.")


class Test_DiagnosticEnvBswModeElement:
    """Test cases for DiagnosticEnvBswModeElement (Table 4.46, p.90)."""

    CLASS_DOCSTRING = (
        "This meta-class represents the ability to refer to a specific ModeDeclaration in the scope of a BswModuleDescription.\n"
        "\n"
        "[constr_1806] Existence of DiagnosticEnvBswModeElement.mode: For each DiagnosticEnvBswModeElement, that attribute mode shall exist at the time when the DEXT is complete."
    )
    MODE_NOTE = (
        "This reference identifies both the ModeDeclarationGroupPrototype and the ModeDeclaration for the specific mode comparison. InstanceRef implemented by: ModeInBswModuleDescriptionInstanceRef"
    )

    def _create(self):
        document = AUTOSAR.getInstance()
        package = document.createARPackage("EnvConds")
        return package.createDiagnosticEnvironmentalCondition("Env1")

    def test_is_concrete(self):
        env_condition = self._create()
        mode_element = DiagnosticEnvBswModeElement(env_condition, "BswMode1")
        assert mode_element is not None

    def test_is_diagnostic_env_mode_element_subclass(self):
        assert issubclass(DiagnosticEnvBswModeElement, DiagnosticEnvModeElement)
        assert issubclass(DiagnosticEnvBswModeElement, Referrable)
        assert issubclass(DiagnosticEnvBswModeElement, ARObject)

    def test_class_docstring_is_spec_note_verbatim(self):
        assert inspect.cleandoc(DiagnosticEnvBswModeElement.__doc__) == self.CLASS_DOCSTRING

    def test_init_has_no_docstring(self):
        assert DiagnosticEnvBswModeElement.__init__.__doc__ is None

    def test_short_name_and_parent(self):
        env_condition = self._create()
        mode_element = DiagnosticEnvBswModeElement(env_condition, "BswMode1")
        assert mode_element.getShortName() == "BswMode1"
        assert mode_element.getParent() is env_condition

    def test_defaults(self):
        env_condition = self._create()
        mode_element = DiagnosticEnvBswModeElement(env_condition, "BswMode1")
        assert mode_element.getModeIRef() is None

    def test_get_set_mode_iref(self):
        env_condition = self._create()
        mode_element = DiagnosticEnvBswModeElement(env_condition, "BswMode1")
        iref = ModeInBswModuleDescriptionInstanceRef()
        iref.setTargetModeRef(_ref("MODE-DECLARATION", "/AUTOSAR/ModeDcls/MDG1/Normal"))
        assert mode_element.setModeIRef(iref) is mode_element
        assert mode_element.getModeIRef() is iref
        mode_element.setModeIRef(None)
        assert mode_element.getModeIRef() is iref

    def test_accessor_docstrings_are_spec_notes_verbatim(self):
        assert inspect.cleandoc(DiagnosticEnvBswModeElement.getModeIRef.__doc__) == self.MODE_NOTE
        assert inspect.cleandoc(DiagnosticEnvBswModeElement.setModeIRef.__doc__) == (self.MODE_NOTE + "\n\nA None value is a no-op and does not overwrite an existing modeIRef.")
