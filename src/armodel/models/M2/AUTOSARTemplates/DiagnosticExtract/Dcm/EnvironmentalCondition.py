from __future__ import annotations

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum

__all__ = ["DiagnosticCompareTypeEnum"]


class DiagnosticCompareTypeEnum(AREnum):
    """Enumeration for the type of a comparison of values usually expressed by the following operators: ==, !=, <, <=, >, >="""

    # DiagnosticCompareTypeEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.40, p.83
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on DiagnosticEnvCompareCondition.compareType
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # equal Tags: atp.EnumerationLiteralIndex=0
    IS_EQUAL = "IS-EQUAL"

    # greater than or equal Tags: atp.EnumerationLiteralIndex=5
    IS_GREATER_OR_EQUAL = "IS-GREATER-OR-EQUAL"

    # greater than Tags: atp.EnumerationLiteralIndex=4
    IS_GREATER_THAN = "IS-GREATER-THAN"

    # less than or equal Tags: atp.EnumerationLiteralIndex=3
    IS_LESS_OR_EQUAL = "IS-LESS-OR-EQUAL"

    # less than Tags: atp.EnumerationLiteralIndex=2
    IS_LESS_THAN = "IS-LESS-THAN"

    # not equal Tags: atp.EnumerationLiteralIndex=1
    IS_NOT_EQUAL = "IS-NOT-EQUAL"

    def __init__(self):
        super().__init__(
            (
                DiagnosticCompareTypeEnum.IS_EQUAL,
                DiagnosticCompareTypeEnum.IS_GREATER_OR_EQUAL,
                DiagnosticCompareTypeEnum.IS_GREATER_THAN,
                DiagnosticCompareTypeEnum.IS_LESS_OR_EQUAL,
                DiagnosticCompareTypeEnum.IS_LESS_THAN,
                DiagnosticCompareTypeEnum.IS_NOT_EQUAL,
            )
        )
