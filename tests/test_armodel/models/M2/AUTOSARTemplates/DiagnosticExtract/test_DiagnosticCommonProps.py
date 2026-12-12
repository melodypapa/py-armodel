from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.DiagnosticCommonProps import (
    DiagnosticCommonProps,
    DiagnosticEventCombinationBehaviorEnum,
    DiagnosticEventCombinationReportingBehaviorEnum,
    DiagnosticOccurrenceCounterProcessingEnum,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import DiagnosticDebounceAlgorithmProps
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    AREnum,
    Boolean,
    ByteOrderEnum,
    PositiveInteger,
    TimeValue,
)


class TestDiagnosticCommonProps:
    """
    Test class for DiagnosticCommonProps functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.19, p.65
    """

    def _create_props(self) -> DiagnosticCommonProps:
        return DiagnosticCommonProps()

    def test_initialization(self):
        """
        Test that DiagnosticCommonProps is initialized with the spec defaults.
        """
        obj = self._create_props()

        assert obj.getAuthenticationTimeout() is None
        assert obj.getDebounceAlgorithmProps() == []
        assert obj.getDefaultEndianness() is None
        assert obj.getEventCombinationReportingBehavior() is None
        assert obj.getMaxNumberOfRequestCorrectlyReceivedResponsePending() is None
        assert obj.getOccurrenceCounterProcessing() is None
        assert obj.getResetConfirmedBitOnOverflow() is None
        assert obj.getResetPendingBitOnOverflow() is None
        assert obj.getResponseOnAllRequestSids() is None
        assert obj.getResponseOnSecondDeclinedRequest() is None
        assert obj.getTypeOfEventCombinationSupported() is None

    def test_get_set_authentication_timeout(self):
        """
        Test getAuthenticationTimeout and setAuthenticationTimeout round-trip and None no-op.
        """
        obj = self._create_props()

        timeout = TimeValue()
        timeout.setValue(0.5)
        result = obj.setAuthenticationTimeout(timeout)
        assert result is obj  # method chaining
        assert obj.getAuthenticationTimeout() is timeout

        result = obj.setAuthenticationTimeout(None)
        assert result is obj  # method chaining with None
        assert obj.getAuthenticationTimeout() is timeout  # None is a no-op

    def test_create_debounce_algorithm_props(self):
        """
        Test createDebounceAlgorithmProps creates, appends and returns the existing one for a duplicate short name.
        """
        obj = self._create_props()

        props = obj.createDebounceAlgorithmProps("Deb1")
        assert props is not None
        assert isinstance(props, DiagnosticDebounceAlgorithmProps)
        assert props.getShortName() == "Deb1"
        assert props.getParent() is obj
        assert obj.getDebounceAlgorithmProps() == [props]

        duplicate = obj.createDebounceAlgorithmProps("Deb1")
        assert duplicate is props  # duplicate short name returns the existing element

    def test_get_set_default_endianness(self):
        """
        Test getDefaultEndianness and setDefaultEndianness round-trip and None no-op.
        """
        obj = self._create_props()

        endianness = ByteOrderEnum().setValue(ByteOrderEnum.OPAQUE)
        result = obj.setDefaultEndianness(endianness)
        assert result is obj  # method chaining
        assert obj.getDefaultEndianness() is endianness
        assert obj.getDefaultEndianness().getValue() == ByteOrderEnum.OPAQUE

        result = obj.setDefaultEndianness(None)
        assert result is obj  # method chaining with None
        assert obj.getDefaultEndianness() is endianness  # None is a no-op

    def test_get_set_max_number_of_request_correctly_received_response_pending(self):
        """
        Test getMaxNumberOfRequestCorrectlyReceivedResponsePending and its setter round-trip and None no-op.
        """
        obj = self._create_props()

        max_number = PositiveInteger()
        max_number.setValue("10")
        result = obj.setMaxNumberOfRequestCorrectlyReceivedResponsePending(max_number)
        assert result is obj  # method chaining
        assert obj.getMaxNumberOfRequestCorrectlyReceivedResponsePending() is max_number
        assert obj.getMaxNumberOfRequestCorrectlyReceivedResponsePending().getValue() == 10

        result = obj.setMaxNumberOfRequestCorrectlyReceivedResponsePending(None)
        assert result is obj  # method chaining with None
        assert obj.getMaxNumberOfRequestCorrectlyReceivedResponsePending() is max_number  # None is a no-op

    def test_get_set_occurrence_counter_processing(self):
        """
        Test getOccurrenceCounterProcessing and setOccurrenceCounterProcessing round-trip and None no-op.
        """
        obj = self._create_props()

        processing = DiagnosticOccurrenceCounterProcessingEnum().setValue(DiagnosticOccurrenceCounterProcessingEnum.CONFIRMED_DTC_BIT)
        result = obj.setOccurrenceCounterProcessing(processing)
        assert result is obj  # method chaining
        assert obj.getOccurrenceCounterProcessing() is processing
        assert obj.getOccurrenceCounterProcessing().getValue() == DiagnosticOccurrenceCounterProcessingEnum.CONFIRMED_DTC_BIT

        result = obj.setOccurrenceCounterProcessing(None)
        assert result is obj  # method chaining with None
        assert obj.getOccurrenceCounterProcessing() is processing  # None is a no-op

    def test_get_set_reset_confirmed_bit_on_overflow(self):
        """
        Test getResetConfirmedBitOnOverflow and setResetConfirmedBitOnOverflow round-trip and None no-op.
        """
        obj = self._create_props()

        value = Boolean()
        value.setValue(True)
        result = obj.setResetConfirmedBitOnOverflow(value)
        assert result is obj  # method chaining
        assert obj.getResetConfirmedBitOnOverflow() is value

        result = obj.setResetConfirmedBitOnOverflow(None)
        assert result is obj  # method chaining with None
        assert obj.getResetConfirmedBitOnOverflow() is value  # None is a no-op

    def test_get_set_reset_pending_bit_on_overflow(self):
        """
        Test getResetPendingBitOnOverflow and setResetPendingBitOnOverflow round-trip and None no-op.
        """
        obj = self._create_props()

        value = Boolean()
        value.setValue(False)
        result = obj.setResetPendingBitOnOverflow(value)
        assert result is obj  # method chaining
        assert obj.getResetPendingBitOnOverflow() is value

        result = obj.setResetPendingBitOnOverflow(None)
        assert result is obj  # method chaining with None
        assert obj.getResetPendingBitOnOverflow() is value  # None is a no-op

    def test_get_set_response_on_all_request_sids(self):
        """
        Test getResponseOnAllRequestSids and setResponseOnAllRequestSids round-trip and None no-op.
        """
        obj = self._create_props()

        value = Boolean()
        value.setValue(False)
        result = obj.setResponseOnAllRequestSids(value)
        assert result is obj  # method chaining
        assert obj.getResponseOnAllRequestSids() is value

        result = obj.setResponseOnAllRequestSids(None)
        assert result is obj  # method chaining with None
        assert obj.getResponseOnAllRequestSids() is value  # None is a no-op

    def test_get_set_event_combination_reporting_behavior(self):
        """
        Test getEventCombinationReportingBehavior and setEventCombinationReportingBehavior round-trip and None no-op.
        """
        obj = self._create_props()

        behavior = DiagnosticEventCombinationReportingBehaviorEnum().setValue(DiagnosticEventCombinationReportingBehaviorEnum.REPORTING_IN_CHRONLOGICAL_ORDER_OLDEST_FIRST)
        result = obj.setEventCombinationReportingBehavior(behavior)
        assert result is obj  # method chaining
        assert obj.getEventCombinationReportingBehavior() is behavior
        assert obj.getEventCombinationReportingBehavior().getValue() == DiagnosticEventCombinationReportingBehaviorEnum.REPORTING_IN_CHRONLOGICAL_ORDER_OLDEST_FIRST

        result = obj.setEventCombinationReportingBehavior(None)
        assert result is obj  # method chaining with None
        assert obj.getEventCombinationReportingBehavior() is behavior  # None is a no-op

    def test_get_set_type_of_event_combination_supported(self):
        """
        Test getTypeOfEventCombinationSupported and setTypeOfEventCombinationSupported round-trip and None no-op.
        """
        obj = self._create_props()

        behavior = DiagnosticEventCombinationBehaviorEnum().setValue(DiagnosticEventCombinationBehaviorEnum.EVENT_COMBINATION_ON_STORAGE)
        result = obj.setTypeOfEventCombinationSupported(behavior)
        assert result is obj  # method chaining
        assert obj.getTypeOfEventCombinationSupported() is behavior
        assert obj.getTypeOfEventCombinationSupported().getValue() == DiagnosticEventCombinationBehaviorEnum.EVENT_COMBINATION_ON_STORAGE

        result = obj.setTypeOfEventCombinationSupported(None)
        assert result is obj  # method chaining with None
        assert obj.getTypeOfEventCombinationSupported() is behavior  # None is a no-op

    def test_get_set_response_on_second_declined_request(self):
        """
        Test getResponseOnSecondDeclinedRequest and setResponseOnSecondDeclinedRequest round-trip and None no-op.
        """
        obj = self._create_props()

        value = Boolean()
        value.setValue(True)
        result = obj.setResponseOnSecondDeclinedRequest(value)
        assert result is obj  # method chaining
        assert obj.getResponseOnSecondDeclinedRequest() is value

        result = obj.setResponseOnSecondDeclinedRequest(None)
        assert result is obj  # method chaining with None
        assert obj.getResponseOnSecondDeclinedRequest() is value  # None is a no-op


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
