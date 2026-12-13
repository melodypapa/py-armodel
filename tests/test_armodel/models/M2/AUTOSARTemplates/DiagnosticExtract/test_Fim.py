from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.Fim import DiagnosticInhibitionMaskEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum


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
