"""Tests for inline attribute enumerations."""

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum, ARLiteral
from armodel.models.M2.MSR.Documentation.TextModel.InlineAttributeEnums import (
    EEnum,
    EEnumFont,
    ExtIdClassEnum,
    ResolutionPolicyEnum,
    ShowContentEnum,
    ShowResourceAliasNameEnum,
    ShowResourceCategoryEnum,
    ShowResourceLongNameEnum,
    ShowResourceNumberEnum,
    ShowResourcePageEnum,
    ShowResourceShortNameEnum,
    ShowResourceTypeEnum,
    ShowSeeEnum,
)


class TestResolutionPolicyEnum:
    def test_initialization_and_values(self):
        enum = ResolutionPolicyEnum()

        assert isinstance(enum, AREnum)
        assert set(enum.getEnumValues()) == {ResolutionPolicyEnum.NO_SLOPPY, ResolutionPolicyEnum.SLOPPY}

    def test_resolution_policy_literals(self):
        enum = ResolutionPolicyEnum()

        assert enum.validateEnumValue(ResolutionPolicyEnum.NO_SLOPPY)
        assert enum.validateEnumValue(ResolutionPolicyEnum.SLOPPY)
        assert ResolutionPolicyEnum.NO_SLOPPY == "NO-SLOPPY"
        assert ResolutionPolicyEnum.SLOPPY == "SLOPPY"

        enum.setValue(ResolutionPolicyEnum.SLOPPY)
        assert enum.getValue() == "SLOPPY"
        assert enum.validateEnumValue("invalid") is False


class TestShowContentEnum:
    def test_initialization_and_values(self):
        enum = ShowContentEnum()

        assert isinstance(enum, AREnum)
        assert set(enum.getEnumValues()) == {ShowContentEnum.NO_SHOW_CONTENT, ShowContentEnum.SHOW_CONTENT}

    def test_show_content_literals(self):
        enum = ShowContentEnum()

        assert enum.validateEnumValue(ShowContentEnum.NO_SHOW_CONTENT)
        assert enum.validateEnumValue(ShowContentEnum.SHOW_CONTENT)
        assert ShowContentEnum.NO_SHOW_CONTENT == "NO-SHOW-CONTENT"
        assert ShowContentEnum.SHOW_CONTENT == "SHOW-CONTENT"

        assert enum.setValue(ShowContentEnum.SHOW_CONTENT) is enum
        assert enum.getValue() == "SHOW-CONTENT"
        assert enum.validateEnumValue("invalid") is False


class TestShowResourceAliasNameEnum:
    def test_initialization_and_values(self):
        enum = ShowResourceAliasNameEnum()

        assert isinstance(enum, AREnum)
        assert set(enum.getEnumValues()) == {
            ShowResourceAliasNameEnum.NO_SHOW_ALIAS_NAME,
            ShowResourceAliasNameEnum.SHOW_ALIAS_NAME,
        }

    def test_show_resource_alias_name_literals(self):
        enum = ShowResourceAliasNameEnum()

        assert enum.validateEnumValue(ShowResourceAliasNameEnum.NO_SHOW_ALIAS_NAME)
        assert enum.validateEnumValue(ShowResourceAliasNameEnum.SHOW_ALIAS_NAME)
        assert ShowResourceAliasNameEnum.NO_SHOW_ALIAS_NAME == "NO-SHOW-ALIAS-NAME"
        assert ShowResourceAliasNameEnum.SHOW_ALIAS_NAME == "SHOW-ALIAS-NAME"

        assert enum.setValue(ShowResourceAliasNameEnum.SHOW_ALIAS_NAME) is enum
        assert enum.getValue() == "SHOW-ALIAS-NAME"
        assert enum.validateEnumValue("invalid") is False


class TestShowResourceCategoryEnum:
    def test_initialization_and_values(self):
        enum = ShowResourceCategoryEnum()

        assert isinstance(enum, AREnum)
        assert set(enum.getEnumValues()) == {ShowResourceCategoryEnum.NO_SHOW_CATEGORY, ShowResourceCategoryEnum.SHOW_CATEGORY}

    def test_show_resource_category_literals(self):
        enum = ShowResourceCategoryEnum()

        assert enum.validateEnumValue(ShowResourceCategoryEnum.NO_SHOW_CATEGORY)
        assert enum.validateEnumValue(ShowResourceCategoryEnum.SHOW_CATEGORY)
        assert ShowResourceCategoryEnum.NO_SHOW_CATEGORY == "NO-SHOW-CATEGORY"
        assert ShowResourceCategoryEnum.SHOW_CATEGORY == "SHOW-CATEGORY"

        assert enum.setValue(ShowResourceCategoryEnum.SHOW_CATEGORY) is enum
        assert enum.getValue() == "SHOW-CATEGORY"
        assert enum.validateEnumValue("invalid") is False


class TestShowResourceLongNameEnum:
    def test_initialization_and_values(self):
        enum = ShowResourceLongNameEnum()

        assert isinstance(enum, AREnum)
        assert set(enum.getEnumValues()) == {ShowResourceLongNameEnum.NO_SHOW_LONG_NAME, ShowResourceLongNameEnum.SHOW_LONG_NAME}

    def test_show_resource_long_name_literals(self):
        enum = ShowResourceLongNameEnum()

        assert enum.validateEnumValue(ShowResourceLongNameEnum.NO_SHOW_LONG_NAME)
        assert enum.validateEnumValue(ShowResourceLongNameEnum.SHOW_LONG_NAME)
        assert ShowResourceLongNameEnum.NO_SHOW_LONG_NAME == "NO-SHOW-LONG-NAME"
        assert ShowResourceLongNameEnum.SHOW_LONG_NAME == "SHOW-LONG-NAME"

        assert enum.setValue(ShowResourceLongNameEnum.SHOW_LONG_NAME) is enum
        assert enum.getValue() == "SHOW-LONG-NAME"
        assert enum.validateEnumValue("invalid") is False


class TestShowResourceNumberEnum:
    def test_initialization_and_values(self):
        enum = ShowResourceNumberEnum()

        assert isinstance(enum, AREnum)
        assert set(enum.getEnumValues()) == {ShowResourceNumberEnum.NO_SHOW_NUMBER, ShowResourceNumberEnum.SHOW_NUMBER}

    def test_show_resource_number_literals(self):
        enum = ShowResourceNumberEnum()

        assert enum.validateEnumValue(ShowResourceNumberEnum.NO_SHOW_NUMBER)
        assert enum.validateEnumValue(ShowResourceNumberEnum.SHOW_NUMBER)
        assert ShowResourceNumberEnum.NO_SHOW_NUMBER == "NO-SHOW-NUMBER"
        assert ShowResourceNumberEnum.SHOW_NUMBER == "SHOW-NUMBER"

        assert enum.setValue(ShowResourceNumberEnum.SHOW_NUMBER) is enum
        assert enum.getValue() == "SHOW-NUMBER"
        assert enum.validateEnumValue("invalid") is False


class TestShowResourcePageEnum:
    def test_initialization_and_values(self):
        enum = ShowResourcePageEnum()

        assert isinstance(enum, AREnum)
        assert set(enum.getEnumValues()) == {ShowResourcePageEnum.NO_SHOW_PAGE, ShowResourcePageEnum.SHOW_PAGE}

    def test_show_resource_page_literals(self):
        enum = ShowResourcePageEnum()

        assert enum.validateEnumValue(ShowResourcePageEnum.NO_SHOW_PAGE)
        assert enum.validateEnumValue(ShowResourcePageEnum.SHOW_PAGE)
        assert ShowResourcePageEnum.NO_SHOW_PAGE == "NO-SHOW-PAGE"
        assert ShowResourcePageEnum.SHOW_PAGE == "SHOW-PAGE"

        assert enum.setValue(ShowResourcePageEnum.SHOW_PAGE) is enum
        assert enum.getValue() == "SHOW-PAGE"
        assert enum.validateEnumValue("invalid") is False


class TestShowResourceShortNameEnum:
    def test_initialization_and_values(self):
        enum = ShowResourceShortNameEnum()

        assert isinstance(enum, AREnum)
        assert set(enum.getEnumValues()) == {
            ShowResourceShortNameEnum.NO_SHOW_SHORT_NAME,
            ShowResourceShortNameEnum.SHOW_SHORT_NAME,
        }

    def test_show_resource_short_name_literals(self):
        enum = ShowResourceShortNameEnum()

        assert enum.validateEnumValue(ShowResourceShortNameEnum.NO_SHOW_SHORT_NAME)
        assert enum.validateEnumValue(ShowResourceShortNameEnum.SHOW_SHORT_NAME)
        assert ShowResourceShortNameEnum.NO_SHOW_SHORT_NAME == "NO-SHOW-SHORT-NAME"
        assert ShowResourceShortNameEnum.SHOW_SHORT_NAME == "SHOW-SHORT-NAME"

        assert enum.setValue(ShowResourceShortNameEnum.SHOW_SHORT_NAME) is enum
        assert enum.getValue() == "SHOW-SHORT-NAME"
        assert enum.validateEnumValue("invalid") is False


class TestShowResourceTypeEnum:
    def test_initialization_and_values(self):
        enum = ShowResourceTypeEnum()

        assert isinstance(enum, AREnum)
        assert set(enum.getEnumValues()) == {ShowResourceTypeEnum.NO_SHOW_TYPE, ShowResourceTypeEnum.SHOW_TYPE}

    def test_show_resource_type_literals(self):
        enum = ShowResourceTypeEnum()

        assert enum.validateEnumValue(ShowResourceTypeEnum.NO_SHOW_TYPE)
        assert enum.validateEnumValue(ShowResourceTypeEnum.SHOW_TYPE)
        assert ShowResourceTypeEnum.NO_SHOW_TYPE == "NO-SHOW-TYPE"
        assert ShowResourceTypeEnum.SHOW_TYPE == "SHOW-TYPE"

        assert enum.setValue(ShowResourceTypeEnum.SHOW_TYPE) is enum
        assert enum.getValue() == "SHOW-TYPE"
        assert enum.validateEnumValue("invalid") is False


class TestShowSeeEnum:
    def test_initialization_and_values(self):
        enum = ShowSeeEnum()

        assert isinstance(enum, AREnum)
        assert set(enum.getEnumValues()) == {ShowSeeEnum.NO_SHOW_SEE, ShowSeeEnum.SHOW_SEE}

    def test_show_see_literals(self):
        enum = ShowSeeEnum()

        assert enum.validateEnumValue(ShowSeeEnum.NO_SHOW_SEE)
        assert enum.validateEnumValue(ShowSeeEnum.SHOW_SEE)
        assert ShowSeeEnum.NO_SHOW_SEE == "NO-SHOW-SEE"
        assert ShowSeeEnum.SHOW_SEE == "SHOW-SEE"

        assert enum.setValue(ShowSeeEnum.SHOW_SEE) is enum
        assert enum.getValue() == "SHOW-SEE"
        assert enum.validateEnumValue("invalid") is False


class TestEEnumFont:
    """
    Test class for EEnumFont functionality (Table 9.44).
    """

    def test_initialization(self):
        enum = EEnumFont()
        assert enum is not None
        assert enum._value is None

    def test_literal_members(self):
        assert EEnumFont.DEFAULT == "DEFAULT"
        assert EEnumFont.MONO == "MONO"

    def test_enum_values(self):
        assert list(EEnumFont().getEnumValues()) == ["DEFAULT", "MONO"]

    def test_set_value(self):
        assert EEnumFont().setValue(EEnumFont.MONO).getValue() == "MONO"


class TestEEnum:
    """
    Test class for EEnum functionality (Table 9.45).
    """

    def test_initialization(self):
        enum = EEnum()
        assert enum is not None
        assert enum._value is None

    def test_literal_members(self):
        assert EEnum.BOLD == "BOLD"
        assert EEnum.BOLDITALIC == "BOLDITALIC"
        assert EEnum.ITALIC == "ITALIC"
        assert EEnum.PLAIN == "PLAIN"

    def test_enum_values(self):
        assert list(EEnum().getEnumValues()) == ["BOLD", "BOLDITALIC", "ITALIC", "PLAIN"]

    def test_set_value(self):
        assert EEnum().setValue(EEnum.BOLDITALIC).getValue() == "BOLDITALIC"


class TestExtIdClassEnum:
    """
    Test class for ExtIdClassEnum functionality (Table 9.35).
    """

    def test_initialization(self):
        enum = ExtIdClassEnum()
        assert enum is not None
        assert enum._value is None

    def test_is_string_primitive_not_enum(self):
        enum = ExtIdClassEnum()
        assert isinstance(enum, ARLiteral)
        assert not isinstance(enum, AREnum)

    def test_string_value_semantics(self):
        enum = ExtIdClassEnum()
        assert enum.setValue("AUTOSAR_Documentation").getValue() == "AUTOSAR_Documentation"
        assert enum.setValue(None).getValue() == "AUTOSAR_Documentation"
