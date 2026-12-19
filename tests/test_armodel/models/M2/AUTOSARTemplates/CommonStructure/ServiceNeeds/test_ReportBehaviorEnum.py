"""Model tests for ReportBehaviorEnum (legacy; R4.3.1 AUTOSAR_TPS_BSWModuleDescriptionTemplate.pdf Table 13.38, p.260; R23-11 XSD REPORT-BEHAVIOR-ENUM, atp.Status="removed")."""

import inspect

from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import ReportBehaviorEnum

CLASS_NOTE = "This enumeration specifies the report status of related events before or after diagnostic event initialization."
LITERALS = (
    ("REPORT_AFTER_INIT", "REPORT-AFTER-INIT", "This allows reporting related events after initialization"),
    ("REPORT_BEFORE_INIT", "REPORT-BEFORE-INIT", "This allows reporting related events before initialization"),
)


class TestReportBehaviorEnum:
    def test_class_docstring_note(self):
        assert inspect.cleandoc(ReportBehaviorEnum.__doc__) == CLASS_NOTE

    def test_literals_wire_tokens(self):
        assert ReportBehaviorEnum.REPORT_AFTER_INIT == "REPORT-AFTER-INIT"
        assert ReportBehaviorEnum.REPORT_BEFORE_INIT == "REPORT-BEFORE-INIT"

    def test_literal_comments_verbatim(self):
        src = inspect.getsource(ReportBehaviorEnum)
        for _name, _token, desc in LITERALS:
            assert desc in src, desc

    def test_literal_order(self):
        literals = [n for n in vars(ReportBehaviorEnum) if n.startswith("REPORT_")]
        assert literals == ["REPORT_AFTER_INIT", "REPORT_BEFORE_INIT"]

    def test_set_value_round_trip(self):
        for _name, token, _desc in LITERALS:
            enum = ReportBehaviorEnum()
            enum.setValue(token)
            assert enum.getValue() == token
            assert ReportBehaviorEnum().validateEnumValue(token) is True
