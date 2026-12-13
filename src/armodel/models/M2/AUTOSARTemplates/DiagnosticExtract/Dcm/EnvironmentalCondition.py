from __future__ import annotations

from typing import TYPE_CHECKING, Optional, cast

from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswOverview.InstanceRefs import ModeInBswModuleDescriptionInstanceRef
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.EnvironmentalCondition import DiagnosticEnvCompareCondition, DiagnosticEnvModeElement
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.InstanceRefs import DataPrototypeInSystemInstanceRef, PModeInSystemInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum, RefType

if TYPE_CHECKING:
    from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import ValueSpecification
    from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps

__all__ = ["DiagnosticCompareTypeEnum", "DiagnosticEnvBswModeElement", "DiagnosticEnvDataCondition", "DiagnosticEnvDataElementCondition", "DiagnosticEnvModeCondition", "DiagnosticEnvSwcModeElement"]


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


class DiagnosticEnvDataElementCondition(DiagnosticEnvCompareCondition):
    """
    This meta-class represents the ability to formulate a diagnostic environment condition based on the value of a data element owned by the application software.

    [constr_10115] Existence of attributes of DiagnosticEnvDataElementCondition if the reference in the role dataPrototype exists: If the reference in the role DiagnosticEnvDataElementCondition.dataPrototype exists, then the aggregation in the role compareValue shall exist and the aggregation in the role swDataDefProps shall not exist at the time when the DEXT is complete.

    [constr_10116] Existence of attributes of DiagnosticEnvDataElementCondition if the reference in the role dataPrototype does not exist: If the reference in the role DiagnosticEnvDataElementCondition.dataPrototype does not exist, then the aggregations in the role compareValue and swDataDefProps shall exist at the time when the DEXT is complete.

    [constr_10117] Existence of attributes of DiagnosticEnvDataElementCondition.swDataDefProps: baseType 1, compuMethod 0..1, dataConstr 0..1. This rule shall be imposed at the time when the DEXT is complete.
    """

    # DiagnosticEnvDataElementCondition method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.42, p.85
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCompareValue       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCompareValue       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDataPrototypeIRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDataPrototypeIRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwDataDefProps     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwDataDefProps     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This aggregation represents the definition of the compare value against which the value taken from the application software shall be compared.
        self.compareValue: Optional[ValueSpecification] = None

        # This instanceRef represent the ability to access a data element owned by the application software on the AUTOSAR classic platform. InstanceRef implemented by: DataPrototypeInSystemInstanceRef
        self.dataPrototypeIRef: Optional[DataPrototypeInSystemInstanceRef] = None

        # Via this aggregation it is possible to describe the properties of the data that is obtained from the application for the environmental condition.
        self.swDataDefProps: Optional[SwDataDefProps] = None

    def getCompareValue(self) -> Optional[ValueSpecification]:
        """
        This aggregation represents the definition of the compare value against which the value taken from the application software shall be compared.
        """
        return self.compareValue

    def setCompareValue(self, value: Optional[ValueSpecification]) -> DiagnosticEnvDataElementCondition:
        """
        This aggregation represents the definition of the compare value against which the value taken from the application software shall be compared.

        A None value is a no-op and does not overwrite an existing compareValue.
        """
        if value is not None:
            self.compareValue = value
        return self

    def getDataPrototypeIRef(self) -> Optional[DataPrototypeInSystemInstanceRef]:
        """
        This instanceRef represent the ability to access a data element owned by the application software on the AUTOSAR classic platform. InstanceRef implemented by: DataPrototypeInSystemInstanceRef
        """
        return self.dataPrototypeIRef

    def setDataPrototypeIRef(self, value: Optional[DataPrototypeInSystemInstanceRef]) -> DiagnosticEnvDataElementCondition:
        """
        This instanceRef represent the ability to access a data element owned by the application software on the AUTOSAR classic platform. InstanceRef implemented by: DataPrototypeInSystemInstanceRef

        A None value is a no-op and does not overwrite an existing dataPrototypeIRef.
        """
        if value is not None:
            self.dataPrototypeIRef = value
        return self

    def getSwDataDefProps(self) -> Optional[SwDataDefProps]:
        """
        Via this aggregation it is possible to describe the properties of the data that is obtained from the application for the environmental condition.
        """
        return self.swDataDefProps

    def setSwDataDefProps(self, value: Optional[SwDataDefProps]) -> DiagnosticEnvDataElementCondition:
        """
        Via this aggregation it is possible to describe the properties of the data that is obtained from the application for the environmental condition.

        A None value is a no-op and does not overwrite an existing swDataDefProps.
        """
        if value is not None:
            self.swDataDefProps = value
        return self


class DiagnosticEnvModeCondition(DiagnosticEnvCompareCondition):
    """
    DiagnosticEnvModeCondition are atomic condition based on the comparison of the active Mode Declaration in a ModeDeclarationGroupProtoype with the constant value of a ModeDeclaration. The formulation of this condition uses only one DiagnosticEnvElement, which contains enough information to deduce the variable part (i.e. the part that changes at runtime) as well as the constant part of the comparison. Only DiagnosticCompareTypeEnum.isEqual or DiagnosticCompareTypeEnum.isNotEqual are eligible values for DiagnosticAtomicCondition.compareType.

    [constr_1804] Existence of DiagnosticEnvModeCondition.modeElement: For each DiagnosticEnvModeCondition, that attribute modeElement shall exist at the time when the DEXT is complete.
    """

    # DiagnosticEnvModeCondition method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.43, p.89
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getModeElementRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setModeElementRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This reference represents both the ModeDeclarationGroupPrototype and the ModeDeclaration relevant for the mode comparison.
        self.modeElementRef: Optional[RefType] = None

    def getModeElementRef(self) -> Optional[RefType]:
        """
        This reference represents both the ModeDeclarationGroupPrototype and the ModeDeclaration relevant for the mode comparison.
        """
        return self.modeElementRef

    def setModeElementRef(self, value: Optional[RefType]) -> DiagnosticEnvModeCondition:
        """
        This reference represents both the ModeDeclarationGroupPrototype and the ModeDeclaration relevant for the mode comparison.

        A None value is a no-op and does not overwrite an existing modeElementRef.
        """
        if value is not None:
            self.modeElementRef = value
        return self


class DiagnosticEnvSwcModeElement(DiagnosticEnvModeElement):
    """
    This meta-class represents the ability to refer to a ModeDeclaration in a concrete System context.

    [constr_1805] Existence of DiagnosticEnvSwcModeElement.mode: For each DiagnosticEnvSwcModeElement, that attribute mode shall exist at the time when the DEXT is complete.
    """

    # DiagnosticEnvSwcModeElement method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.45, p.89
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getModeIRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setModeIRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This reference identifies both the ModeDeclarationGroupPrototype and the ModeDeclaration for the specific mode comparison. InstanceRef implemented by: PModeInSystemInstanceRef
        self.modeIRef: Optional[PModeInSystemInstanceRef] = None

    def getModeIRef(self) -> Optional[RefType]:
        """
        This reference identifies both the ModeDeclarationGroupPrototype and the ModeDeclaration for the specific mode comparison. InstanceRef implemented by: PModeInSystemInstanceRef
        """
        return cast(Optional[RefType], self.modeIRef)

    def setModeIRef(self, value: Optional[RefType]):
        """
        This reference identifies both the ModeDeclarationGroupPrototype and the ModeDeclaration for the specific mode comparison. InstanceRef implemented by: PModeInSystemInstanceRef

        A None value is a no-op and does not overwrite an existing modeIRef.
        """
        if value is not None:
            self.modeIRef = cast(PModeInSystemInstanceRef, value)
        return self


class DiagnosticEnvBswModeElement(DiagnosticEnvModeElement):
    """
    This meta-class represents the ability to refer to a specific ModeDeclaration in the scope of a BswModuleDescription.

    [constr_1806] Existence of DiagnosticEnvBswModeElement.mode: For each DiagnosticEnvBswModeElement, that attribute mode shall exist at the time when the DEXT is complete.
    """

    # DiagnosticEnvBswModeElement method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.46, p.90
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getModeIRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setModeIRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This reference identifies both the ModeDeclarationGroupPrototype and the ModeDeclaration for the specific mode comparison. InstanceRef implemented by: ModeInBswModuleDescriptionInstanceRef
        self.modeIRef: Optional[ModeInBswModuleDescriptionInstanceRef] = None

    def getModeIRef(self) -> Optional[RefType]:
        """
        This reference identifies both the ModeDeclarationGroupPrototype and the ModeDeclaration for the specific mode comparison. InstanceRef implemented by: ModeInBswModuleDescriptionInstanceRef
        """
        return cast(Optional[RefType], self.modeIRef)

    def setModeIRef(self, value: Optional[RefType]):
        """
        This reference identifies both the ModeDeclarationGroupPrototype and the ModeDeclaration for the specific mode comparison. InstanceRef implemented by: ModeInBswModuleDescriptionInstanceRef

        A None value is a no-op and does not overwrite an existing modeIRef.
        """
        if value is not None:
            self.modeIRef = cast(ModeInBswModuleDescriptionInstanceRef, value)
        return self
