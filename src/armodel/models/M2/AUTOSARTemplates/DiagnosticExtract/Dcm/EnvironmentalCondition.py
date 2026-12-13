from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.EnvironmentalCondition import DiagnosticEnvCompareCondition
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum, RefType

if TYPE_CHECKING:
    from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import ValueSpecification

__all__ = ["DiagnosticCompareTypeEnum", "DiagnosticEnvDataCondition"]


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


class DiagnosticEnvDataCondition(DiagnosticEnvCompareCondition):
    """
    A DiagnosticEnvDataCondition is an atomic condition that compares the current value of the referenced DiagnosticDataElement with a constant value defined by the ValueSpecification. All compareTypes are supported.

    [constr_1802] Existence of DiagnosticEnvDataCondition.compareValue: For each DiagnosticEnvDataCondition, that attribute compareValue shall exist at the time when the DEXT is complete.

    [constr_1803] Existence of DiagnosticEnvDataCondition.dataElement: For each DiagnosticEnvDataCondition, that attribute dataElement shall exist at the time when the DEXT is complete.
    """

    # DiagnosticEnvDataCondition method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.41, p.84
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCompareValue     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCompareValue     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDataElementRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDataElementRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This attribute represents a fixed compare value taken to evaluate the compare condition.
        self.compareValue: Optional[ValueSpecification] = None

        # This reference represents the related diagnostic data element.
        self.dataElementRef: Optional[RefType] = None

    def getCompareValue(self) -> Optional[ValueSpecification]:
        """
        This attribute represents a fixed compare value taken to evaluate the compare condition.
        """
        return self.compareValue

    def setCompareValue(self, value: Optional[ValueSpecification]) -> DiagnosticEnvDataCondition:
        """
        This attribute represents a fixed compare value taken to evaluate the compare condition.

        A None value is a no-op and does not overwrite an existing compareValue.
        """
        if value is not None:
            self.compareValue = value
        return self

    def getDataElementRef(self) -> Optional[RefType]:
        """
        This reference represents the related diagnostic data element.
        """
        return self.dataElementRef

    def setDataElementRef(self, value: Optional[RefType]) -> DiagnosticEnvDataCondition:
        """
        This reference represents the related diagnostic data element.

        A None value is a no-op and does not overwrite an existing dataElementRef.
        """
        if value is not None:
            self.dataElementRef = value
        return self
