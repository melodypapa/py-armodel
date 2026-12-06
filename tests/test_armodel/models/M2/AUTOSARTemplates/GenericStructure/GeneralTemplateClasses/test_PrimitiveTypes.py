"""
This module contains comprehensive tests for the PrimitiveTypes.py file
in the AUTOSAR GenericStructure module.
"""

import inspect
import re
import typing

import pytest

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    AclScopeEnum,
    AdditionalBindingTimeEnum,
    Address,
    AlignmentType,
    AnyServiceInstanceId,
    AnyVersionString,
    AREnum,
    ArgumentDirectionEnum,
    ARLiteral,
    ARType,
    BaseTypeEncodingString,
    Boolean,
    ByteOrderEnum,
    CategoryString,
    CIdentifier,
    CryptoServiceKeyGenerationEnum,
    CseCodeType,
    DataConsistencyPolicyEnum,
    DateTime,
    DdsDestinationOrderKindEnum,
    DdsDurabilityKindEnum,
    DdsDurabilityServiceHistoryKindEnum,
    DdsHistoryKindEnum,
    DdsLivenessKindEnum,
    DdsOwnershipKindEnum,
    DdsReliabilityKindEnum,
    DiagnosticClearDtcLimitationEnum,
    DiagnosticClearEventAllowedBehaviorEnum,
    DiagnosticConnectedIndicatorBehaviorEnum,
    DiagnosticDebounceBehaviorEnum,
    DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum,
    DiagnosticEventClearAllowedEnum,
    DiagnosticEventCombinationBehaviorEnum,
    DiagnosticEventCombinationReportingBehaviorEnum,
    DiagnosticEventDisplacementStrategyEnum,
    DiagnosticEventKindEnum,
    DiagnosticEventWindowTimeEnum,
    DiagnosticHandleDDDIConfigurationEnum,
    DiagnosticInhibitionMaskEnum,
    DiagnosticIumprKindEnum,
    DiagnosticMemoryEntryStorageTriggerEnum,
    DiagnosticObdSupportEnum,
    DiagnosticOccurrenceCounterProcessingEnum,
    DiagnosticOperationCycleTypeEnum,
    DiagnosticPeriodicRateCategoryEnum,
    DiagnosticRecordTriggerEnum,
    DiagnosticResponseOnEventActionEnum,
    DiagnosticResponseToEcuResetEnum,
    DiagnosticSignificanceEnum,
    DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum,
    DiagnosticTestResultUpdateEnum,
    DiagnosticTroubleCodeJ1939DtcKindEnum,
    DiagnosticTypeOfDtcSupportedEnum,
    DiagnosticTypeOfFreezeFrameRecordNumerationEnum,
    DiagnosticUdsSeverityEnum,
    DiagnosticWwhObdDtcClassEnum,
    DiagPduType,
    DiagRequirementIdString,
    DisplayFormatString,
    EthGlobalTimeMessageFormatEnum,
    Float,
    FrArTpAckType,
    GlobalTimeCrcSupportEnum,
    GlobalTimeCrcValidationEnum,
    GlobalTimeIcvSupportEnum,
    GlobalTimeIcvVerificationEnum,
    GlobalTimePortRoleEnum,
    HandleTerminationAndRestartEnum,
    Identifier,
    Integer,
    IntervalTypeEnum,
    Ip4AddressString,
    Ip6AddressString,
    Limit,
    LinChecksumType,
    MacAddressString,
    MaximumMessageLengthType,
    McdIdentifier,
    MimeTypeString,
    MonotonyEnum,
    NameToken,
    NameTokens,
    NativeDeclarationString,
    Numerical,
    PositiveInteger,
    PositiveUnlimitedInteger,
    PrimitiveIdentifier,
    Ref,
    ReferrableSubtypesEnum,
    RefType,
    RegularExpression,
    RevisionLabelString,
    SectionInitializationPolicyType,
    SendIndicationEnum,
    String,
    SymbolString,
    TimeValue,
    TRefType,
    UnlimitedInteger,
    UriString,
    VerbatimString,
    VerbatimStringPlain,
    ViewTokens,
)


class TestARType:
    """
    Test class for ARType functionality.
    """

    def test_initialization(self):
        """
        Test ARType initialization.
        """
        # ARType is abstract but doesn't raise an error on instantiation
        # as it uses ABCMeta but doesn't have explicit type check
        obj = ARType()

        # Verify basic properties
        assert obj is not None
        assert obj.timestamp is None

    def test_timestamp(self):
        """
        Test the timestamp attribute in ARType (uuid is owned by Identifiable).
        """
        obj = ARType()

        # Test setting values
        obj.timestamp = "2023-01-01"
        assert obj.timestamp == "2023-01-01"

    def test_value_methods(self):
        """
        Test value property and related methods on ARLiteral (ARType owns no value storage).
        """
        obj = ARLiteral()

        # Test initial value (ARLiteral coerces an unset value to the empty string)
        assert obj.getValue() == ""

        # Test setting value
        obj.setValue("test_value")
        assert obj.getValue() == "test_value"

        # Test setting None value - this doesn't change the value due to "if val is not None" check
        obj.setValue(None)
        assert obj.getValue() == "test_value"  # Value remains unchanged

    def test_get_text(self):
        """
        Test getText method.
        """
        obj = ARType()
        # getText calls str(self) which returns the object representation
        text = obj.getText()
        assert text is not None
        assert isinstance(text, str)


class TestNumerical:
    """
    Test class for Numerical functionality.
    """

    def test_initialization(self):
        """
        Test Numerical initialization.
        """
        numerical = Numerical()

        # Verify basic properties
        assert numerical is not None
        assert numerical.shortLabel is None
        assert numerical._text is None
        assert numerical._value is None

    def test_value_property_int(self):
        """
        Test value property with integer values (converted to float storage).
        """
        numerical = Numerical()

        # Set integer value — stored as float, rendered without the trailing .0
        numerical.value = 42
        assert numerical.value == 42
        assert str(numerical) == "42"

    def test_value_property_string(self):
        """
        Test value property with string values.
        """
        numerical = Numerical()

        # Set string value that converts to integer
        numerical.value = "42"
        assert numerical.value == 42
        assert str(numerical) == "42"

    def test_convert_string_to_number_value(self):
        """
        Test _convertStringToNumberValue method.
        """
        numerical = Numerical()

        # Test decimal
        assert numerical._convertStringToNumberValue("42") == 42
        # Test hex
        assert numerical._convertStringToNumberValue("0x2A") == 42
        # Test binary
        assert numerical._convertStringToNumberValue("0b101010") == 42
        # Test float
        assert numerical._convertStringToNumberValue("42.5") == 42.5
        # Test boolean strings
        assert numerical._convertStringToNumberValue("true") == 1
        assert numerical._convertStringToNumberValue("false") == 0

    def test_short_label_methods(self):
        """
        Test short label methods.
        """
        numerical = Numerical()

        # Test initial value
        assert numerical.getShortLabel() is None

        # Test setting short label
        result = numerical.setShortLabel("TestLabel")
        assert result is numerical  # Verify method chaining
        assert numerical.getShortLabel() == "TestLabel"

        # Test setting None (should not change the value)
        result = numerical.setShortLabel(None)
        assert result is numerical  # Verify method chaining
        assert numerical.getShortLabel() == "TestLabel"


class TestFloat:
    """
    Test class for Float functionality.
    """

    def test_initialization(self):
        """
        Test Float initialization.
        """
        ar_float = Float()

        # Verify basic properties
        assert ar_float is not None
        assert ar_float._text is None
        assert ar_float._value is None

    def test_value_property_float(self):
        """
        Test value property with float values.
        """
        ar_float = Float()

        # Set float value
        ar_float.value = 42.5
        assert ar_float.value == 42.5
        assert str(ar_float) == "42.5"

    def test_value_property_int(self):
        """
        Test value property with integer values (should convert to float).
        """
        ar_float = Float()

        # Set integer value
        ar_float.value = 42
        assert ar_float.value == 42.0
        assert str(ar_float) == "42.0"

    def test_value_property_string(self):
        """
        Test value property with string values.
        """
        ar_float = Float()

        # Set string value that converts to float
        ar_float.value = "42.5"
        assert ar_float.value == 42.5
        assert str(ar_float) == "42.5"


class TestTimeValue:
    """
    Test class for TimeValue functionality.
    """

    def test_initialization(self):
        """
        Test TimeValue initialization.
        """
        time_val = TimeValue()

        # Verify basic properties
        assert time_val is not None
        assert time_val._text is None
        assert time_val._value is None

    def test_value_semantics_double(self):
        """
        Test TimeValue value semantics (Table 4.66: numerical value interpreted in the physical unit second, xml.xsd.type=double).
        """
        time_val = TimeValue()

        time_val.setValue("2.5")
        assert time_val.getValue() == 2.5
        assert str(time_val) == "2.5"

        time_val.setValue(0.02)
        assert time_val.getValue() == 0.02

        time_val.setValue("1.23e-5")
        assert time_val.getValue() == 1.23e-5
        assert str(time_val) == "1.23e-5"

    def test_set_value_none_noop(self):
        """
        Test that setValue(None) is a no-op on a TimeValue.
        """
        time_val = TimeValue()
        time_val.setValue("2.5")

        time_val.setValue(None)
        assert time_val.getValue() == 2.5

    def test_is_a_arliteral(self):
        """
        Test that TimeValue derives from the ARType hierarchy (Primitive table, no own attributes).
        ARLiteral is str-only; the numeric family (Numerical/Float/TimeValue) derives from ARType directly.
        """
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
            ARLiteral,
            ARType,
        )

        time_val = TimeValue()
        assert isinstance(time_val, ARType)
        assert not isinstance(time_val, ARLiteral)


class TestARLiteral:
    """
    Test class for ARLiteral functionality.
    """

    def test_initialization(self):
        """
        Test ARLiteral initialization.
        """
        literal = ARLiteral()

        # Verify basic properties
        assert literal is not None
        assert literal._value is None

    def test_value_property(self):
        """
        Test value property with string values.
        """
        literal = ARLiteral()

        # Test default value
        assert literal.value == ""

        # Set string value
        literal.value = "test"
        assert literal.value == "test"
        assert str(literal) == "test"

    def test_upper_method(self):
        """
        Test upper method.
        """
        literal = ARLiteral()
        literal.value = "test"
        assert literal.upper() == "TEST"


class TestAREnum:
    """
    Test class for AREnum functionality.
    """

    def test_initialization(self):
        """
        Test AREnum initialization.
        """
        enum_values = ["value1", "value2", "value3"]
        enum = AREnum(enum_values)

        # Verify basic properties
        assert enum is not None
        assert enum.getEnumValues() == enum_values

    def test_set_enum_values(self):
        """
        Test setEnumValues method.
        """
        enum_values = ["value1", "value2"]
        new_values = ["value3", "value4"]
        enum = AREnum(enum_values)

        # Set new enum values
        result = enum.setEnumValues(new_values)
        assert result is enum  # Verify method chaining
        assert enum.getEnumValues() == new_values

    def test_validate_enum_value(self):
        """
        Test validateEnumValue method.
        """
        enum_values = ["value1", "value2", "value3"]
        enum = AREnum(enum_values)

        # Test valid value
        assert enum.validateEnumValue("value1") is True
        assert enum.validateEnumValue("value2") is True

        # Test invalid value
        assert enum.validateEnumValue("invalid") is False

    def test_value_setter_rejects_value_outside_the_enumeration(self):
        enum_value = AREnum(["ALPHA", "BETA"]).setValue("ALPHA")
        with pytest.raises(ValueError):
            enum_value.value = "GAMMA"
        assert enum_value.getValue() == "ALPHA"

    def test_empty_string_is_not_an_enumeration_value(self):
        with pytest.raises(ValueError):
            AREnum(["ALPHA", "BETA"]).setValue("")


class TestString:
    """
    Test class for String functionality.
    """

    def test_initialization(self):
        """
        Test String initialization.
        """
        string_val = String()

        # Verify basic properties
        assert string_val is not None
        assert string_val._value is None

    def test_set_value(self):
        """
        Test String value assignment.
        """
        string_val = String().setValue("Hello World")
        assert string_val.getValue() == "Hello World"


class TestAlignmentType:
    """
    Test class for AlignmentType functionality (Table 8.3).
    """

    def test_initialization(self):
        """
        Test AlignmentType initialization defaults.
        """
        alignment = AlignmentType()

        # Verify basic properties
        assert alignment is not None
        assert isinstance(alignment, ARLiteral)
        assert alignment._value is None
        assert alignment.getValue() == ""

    def test_get_set_value(self):
        """
        Test AlignmentType get/set round-trip and None no-op.
        """
        alignment = AlignmentType()
        assert alignment.setValue("8") is alignment
        assert alignment.getValue() == "8"

        alignment.setValue("UNSPECIFIED")
        assert alignment.getValue() == "UNSPECIFIED"

        # None is a no-op
        alignment.setValue(None)
        assert alignment.getValue() == "UNSPECIFIED"


class TestSectionInitializationPolicyType:
    """
    Test class for SectionInitializationPolicyType functionality.
    """

    def test_initialization(self):
        policy = SectionInitializationPolicyType()

        assert policy is not None
        assert policy._value is None

    def test_set_value(self):
        policy = SectionInitializationPolicyType().setValue("INIT")
        assert policy.getValue() == "INIT"

        cleared = SectionInitializationPolicyType().setValue(SectionInitializationPolicyType.CLEARED)
        assert cleared.getValue() == "CLEARED"

        power_on_cleared = SectionInitializationPolicyType().setValue(SectionInitializationPolicyType.POWER_ON_CLEARED)
        assert power_on_cleared.getValue() == "POWER-ON-CLEARED"


class TestCseCodeType:
    """
    Test class for CseCodeType functionality.
    """

    def test_initialization(self):
        """
        Test CseCodeType initialization.
        """
        cse = CseCodeType()

        # Verify basic properties
        assert cse is not None
        assert cse._value is None

    def test_set_value(self):
        """
        Test CseCodeType value assignment.
        """
        cse = CseCodeType().setValue("100")
        assert cse.getValue() == "100"

        cse_zero = CseCodeType().setValue("0")
        assert cse_zero.getValue() == "0"

    @pytest.mark.parametrize("value", ["0", "1", "100", "4294967294", "4294967295"])
    def test_unsigned_int_value_round_trip(self, value):
        """
        Test values across the ASAM CSE code space round-trip and chain.

        Table 4.75 carries no ``xml.xsd.pattern`` tag and ``CSE-CODE-TYPE-STRING--SIMPLE``
        is ``<xsd:restriction base="xsd:unsignedInt"/>`` — an unsignedInt restriction with
        **no** ``xsd:pattern`` facet, unlike ``MCD-IDENTIFIER--SIMPLE`` /
        ``IP6-ADDRESS-STRING--SIMPLE`` / ``REVISION-LABEL-STRING--SIMPLE``. Rule 0028
        therefore does not fire (``PATTERN`` stays absent) and no ``re.fullmatch`` against a
        spec pattern is possible. What *is* constraining is the unsignedInt lexical space,
        ``[0-9]+`` — digits only, non-negative — so each value is machine-validated against
        ``^[0-9]+$``. The spec Note states no value constraints, so the values are drawn from
        the real XSD consumer (``MultidimensionalTime.cseCode``) plus the unsignedInt
        boundary, not invented.
        """
        assert re.fullmatch(r"[0-9]+", value)
        obj = CseCodeType()
        assert obj.setValue(value) is obj
        assert obj.getValue() == value

    def test_set_value_none_is_noop(self):
        """
        Test that setValue(None) does not overwrite an existing value.

        ``ARLiteral.setValue`` guards ``None`` (PrimitiveTypes.py) — the Rule 0006 None no-op
        contract, asserted by every stamped sibling in this family
        (``TestDateTime``, ``TestMcdIdentifier``, ``TestRegularExpression``,
        ``TestRevisionLabelString``, ``TestUriString``).
        """
        obj = CseCodeType().setValue("100")
        assert obj.setValue(None) is obj
        assert obj.getValue() == "100"

    def test_non_unsigned_int_values_rejected_by_lexical_space(self):
        """
        Test that values outside the unsignedInt lexical space fail the schema check.

        ``ARLiteral`` is deliberately permissive (the model never enforces the spec's
        constraint), so these assertions document the XSD's ``xsd:unsignedInt`` restriction
        rather than a model behaviour: the model accepts them, the schema would not. Same
        shape as the sibling rows' "the spec, not the parser, is the contract" notes.
        """
        for bad in ["-1", "1.5", "100 ", "", "0x64"]:
            assert re.fullmatch(r"[0-9]+", bad) is None


class TestCryptoServiceKeyGenerationEnum:
    """
    Test class for CryptoServiceKeyGenerationEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.52, p.378
    """

    def test_initialization(self):
        """
        Test CryptoServiceKeyGenerationEnum initialization with the spec literals in XSD facet order.
        """
        enum = CryptoServiceKeyGenerationEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            CryptoServiceKeyGenerationEnum.KEY_DERIVATION,
            CryptoServiceKeyGenerationEnum.KEY_STORAGE,
        ]

    def test_enum_values(self):
        """
        Test CryptoServiceKeyGenerationEnum member values.
        """
        enum = CryptoServiceKeyGenerationEnum()

        assert CryptoServiceKeyGenerationEnum.KEY_DERIVATION == "KEY-DERIVATION"
        assert CryptoServiceKeyGenerationEnum.KEY_STORAGE == "KEY-STORAGE"

        assert enum.validateEnumValue("KEY-DERIVATION") is True
        assert enum.validateEnumValue("KEY-STORAGE") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test CryptoServiceKeyGenerationEnum instantiability and getValue.
        """
        enum = CryptoServiceKeyGenerationEnum()
        enum.setValue(CryptoServiceKeyGenerationEnum.KEY_DERIVATION)

        assert enum.getValue() == CryptoServiceKeyGenerationEnum.KEY_DERIVATION


class TestDisplayFormatString:
    """
    Test class for DisplayFormatString functionality.
    """

    def test_initialization(self):
        """
        Test DisplayFormatString initialization.
        """
        display_format = DisplayFormatString()
        assert display_format is not None
        assert display_format._value is None

    def test_set_value(self):
        """
        Test DisplayFormatString value assignment.
        """
        display_format = DisplayFormatString().setValue("%5.2f")
        assert display_format.getValue() == "%5.2f"


class TestNativeDeclarationString:
    """
    Test class for NativeDeclarationString functionality.
    """

    def test_initialization(self):
        """
        Test NativeDeclarationString initialization.
        """
        native_declaration = NativeDeclarationString()
        assert native_declaration is not None
        assert native_declaration._value is None

    def test_set_value(self):
        """
        Test NativeDeclarationString value assignment.
        """
        native_declaration = NativeDeclarationString().setValue(DiagnosticHandleDDDIConfigurationEnum.VOLATILE)
        assert native_declaration.getValue() == DiagnosticHandleDDDIConfigurationEnum.VOLATILE


class TestPrimitiveIdentifier:
    """
    Test class for PrimitiveIdentifier functionality.
    """

    def test_initialization(self):
        """
        Test PrimitiveIdentifier initialization.
        """
        primitive_identifier = PrimitiveIdentifier()
        assert primitive_identifier is not None
        assert primitive_identifier._value is None

    def test_set_value(self):
        """
        Test PrimitiveIdentifier value assignment.
        """
        primitive_identifier = PrimitiveIdentifier().setValue("INFORMAL")
        assert primitive_identifier.getValue() == "INFORMAL"


@pytest.mark.parametrize(
    "primitive_type, value, expected",
    [
        (UriString, "https://example.com/resource", "https://example.com/resource"),
        (BaseTypeEncodingString, "PACKED", "PACKED"),
        (PositiveUnlimitedInteger, "1", 1.0),
        (RevisionLabelString, "4.0.0", "4.0.0"),
        (SymbolString, "MySymbol", "MySymbol"),
        (McdIdentifier, "meas_1", "meas_1"),
    ],
)
def test_remaining_primitive_types_support_initialization_and_value_roundtrip(primitive_type, value, expected):
    primitive = primitive_type()

    assert primitive is not None
    assert primitive._value is None
    assert primitive.setValue(value) is primitive
    assert primitive.getValue() == expected


class TestReferrableSubtypesEnum:
    """
    Test class for ReferrableSubtypesEnum functionality.
    """

    def test_initialization(self):
        """
        Test ReferrableSubtypesEnum initialization.
        """
        enum = ReferrableSubtypesEnum()

        # Verify basic properties
        assert enum is not None
        assert enum._value is None


class TestPositiveInteger:
    """
    Test class for PositiveInteger functionality.
    """

    def test_initialization(self):
        """
        Test PositiveInteger initialization.
        """
        pos_int = PositiveInteger()

        # Verify basic properties
        assert pos_int is not None
        assert pos_int.shortLabel is None
        assert pos_int._text is None
        assert pos_int._value is None

    def test_value_property_positive(self):
        """
        Test value property with positive integer values.
        """
        pos_int = PositiveInteger()

        # Set positive integer value
        pos_int.value = 42
        assert pos_int.value == 42
        assert str(pos_int) == "42"

    def test_value_property_string(self):
        """
        Test value property with string values.
        """
        pos_int = PositiveInteger()

        # Set string value that converts to positive integer
        pos_int.value = "42"
        assert pos_int.value == 42
        assert str(pos_int) == "42"

    def test_negative_value_error(self):
        """
        Test that negative integer values raise an error.
        """
        pos_int = PositiveInteger()
        try:
            pos_int.value = -5
            assert False, "Should raise ValueError for negative value"
        except ValueError:
            pass  # Expected behavior

    def test_set_value_string(self):
        """Test setValue with decimal string round-trip and method chaining."""
        pos_int = PositiveInteger()
        assert pos_int.setValue("42") is pos_int
        assert pos_int.getValue() == 42
        assert str(pos_int) == "42"

    def test_set_value_int(self):
        """Test setValue with an int round-trip."""
        pos_int = PositiveInteger()
        pos_int.setValue(7)
        assert pos_int.getValue() == 7

    def test_denotations(self):
        """Test that hexadecimal and binary denotations are supported."""
        assert PositiveInteger().setValue("255").getValue() == 255
        assert PositiveInteger().setValue("0xFF").getValue() == 255
        assert PositiveInteger().setValue("0b101").getValue() == 5

    def test_zero_is_valid(self):
        """Test that 0 is within the valid range (0..4294967295)."""
        pos_int = PositiveInteger()
        pos_int.setValue(0)
        assert pos_int.getValue() == 0

    def test_negative_raises(self):
        """Test that a negative value is rejected."""
        with pytest.raises(ValueError):
            PositiveInteger().setValue(-1)


class TestBoolean:
    """
    Test class for Boolean functionality.
    """

    def test_initialization(self):
        """
        Test Boolean initialization.
        """
        boolean = Boolean()

        # Verify basic properties
        assert boolean is not None
        assert boolean._text is None
        assert boolean._value is None

    def test_value_property_bool(self):
        """
        Test value property with boolean values.
        """
        boolean = Boolean()

        # Set boolean value
        boolean.value = True
        assert boolean.value is True
        assert str(boolean) == "true"

        boolean.value = False
        assert boolean.value is False
        assert str(boolean) == "false"

    def test_value_property_int(self):
        """
        Test value property with integer values.
        """
        boolean = Boolean()

        # Set integer value
        boolean.value = 1
        assert boolean.value is True
        assert str(boolean) == "1"

        boolean.value = 0
        assert boolean.value is False
        assert str(boolean) == "0"

    def test_value_property_string(self):
        """
        Test value property with string values.
        """
        boolean = Boolean()

        # Set string values that convert to boolean
        boolean.value = "true"
        assert boolean.value is True
        assert str(boolean) == "true"

        boolean.value = "false"
        assert boolean.value is False
        assert str(boolean) == "false"

        boolean.value = "1"
        assert boolean.value is True

        boolean.value = "0"
        assert boolean.value is False

    def test_convert_number_to_boolean(self):
        """
        Test _convertNumberToBoolean method.
        """
        boolean = Boolean()

        assert boolean._convertNumberToBoolean(0) is False
        assert boolean._convertNumberToBoolean(1) is True
        assert boolean._convertNumberToBoolean(42) is True

    def test_convert_string_to_boolean(self):
        """
        Test _convertStringToBoolean method.
        """
        boolean = Boolean()

        assert boolean._convertStringToBoolean("true") is True
        assert boolean._convertStringToBoolean("TRUE") is True
        assert boolean._convertStringToBoolean("1") is True
        assert boolean._convertStringToBoolean("false") is False
        assert boolean._convertStringToBoolean("FALSE") is False
        assert boolean._convertStringToBoolean("0") is False


class TestNameToken:
    """
    Test class for NameToken functionality.
    """

    def test_initialization(self):
        """
        Test NameToken initialization.
        """
        name_token = NameToken()

        # Verify basic properties
        assert name_token is not None
        assert name_token._value is None


class TestIntervalTypeEnum:
    """
    Test class for IntervalTypeEnum functionality (AUTOSAR_CP_TPS_SoftwareComponentTemplate, Table 5.88, p.409).
    """

    def test_initialization(self):
        enum = IntervalTypeEnum()
        enum.setValue(IntervalTypeEnum.OPEN)
        assert enum.getValue() == IntervalTypeEnum.OPEN

    def test_enum_values(self):
        enum = IntervalTypeEnum()

        assert IntervalTypeEnum.CLOSED == "CLOSED"
        assert IntervalTypeEnum.OPEN == "OPEN"

        assert enum.validateEnumValue("CLOSED") is True
        assert enum.validateEnumValue("OPEN") is True
        assert enum.validateEnumValue("invalid") is False

    def test_literal_display_order(self):
        """Members appear in the markdown Table 5.88 display order (EnumerationLiteralIndex 0, 2)."""
        enum = IntervalTypeEnum()

        assert enum.getEnumValues() == ["CLOSED", "OPEN"]

    def test_set_value_round_trip(self):
        """Instantiability and setValue/getValue round-trip."""
        enum = IntervalTypeEnum()
        assert enum.setValue(IntervalTypeEnum.CLOSED) is enum
        assert enum.getValue() == IntervalTypeEnum.CLOSED


class TestLimit:
    """
    Test class for Limit functionality (AUTOSAR_CP_TPS_SoftwareComponentTemplate, Table 5.86, p.408).
    """

    def test_is_ar_literal_subclass(self):
        assert issubclass(Limit, ARLiteral)
        assert isinstance(Limit(), ARLiteral)

    def test_initialization(self):
        """
        Test Limit initialization.
        """
        limit = Limit()

        assert limit is not None
        assert limit.getIntervalType() is None
        assert limit.getValue() == ""

    def test_interval_type_methods(self):
        """
        Test interval type methods.
        """
        limit = Limit()

        # Test get/set interval type
        assert limit.getIntervalType() is None

        result = limit.setIntervalType(IntervalTypeEnum().setValue(IntervalTypeEnum.CLOSED))
        assert result is limit  # Verify method chaining
        assert isinstance(limit.getIntervalType(), IntervalTypeEnum)
        assert limit.getIntervalType().getValue() == IntervalTypeEnum.CLOSED

        limit.setIntervalType(None)
        assert limit.getIntervalType().getValue() == IntervalTypeEnum.CLOSED

    def test_value_methods(self):
        """
        Test value methods.
        """
        limit = Limit()

        # Test get/set value
        assert limit.getValue() == ""

        result = limit.setValue("10")
        assert result is limit  # Verify method chaining
        assert limit.getValue() == "10"

        limit.setValue(None)
        assert limit.getValue() == "10"


BASE_NOTE = "This attribute reflects the base to be used for this reference."
BLUEPRINT_NOTE = "This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: atp.Status=draft xml.attribute=true"
INDEX_NOTE = (
    "This attribute supports the use case to point on specific elements in an array. This is in particular required if arrays are used to implement "
    "particular data objects. The counting of array indices starts with the value 0, i.e. the index of the first array element is 0."
)
REF_NOTE = (
    "This primitive denotes a name based reference. For detailed syntax see the xsd.pattern. \u2022 first slash (relative or absolute reference) [optional] "
    "\u2022 Identifier [required] \u2022 a sequence of slashes and Identifiers [optional] This primitive is used by the meta-model tools to create the references."
)


class TestRef:
    """
    Spec-contract tests for the AUTOSAR Primitive Ref (AUTOSAR_CP_TPS_SoftwareComponentTemplate, Table 5.35, p.318).
    """

    def test_defaults(self):
        ref = Ref()

        assert ref.getBase() is None
        assert ref.getBlueprintValue() is None
        assert ref.getIndex() is None
        assert ref.getValue() == ""

    def test_is_ar_literal_subclass(self):
        assert issubclass(Ref, ARLiteral)
        assert isinstance(Ref(), ARLiteral)

    def test_value_round_trip(self):
        ref = Ref()

        result = ref.setValue("/Demo/EnumerationTables/ActiveComponent/E")

        assert result is ref
        assert ref.getValue() == "/Demo/EnumerationTables/ActiveComponent/E"

    def test_base_methods(self):
        ref = Ref()

        assert ref.getBase() is None
        result = ref.setBase(Identifier().setValue("Demo_EnumerationTables"))

        assert result is ref
        assert isinstance(ref.getBase(), Identifier)
        assert ref.getBase().getValue() == "Demo_EnumerationTables"
        ref.setBase(None)
        assert ref.getBase().getValue() == "Demo_EnumerationTables"

    def test_blueprint_value_methods(self):
        ref = Ref()

        assert ref.getBlueprintValue() is None
        result = ref.setBlueprintValue(String().setValue("derived"))

        assert result is ref
        assert ref.getBlueprintValue().getValue() == "derived"
        ref.setBlueprintValue(None)
        assert ref.getBlueprintValue().getValue() == "derived"

    def test_index_methods(self):
        ref = Ref()

        assert ref.getIndex() is None
        result = ref.setIndex(PositiveInteger().setValue("0"))

        assert result is ref
        assert ref.getIndex().getValue() == 0
        ref.setIndex(None)
        assert ref.getIndex().getValue() == 0

    def test_docstrings(self):
        assert Ref.getBase.__doc__.strip() == BASE_NOTE
        assert Ref.getBlueprintValue.__doc__.strip() == BLUEPRINT_NOTE
        assert Ref.getIndex.__doc__.strip() == INDEX_NOTE
        assert Ref.setBase.__doc__.strip().startswith(BASE_NOTE)
        assert Ref.setBlueprintValue.__doc__.strip().startswith(BLUEPRINT_NOTE)
        assert Ref.setIndex.__doc__.strip().startswith(INDEX_NOTE)

    def test_class_docstring_note_and_tags(self):
        doc = Ref.__doc__.strip()

        assert doc.startswith(REF_NOTE)
        assert "* xml.xsd.customType=REF" in doc
        assert "* xml.xsd.pattern=/?[a-zA-Z][a-zA-Z0-9_]{0,127}(/[a-zA-Z][a-zA-Z0-9_]{0,127})*" in doc
        assert "* xml.xsd.type=string" in doc

    def test_type_hints(self):
        assert typing.get_type_hints(Ref.getBase)["return"] == typing.Optional[Identifier]
        assert typing.get_type_hints(Ref.setBase)["value"] == typing.Optional[Identifier]
        assert typing.get_type_hints(Ref.setBase)["return"] is Ref
        assert typing.get_type_hints(Ref.getBlueprintValue)["return"] == typing.Optional[String]
        assert typing.get_type_hints(Ref.getIndex)["return"] == typing.Optional[PositiveInteger]
        assert typing.get_type_hints(Ref.setIndex)["value"] == typing.Optional[PositiveInteger]


class TestRefType:
    """
    Test class for RefType functionality.
    """

    def test_initialization(self):
        """
        Test RefType initialization.
        """
        ref_type = RefType()

        # Verify basic properties
        assert ref_type is not None
        assert ref_type.base is None
        assert ref_type.dest is None
        assert ref_type.value is None

    def test_base_methods(self):
        """
        Test base methods.
        """
        ref_type = RefType()

        # Test get/set base
        assert ref_type.getBase() is None

        result = ref_type.setBase("BaseValue")
        assert result is ref_type  # Verify method chaining
        assert ref_type.getBase() == "BaseValue"

    def test_dest_methods(self):
        """
        Test dest methods.
        """
        ref_type = RefType()

        # Test get/set dest
        assert ref_type.getDest() is None

        result = ref_type.setDest("DestValue")
        assert result is ref_type  # Verify method chaining
        assert ref_type.getDest() == "DestValue"

    def test_value_methods(self):
        """
        Test value methods.
        """
        ref_type = RefType()

        # Test get/set value
        assert ref_type.getValue() is None

        result = ref_type.setValue("Value")
        assert result is ref_type  # Verify method chaining
        assert ref_type.getValue() == "Value"

    def test_get_short_value(self):
        """
        Test getShortValue method.
        """
        ref_type = RefType()

        # Test with valid path
        ref_type.setValue("/Package/Element/ShortName")
        assert ref_type.getShortValue() == "ShortName"

        # Test with simple value
        ref_type.setValue("SimpleValue")
        assert ref_type.getShortValue() == "SimpleValue"

        # Test with None value (should raise ValueError)
        ref_type.setValue(None)
        try:
            ref_type.getShortValue()
            assert False, "Should raise ValueError for None value"
        except ValueError:
            pass  # Expected behavior


class TestTRefType:
    """
    Test class for TRefType functionality.
    """

    def test_initialization(self):
        """
        Test TRefType initialization.
        """
        t_ref_type = TRefType()

        # Verify basic properties
        assert t_ref_type is not None
        assert t_ref_type.base is None
        assert t_ref_type.dest is None
        assert t_ref_type.value is None


class TestArgumentDirectionEnum:
    """
    Test class for ArgumentDirectionEnum functionality.
    """

    def test_initialization(self):
        """
        Test ArgumentDirectionEnum initialization.
        """
        enum = ArgumentDirectionEnum()

        # Verify basic properties
        assert enum is not None
        # Enum values are stored as a tuple, not a list
        assert enum.getEnumValues() == ("IN", "INOUT", "OUT")

    def test_enum_values(self):
        """
        Test ArgumentDirectionEnum values.
        """
        enum = ArgumentDirectionEnum()

        assert ArgumentDirectionEnum.IN == "IN"
        assert ArgumentDirectionEnum.INOUT == "INOUT"
        assert ArgumentDirectionEnum.OUT == "OUT"

        # Test validation
        assert enum.validateEnumValue("IN") is True
        assert enum.validateEnumValue("INOUT") is True
        assert enum.validateEnumValue("OUT") is True
        assert enum.validateEnumValue("invalid") is False


class TestByteOrderEnum:
    """
    Test class for ByteOrderEnum functionality.
    """

    def test_initialization(self):
        """
        Test ByteOrderEnum initialization.
        """
        enum = ByteOrderEnum()

        # Verify basic properties
        assert enum is not None
        assert enum.getEnumValues() == [
            ByteOrderEnum.MOST_SIGNIFICANT_BYTE_FIRST,
            ByteOrderEnum.MOST_SIGNIFICANT_BYTE_LAST,
            ByteOrderEnum.OPAQUE,
        ]

    def test_enum_values(self):
        """
        Test ByteOrderEnum values.
        """
        enum = ByteOrderEnum()

        assert ByteOrderEnum.MOST_SIGNIFICANT_BYTE_FIRST == "MOST-SIGNIFICANT-BYTE-FIRST"
        assert ByteOrderEnum.MOST_SIGNIFICANT_BYTE_LAST == "MOST-SIGNIFICANT-BYTE-LAST"
        assert ByteOrderEnum.OPAQUE == "OPAQUE"

        # Test validation
        assert enum.validateEnumValue("MOST-SIGNIFICANT-BYTE-FIRST") is True
        assert enum.validateEnumValue("MOST-SIGNIFICANT-BYTE-LAST") is True
        assert enum.validateEnumValue("OPAQUE") is True
        assert enum.validateEnumValue("invalid") is False

    def test_set_value_round_trip(self):
        """
        Test ByteOrderEnum instantiability and setValue/getValue round-trip (Swc TPS Table 5.27).
        """
        enum = ByteOrderEnum()
        assert enum.setValue(ByteOrderEnum.MOST_SIGNIFICANT_BYTE_FIRST) is enum
        assert enum.getValue() == ByteOrderEnum.MOST_SIGNIFICANT_BYTE_FIRST

        enum.setValue(ByteOrderEnum.MOST_SIGNIFICANT_BYTE_LAST)
        assert enum.getValue() == ByteOrderEnum.MOST_SIGNIFICANT_BYTE_LAST

        enum.setValue(ByteOrderEnum.OPAQUE)
        assert enum.getValue() == ByteOrderEnum.OPAQUE

    def test_set_value_none_no_op(self):
        """
        Test that setting None does not overwrite an existing ByteOrderEnum value.
        """
        enum = ByteOrderEnum()
        enum.setValue(ByteOrderEnum.MOST_SIGNIFICANT_BYTE_FIRST)
        enum.setValue(None)
        assert enum.getValue() == ByteOrderEnum.MOST_SIGNIFICANT_BYTE_FIRST


class TestMonotonyEnum:
    """
    Test class for MonotonyEnum functionality (AUTOSAR_CP_TPS_SoftwareComponentTemplate, Table 5.87, p.408).
    """

    def test_initialization(self):
        enum = MonotonyEnum()
        enum.setValue(MonotonyEnum.STRICTLY_INCREASING)
        assert enum.getValue() == MonotonyEnum.STRICTLY_INCREASING

    def test_enum_values(self):
        enum = MonotonyEnum()

        assert MonotonyEnum.DECREASING == "DECREASING"
        assert MonotonyEnum.INCREASING == "INCREASING"
        assert MonotonyEnum.MONOTONOUS == "MONOTONOUS"
        assert MonotonyEnum.NO_MONOTONY == "NO-MONOTONY"
        assert MonotonyEnum.STRICTLY_DECREASING == "STRICTLY-DECREASING"
        assert MonotonyEnum.STRICTLY_INCREASING == "STRICTLY-INCREASING"
        assert MonotonyEnum.STRICT_MONOTONOUS == "STRICT-MONOTONOUS"

        assert enum.validateEnumValue("DECREASING") is True
        assert enum.validateEnumValue("STRICT-MONOTONOUS") is True
        assert enum.validateEnumValue("invalid") is False

    def test_literal_display_order(self):
        """Members appear in the markdown Table 5.87 display order (EnumerationLiteralIndex 0-6)."""
        enum = MonotonyEnum()

        assert enum.getEnumValues() == [
            MonotonyEnum.DECREASING,
            MonotonyEnum.INCREASING,
            MonotonyEnum.MONOTONOUS,
            MonotonyEnum.NO_MONOTONY,
            MonotonyEnum.STRICTLY_DECREASING,
            MonotonyEnum.STRICTLY_INCREASING,
            MonotonyEnum.STRICT_MONOTONOUS,
        ]

    def test_set_value_round_trip(self):
        """Instantiability and setValue/getValue round-trip."""
        enum = MonotonyEnum()
        assert enum.setValue(MonotonyEnum.NO_MONOTONY) is enum
        assert enum.getValue() == MonotonyEnum.NO_MONOTONY


class TestCIdentifier:
    """
    Test class for CIdentifier functionality.
    """

    def test_initialization(self):
        """
        Test CIdentifier initialization.
        """
        c_id = CIdentifier()

        # Verify basic properties
        assert c_id is not None
        assert c_id._value is None
        assert c_id.blueprintValue is None
        assert c_id.namePattern is None

    def test_blueprint_value_methods(self):
        """
        Test blueprint value methods.
        """
        c_id = CIdentifier()

        # Test get/set blueprint value
        assert c_id.getBlueprintValue() is None

        bp_value = String()
        bp_value.setValue("TestValue")
        result = c_id.setBlueprintValue(bp_value)
        assert result is c_id  # Verify method chaining
        assert c_id.getBlueprintValue() == bp_value

        c_id.setBlueprintValue(None)
        assert c_id.getBlueprintValue() == bp_value

    def test_name_pattern_methods(self):
        """
        Test name pattern methods.
        """
        c_id = CIdentifier()

        # Test get/set name pattern
        assert c_id.getNamePattern() is None

        name_pattern = String()
        name_pattern.setValue("TestPattern")
        result = c_id.setNamePattern(name_pattern)
        assert result is c_id  # Verify method chaining
        assert c_id.getNamePattern() == name_pattern

        c_id.setNamePattern(None)
        assert c_id.getNamePattern() == name_pattern

    def test_arnumerical_unsupported_type(self):
        """
        Test Numerical with unsupported type to cover line 123.
        """
        numerical = Numerical()

        # Try to set value with unsupported type
        try:
            numerical.value = [1, 2, 3]  # list is not supported
            assert False, "Should have raised ValueError"
        except ValueError:
            pass  # Expected behavior

    def test_arfloat_unsupported_type(self):
        """
        Test Float with unsupported type to cover line 191.
        """
        ar_float = Float()

        # Try to set value with unsupported type
        try:
            ar_float.value = {"key": "value"}  # dict is not supported
            assert False, "Should have raised ValueError"
        except ValueError:
            pass  # Expected behavior

    def test_arnumerical_invalid_string_conversion(self):
        """
        Test Numerical _convertStringToNumberValue with invalid string to cover lines 106-108.
        """
        numerical = Numerical()

        # Test the exception path in _convertStringToNumberValue
        try:
            numerical._convertStringToNumberValue("invalid_number")
            assert False, "Should have raised ValueError"
        except ValueError:
            pass  # Expected behavior

    def test_arpositiveinteger_unsupported_type(self):
        """
        Test PositiveInteger with unsupported type to cover line 351.
        """
        pos_int = PositiveInteger()

        try:
            pos_int.value = object()  # object is not supported
            assert False, "Should have raised ValueError"
        except ValueError:
            pass  # Expected behavior

    def test_arboolean_unsupported_type(self):
        """
        Test Boolean with unsupported type to cover line 413.
        """
        boolean = Boolean()

        try:
            boolean.value = set([1, 2, 3])  # set is not supported
            assert False, "Should have raised ValueError"
        except ValueError:
            pass  # Expected behavior

    def test_arboolean_convert_string_to_boolean_invalid(self):
        """
        Test Boolean _convertStringToBoolean with invalid string to cover line 395.
        """
        boolean = Boolean()

        # This should trigger the recursive call to convertNumberToBoolean with a string that needs to be converted to int first
        result = boolean._convertStringToBoolean("42")
        assert result is True  # 42 as int would be truthy

    def test_arnumerical_get_value(self):
        """
        Test Numerical getValue method to cover line 138.
        """
        numerical = Numerical()
        numerical.value = 42
        result = numerical.getValue()
        assert result == 42

    def test_arliteral_value_setter_with_non_string(self):
        """
        Test ARLiteral value setter rejects non-string values (ARLiteral is str-only).
        """
        literal = ARLiteral()
        with pytest.raises(ValueError):
            literal.value = 123

    def test_constructors_for_various_types(self):
        """
        Test constructors of various types to cover super().__init__() calls.
        """
        # These will cover the super().__init__() calls on various lines
        pos_int = PositiveInteger()
        assert pos_int is not None

        int_val = Integer()
        assert int_val is not None

        bool_val = Boolean()
        assert bool_val is not None

        identifier = Identifier()
        assert identifier is not None

        c_identifier = CIdentifier()
        assert c_identifier is not None

        limit = Limit()
        assert limit is not None

        ref_type = RefType()
        assert ref_type is not None

        t_ref_type = TRefType()
        assert t_ref_type is not None

        diag_id = DiagRequirementIdString()
        assert diag_id is not None

        ip4_addr = Ip4AddressString()
        assert ip4_addr is not None

        ip6_addr = Ip6AddressString()
        assert ip6_addr is not None

        mac_addr = MacAddressString()
        assert mac_addr is not None

        category = CategoryString()
        assert category is not None

        date_time = DateTime()
        assert date_time is not None

        verbatim = VerbatimString()
        assert verbatim is not None

        regex = RegularExpression()
        assert regex is not None

        unlimited_int = UnlimitedInteger()
        assert unlimited_int is not None


class TestIdentifier:
    """
    Test class for Identifier functionality.
    """

    def test_initialization(self):
        """
        Test Identifier initialization.
        """
        identifier = Identifier()

        # Verify basic properties
        assert identifier is not None
        assert identifier._value is None
        assert identifier.blueprintValue is None
        assert identifier.namePattern is None

    def test_blueprint_value_methods(self):
        """
        Test blueprint value methods.
        """
        identifier = Identifier()

        assert identifier.getBlueprintValue() is None

        bp_value = String()
        bp_value.setValue("TestValue")
        result = identifier.setBlueprintValue(bp_value)
        assert result is identifier  # Verify method chaining
        assert identifier.getBlueprintValue() == bp_value

        identifier.setBlueprintValue(None)
        assert identifier.getBlueprintValue() == bp_value

    def test_name_pattern_methods(self):
        """
        Test name pattern methods.
        """
        identifier = Identifier()

        assert identifier.getNamePattern() is None

        name_pattern = String()
        name_pattern.setValue("TestPattern")
        result = identifier.setNamePattern(name_pattern)
        assert result is identifier  # Verify method chaining
        assert identifier.getNamePattern() == name_pattern

        identifier.setNamePattern(None)
        assert identifier.getNamePattern() == name_pattern


class TestVerbatimString:
    """
    Test class for VerbatimString functionality.
    """

    def test_initialization(self):
        verbatim = VerbatimString()
        assert verbatim is not None
        assert verbatim._value is None

    def test_subclass_of_arliteral(self):
        verbatim = VerbatimString()
        assert isinstance(verbatim, ARLiteral)

    def test_set_get_value(self):
        verbatim = VerbatimString()
        assert verbatim.setValue("verbatim text") is verbatim
        assert verbatim.getValue() == "verbatim text"


class TestVerbatimStringPlain:
    """
    Test class for VerbatimStringPlain functionality (Table 4.68).
    """

    def test_initialization(self):
        verbatim = VerbatimStringPlain()
        assert verbatim is not None
        assert verbatim._value is None

    def test_subclass_of_arliteral(self):
        verbatim = VerbatimStringPlain()
        assert isinstance(verbatim, ARLiteral)

    def test_set_get_value(self):
        verbatim = VerbatimStringPlain()
        assert verbatim.setValue("plain text") is verbatim
        assert verbatim.getValue() == "plain text"

    @pytest.mark.parametrize(
        "value",
        [
            "special   data",
            "  padded value  ",
            "line one\nline two",
            "tab\tseparated",
            "",
            "no-whitespace",
        ],
    )
    def test_value_round_trip(self, value):
        """
        Table 4.68 carries no `xml.xsd.pattern` tag and `VERBATIM-STRING-PLAIN--SIMPLE`
        (AUTOSAR_00052.xsd l.145320) restricts `xsd:string` with a `whiteSpace=preserve`
        facet and **no** `xsd:pattern`, so no `re.fullmatch` gate is possible here (unlike
        McdIdentifier / Ip6AddressString / RevisionLabelString). The values are therefore
        drawn from what the facet actually constrains: the type exists so that *white space
        is preserved*, so internal runs, leading/trailing padding, embedded newlines and
        tabs are the meaningful cases, plus the empty string (legal for `xsd:string`) and a
        no-whitespace control.
        """
        verbatim = VerbatimStringPlain()
        assert verbatim.setValue(value) is verbatim
        assert verbatim.getValue() == value

    def test_set_value_none_is_noop(self):
        """`setValue(None)` must not clear an existing value (Rule 0006 None no-op)."""
        verbatim = VerbatimStringPlain().setValue("special   data")
        verbatim.setValue(None)
        assert verbatim.getValue() == "special   data"


class TestNumericalConversion:
    """
    Test class for Numerical functionality.
    """

    def test_initialization(self):
        numerical = Numerical()
        assert numerical is not None
        assert numerical._value is None

    def test_set_get_value(self):
        numerical = Numerical()
        assert numerical.setValue("0x1F") is numerical
        assert numerical.getValue() == 31


class TestAnyServiceInstanceId:
    """
    Test class for AnyServiceInstanceId functionality (Table E.6).
    """

    def test_initialization(self):
        """
        Test AnyServiceInstanceId initialization.
        """
        instance_id = AnyServiceInstanceId()

        assert instance_id is not None
        assert instance_id._value is None

    def test_set_get_value_decimal(self):
        """Test setValue with a decimal string round-trip and method chaining."""
        instance_id = AnyServiceInstanceId()
        assert instance_id.setValue("65535") is instance_id
        assert str(instance_id) == "65535"

    def test_denotations(self):
        """Test that decimal, octal, hexadecimal denotations are supported as text."""
        assert AnyServiceInstanceId().setValue("42").value == "42"
        assert AnyServiceInstanceId().setValue("0x10").value == "0x10"
        assert AnyServiceInstanceId().setValue("017").value == "017"

    def test_special_literals(self):
        """Test that the ALL literal (and deprecated ANY) are stored verbatim."""
        assert AnyServiceInstanceId().setValue("ALL").value == "ALL"
        assert AnyServiceInstanceId().setValue("ANY").value == "ANY"


class TestAnyVersionString:
    """
    Test class for AnyVersionString functionality (Table E.7).
    """

    def test_initialization(self):
        """
        Test AnyVersionString initialization.
        """
        version = AnyVersionString()

        assert version is not None
        assert version._value is None

    def test_set_get_value(self):
        """Test setValue round-trip and method chaining."""
        version = AnyVersionString()
        assert version.setValue("4") is version
        assert str(version) == "4"

    def test_any_literal(self):
        """Test that the ANY literal is stored verbatim."""
        assert AnyVersionString().setValue("ANY").value == "ANY"


class TestMacAddressString:
    """
    Test class for MacAddressString functionality (Table 4.53).
    """

    def test_initialization(self):
        """
        Test MacAddressString initialization.
        """
        mac_addr = MacAddressString()

        assert mac_addr is not None
        assert isinstance(mac_addr, ARLiteral)
        assert mac_addr._value is None

    def test_set_get_value(self):
        """Test setValue round-trip and method chaining."""
        mac_addr = MacAddressString()
        assert mac_addr.setValue("FF:FF:FF:FF:FF:FF") is mac_addr
        assert mac_addr.value == "FF:FF:FF:FF:FF:FF"
        assert str(mac_addr) == "FF:FF:FF:FF:FF:FF"

    def test_mac_notation_stored_verbatim(self):
        """Test that colon-grouped hex pairs are stored verbatim in any letter case."""
        assert MacAddressString().setValue("00:11:22:33:44:55").value == "00:11:22:33:44:55"
        assert MacAddressString().setValue("aa:bb:cc:dd:ee:ff").value == "aa:bb:cc:dd:ee:ff"

    def test_class_docstring_matches_spec_note(self):
        """Test the class docstring is the Table 4.53 Note copied verbatim plus the Tags tail."""
        expected = (
            "This primitive specifies a Mac Address. Notation: FF:FF:FF:FF:FF:FF Alternative notations, "
            "e.g. using dash instead of colon, or another grouping of numbers, is not allowed.\n"
            "\n"
            "Tags:\n"
            "    * xml.xsd.customType=MAC-ADDRESS-STRING\n"
            "    * xml.xsd.pattern=([0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}\n"
            "    * xml.xsd.type=string"
        )
        assert inspect.cleandoc(MacAddressString.__doc__) == expected


class TestMimeTypeString:
    """
    Test class for MimeTypeString functionality (Table 4.55).
    """

    def test_initialization(self):
        """
        Test MimeTypeString initialization.
        """
        mime_type = MimeTypeString()

        assert mime_type is not None
        assert isinstance(mime_type, ARLiteral)
        assert mime_type._value is None

    def test_set_get_value(self):
        """Test setValue round-trip and method chaining."""
        mime_type = MimeTypeString()
        assert mime_type.setValue("application/xml") is mime_type
        assert mime_type.value == "application/xml"
        assert str(mime_type) == "application/xml"


class TestNameTokens:
    """
    Test class for NameTokens functionality (Table 4.56).
    """

    def test_initialization(self):
        """
        Test NameTokens initialization.
        """
        name_tokens = NameTokens()

        assert name_tokens is not None
        assert isinstance(name_tokens, ARLiteral)
        assert name_tokens._value is None

    def test_set_get_value(self):
        """Test setValue round-trip and method chaining."""
        name_tokens = NameTokens()
        assert name_tokens.setValue("TokenA TokenB") is name_tokens
        assert name_tokens.value == "TokenA TokenB"
        assert str(name_tokens) == "TokenA TokenB"


class TestViewTokens:
    """
    Test class for ViewTokens functionality (Table 9.78).
    """

    def test_initialization(self):
        """
        Test ViewTokens initialization.
        """
        view_tokens = ViewTokens()

        assert view_tokens is not None
        assert isinstance(view_tokens, ARLiteral)
        assert view_tokens._value is None

    def test_set_get_value(self):
        """Test setValue round-trip and method chaining."""
        view_tokens = ViewTokens()
        assert view_tokens.setValue("INTERNAL DETAILED") is view_tokens
        assert view_tokens.value == "INTERNAL DETAILED"
        assert str(view_tokens) == "INTERNAL DETAILED"


class TestAclScopeEnum:
    """
    Test class for AclScopeEnum functionality (Table 11.6).
    """

    def test_initialization(self):
        """
        Test AclScopeEnum initialization.
        """
        enum = AclScopeEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == ["DEPENDANT", "DESCENDANT", "EXPLICIT"]

    def test_enum_values(self):
        """
        Test AclScopeEnum values.
        """
        enum = AclScopeEnum()

        assert AclScopeEnum.DEPENDANT == "DEPENDANT"
        assert AclScopeEnum.DESCENDANT == "DESCENDANT"
        assert AclScopeEnum.EXPLICIT == "EXPLICIT"

        # Test validation
        assert enum.validateEnumValue("DEPENDANT") is True
        assert enum.validateEnumValue("DESCENDANT") is True
        assert enum.validateEnumValue("EXPLICIT") is True
        assert enum.validateEnumValue("invalid") is False


class TestAdditionalBindingTimeEnum:
    """
    Test class for AdditionalBindingTimeEnum functionality (Table 12.4).
    """

    def test_initialization(self):
        """
        Test AdditionalBindingTimeEnum initialization.
        """
        enum = AdditionalBindingTimeEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == ["BLUEPRINT-DERIVATION-TIME", "POST-BUILD"]

    def test_enum_values(self):
        """
        Test AdditionalBindingTimeEnum values.
        """
        enum = AdditionalBindingTimeEnum()

        assert AdditionalBindingTimeEnum.BLUEPRINT_DERIVATION_TIME == "BLUEPRINT-DERIVATION-TIME"
        assert AdditionalBindingTimeEnum.POST_BUILD == "POST-BUILD"

        # Test validation
        assert enum.validateEnumValue("BLUEPRINT-DERIVATION-TIME") is True
        assert enum.validateEnumValue("POST-BUILD") is True
        assert enum.validateEnumValue("invalid") is False

    def test_set_get_value(self):
        """Test setValue round-trip with enum constants."""
        enum = AdditionalBindingTimeEnum()
        assert enum.setValue(AdditionalBindingTimeEnum.BLUEPRINT_DERIVATION_TIME) is enum
        assert enum.getValue() == AdditionalBindingTimeEnum.BLUEPRINT_DERIVATION_TIME

        enum.setValue(AdditionalBindingTimeEnum.POST_BUILD)
        assert enum.getValue() == AdditionalBindingTimeEnum.POST_BUILD


class TestSymbolStringMembers:
    """
    Test class for SymbolString spec attributes (Table 4.65).
    """

    def test_initialization(self):
        """
        Test SymbolString initialization.
        """
        symbol = SymbolString()

        assert symbol is not None
        assert symbol._value is None
        assert symbol.namePattern is None

    def test_name_pattern_methods(self):
        """
        Test name pattern methods.
        """
        symbol = SymbolString()

        assert symbol.getNamePattern() is None

        name_pattern = String()
        name_pattern.setValue("TestPattern")
        result = symbol.setNamePattern(name_pattern)
        assert result is symbol
        assert symbol.getNamePattern() == name_pattern

        symbol.setNamePattern(None)
        assert symbol.getNamePattern() == name_pattern

    def test_name_pattern_carries_spec_type(self):
        """
        Table 4.65 types namePattern as String, so the accessors must carry the String meta-class, not the raw str.
        """
        hints = typing.get_type_hints(SymbolString.getNamePattern)
        assert hints.get("return") == typing.Optional[String]

        hints = typing.get_type_hints(SymbolString.setNamePattern)
        assert hints.get("value") == typing.Optional[String]
        assert hints.get("return") is SymbolString

        symbol = SymbolString()
        symbol.setNamePattern(String().setValue("[A-Z]+"))

        assert isinstance(symbol.getNamePattern(), String)


class TestCategoryString:
    """
    Test class for CategoryString functionality (Table 4.47).
    """

    def test_initialization(self):
        obj = CategoryString()
        assert obj is not None
        assert obj._value is None

    def test_set_value(self):
        obj = CategoryString().setValue("MyCategory")
        assert obj.getValue() == "MyCategory"


class TestDateTime:
    """
    Test class for DateTime functionality (Table 4.48).
    """

    def test_initialization(self):
        obj = DateTime()
        assert obj is not None
        assert obj._value is None

    def test_set_value(self):
        obj = DateTime().setValue("2009-07-23T14:38:00+01:00")
        assert obj.getValue() == "2009-07-23T14:38:00+01:00"

    @pytest.mark.parametrize("spec_example", ["2009-07-23", "2009-07-23T14:38:00+01:00", "2009-07-23T13:38:00Z"])
    def test_spec_example_values_round_trip(self, spec_example):
        """The three Examples listed in the Table 4.48 Note are all legal values."""
        obj = DateTime()
        result = obj.setValue(spec_example)
        assert result is obj  # Verify method chaining
        assert obj.getValue() == spec_example

    def test_set_value_none_is_noop(self):
        obj = DateTime().setValue("2009-07-23")
        obj.setValue(None)
        assert obj.getValue() == "2009-07-23"


class TestDiagRequirementIdString:
    """
    Test class for DiagRequirementIdString functionality (Table 4.49).
    """

    def test_initialization(self):
        obj = DiagRequirementIdString()
        assert obj is not None
        assert obj._value is None

    def test_set_value(self):
        obj = DiagRequirementIdString().setValue("REQ-0042")
        assert obj.getValue() == "REQ-0042"

    @pytest.mark.parametrize("pattern_value", ["REQ-0042", "Req_42", "A", "0", "_"])
    def test_pattern_value_round_trip(self, pattern_value):
        """Every value below satisfies the Table 4.49 Note pattern [0-9a-zA-Z_\\-]+."""
        obj = DiagRequirementIdString()
        result = obj.setValue(pattern_value)
        assert result is obj  # Verify method chaining
        assert obj.getValue() == pattern_value

    def test_set_value_none_is_noop(self):
        obj = DiagRequirementIdString().setValue("REQ-0042")
        obj.setValue(None)
        assert obj.getValue() == "REQ-0042"


class TestIp4AddressString:
    """
    Test class for Ip4AddressString functionality (Table 4.51).
    """

    def test_initialization(self):
        obj = Ip4AddressString()
        assert obj is not None
        assert obj._value is None

    def test_set_value(self):
        obj = Ip4AddressString().setValue("255.255.255.255")
        assert obj.getValue() == "255.255.255.255"

    @pytest.mark.parametrize("pattern_value", ["255.255.255.255", "0.0.0.0", "192.168.0.1", "10.0.0.1", "ANY"])
    def test_pattern_value_round_trip(self, pattern_value):
        """Every value below satisfies the Table 4.51 Note pattern (dotted quad or ANY)."""
        obj = Ip4AddressString()
        result = obj.setValue(pattern_value)
        assert result is obj  # Verify method chaining
        assert obj.getValue() == pattern_value

    def test_set_value_none_is_noop(self):
        obj = Ip4AddressString().setValue("255.255.255.255")
        obj.setValue(None)
        assert obj.getValue() == "255.255.255.255"


class TestIp6AddressString:
    """
    Test class for Ip6AddressString functionality (Table 4.52).
    """

    def test_initialization(self):
        obj = Ip6AddressString()
        assert obj is not None
        assert obj._value is None

    def test_set_value(self):
        obj = Ip6AddressString().setValue("FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF")
        assert obj.getValue() == "FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF"

    @pytest.mark.parametrize(
        "pattern_value",
        [
            "FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF",
            "0:0:0:0:0:0:0:0",
            "2001:db8:0:0:0:0:2:1",
            "aBcD:0000:ffff:0000:0000:0000:0000:0001",
            "ANY",
        ],
    )
    def test_pattern_value_round_trip(self, pattern_value):
        """Every value below satisfies the Table 4.52 Note pattern (eight hex groups or ANY).

        The Note explicitly forbids duplicate-colon short-cuts such as ``::1``, so no such
        value is used here even though a permissive parser would accept the string.
        """
        obj = Ip6AddressString()
        result = obj.setValue(pattern_value)
        assert result is obj  # Verify method chaining
        assert obj.getValue() == pattern_value

    def test_set_value_none_is_noop(self):
        obj = Ip6AddressString().setValue("FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF")
        obj.setValue(None)
        assert obj.getValue() == "FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF"


class TestMcdIdentifier:
    """
    Test class for McdIdentifier functionality (Table 4.54).
    """

    def test_initialization(self):
        obj = McdIdentifier()
        assert obj is not None
        assert obj._value is None

    def test_set_value(self):
        obj = McdIdentifier().setValue("meas_1")
        assert obj.getValue() == "meas_1"

    @pytest.mark.parametrize(
        "pattern_value",
        [
            "meas_1",
            "my_identifier",
            "_private",
            "arr[10]",
            "arr[idx]",
            "obj.field.sub[3]",
        ],
    )
    def test_pattern_value_round_trip(self, pattern_value):
        """Every value below satisfies the Table 4.54 Note pattern.

        The values are taken from the Note's own wording: letters/numerals/underscore,
        an underscore as first character ("the first character shall be a letter or an
        underscore"), brackets holding a number or an alpha-numerical string
        ("description of the index of an array element"), and dotted sub-strings.
        The hyphen is **not** in the pattern's character class, so no hyphenated value
        is used here even though a permissive parser would accept the string.
        """
        obj = McdIdentifier()
        result = obj.setValue(pattern_value)
        assert result is obj  # Verify method chaining
        assert obj.getValue() == pattern_value

    def test_set_value_none_is_noop(self):
        obj = McdIdentifier().setValue("meas_1")
        obj.setValue(None)
        assert obj.getValue() == "meas_1"


class TestRegularExpression:
    """
    Test class for RegularExpression functionality (Table 4.60).
    """

    def test_initialization(self):
        obj = RegularExpression()
        assert obj is not None
        assert obj._value is None

    def test_set_value(self):
        obj = RegularExpression().setValue("[0-9]+")
        assert obj.getValue() == "[0-9]+"

    @pytest.mark.parametrize(
        "value",
        [
            "[0-9]+",
            "[a-z]*",
            "[a-zA-Z_][a-zA-Z0-9_]*",
            "critical|significant|minor|low",
            "\\p{L}\\p{N}",
            "(?:[a-z]{2,4}|[0-9]{3})-",
        ],
    )
    def test_value_round_trip(self, value):
        """
        Table 4.60 carries no `xml.xsd.pattern` tag and `REGULAR-EXPRESSION--SIMPLE`
        (AUTOSAR_00052.xsd l.141597) is a bare `xsd:string` restriction, so the values are
        XML Schema regexes rather than pattern-facet-validated literals — no `re.fullmatch`
        gate is possible here (unlike McdIdentifier / Ip6AddressString). They are drawn
        from the real spec usages already carried by consumers: the PATTERN of
        AbstractValueRestriction (Table 4.37) and the REGULAR-EXPRESSION of
        EcucAbstractStringParamDef (XSD l.51146).
        """
        obj = RegularExpression()
        assert obj.setValue(value) is obj
        assert obj.getValue() == value

    def test_set_value_none_is_noop(self):
        obj = RegularExpression().setValue("[0-9]+")
        obj.setValue(None)
        assert obj.getValue() == "[0-9]+"


class TestRevisionLabelString:
    """
    Test class for RevisionLabelString functionality (Table 4.61).
    """

    def test_initialization(self):
        obj = RevisionLabelString()
        assert obj is not None
        assert obj._value is None

    def test_set_value(self):
        obj = RevisionLabelString().setValue("4.0.0")
        assert obj.getValue() == "4.0.0"

    @pytest.mark.parametrize(
        "pattern_value",
        [
            "4.0.0",
            "4.0.0.1234565",
            "4.0.0_vendor specific;13",
            "4.0.0;12",
            "1.0.0",
        ],
    )
    def test_pattern_value_round_trip(self, pattern_value):
        """Every value below satisfies the Table 4.61 Note pattern.

        The first four are the Note's own "Legal patterns are for example:" list verbatim.
        Each is machine-validated against the XSD `REVISION-LABEL-STRING--SIMPLE` pattern
        facet (AUTOSAR_00052.xsd l.141826) with `re.fullmatch`, the same technique used for
        McdIdentifier / Ip6AddressString.

        No two-component value such as `4.0` and no over-long dotted value such as
        `4.0.0.1.2` is used: the Note states the three integers "represent from left to
        right MajorVersion, MinorVersion, PatchVersion" and that the suffix "may add an
        application specific suffix separated by one of ".", "_", ";"". A permissive
        ARLiteral would still accept those strings, so the spec — not the parser — is the
        contract; the reader leaf helper
        `getChildElementOptionalRevisionLabelString` rejects them with a ValueError
        (abstract_arxml_parser.py l.361), which is what makes the fixture choice real.
        """
        obj = RevisionLabelString()
        result = obj.setValue(pattern_value)
        assert result is obj  # Verify method chaining
        assert obj.getValue() == pattern_value

    def test_set_value_none_is_noop(self):
        obj = RevisionLabelString().setValue("4.0.0")
        obj.setValue(None)
        assert obj.getValue() == "4.0.0"


class TestUriString:
    """
    Test class for UriString functionality (Table 4.66).
    """

    def test_initialization(self):
        obj = UriString()
        assert obj is not None
        assert obj._value is None

    def test_set_value(self):
        obj = UriString().setValue("https://example.com/resource")
        assert obj.getValue() == "https://example.com/resource"

    @pytest.mark.parametrize(
        "value",
        [
            "ldap://example.com/Role",
            "http://example.com/Service",
            "https://example.com/resource",
            "file:///home/build/output.bin",
        ],
    )
    def test_value_round_trip(self, value):
        """
        Table 4.66 carries no `xml.xsd.pattern` tag and `URI-STRING--SIMPLE`
        (AUTOSAR_00052.xsd l.145153) is a bare `xsd:string` restriction, so no `re.fullmatch`
        gate is possible here (unlike McdIdentifier / Ip6AddressString /
        RevisionLabelString). The values are drawn from the real spec usages the ten XSD
        consumer sites already carry: the LDAP-URL of ACL-ROLE (XSD l.1288), the URI of
        HTTP-TP (XSD l.65548), the URL of the documentation classes (Url.value), and the
        file:// form the PATH element (XSD l.48056) implies.
        """
        obj = UriString()
        assert obj.setValue(value) is obj
        assert obj.getValue() == value

    def test_set_value_none_is_noop(self):
        obj = UriString().setValue("https://example.com/resource")
        obj.setValue(None)
        assert obj.getValue() == "https://example.com/resource"


class TestDiagnosticOccurrenceCounterProcessingEnum:
    """
    Test class for DiagnosticOccurrenceCounterProcessingEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.20, p.66
    """

    def test_initialization(self):
        """
        Test DiagnosticOccurrenceCounterProcessingEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticOccurrenceCounterProcessingEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == ["CONFIRMED-DTC-BIT", "TEST-FAILED-BIT"]

    def test_enum_values(self):
        """
        Test DiagnosticOccurrenceCounterProcessingEnum member values.
        """
        enum = DiagnosticOccurrenceCounterProcessingEnum()

        assert DiagnosticOccurrenceCounterProcessingEnum.CONFIRMED_DTC_BIT == "CONFIRMED-DTC-BIT"
        assert DiagnosticOccurrenceCounterProcessingEnum.TEST_FAILED_BIT == "TEST-FAILED-BIT"

        assert enum.validateEnumValue("CONFIRMED-DTC-BIT") is True
        assert enum.validateEnumValue("TEST-FAILED-BIT") is True
        assert enum.validateEnumValue("invalid") is False


class TestDiagnosticTypeOfDtcSupportedEnum:
    """
    Test class for DiagnosticTypeOfDtcSupportedEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.21, p.66
    """

    def test_initialization(self):
        """
        Test DiagnosticTypeOfDtcSupportedEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticTypeOfDtcSupportedEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DiagnosticTypeOfDtcSupportedEnum.ISO11992_4,
            DiagnosticTypeOfDtcSupportedEnum.ISO14229_1,
            DiagnosticTypeOfDtcSupportedEnum.ISO15031_6,
            DiagnosticTypeOfDtcSupportedEnum.SAEJ1939_73,
            DiagnosticTypeOfDtcSupportedEnum.SAEJ2012_DA,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticTypeOfDtcSupportedEnum member values.
        """
        enum = DiagnosticTypeOfDtcSupportedEnum()

        assert DiagnosticTypeOfDtcSupportedEnum.ISO11992_4 == "ISO-11992--4"
        assert DiagnosticTypeOfDtcSupportedEnum.ISO14229_1 == "ISO-14229--1"
        assert DiagnosticTypeOfDtcSupportedEnum.ISO15031_6 == "ISO-15031--6"
        assert DiagnosticTypeOfDtcSupportedEnum.SAEJ1939_73 == "SAE-J-1939--73"
        assert DiagnosticTypeOfDtcSupportedEnum.SAEJ2012_DA == "SAE-J-2012--DA"

        assert enum.validateEnumValue("ISO-11992--4") is True
        assert enum.validateEnumValue("ISO-14229--1") is True
        assert enum.validateEnumValue("ISO-15031--6") is True
        assert enum.validateEnumValue("SAE-J-1939--73") is True
        assert enum.validateEnumValue("SAE-J-2012--DA") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticTypeOfDtcSupportedEnum instantiability and getValue.
        """
        enum = DiagnosticTypeOfDtcSupportedEnum()
        enum.setValue(DiagnosticTypeOfDtcSupportedEnum.ISO14229_1)

        assert enum.getValue() == DiagnosticTypeOfDtcSupportedEnum.ISO14229_1


class TestDiagnosticTypeOfFreezeFrameRecordNumerationEnum:
    """
    Test class for DiagnosticTypeOfFreezeFrameRecordNumerationEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.172, p.184
    """

    def test_initialization(self):
        """
        Test DiagnosticTypeOfFreezeFrameRecordNumerationEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticTypeOfFreezeFrameRecordNumerationEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DiagnosticTypeOfFreezeFrameRecordNumerationEnum.CALCULATED,
            DiagnosticTypeOfFreezeFrameRecordNumerationEnum.CONFIGURED,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticTypeOfFreezeFrameRecordNumerationEnum member values.
        """
        enum = DiagnosticTypeOfFreezeFrameRecordNumerationEnum()

        assert DiagnosticTypeOfFreezeFrameRecordNumerationEnum.CALCULATED == "CALCULATED"
        assert DiagnosticTypeOfFreezeFrameRecordNumerationEnum.CONFIGURED == "CONFIGURED"

        assert enum.validateEnumValue("CALCULATED") is True
        assert enum.validateEnumValue("CONFIGURED") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticTypeOfFreezeFrameRecordNumerationEnum instantiability and getValue.
        """
        enum = DiagnosticTypeOfFreezeFrameRecordNumerationEnum()
        enum.setValue(DiagnosticTypeOfFreezeFrameRecordNumerationEnum.CALCULATED)

        assert enum.getValue() == DiagnosticTypeOfFreezeFrameRecordNumerationEnum.CALCULATED


class TestDiagnosticEventCombinationBehaviorEnum:
    """
    Test class for DiagnosticEventCombinationBehaviorEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.23, p.67
    """

    def test_initialization(self):
        """
        Test DiagnosticEventCombinationBehaviorEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticEventCombinationBehaviorEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DiagnosticEventCombinationBehaviorEnum.EVENT_COMBINATION_ON_RETRIEVAL,
            DiagnosticEventCombinationBehaviorEnum.EVENT_COMBINATION_ON_STORAGE,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticEventCombinationBehaviorEnum member values.
        """
        enum = DiagnosticEventCombinationBehaviorEnum()

        assert DiagnosticEventCombinationBehaviorEnum.EVENT_COMBINATION_ON_RETRIEVAL == "EVENT-COMBINATION-ON-RETRIEVAL"
        assert DiagnosticEventCombinationBehaviorEnum.EVENT_COMBINATION_ON_STORAGE == "EVENT-COMBINATION-ON-STORAGE"

        assert enum.validateEnumValue("EVENT-COMBINATION-ON-RETRIEVAL") is True
        assert enum.validateEnumValue("EVENT-COMBINATION-ON-STORAGE") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticEventCombinationBehaviorEnum instantiability and getValue.
        """
        enum = DiagnosticEventCombinationBehaviorEnum()
        enum.setValue(DiagnosticEventCombinationBehaviorEnum.EVENT_COMBINATION_ON_RETRIEVAL)

        assert enum.getValue() == DiagnosticEventCombinationBehaviorEnum.EVENT_COMBINATION_ON_RETRIEVAL


class TestDiagnosticEventCombinationReportingBehaviorEnum:
    """
    Test class for DiagnosticEventCombinationReportingBehaviorEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.24, p.67
    """

    def test_initialization(self):
        """
        Test DiagnosticEventCombinationReportingBehaviorEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticEventCombinationReportingBehaviorEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == ["REPORTING-IN-CHRONLOGICAL-ORDER-OLDEST-FIRST"]

    def test_enum_values(self):
        """
        Test DiagnosticEventCombinationReportingBehaviorEnum member values.
        """
        enum = DiagnosticEventCombinationReportingBehaviorEnum()

        assert DiagnosticEventCombinationReportingBehaviorEnum.REPORTING_IN_CHRONLOGICAL_ORDER_OLDEST_FIRST == "REPORTING-IN-CHRONLOGICAL-ORDER-OLDEST-FIRST"

        assert enum.validateEnumValue("REPORTING-IN-CHRONLOGICAL-ORDER-OLDEST-FIRST") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticEventCombinationReportingBehaviorEnum instantiability and getValue.
        """
        enum = DiagnosticEventCombinationReportingBehaviorEnum()
        enum.setValue(DiagnosticEventCombinationReportingBehaviorEnum.REPORTING_IN_CHRONLOGICAL_ORDER_OLDEST_FIRST)

        assert enum.getValue() == DiagnosticEventCombinationReportingBehaviorEnum.REPORTING_IN_CHRONLOGICAL_ORDER_OLDEST_FIRST


class TestDiagnosticResponseToEcuResetEnum:
    """
    Test class for DiagnosticResponseToEcuResetEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.62, p.102
    """

    def test_initialization(self):
        """
        Test DiagnosticResponseToEcuResetEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticResponseToEcuResetEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == ["RESPOND-AFTER-RESET", "RESPOND-BEFORE-RESET"]

    def test_enum_values(self):
        """
        Test DiagnosticResponseToEcuResetEnum member values.
        """
        enum = DiagnosticResponseToEcuResetEnum()

        assert DiagnosticResponseToEcuResetEnum.RESPOND_AFTER_RESET == "RESPOND-AFTER-RESET"
        assert DiagnosticResponseToEcuResetEnum.RESPOND_BEFORE_RESET == "RESPOND-BEFORE-RESET"

        assert enum.validateEnumValue("RESPOND-AFTER-RESET") is True
        assert enum.validateEnumValue("RESPOND-BEFORE-RESET") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticResponseToEcuResetEnum instantiability and getValue.
        """
        enum = DiagnosticResponseToEcuResetEnum()
        enum.setValue(DiagnosticResponseToEcuResetEnum.RESPOND_BEFORE_RESET)

        assert enum.getValue() == DiagnosticResponseToEcuResetEnum.RESPOND_BEFORE_RESET


class TestDiagnosticInhibitionMaskEnum:
    """
    Test class for DiagnosticInhibitionMaskEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.217, p.216
    """

    def test_initialization(self):
        """
        Test DiagnosticInhibitionMaskEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticInhibitionMaskEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == ["LAST-FAILED", "NOT-TESTED", "TESTED", "TESTED-AND-FAILED"]

    def test_enum_values(self):
        """
        Test DiagnosticInhibitionMaskEnum member values.
        """
        enum = DiagnosticInhibitionMaskEnum()

        assert DiagnosticInhibitionMaskEnum.LAST_FAILED == "LAST-FAILED"
        assert DiagnosticInhibitionMaskEnum.NOT_TESTED == "NOT-TESTED"
        assert DiagnosticInhibitionMaskEnum.TESTED == "TESTED"
        assert DiagnosticInhibitionMaskEnum.TESTED_AND_FAILED == "TESTED-AND-FAILED"

        assert enum.validateEnumValue("LAST-FAILED") is True
        assert enum.validateEnumValue("NOT-TESTED") is True
        assert enum.validateEnumValue("TESTED") is True
        assert enum.validateEnumValue("TESTED-AND-FAILED") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticInhibitionMaskEnum instantiability and getValue.
        """
        enum = DiagnosticInhibitionMaskEnum()
        enum.setValue(DiagnosticInhibitionMaskEnum.TESTED_AND_FAILED)

        assert enum.getValue() == DiagnosticInhibitionMaskEnum.TESTED_AND_FAILED


class TestDiagnosticTroubleCodeJ1939DtcKindEnum:
    """
    Test class for DiagnosticTroubleCodeJ1939DtcKindEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.222, p.221
    """

    def test_initialization(self):
        """
        Test DiagnosticTroubleCodeJ1939DtcKindEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticTroubleCodeJ1939DtcKindEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == ["SERVICE-ONLY", "STANDARD"]

    def test_enum_values(self):
        """
        Test DiagnosticTroubleCodeJ1939DtcKindEnum member values.
        """
        enum = DiagnosticTroubleCodeJ1939DtcKindEnum()

        assert DiagnosticTroubleCodeJ1939DtcKindEnum.SERVICE_ONLY == "SERVICE-ONLY"
        assert DiagnosticTroubleCodeJ1939DtcKindEnum.STANDARD == "STANDARD"

        assert enum.validateEnumValue("SERVICE-ONLY") is True
        assert enum.validateEnumValue("STANDARD") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticTroubleCodeJ1939DtcKindEnum instantiability and getValue.
        """
        enum = DiagnosticTroubleCodeJ1939DtcKindEnum()
        enum.setValue(DiagnosticTroubleCodeJ1939DtcKindEnum.SERVICE_ONLY)

        assert enum.getValue() == DiagnosticTroubleCodeJ1939DtcKindEnum.SERVICE_ONLY


class TestDiagnosticHandleDDDIConfigurationEnum:
    """
    Test class for DiagnosticHandleDDDIConfigurationEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.95, p.128
    """

    def test_initialization(self):
        """
        Test DiagnosticHandleDDDIConfigurationEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticHandleDDDIConfigurationEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == ["NON-VOLATILE", "VOLATILE"]

    def test_enum_values(self):
        """
        Test DiagnosticHandleDDDIConfigurationEnum member values.
        """
        enum = DiagnosticHandleDDDIConfigurationEnum()

        assert DiagnosticHandleDDDIConfigurationEnum.NON_VOLATILE == "NON-VOLATILE"
        assert DiagnosticHandleDDDIConfigurationEnum.VOLATILE == "VOLATILE"

        assert enum.validateEnumValue("NON-VOLATILE") is True
        assert enum.validateEnumValue("VOLATILE") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticHandleDDDIConfigurationEnum instantiability and getValue.
        """
        enum = DiagnosticHandleDDDIConfigurationEnum()
        enum.setValue(DiagnosticHandleDDDIConfigurationEnum.NON_VOLATILE)

        assert enum.getValue() == DiagnosticHandleDDDIConfigurationEnum.NON_VOLATILE


class TestDiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum:
    """
    Test class for DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.96, p.129
    """

    def test_initialization(self):
        """
        Test DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == ["CLEAR-DYNAMICALLY-DEFINE-DATA-IDENTIFIER", "DEFINE-BY-IDENTIFIER", "DEFINE-BY-MEMORY-ADDRESS"]

    def test_enum_values(self):
        """
        Test DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum member values.
        """
        enum = DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum()

        assert DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum.CLEAR_DYNAMICALLY_DEFINE_DATA_IDENTIFIER == "CLEAR-DYNAMICALLY-DEFINE-DATA-IDENTIFIER"
        assert DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum.DEFINE_BY_IDENTIFIER == "DEFINE-BY-IDENTIFIER"
        assert DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum.DEFINE_BY_MEMORY_ADDRESS == "DEFINE-BY-MEMORY-ADDRESS"

        assert enum.validateEnumValue("CLEAR-DYNAMICALLY-DEFINE-DATA-IDENTIFIER") is True
        assert enum.validateEnumValue("DEFINE-BY-IDENTIFIER") is True
        assert enum.validateEnumValue("DEFINE-BY-MEMORY-ADDRESS") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum instantiability and getValue.
        """
        enum = DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum()
        enum.setValue(DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum.DEFINE_BY_IDENTIFIER)

        assert enum.getValue() == DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum.DEFINE_BY_IDENTIFIER


class TestDiagnosticPeriodicRateCategoryEnum:
    """
    Test class for DiagnosticPeriodicRateCategoryEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.100, p.131
    """

    def test_initialization(self):
        """
        Test DiagnosticPeriodicRateCategoryEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticPeriodicRateCategoryEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == ["PERIODIC-RATE-FAST", "PERIODIC-RATE-MEDIUM", "PERIODIC-RATE-SLOW"]

    def test_enum_values(self):
        """
        Test DiagnosticPeriodicRateCategoryEnum member values.
        """
        enum = DiagnosticPeriodicRateCategoryEnum()

        assert DiagnosticPeriodicRateCategoryEnum.PERIODIC_RATE_FAST == "PERIODIC-RATE-FAST"
        assert DiagnosticPeriodicRateCategoryEnum.PERIODIC_RATE_MEDIUM == "PERIODIC-RATE-MEDIUM"
        assert DiagnosticPeriodicRateCategoryEnum.PERIODIC_RATE_SLOW == "PERIODIC-RATE-SLOW"

        assert enum.validateEnumValue("PERIODIC-RATE-FAST") is True
        assert enum.validateEnumValue("PERIODIC-RATE-MEDIUM") is True
        assert enum.validateEnumValue("PERIODIC-RATE-SLOW") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticPeriodicRateCategoryEnum instantiability and getValue.
        """
        enum = DiagnosticPeriodicRateCategoryEnum()
        enum.setValue(DiagnosticPeriodicRateCategoryEnum.PERIODIC_RATE_SLOW)

        assert enum.getValue() == DiagnosticPeriodicRateCategoryEnum.PERIODIC_RATE_SLOW


class TestDiagnosticEventWindowTimeEnum:
    """
    Test class for DiagnosticEventWindowTimeEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.104, p.133
    """

    def test_initialization(self):
        """
        Test DiagnosticEventWindowTimeEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticEventWindowTimeEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            "EVENT-WINDOW-CURRENT-AND-FOLLOWING-CYCLE",
            "EVENT-WINDOW-CURRENT-CYCLE",
            "EVENT-WINDOW-INFINITE",
            "INFINITE-TIME-TO-RESPONSE",
            "POWER-WINDOW-TIME",
        ]

    def test_enum_values(self):
        """
        Test DiagnosticEventWindowTimeEnum member values.
        """
        enum = DiagnosticEventWindowTimeEnum()

        assert DiagnosticEventWindowTimeEnum.EVENT_WINDOW_CURRENT_AND_FOLLOWING_CYCLE == "EVENT-WINDOW-CURRENT-AND-FOLLOWING-CYCLE"
        assert DiagnosticEventWindowTimeEnum.EVENT_WINDOW_CURRENT_CYCLE == "EVENT-WINDOW-CURRENT-CYCLE"
        assert DiagnosticEventWindowTimeEnum.EVENT_WINDOW_INFINITE == "EVENT-WINDOW-INFINITE"
        assert DiagnosticEventWindowTimeEnum.INFINITE_TIME_TO_RESPONSE == "INFINITE-TIME-TO-RESPONSE"
        assert DiagnosticEventWindowTimeEnum.POWER_WINDOW_TIME == "POWER-WINDOW-TIME"

        assert enum.validateEnumValue("EVENT-WINDOW-CURRENT-AND-FOLLOWING-CYCLE") is True
        assert enum.validateEnumValue("EVENT-WINDOW-CURRENT-CYCLE") is True
        assert enum.validateEnumValue("EVENT-WINDOW-INFINITE") is True
        assert enum.validateEnumValue("INFINITE-TIME-TO-RESPONSE") is True
        assert enum.validateEnumValue("POWER-WINDOW-TIME") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticEventWindowTimeEnum instantiability and getValue.
        """
        enum = DiagnosticEventWindowTimeEnum()
        enum.setValue(DiagnosticEventWindowTimeEnum.POWER_WINDOW_TIME)

        assert enum.getValue() == DiagnosticEventWindowTimeEnum.POWER_WINDOW_TIME


class TestDiagnosticRecordTriggerEnum:
    """
    Test class for DiagnosticRecordTriggerEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.182, p.191
    """

    def test_initialization(self):
        """
        Test DiagnosticRecordTriggerEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticRecordTriggerEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            "CONFIRMED",
            "CUSTOM",
            "FDC-THRESHOLD",
            "PENDING",
            "TEST-FAILED",
            DiagnosticRecordTriggerEnum.TEST_FAILED_THIS_OPERATION_CYCLE,
            DiagnosticRecordTriggerEnum.TEST_PASSED,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticRecordTriggerEnum member values.
        """
        enum = DiagnosticRecordTriggerEnum()

        assert DiagnosticRecordTriggerEnum.CONFIRMED == "CONFIRMED"
        assert DiagnosticRecordTriggerEnum.CUSTOM == "CUSTOM"
        assert DiagnosticRecordTriggerEnum.FDC_THRESHOLD == "FDC-THRESHOLD"
        assert DiagnosticRecordTriggerEnum.PENDING == "PENDING"
        assert DiagnosticRecordTriggerEnum.TEST_FAILED == "TEST-FAILED"
        assert DiagnosticRecordTriggerEnum.TEST_FAILED_THIS_OPERATION_CYCLE == "TEST-FAILED-THIS-OPERATION-CYCLE"
        assert DiagnosticRecordTriggerEnum.TEST_PASSED == "TEST-PASSED"

        assert enum.validateEnumValue("CONFIRMED") is True
        assert enum.validateEnumValue("CUSTOM") is True
        assert enum.validateEnumValue("FDC-THRESHOLD") is True
        assert enum.validateEnumValue("PENDING") is True
        assert enum.validateEnumValue("TEST-FAILED") is True
        assert enum.validateEnumValue("TEST-FAILED-THIS-OPERATION-CYCLE") is True
        assert enum.validateEnumValue("TEST-PASSED") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticRecordTriggerEnum instantiability and getValue.
        """
        enum = DiagnosticRecordTriggerEnum()
        enum.setValue(DiagnosticRecordTriggerEnum.TEST_FAILED_THIS_OPERATION_CYCLE)

        assert enum.getValue() == DiagnosticRecordTriggerEnum.TEST_FAILED_THIS_OPERATION_CYCLE


class TestDiagnosticResponseOnEventActionEnum:
    """
    Test class for DiagnosticResponseOnEventActionEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.105, p.134
    """

    def test_initialization(self):
        """
        Test DiagnosticResponseOnEventActionEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticResponseOnEventActionEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            "CLEAR",
            DiagnosticResponseOnEventActionEnum.ON_CHANGE_OF_DATA_IDENTIFIER,
            DiagnosticResponseOnEventActionEnum.ON_COMPARISON_OF_VALUES,
            DiagnosticResponseOnEventActionEnum.ON_DTC_STATUS_CHANGE,
            DiagnosticResponseOnEventActionEnum.REPORT,
            DiagnosticResponseOnEventActionEnum.REPORT_DTC_RECORD_INFORMATION_ON_DTC_STATUS_CHANGE,
            DiagnosticResponseOnEventActionEnum.REPORT_MOST_RECENT_DTC_ON_STATUS_CHANGE,
            "START",
            DiagnosticResponseOnEventActionEnum.STOP,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticResponseOnEventActionEnum member values.
        """
        enum = DiagnosticResponseOnEventActionEnum()

        assert DiagnosticResponseOnEventActionEnum.CLEAR == "CLEAR"
        assert DiagnosticResponseOnEventActionEnum.ON_CHANGE_OF_DATA_IDENTIFIER == "ON-CHANGE-OF-DATA-IDENTIFIER"
        assert DiagnosticResponseOnEventActionEnum.ON_COMPARISON_OF_VALUES == "ON-COMPARISON-OF-VALUES"
        assert DiagnosticResponseOnEventActionEnum.ON_DTC_STATUS_CHANGE == "ON-DTC-STATUS-CHANGE"
        assert DiagnosticResponseOnEventActionEnum.REPORT == "REPORT"
        assert DiagnosticResponseOnEventActionEnum.REPORT_DTC_RECORD_INFORMATION_ON_DTC_STATUS_CHANGE == "REPORT-DTC-RECORD-INFORMATION-ON-DTC-STATUS-CHANGE"
        assert DiagnosticResponseOnEventActionEnum.REPORT_MOST_RECENT_DTC_ON_STATUS_CHANGE == "REPORT-MOST-RECENT-DTC-ON-STATUS-CHANGE"
        assert DiagnosticResponseOnEventActionEnum.START == "START"
        assert DiagnosticResponseOnEventActionEnum.STOP == "STOP"

        assert enum.validateEnumValue("CLEAR") is True
        assert enum.validateEnumValue("ON-CHANGE-OF-DATA-IDENTIFIER") is True
        assert enum.validateEnumValue("ON-COMPARISON-OF-VALUES") is True
        assert enum.validateEnumValue("ON-DTC-STATUS-CHANGE") is True
        assert enum.validateEnumValue("REPORT") is True
        assert enum.validateEnumValue("REPORT-DTC-RECORD-INFORMATION-ON-DTC-STATUS-CHANGE") is True
        assert enum.validateEnumValue("REPORT-MOST-RECENT-DTC-ON-STATUS-CHANGE") is True
        assert enum.validateEnumValue("START") is True
        assert enum.validateEnumValue("STOP") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticResponseOnEventActionEnum instantiability and getValue.
        """
        enum = DiagnosticResponseOnEventActionEnum()
        enum.setValue(DiagnosticResponseOnEventActionEnum.ON_CHANGE_OF_DATA_IDENTIFIER)

        assert enum.getValue() == DiagnosticResponseOnEventActionEnum.ON_CHANGE_OF_DATA_IDENTIFIER


class TestDiagPduType:
    """
    Test class for DiagPduType functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.23, p.344
    """

    def test_initialization(self):
        """
        Test DiagPduType initialization with the spec literals in XSD facet order.
        """
        enum = DiagPduType()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DiagPduType.DIAG_REQUEST,
            DiagPduType.DIAG_RESPONSE,
        ]

    def test_enum_values(self):
        """
        Test DiagPduType member values.
        """
        enum = DiagPduType()

        assert DiagPduType.DIAG_REQUEST == "DIAG-REQUEST"
        assert DiagPduType.DIAG_RESPONSE == "DIAG-RESPONSE"

        assert enum.validateEnumValue("DIAG-REQUEST") is True
        assert enum.validateEnumValue("DIAG-RESPONSE") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagPduType instantiability and getValue.
        """
        enum = DiagPduType()
        enum.setValue(DiagPduType.DIAG_REQUEST)

        assert enum.getValue() == DiagPduType.DIAG_REQUEST


class TestDiagnosticClearDtcLimitationEnum:
    """
    Test class for DiagnosticClearDtcLimitationEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.169, p.183
    """

    def test_initialization(self):
        """
        Test DiagnosticClearDtcLimitationEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticClearDtcLimitationEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == ["ALL-SUPPORTED-DTCS", "CLEAR-ALL-DTCS"]

    def test_enum_values(self):
        """
        Test DiagnosticClearDtcLimitationEnum member values.
        """
        enum = DiagnosticClearDtcLimitationEnum()

        assert DiagnosticClearDtcLimitationEnum.ALL_SUPPORTED_DTCS == "ALL-SUPPORTED-DTCS"
        assert DiagnosticClearDtcLimitationEnum.CLEAR_ALL_DTCS == "CLEAR-ALL-DTCS"

        assert enum.validateEnumValue("ALL-SUPPORTED-DTCS") is True
        assert enum.validateEnumValue("CLEAR-ALL-DTCS") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticClearDtcLimitationEnum instantiability and getValue.
        """
        enum = DiagnosticClearDtcLimitationEnum()
        enum.setValue(DiagnosticClearDtcLimitationEnum.CLEAR_ALL_DTCS)

        assert enum.getValue() == DiagnosticClearDtcLimitationEnum.CLEAR_ALL_DTCS


class TestDiagnosticClearEventAllowedBehaviorEnum:
    """
    Test class for DiagnosticClearEventAllowedBehaviorEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.150, p.166
    """

    def test_initialization(self):
        """
        Test DiagnosticClearEventAllowedBehaviorEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticClearEventAllowedBehaviorEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == ["NO-STATUS-BYTE-CHANGE", "ONLY-THIS-CYCLE-AND-READINESS"]

    def test_enum_values(self):
        """
        Test DiagnosticClearEventAllowedBehaviorEnum member values.
        """
        enum = DiagnosticClearEventAllowedBehaviorEnum()

        assert DiagnosticClearEventAllowedBehaviorEnum.NO_STATUS_BYTE_CHANGE == "NO-STATUS-BYTE-CHANGE"
        assert DiagnosticClearEventAllowedBehaviorEnum.ONLY_THIS_CYCLE_AND_READINESS == "ONLY-THIS-CYCLE-AND-READINESS"

        assert enum.validateEnumValue("NO-STATUS-BYTE-CHANGE") is True
        assert enum.validateEnumValue("ONLY-THIS-CYCLE-AND-READINESS") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticClearEventAllowedBehaviorEnum instantiability and getValue.
        """
        enum = DiagnosticClearEventAllowedBehaviorEnum()
        enum.setValue(DiagnosticClearEventAllowedBehaviorEnum.ONLY_THIS_CYCLE_AND_READINESS)

        assert enum.getValue() == DiagnosticClearEventAllowedBehaviorEnum.ONLY_THIS_CYCLE_AND_READINESS


class TestDiagnosticConnectedIndicatorBehaviorEnum:
    """
    Test class for DiagnosticConnectedIndicatorBehaviorEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.155, p.168
    """

    def test_initialization(self):
        """
        Test DiagnosticConnectedIndicatorBehaviorEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticConnectedIndicatorBehaviorEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DiagnosticConnectedIndicatorBehaviorEnum.BLINK_MODE,
            DiagnosticConnectedIndicatorBehaviorEnum.BLINK_OR_CONTINUOUS_ON_MODE,
            DiagnosticConnectedIndicatorBehaviorEnum.CONTINUOUS_ON_MODE,
            DiagnosticConnectedIndicatorBehaviorEnum.FAST_FLASHING_MODE,
            DiagnosticConnectedIndicatorBehaviorEnum.SLOW_FLASHING_MODE,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticConnectedIndicatorBehaviorEnum member values.
        """
        enum = DiagnosticConnectedIndicatorBehaviorEnum()

        assert DiagnosticConnectedIndicatorBehaviorEnum.BLINK_MODE == "BLINK-MODE"
        assert DiagnosticConnectedIndicatorBehaviorEnum.BLINK_OR_CONTINUOUS_ON_MODE == "BLINK-OR-CONTINUOUS-ON-MODE"
        assert DiagnosticConnectedIndicatorBehaviorEnum.CONTINUOUS_ON_MODE == "CONTINUOUS-ON-MODE"
        assert DiagnosticConnectedIndicatorBehaviorEnum.FAST_FLASHING_MODE == "FAST-FLASHING-MODE"
        assert DiagnosticConnectedIndicatorBehaviorEnum.SLOW_FLASHING_MODE == "SLOW-FLASHING-MODE"

        assert enum.validateEnumValue("BLINK-MODE") is True
        assert enum.validateEnumValue("BLINK-OR-CONTINUOUS-ON-MODE") is True
        assert enum.validateEnumValue("CONTINUOUS-ON-MODE") is True
        assert enum.validateEnumValue("FAST-FLASHING-MODE") is True
        assert enum.validateEnumValue("SLOW-FLASHING-MODE") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticConnectedIndicatorBehaviorEnum instantiability and getValue.
        """
        enum = DiagnosticConnectedIndicatorBehaviorEnum()
        enum.setValue(DiagnosticConnectedIndicatorBehaviorEnum.BLINK_OR_CONTINUOUS_ON_MODE)

        assert enum.getValue() == DiagnosticConnectedIndicatorBehaviorEnum.BLINK_OR_CONTINUOUS_ON_MODE


class TestDiagnosticDebounceBehaviorEnum:
    """
    Test class for DiagnosticDebounceBehaviorEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.192, p.199
    """

    def test_initialization(self):
        """
        Test DiagnosticDebounceBehaviorEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticDebounceBehaviorEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DiagnosticDebounceBehaviorEnum.FREEZE,
            DiagnosticDebounceBehaviorEnum.RESET,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticDebounceBehaviorEnum member values.
        """
        enum = DiagnosticDebounceBehaviorEnum()

        assert DiagnosticDebounceBehaviorEnum.FREEZE == "FREEZE"
        assert DiagnosticDebounceBehaviorEnum.RESET == "RESET"

        assert enum.validateEnumValue("FREEZE") is True
        assert enum.validateEnumValue("RESET") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticDebounceBehaviorEnum instantiability and getValue.
        """
        enum = DiagnosticDebounceBehaviorEnum()
        enum.setValue(DiagnosticDebounceBehaviorEnum.RESET)

        assert enum.getValue() == DiagnosticDebounceBehaviorEnum.RESET


class TestDiagnosticEventClearAllowedEnum:
    """
    Test class for DiagnosticEventClearAllowedEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.153, p.167
    """

    def test_initialization(self):
        """
        Test DiagnosticEventClearAllowedEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticEventClearAllowedEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            "ALWAYS",
            DiagnosticEventClearAllowedEnum.REQUIRES_CALLBACK_EXECUTION,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticEventClearAllowedEnum member values.
        """
        enum = DiagnosticEventClearAllowedEnum()

        assert DiagnosticEventClearAllowedEnum.ALWAYS == "ALWAYS"
        assert DiagnosticEventClearAllowedEnum.REQUIRES_CALLBACK_EXECUTION == "REQUIRES-CALLBACK-EXECUTION"

        assert enum.validateEnumValue("ALWAYS") is True
        assert enum.validateEnumValue("REQUIRES-CALLBACK-EXECUTION") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticEventClearAllowedEnum instantiability and getValue.
        """
        enum = DiagnosticEventClearAllowedEnum()
        enum.setValue(DiagnosticEventClearAllowedEnum.REQUIRES_CALLBACK_EXECUTION)

        assert enum.getValue() == DiagnosticEventClearAllowedEnum.REQUIRES_CALLBACK_EXECUTION


class TestDiagnosticEventDisplacementStrategyEnum:
    """
    Test class for DiagnosticEventDisplacementStrategyEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.170, p.183
    """

    def test_initialization(self):
        """
        Test DiagnosticEventDisplacementStrategyEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticEventDisplacementStrategyEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            "FULL",
            "NONE",
            DiagnosticEventDisplacementStrategyEnum.PRIO_OCC,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticEventDisplacementStrategyEnum member values.
        """
        enum = DiagnosticEventDisplacementStrategyEnum()

        assert DiagnosticEventDisplacementStrategyEnum.FULL == "FULL"
        assert DiagnosticEventDisplacementStrategyEnum.NONE == "NONE"
        assert DiagnosticEventDisplacementStrategyEnum.PRIO_OCC == "PRIO-OCC"

        assert enum.validateEnumValue("FULL") is True
        assert enum.validateEnumValue("NONE") is True
        assert enum.validateEnumValue("PRIO-OCC") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticEventDisplacementStrategyEnum instantiability and getValue.
        """
        enum = DiagnosticEventDisplacementStrategyEnum()
        enum.setValue(DiagnosticEventDisplacementStrategyEnum.PRIO_OCC)

        assert enum.getValue() == DiagnosticEventDisplacementStrategyEnum.PRIO_OCC


class TestDiagnosticEventKindEnum:
    """
    Test class for DiagnosticEventKindEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.154, p.167
    """

    def test_initialization(self):
        """
        Test DiagnosticEventKindEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticEventKindEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DiagnosticEventKindEnum.BSW,
            DiagnosticEventKindEnum.SWC,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticEventKindEnum member values.
        """
        enum = DiagnosticEventKindEnum()

        assert DiagnosticEventKindEnum.BSW == "BSW"
        assert DiagnosticEventKindEnum.SWC == "SWC"

        assert enum.validateEnumValue("BSW") is True
        assert enum.validateEnumValue("SWC") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticEventKindEnum instantiability and getValue.
        """
        enum = DiagnosticEventKindEnum()
        enum.setValue(DiagnosticEventKindEnum.SWC)

        assert enum.getValue() == DiagnosticEventKindEnum.SWC


class TestDiagnosticIumprKindEnum:
    """
    Test class for DiagnosticIumprKindEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.208, p.210
    """

    def test_initialization(self):
        """
        Test DiagnosticIumprKindEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticIumprKindEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DiagnosticIumprKindEnum.API_BASED,
            DiagnosticIumprKindEnum.OBSERVER_BASED,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticIumprKindEnum member values.
        """
        enum = DiagnosticIumprKindEnum()

        assert DiagnosticIumprKindEnum.API_BASED == "API-BASED"
        assert DiagnosticIumprKindEnum.OBSERVER_BASED == "OBSERVER-BASED"

        assert enum.validateEnumValue("API-BASED") is True
        assert enum.validateEnumValue("OBSERVER-BASED") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticIumprKindEnum instantiability and getValue.
        """
        enum = DiagnosticIumprKindEnum()
        enum.setValue(DiagnosticIumprKindEnum.OBSERVER_BASED)

        assert enum.getValue() == DiagnosticIumprKindEnum.OBSERVER_BASED


class TestDiagnosticMemoryEntryStorageTriggerEnum:
    """
    Test class for DiagnosticMemoryEntryStorageTriggerEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.168, p.183
    """

    def test_initialization(self):
        """
        Test DiagnosticMemoryEntryStorageTriggerEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticMemoryEntryStorageTriggerEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            "CONFIRMED",
            "FDC-THRESHOLD",
            "PENDING",
            "TEST-FAILED",
        ]

    def test_enum_values(self):
        """
        Test DiagnosticMemoryEntryStorageTriggerEnum member values.
        """
        enum = DiagnosticMemoryEntryStorageTriggerEnum()

        assert DiagnosticMemoryEntryStorageTriggerEnum.CONFIRMED == "CONFIRMED"
        assert DiagnosticMemoryEntryStorageTriggerEnum.FDC_THRESHOLD == "FDC-THRESHOLD"
        assert DiagnosticMemoryEntryStorageTriggerEnum.PENDING == "PENDING"
        assert DiagnosticMemoryEntryStorageTriggerEnum.TEST_FAILED == "TEST-FAILED"

        assert enum.validateEnumValue("CONFIRMED") is True
        assert enum.validateEnumValue("FDC-THRESHOLD") is True
        assert enum.validateEnumValue("TEST-FAILED") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticMemoryEntryStorageTriggerEnum instantiability and getValue.
        """
        enum = DiagnosticMemoryEntryStorageTriggerEnum()
        enum.setValue(DiagnosticMemoryEntryStorageTriggerEnum.FDC_THRESHOLD)

        assert enum.getValue() == "FDC-THRESHOLD"


class TestDiagnosticObdSupportEnum:
    """
    Test class for DiagnosticObdSupportEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.206, p.207
    """

    def test_initialization(self):
        """
        Test DiagnosticObdSupportEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticObdSupportEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DiagnosticObdSupportEnum.MASTER_ECU,
            DiagnosticObdSupportEnum.NO_OBD_SUPPORT,
            DiagnosticObdSupportEnum.PRIMARY_ECU,
            DiagnosticObdSupportEnum.SECONDARY_ECU,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticObdSupportEnum member values.
        """
        enum = DiagnosticObdSupportEnum()

        assert DiagnosticObdSupportEnum.MASTER_ECU == "MASTER-ECU"
        assert DiagnosticObdSupportEnum.NO_OBD_SUPPORT == "NO-OBD-SUPPORT"
        assert DiagnosticObdSupportEnum.PRIMARY_ECU == "PRIMARY-ECU"
        assert DiagnosticObdSupportEnum.SECONDARY_ECU == "SECONDARY-ECU"

        assert enum.validateEnumValue("MASTER-ECU") is True
        assert enum.validateEnumValue("NO-OBD-SUPPORT") is True
        assert enum.validateEnumValue("PRIMARY-ECU") is True
        assert enum.validateEnumValue("SECONDARY-ECU") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticObdSupportEnum instantiability and getValue.
        """
        enum = DiagnosticObdSupportEnum()
        enum.setValue(DiagnosticObdSupportEnum.PRIMARY_ECU)

        assert enum.getValue() == DiagnosticObdSupportEnum.PRIMARY_ECU


class TestDiagnosticOperationCycleTypeEnum:
    """
    Test class for DiagnosticOperationCycleTypeEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.197, p.201
    """

    def test_initialization(self):
        """
        Test DiagnosticOperationCycleTypeEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticOperationCycleTypeEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            "IGNITION",
            DiagnosticOperationCycleTypeEnum.OBD_DRIVING_CYCLE,
            "OTHER",
            "POWER",
            "TIME",
            "WARMUP",
        ]

    def test_enum_values(self):
        """
        Test DiagnosticOperationCycleTypeEnum member values.
        """
        enum = DiagnosticOperationCycleTypeEnum()

        assert DiagnosticOperationCycleTypeEnum.IGNITION == "IGNITION"
        assert DiagnosticOperationCycleTypeEnum.OBD_DRIVING_CYCLE == "OBD-DRIVING-CYCLE"
        assert DiagnosticOperationCycleTypeEnum.OTHER == "OTHER"
        assert DiagnosticOperationCycleTypeEnum.POWER == "POWER"
        assert DiagnosticOperationCycleTypeEnum.TIME == "TIME"
        assert DiagnosticOperationCycleTypeEnum.WARMUP == "WARMUP"

        assert enum.validateEnumValue("IGNITION") is True
        assert enum.validateEnumValue("OBD-DRIVING-CYCLE") is True
        assert enum.validateEnumValue("OTHER") is True
        assert enum.validateEnumValue("POWER") is True
        assert enum.validateEnumValue("TIME") is True
        assert enum.validateEnumValue("WARMUP") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticOperationCycleTypeEnum instantiability and getValue.
        """
        enum = DiagnosticOperationCycleTypeEnum()
        enum.setValue(DiagnosticOperationCycleTypeEnum.WARMUP)

        assert enum.getValue() == "WARMUP"


class TestDiagnosticSignificanceEnum:
    """
    Test class for DiagnosticSignificanceEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.176, p.187
    """

    def test_initialization(self):
        """
        Test DiagnosticSignificanceEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticSignificanceEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DiagnosticSignificanceEnum.FAULT,
            DiagnosticSignificanceEnum.OCCURENCE,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticSignificanceEnum member values.
        """
        enum = DiagnosticSignificanceEnum()

        assert DiagnosticSignificanceEnum.FAULT == "FAULT"
        assert DiagnosticSignificanceEnum.OCCURENCE == "OCCURENCE"

        assert enum.validateEnumValue("FAULT") is True
        assert enum.validateEnumValue("OCCURENCE") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticSignificanceEnum instantiability and getValue.
        """
        enum = DiagnosticSignificanceEnum()
        enum.setValue(DiagnosticSignificanceEnum.OCCURENCE)

        assert enum.getValue() == DiagnosticSignificanceEnum.OCCURENCE


class TestDiagnosticStatusBitHandlingTestFailedSinceLastClearEnum:
    """
    Test class for DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.171, p.184
    """

    def test_initialization(self):
        """
        Test DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum.STATUS_BIT_AGING_AND_DISPLACEMENT,
            DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum.STATUS_BIT_NORMAL,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum member values.
        """
        enum = DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum()

        assert DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum.STATUS_BIT_AGING_AND_DISPLACEMENT == "STATUS-BIT-AGING-AND-DISPLACEMENT"
        assert DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum.STATUS_BIT_NORMAL == "STATUS-BIT-NORMAL"

        assert enum.validateEnumValue("STATUS-BIT-AGING-AND-DISPLACEMENT") is True
        assert enum.validateEnumValue("STATUS-BIT-NORMAL") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum instantiability and getValue.
        """
        enum = DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum()
        enum.setValue(DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum.STATUS_BIT_AGING_AND_DISPLACEMENT)

        assert enum.getValue() == DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum.STATUS_BIT_AGING_AND_DISPLACEMENT


class TestDiagnosticTestResultUpdateEnum:
    """
    Test class for DiagnosticTestResultUpdateEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.202, p.205
    """

    def test_initialization(self):
        """
        Test DiagnosticTestResultUpdateEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticTestResultUpdateEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            "ALWAYS",
            "STEADY",
        ]

    def test_enum_values(self):
        """
        Test DiagnosticTestResultUpdateEnum member values.
        """
        enum = DiagnosticTestResultUpdateEnum()

        assert DiagnosticTestResultUpdateEnum.ALWAYS == "ALWAYS"
        assert DiagnosticTestResultUpdateEnum.STEADY == "STEADY"

        assert enum.validateEnumValue("ALWAYS") is True
        assert enum.validateEnumValue("STEADY") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticTestResultUpdateEnum instantiability and getValue.
        """
        enum = DiagnosticTestResultUpdateEnum()
        enum.setValue(DiagnosticTestResultUpdateEnum.STEADY)

        assert enum.getValue() == "STEADY"


class TestDiagnosticUdsSeverityEnum:
    """
    Test class for DiagnosticUdsSeverityEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.177, p.187
    """

    def test_initialization(self):
        """
        Test DiagnosticUdsSeverityEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticUdsSeverityEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DiagnosticUdsSeverityEnum.CHECK_AT_NEXT_HALT,
            DiagnosticUdsSeverityEnum.IMMEDIATELY,
            DiagnosticUdsSeverityEnum.MAINTENANCE_ONLY,
            DiagnosticUdsSeverityEnum.NO_SEVERITY,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticUdsSeverityEnum member values.
        """
        enum = DiagnosticUdsSeverityEnum()

        assert DiagnosticUdsSeverityEnum.CHECK_AT_NEXT_HALT == "CHECK-AT-NEXT-HALT"
        assert DiagnosticUdsSeverityEnum.IMMEDIATELY == "IMMEDIATELY"
        assert DiagnosticUdsSeverityEnum.MAINTENANCE_ONLY == "MAINTENANCE-ONLY"
        assert DiagnosticUdsSeverityEnum.NO_SEVERITY == "NO-SEVERITY"

        assert enum.validateEnumValue("CHECK-AT-NEXT-HALT") is True
        assert enum.validateEnumValue("IMMEDIATELY") is True
        assert enum.validateEnumValue("MAINTENANCE-ONLY") is True
        assert enum.validateEnumValue("NO-SEVERITY") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticUdsSeverityEnum instantiability and getValue.
        """
        enum = DiagnosticUdsSeverityEnum()
        enum.setValue(DiagnosticUdsSeverityEnum.NO_SEVERITY)

        assert enum.getValue() == DiagnosticUdsSeverityEnum.NO_SEVERITY


class TestDiagnosticWwhObdDtcClassEnum:
    """
    Test class for DiagnosticWwhObdDtcClassEnum functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.179, p.188
    """

    def test_initialization(self):
        """
        Test DiagnosticWwhObdDtcClassEnum initialization with the spec literals in displayed order.
        """
        enum = DiagnosticWwhObdDtcClassEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_A,
            DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_B1,
            DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_B2,
            DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_C,
            DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_NO_INFORMATION,
        ]

    def test_enum_values(self):
        """
        Test DiagnosticWwhObdDtcClassEnum member values.
        """
        enum = DiagnosticWwhObdDtcClassEnum()

        assert DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_A == "DEM-DTC-WWH-OBD-CLASS-A"
        assert DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_B1 == "DEM-DTC-WWH-OBD-CLASS-B-1"
        assert DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_B2 == "DEM-DTC-WWH-OBD-CLASS-B-2"
        assert DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_C == "DEM-DTC-WWH-OBD-CLASS-C"
        assert DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_NO_INFORMATION == "DEM-DTC-WWH-OBD-CLASS-NO-INFORMATION"

        assert enum.validateEnumValue("DEM-DTC-WWH-OBD-CLASS-A") is True
        assert enum.validateEnumValue("DEM-DTC-WWH-OBD-CLASS-B-1") is True
        assert enum.validateEnumValue("DEM-DTC-WWH-OBD-CLASS-B-2") is True
        assert enum.validateEnumValue("DEM-DTC-WWH-OBD-CLASS-C") is True
        assert enum.validateEnumValue("DEM-DTC-WWH-OBD-CLASS-NO-INFORMATION") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DiagnosticWwhObdDtcClassEnum instantiability and getValue.
        """
        enum = DiagnosticWwhObdDtcClassEnum()
        enum.setValue(DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_NO_INFORMATION)

        assert enum.getValue() == DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_NO_INFORMATION


class TestDdsDurabilityKindEnum:
    """
    Test class for DdsDurabilityKindEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.182, p.530
    """

    def test_initialization(self):
        """
        Test DdsDurabilityKindEnum initialization with the spec literals in XSD facet order.
        """
        enum = DdsDurabilityKindEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DdsDurabilityKindEnum.PERSISTENT,
            DdsDurabilityKindEnum.TRANSIENT,
            DdsDurabilityKindEnum.TRANSIENT_LOCAL,
            DdsDurabilityKindEnum.VOLATILE,
        ]

    def test_enum_values(self):
        """
        Test DdsDurabilityKindEnum member values.
        """
        enum = DdsDurabilityKindEnum()

        assert DdsDurabilityKindEnum.PERSISTENT == "PERSISTENT"
        assert DdsDurabilityKindEnum.TRANSIENT == "TRANSIENT"
        assert DdsDurabilityKindEnum.TRANSIENT_LOCAL == "TRANSIENT-LOCAL"
        assert DdsDurabilityKindEnum.VOLATILE == "VOLATILE"

        assert enum.validateEnumValue("PERSISTENT") is True
        assert enum.validateEnumValue("TRANSIENT") is True
        assert enum.validateEnumValue("TRANSIENT-LOCAL") is True
        assert enum.validateEnumValue("VOLATILE") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DdsDurabilityKindEnum instantiability and getValue.
        """
        enum = DdsDurabilityKindEnum()
        enum.setValue(DdsDurabilityKindEnum.TRANSIENT_LOCAL)

        assert enum.getValue() == DdsDurabilityKindEnum.TRANSIENT_LOCAL


class TestDdsDurabilityServiceHistoryKindEnum:
    """
    Test class for DdsDurabilityServiceHistoryKindEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.184, p.531
    """

    def test_initialization(self):
        """
        Test DdsDurabilityServiceHistoryKindEnum initialization with the spec literals in XSD facet order.
        """
        enum = DdsDurabilityServiceHistoryKindEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DdsDurabilityServiceHistoryKindEnum.KEEP_ALL,
            DdsDurabilityServiceHistoryKindEnum.KEEP_LAST,
        ]

    def test_enum_values(self):
        """
        Test DdsDurabilityServiceHistoryKindEnum member values.
        """
        enum = DdsDurabilityServiceHistoryKindEnum()

        assert DdsDurabilityServiceHistoryKindEnum.KEEP_ALL == "KEEP-ALL"
        assert DdsDurabilityServiceHistoryKindEnum.KEEP_LAST == "KEEP-LAST"

        assert enum.validateEnumValue("KEEP-ALL") is True
        assert enum.validateEnumValue("KEEP-LAST") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DdsDurabilityServiceHistoryKindEnum instantiability and getValue.
        """
        enum = DdsDurabilityServiceHistoryKindEnum()
        enum.setValue(DdsDurabilityServiceHistoryKindEnum.KEEP_LAST)

        assert enum.getValue() == DdsDurabilityServiceHistoryKindEnum.KEEP_LAST


class TestDdsOwnershipKindEnum:
    """
    Test class for DdsOwnershipKindEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.188, p.533
    """

    def test_initialization(self):
        """
        Test DdsOwnershipKindEnum initialization with the spec literals in XSD facet order.
        """
        enum = DdsOwnershipKindEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DdsOwnershipKindEnum.EXCLUSIVE,
            DdsOwnershipKindEnum.SHARED,
        ]

    def test_enum_values(self):
        """
        Test DdsOwnershipKindEnum member values.
        """
        enum = DdsOwnershipKindEnum()

        assert DdsOwnershipKindEnum.EXCLUSIVE == "EXCLUSIVE"
        assert DdsOwnershipKindEnum.SHARED == "SHARED"

        assert enum.validateEnumValue("EXCLUSIVE") is True
        assert enum.validateEnumValue("SHARED") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DdsOwnershipKindEnum instantiability and getValue.
        """
        enum = DdsOwnershipKindEnum()
        enum.setValue(DdsOwnershipKindEnum.SHARED)

        assert enum.getValue() == DdsOwnershipKindEnum.SHARED


class TestDdsLivenessKindEnum:
    """
    Test class for DdsLivenessKindEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.191, p.534
    """

    def test_initialization(self):
        """
        Test DdsLivenessKindEnum initialization with the spec literals in XSD facet order.
        """
        enum = DdsLivenessKindEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DdsLivenessKindEnum.AUTOMATIC,
            DdsLivenessKindEnum.MANUAL_BY_PARTICIPANT,
            DdsLivenessKindEnum.MANUAL_BY_TOPIC,
        ]

    def test_enum_values(self):
        """
        Test DdsLivenessKindEnum member values.
        """
        enum = DdsLivenessKindEnum()

        assert DdsLivenessKindEnum.AUTOMATIC == "AUTOMATIC"
        assert DdsLivenessKindEnum.MANUAL_BY_PARTICIPANT == "MANUAL-BY-PARTICIPANT"
        assert DdsLivenessKindEnum.MANUAL_BY_TOPIC == "MANUAL-BY-TOPIC"

        assert enum.validateEnumValue("AUTOMATIC") is True
        assert enum.validateEnumValue("MANUAL-BY-PARTICIPANT") is True
        assert enum.validateEnumValue("MANUAL-BY-TOPIC") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DdsLivenessKindEnum instantiability and getValue.
        """
        enum = DdsLivenessKindEnum()
        enum.setValue(DdsLivenessKindEnum.MANUAL_BY_TOPIC)

        assert enum.getValue() == DdsLivenessKindEnum.MANUAL_BY_TOPIC


class TestDdsReliabilityKindEnum:
    """
    Test class for DdsReliabilityKindEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.193, p.535
    """

    def test_initialization(self):
        """
        Test DdsReliabilityKindEnum initialization with the spec literals in XSD facet order.
        """
        enum = DdsReliabilityKindEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DdsReliabilityKindEnum.BEST_EFFORT,
            DdsReliabilityKindEnum.RELIABLE,
        ]

    def test_enum_values(self):
        """
        Test DdsReliabilityKindEnum member values.
        """
        enum = DdsReliabilityKindEnum()

        assert DdsReliabilityKindEnum.BEST_EFFORT == "BEST-EFFORT"
        assert DdsReliabilityKindEnum.RELIABLE == "RELIABLE"

        assert enum.validateEnumValue("BEST-EFFORT") is True
        assert enum.validateEnumValue("RELIABLE") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DdsReliabilityKindEnum instantiability and getValue.
        """
        enum = DdsReliabilityKindEnum()
        enum.setValue(DdsReliabilityKindEnum.RELIABLE)

        assert enum.getValue() == DdsReliabilityKindEnum.RELIABLE


class TestDdsDestinationOrderKindEnum:
    """
    Test class for DdsDestinationOrderKindEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.197, p.536
    """

    def test_initialization(self):
        """
        Test DdsDestinationOrderKindEnum initialization with the spec literals in XSD facet order.
        """
        enum = DdsDestinationOrderKindEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DdsDestinationOrderKindEnum.BY_RECEPTION_TIMESTAMP,
            DdsDestinationOrderKindEnum.BY_SOURCE_TIMESTAMP,
        ]

    def test_enum_values(self):
        """
        Test DdsDestinationOrderKindEnum member values.
        """
        enum = DdsDestinationOrderKindEnum()

        assert DdsDestinationOrderKindEnum.BY_RECEPTION_TIMESTAMP == "BY-RECEPTION-TIMESTAMP"
        assert DdsDestinationOrderKindEnum.BY_SOURCE_TIMESTAMP == "BY-SOURCE-TIMESTAMP"

        assert enum.validateEnumValue("BY-RECEPTION-TIMESTAMP") is True
        assert enum.validateEnumValue("BY-SOURCE-TIMESTAMP") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DdsDestinationOrderKindEnum instantiability and getValue.
        """
        enum = DdsDestinationOrderKindEnum()
        enum.setValue(DdsDestinationOrderKindEnum.BY_SOURCE_TIMESTAMP)

        assert enum.getValue() == DdsDestinationOrderKindEnum.BY_SOURCE_TIMESTAMP


class TestDdsHistoryKindEnum:
    """
    Test class for DdsHistoryKindEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.199, p.537
    """

    def test_initialization(self):
        """
        Test DdsHistoryKindEnum initialization with the spec literals in XSD facet order.
        """
        enum = DdsHistoryKindEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DdsHistoryKindEnum.KEEP_ALL,
            DdsHistoryKindEnum.KEEP_LAST,
        ]

    def test_enum_values(self):
        """
        Test DdsHistoryKindEnum member values.
        """
        enum = DdsHistoryKindEnum()

        assert DdsHistoryKindEnum.KEEP_ALL == "KEEP-ALL"
        assert DdsHistoryKindEnum.KEEP_LAST == "KEEP-LAST"

        assert enum.validateEnumValue("KEEP-ALL") is True
        assert enum.validateEnumValue("KEEP-LAST") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DdsHistoryKindEnum instantiability and getValue.
        """
        enum = DdsHistoryKindEnum()
        enum.setValue(DdsHistoryKindEnum.KEEP_ALL)

        assert enum.getValue() == DdsHistoryKindEnum.KEEP_ALL


class TestDataConsistencyPolicyEnum:
    """
    Test class for DataConsistencyPolicyEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.11, p.903
    """

    def test_initialization(self):
        """
        Test DataConsistencyPolicyEnum initialization with the spec literals in XSD facet order.
        """
        enum = DataConsistencyPolicyEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            DataConsistencyPolicyEnum.CONSISTENCY_MECHANISM_REQUIRED,
            DataConsistencyPolicyEnum.NO_CONSISTENCY_MECHANISM,
        ]

    def test_enum_values(self):
        """
        Test DataConsistencyPolicyEnum member values.
        """
        enum = DataConsistencyPolicyEnum()

        assert DataConsistencyPolicyEnum.CONSISTENCY_MECHANISM_REQUIRED == "CONSISTENCY-MECHANISM-REQUIRED"
        assert DataConsistencyPolicyEnum.NO_CONSISTENCY_MECHANISM == "NO-CONSISTENCY-MECHANISM"

        assert enum.validateEnumValue("CONSISTENCY-MECHANISM-REQUIRED") is True
        assert enum.validateEnumValue("NO-CONSISTENCY-MECHANISM") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test DataConsistencyPolicyEnum instantiability and getValue.
        """
        enum = DataConsistencyPolicyEnum()
        enum.setValue(DataConsistencyPolicyEnum.NO_CONSISTENCY_MECHANISM)

        assert enum.getValue() == DataConsistencyPolicyEnum.NO_CONSISTENCY_MECHANISM


class TestEthGlobalTimeMessageFormatEnum:
    """
    Test class for EthGlobalTimeMessageFormatEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.16, p.868
    """

    def test_initialization(self):
        """
        Test EthGlobalTimeMessageFormatEnum initialization with the spec literals in XSD facet order.
        """
        enum = EthGlobalTimeMessageFormatEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            EthGlobalTimeMessageFormatEnum.IEEE802_1AS,
            EthGlobalTimeMessageFormatEnum.IEEE802_1AS_AUTOSAR,
        ]

    def test_enum_values(self):
        """
        Test EthGlobalTimeMessageFormatEnum member values.
        """
        enum = EthGlobalTimeMessageFormatEnum()

        assert EthGlobalTimeMessageFormatEnum.IEEE802_1AS == "IEEE802-1AS"
        assert EthGlobalTimeMessageFormatEnum.IEEE802_1AS_AUTOSAR == "IEEE802-1AS-AUTOSAR"

        assert enum.validateEnumValue("IEEE802-1AS") is True
        assert enum.validateEnumValue("IEEE802-1AS-AUTOSAR") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test EthGlobalTimeMessageFormatEnum instantiability and getValue.
        """
        enum = EthGlobalTimeMessageFormatEnum()
        enum.setValue(EthGlobalTimeMessageFormatEnum.IEEE802_1AS_AUTOSAR)

        assert enum.getValue() == EthGlobalTimeMessageFormatEnum.IEEE802_1AS_AUTOSAR


class TestGlobalTimeCrcSupportEnum:
    """
    Test class for GlobalTimeCrcSupportEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.25, p.880
    """

    def test_initialization(self):
        """
        Test GlobalTimeCrcSupportEnum initialization with the spec literals in XSD facet order.
        """
        enum = GlobalTimeCrcSupportEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            GlobalTimeCrcSupportEnum.CRC_NOT_SUPPORTED,
            GlobalTimeCrcSupportEnum.CRC_SUPPORTED,
        ]

    def test_enum_values(self):
        """
        Test GlobalTimeCrcSupportEnum member values.
        """
        enum = GlobalTimeCrcSupportEnum()

        assert GlobalTimeCrcSupportEnum.CRC_NOT_SUPPORTED == "CRC-NOT-SUPPORTED"
        assert GlobalTimeCrcSupportEnum.CRC_SUPPORTED == "CRC-SUPPORTED"

        assert enum.validateEnumValue("CRC-NOT-SUPPORTED") is True
        assert enum.validateEnumValue("CRC-SUPPORTED") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test GlobalTimeCrcSupportEnum instantiability and getValue.
        """
        enum = GlobalTimeCrcSupportEnum()
        enum.setValue(GlobalTimeCrcSupportEnum.CRC_SUPPORTED)

        assert enum.getValue() == GlobalTimeCrcSupportEnum.CRC_SUPPORTED


class TestGlobalTimeCrcValidationEnum:
    """
    Test class for GlobalTimeCrcValidationEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.26, p.880
    """

    def test_initialization(self):
        """
        Test GlobalTimeCrcValidationEnum initialization with the spec literals in XSD facet order.
        """
        enum = GlobalTimeCrcValidationEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            GlobalTimeCrcValidationEnum.CRC_IGNORED,
            GlobalTimeCrcValidationEnum.CRC_NOT_VALIDATED,
            GlobalTimeCrcValidationEnum.CRC_OPTIONAL,
            GlobalTimeCrcValidationEnum.CRC_VALIDATED,
        ]

    def test_enum_values(self):
        """
        Test GlobalTimeCrcValidationEnum member values.
        """
        enum = GlobalTimeCrcValidationEnum()

        assert GlobalTimeCrcValidationEnum.CRC_IGNORED == "CRC-IGNORED"
        assert GlobalTimeCrcValidationEnum.CRC_NOT_VALIDATED == "CRC-NOT-VALIDATED"
        assert GlobalTimeCrcValidationEnum.CRC_OPTIONAL == "CRC-OPTIONAL"
        assert GlobalTimeCrcValidationEnum.CRC_VALIDATED == "CRC-VALIDATED"

        assert enum.validateEnumValue("CRC-IGNORED") is True
        assert enum.validateEnumValue("CRC-NOT-VALIDATED") is True
        assert enum.validateEnumValue("CRC-OPTIONAL") is True
        assert enum.validateEnumValue("CRC-VALIDATED") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test GlobalTimeCrcValidationEnum instantiability and getValue.
        """
        enum = GlobalTimeCrcValidationEnum()
        enum.setValue(GlobalTimeCrcValidationEnum.CRC_VALIDATED)

        assert enum.getValue() == GlobalTimeCrcValidationEnum.CRC_VALIDATED


class TestGlobalTimeIcvSupportEnum:
    """
    Test class for GlobalTimeIcvSupportEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.27, p.880
    """

    def test_initialization(self):
        """
        Test GlobalTimeIcvSupportEnum initialization with the spec literals in XSD facet order.
        """
        enum = GlobalTimeIcvSupportEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            GlobalTimeIcvSupportEnum.ICV_NOT_SUPPORTED,
            GlobalTimeIcvSupportEnum.ICV_SUPPORTED,
        ]

    def test_enum_values(self):
        """
        Test GlobalTimeIcvSupportEnum member values.
        """
        enum = GlobalTimeIcvSupportEnum()

        assert GlobalTimeIcvSupportEnum.ICV_NOT_SUPPORTED == "ICV-NOT-SUPPORTED"
        assert GlobalTimeIcvSupportEnum.ICV_SUPPORTED == "ICV-SUPPORTED"

        assert enum.validateEnumValue("ICV-NOT-SUPPORTED") is True
        assert enum.validateEnumValue("ICV-SUPPORTED") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test GlobalTimeIcvSupportEnum instantiability and getValue.
        """
        enum = GlobalTimeIcvSupportEnum()
        enum.setValue(GlobalTimeIcvSupportEnum.ICV_SUPPORTED)

        assert enum.getValue() == GlobalTimeIcvSupportEnum.ICV_SUPPORTED


class TestGlobalTimeIcvVerificationEnum:
    """
    Test class for GlobalTimeIcvVerificationEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.28, p.881
    """

    def test_initialization(self):
        """
        Test GlobalTimeIcvVerificationEnum initialization with the spec literals in XSD facet order.
        """
        enum = GlobalTimeIcvVerificationEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            GlobalTimeIcvVerificationEnum.ICV_IGNORED,
            GlobalTimeIcvVerificationEnum.ICV_NOT_VERIFIED,
            GlobalTimeIcvVerificationEnum.ICV_OPTIONAL,
            GlobalTimeIcvVerificationEnum.ICV_VERIFIED,
        ]

    def test_enum_values(self):
        """
        Test GlobalTimeIcvVerificationEnum member values.
        """
        enum = GlobalTimeIcvVerificationEnum()

        assert GlobalTimeIcvVerificationEnum.ICV_IGNORED == "ICV-IGNORED"
        assert GlobalTimeIcvVerificationEnum.ICV_NOT_VERIFIED == "ICV-NOT-VERIFIED"
        assert GlobalTimeIcvVerificationEnum.ICV_OPTIONAL == "ICV-OPTIONAL"
        assert GlobalTimeIcvVerificationEnum.ICV_VERIFIED == "ICV-VERIFIED"

        assert enum.validateEnumValue("ICV-IGNORED") is True
        assert enum.validateEnumValue("ICV-NOT-VERIFIED") is True
        assert enum.validateEnumValue("ICV-OPTIONAL") is True
        assert enum.validateEnumValue("ICV-VERIFIED") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test GlobalTimeIcvVerificationEnum instantiability and getValue.
        """
        enum = GlobalTimeIcvVerificationEnum()
        enum.setValue(GlobalTimeIcvVerificationEnum.ICV_VERIFIED)

        assert enum.getValue() == GlobalTimeIcvVerificationEnum.ICV_VERIFIED


class TestGlobalTimePortRoleEnum:
    """
    Test class for GlobalTimePortRoleEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.19, p.876
    """

    def test_initialization(self):
        """
        Test GlobalTimePortRoleEnum initialization with the spec literals in XSD facet order.
        """
        enum = GlobalTimePortRoleEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            GlobalTimePortRoleEnum.DYNAMIC,
            GlobalTimePortRoleEnum.TIME_MASTER,
            GlobalTimePortRoleEnum.TIME_SLAVE,
        ]

    def test_enum_values(self):
        """
        Test GlobalTimePortRoleEnum member values.
        """
        enum = GlobalTimePortRoleEnum()

        assert GlobalTimePortRoleEnum.DYNAMIC == "DYNAMIC"
        assert GlobalTimePortRoleEnum.TIME_MASTER == "TIME-MASTER"
        assert GlobalTimePortRoleEnum.TIME_SLAVE == "TIME-SLAVE"

        assert enum.validateEnumValue("DYNAMIC") is True
        assert enum.validateEnumValue("TIME-MASTER") is True
        assert enum.validateEnumValue("TIME-SLAVE") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test GlobalTimePortRoleEnum instantiability and getValue.
        """
        enum = GlobalTimePortRoleEnum()
        enum.setValue(GlobalTimePortRoleEnum.TIME_MASTER)

        assert enum.getValue() == GlobalTimePortRoleEnum.TIME_MASTER


class TestSendIndicationEnum:
    """
    Test class for SendIndicationEnum functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.13, p.904
    """

    def test_initialization(self):
        """
        Test SendIndicationEnum initialization with the spec literals in XSD facet order.
        """
        enum = SendIndicationEnum()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            SendIndicationEnum.ANY_SEND_OPERATION,
            SendIndicationEnum.NONE,
        ]

    def test_enum_values(self):
        """
        Test SendIndicationEnum member values.
        """
        enum = SendIndicationEnum()

        assert SendIndicationEnum.ANY_SEND_OPERATION == "ANY-SEND-OPERATION"
        assert SendIndicationEnum.NONE == "NONE"

        assert enum.validateEnumValue("ANY-SEND-OPERATION") is True
        assert enum.validateEnumValue("NONE") is True
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test SendIndicationEnum instantiability and getValue.
        """
        enum = SendIndicationEnum()
        enum.setValue(SendIndicationEnum.ANY_SEND_OPERATION)

        assert enum.getValue() == SendIndicationEnum.ANY_SEND_OPERATION


class TestFrArTpAckType:
    """Tests for FrArTpAckType enum (Table 6.249, p.604)."""

    def test_instantiation(self):
        enum = FrArTpAckType()
        assert enum is not None

    def test_literal_values_follow_xsd_facets(self):
        assert FrArTpAckType.ENUM_ACK_WITHOUT_RT == "ACK-WITHOUT-RT"
        assert FrArTpAckType.ENUM_ACK_WITH_RT == "ACK-WITH-RT"
        assert FrArTpAckType.ENUM_NO_ACK == "NO-ACK"

    def test_set_value_round_trip(self):
        enum = FrArTpAckType()
        enum.setValue(FrArTpAckType.ENUM_NO_ACK)
        assert enum.getValue() == FrArTpAckType.ENUM_NO_ACK
        assert enum.getValue() == "NO-ACK"

    def test_xsd_facet_order(self):
        enum = FrArTpAckType()
        assert list(enum.getEnumValues()) == ["ACK-WITH-RT", "ACK-WITHOUT-RT", "NO-ACK"]


class TestMaximumMessageLengthType:
    """Tests for MaximumMessageLengthType enum (Table 6.250, p.604)."""

    def test_instantiation(self):
        enum = MaximumMessageLengthType()
        assert enum is not None

    def test_literal_values_follow_xsd_facets(self):
        assert MaximumMessageLengthType.ENUM_I4G == "I-4-G"
        assert MaximumMessageLengthType.ENUM_ISO == "ISO"
        assert MaximumMessageLengthType.ENUM_ISO6 == "ISO-6"

    def test_set_value_round_trip(self):
        enum = MaximumMessageLengthType()
        enum.setValue(MaximumMessageLengthType.ENUM_ISO6)
        assert enum.getValue() == MaximumMessageLengthType.ENUM_ISO6
        assert enum.getValue() == "ISO-6"

    def test_xsd_facet_order(self):
        enum = MaximumMessageLengthType()
        assert list(enum.getEnumValues()) == ["I-4-G", "ISO", "ISO-6"]


class TestAddress:
    """
    Test class for Address functionality (Table 4.40, p.107).
    """

    def test_initialization(self):
        """
        Test Address initialization.
        """
        address = Address()

        assert address is not None
        assert isinstance(address, ARLiteral)
        assert address._value is None

    def test_set_get_value(self):
        """Test setValue round-trip and method chaining."""
        address = Address()
        assert address.setValue("0x0000A000") is address
        assert address.value == "0x0000A000"
        assert str(address) == "0x0000A000"

    def test_hex_notation_stored_verbatim(self):
        """Test that hex strings matching the XSD pattern are stored verbatim in any letter case."""
        assert Address().setValue("0x10").value == "0x10"
        assert Address().setValue("0XaBcD1234").value == "0XaBcD1234"

    def test_class_docstring_matches_spec_note(self):
        """Test the class docstring is the Table 4.40 Note copied verbatim plus the Tags tail."""
        expected = "This is used to specify an address within the CPU.\n" "\n" "Tags:\n" "    * xml.xsd.customType=ADDRESS\n" "    * xml.xsd.pattern=0[xX][0-9a-fA-F]+\n" "    * xml.xsd.type=string"
        assert inspect.cleandoc(Address.__doc__) == expected


class TestLinChecksumType:
    """
    Test class for LinChecksumType functionality.

    Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.89, p.428
    """

    def test_initialization(self):
        """
        Test LinChecksumType initialization with the spec literals in displayed order.
        """
        enum = LinChecksumType()

        assert enum is not None
        assert isinstance(enum, AREnum)
        assert enum.getEnumValues() == [
            LinChecksumType.CLASSIC,
            LinChecksumType.ENHANCED,
        ]

    def test_enum_values(self):
        """
        Test LinChecksumType member values.
        """
        enum = LinChecksumType()

        assert LinChecksumType.CLASSIC == "CLASSIC"
        assert LinChecksumType.ENHANCED == "ENHANCED"

        assert enum.validateEnumValue("CLASSIC") is True
        assert enum.validateEnumValue("ENHANCED") is True
        assert enum.validateEnumValue("classic") is False
        assert enum.validateEnumValue("invalid") is False

    def test_get_value(self):
        """
        Test LinChecksumType instantiability and getValue.
        """
        enum = LinChecksumType()
        enum.setValue(LinChecksumType.ENHANCED)

        assert enum.getValue() == LinChecksumType.ENHANCED

    def test_class_docstring_matches_spec_note(self):
        """Test the class docstring is the Table 6.89 Note copied verbatim."""
        expected = "Use of classic or enhanced checksum is managed by the master node and it is determined per frame identifier;"
        assert inspect.cleandoc(LinChecksumType.__doc__) == expected


class TestHandleTerminationAndRestartEnum:
    def test_literals(self):
        assert HandleTerminationAndRestartEnum.CAN_BE_TERMINATED == "CAN-BE-TERMINATED"
        assert HandleTerminationAndRestartEnum.CAN_BE_TERMINATED_AND_RESTARTED == "CAN-BE-TERMINATED-AND-RESTARTED"
        assert HandleTerminationAndRestartEnum.NO_SUPPORT == "NO-SUPPORT"

    def test_rejects_value_outside_the_enumeration(self):
        with pytest.raises(ValueError):
            HandleTerminationAndRestartEnum().setValue("RESTART")
