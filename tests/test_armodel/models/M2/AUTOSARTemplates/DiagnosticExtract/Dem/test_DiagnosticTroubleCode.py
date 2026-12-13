from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Dem.DiagnosticTroubleCode import DiagnosticTypeOfDtcSupportedEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum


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
