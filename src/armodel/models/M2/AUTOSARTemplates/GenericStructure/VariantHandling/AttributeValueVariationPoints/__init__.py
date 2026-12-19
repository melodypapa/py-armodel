from __future__ import annotations

from abc import ABC
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import SwSystemconstDependentFormula
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Enumerations import BindingTimeEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    Identifier,
    IntervalTypeEnum,
    PrimitiveIdentifier,
    Ref,
    String,
)


class AttributeValueVariationPoint(SwSystemconstDependentFormula, ABC):
    """
    This class represents the ability to derive the value of the Attribute from a system constant (by SwSystemconstDependentFormula). It also provides a bindingTime.
    """

    # AttributeValueVariationPoint method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 7.2, p.210
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBindingTime     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBindingTime     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getBlueprintValue  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBlueprintValue  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSd              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSd              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getShortLabel      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setShortLabel      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # getMixedString / setMixedString provided by the AtpMixedString mixin (via FormulaExpression) — no spec row (stereotype-inherent)

    def __init__(self):
        if type(self) is AttributeValueVariationPoint:
            raise TypeError("AttributeValueVariationPoint is an abstract class.")

        super().__init__()

        # This is the binding time in which the attribute value needs to be bound. If this attribute is missing, the attribute is not a variation point. In particular this means that It needs to be a single value according to the type specified in the pure model. It is an error if it is still a formula. Tags: xml.attribute=true
        self.bindingTime: Optional[BindingTimeEnum] = None

        # This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: xml.attribute=true
        self.blueprintValue: Optional[String] = None

        # This special data is provided to allow synchronization of Attribute value variation points with variant management systems. The usage is subject of agreement between the involved parties. Tags: xml.attribute=true
        self.sd: Optional[String] = None

        # This allows to identify the variation point. It is also intended to allow RTE support for CompileTime Variation points. Tags: xml.attribute=true
        self.shortLabel: Optional[PrimitiveIdentifier] = None

    def getBindingTime(self) -> Optional[BindingTimeEnum]:
        """
        This is the binding time in which the attribute value needs to be bound. If this attribute is missing, the attribute is not a variation point. In particular this means that It needs to be a single value according to the type specified in the pure model. It is an error if it is still a formula.
        """
        return self.bindingTime

    def setBindingTime(self, value: Optional[BindingTimeEnum]) -> AttributeValueVariationPoint:
        """
        This is the binding time in which the attribute value needs to be bound. If this attribute is missing, the attribute is not a variation point. In particular this means that It needs to be a single value according to the type specified in the pure model. It is an error if it is still a formula. A None value is a no-op and does not overwrite an existing bindingTime.
        """
        if value is not None:
            self.bindingTime = value
        return self

    def getBlueprintValue(self) -> Optional[String]:
        """
        This represents a description that documents how the value shall be defined when deriving objects from the blueprint.
        """
        return self.blueprintValue

    def setBlueprintValue(self, value: Optional[String]) -> AttributeValueVariationPoint:
        """
        This represents a description that documents how the value shall be defined when deriving objects from the blueprint. A None value is a no-op and does not overwrite an existing blueprintValue.
        """
        if value is not None:
            self.blueprintValue = value
        return self

    def getSd(self) -> Optional[String]:
        """
        This special data is provided to allow synchronization of Attribute value variation points with variant management systems. The usage is subject of agreement between the involved parties.
        """
        return self.sd

    def setSd(self, value: Optional[String]) -> AttributeValueVariationPoint:
        """
        This special data is provided to allow synchronization of Attribute value variation points with variant management systems. The usage is subject of agreement between the involved parties. A None value is a no-op and does not overwrite an existing sd.
        """
        if value is not None:
            self.sd = value
        return self

    def getShortLabel(self) -> Optional[PrimitiveIdentifier]:
        """
        This allows to identify the variation point. It is also intended to allow RTE support for CompileTime Variation points.
        """
        return self.shortLabel

    def setShortLabel(self, value: Optional[PrimitiveIdentifier]) -> AttributeValueVariationPoint:
        """
        This allows to identify the variation point. It is also intended to allow RTE support for CompileTime Variation points. A None value is a no-op and does not overwrite an existing shortLabel.
        """
        if value is not None:
            self.shortLabel = value
        return self


class AbstractEnumerationValueVariationPoint(AttributeValueVariationPoint, ABC):
    """
    This is an abstract EnumerationValueVariationPoint. It is introduced to support the case that additional attributes are required for particular purposes.

    Package: M2::AUTOSARTemplates::GenericStructure::VariantHandling::AttributeValueVariationPoints
    Base: ARObject, AttributeValueVariationPoint, FormulaExpression, SwSystemconstDependentFormula
    Stereotypes: atpMixedString
    """

    # AbstractEnumerationValueVariationPoint method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.2, p.421
    # Spec verified: R23-11 (2026-09-27, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBase        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] setBase        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getEnumTable     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setEnumTable     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # getMixedString / setMixedString provided by the AtpMixedString mixin (via FormulaExpression) — no spec row (stereotype-inherent)
    # base/enumTable serialize as XML attributes (XSD attributeGroup L283) on AEVP-concrete content only;
    # readAbstractEnumerationValueVariationPoint / writeAbstractEnumerationValueVariationPoint cover them;
    # the auto-generated {Type}ValueVariationPoint concrete subclasses are not modeled in src.

    def __init__(self):
        if type(self) is AbstractEnumerationValueVariationPoint:
            raise TypeError("AbstractEnumerationValueVariationPoint is an abstract class.")

        super().__init__()

        # This attribute reflects the base to be used in context of EnumerationMappingTable for this reference. Tags: xml.attribute=true
        self.base: Optional[Identifier] = None

        # This represents the assigned enumeration table. Tags: xml.attribute=true
        self.enumTable: Optional[Ref] = None

    def getBase(self) -> Optional[Identifier]:
        """This attribute reflects the base to be used in context of EnumerationMappingTable for this reference."""
        return self.base

    def setBase(self, value: Optional[Identifier]) -> AbstractEnumerationValueVariationPoint:
        """This attribute reflects the base to be used in context of EnumerationMappingTable for this reference. A None value is a no-op and does not overwrite an existing base."""
        if value is not None:
            self.base = value
        return self

    def getEnumTable(self) -> Optional[Ref]:
        """This represents the assigned enumeration table."""
        return self.enumTable

    def setEnumTable(self, value: Optional[Ref]) -> AbstractEnumerationValueVariationPoint:
        """This represents the assigned enumeration table. A None value is a no-op and does not overwrite an existing enumTable."""
        if value is not None:
            self.enumTable = value
        return self


class AbstractNumericalVariationPoint(AttributeValueVariationPoint, ABC):
    """
    This is an abstract NumericalValueVariationPoint. It is introduced to support the case that additional attributes are required for particular purposes.

    Package: M2::AUTOSARTemplates::GenericStructure::VariantHandling::AttributeValueVariationPoints
    Base: ARObject, AttributeValueVariationPoint, FormulaExpression, SwSystemconstDependentFormula
    Stereotypes: atpMixedString
    """

    # AbstractNumericalVariationPoint method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 7.11, p.240
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        if type(self) is AbstractNumericalVariationPoint:
            raise TypeError("AbstractNumericalVariationPoint is an abstract class.")

        super().__init__()


class NumericalValueVariationPoint(AbstractNumericalVariationPoint):
    """
    This class represents an attribute value variation point for Numerical attributes. Note that this class might be used in the extended meta-model only.

    Package: M2::AUTOSARTemplates::GenericStructure::VariantHandling::AttributeValueVariationPoints
    Base: ARObject, AbstractNumericalVariationPoint, AttributeValueVariationPoint, FormulaExpression, SwSystemconstDependentFormula
    Stereotypes: atpMixedString
    """

    # NumericalValueVariationPoint method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 7.16, p.241
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class LimitValueVariationPoint(AbstractNumericalVariationPoint):
    """
    This class represents the ability to express a numerical limit. Note that this is in fact a NumericalValuation Point but has the additional attribute intervalType. Note that the xml.name is "LIMIT" for backward compatibility reasons. Tags: xml.name=LIMIT

    Package: M2::AUTOSARTemplates::GenericStructure::VariantHandling::AttributeValueVariationPoints
    Base: ARObject, AbstractNumericalVariationPoint, AttributeValueVariationPoint, FormulaExpression, SwSystemconstDependentFormula
    Stereotypes: atpMixedString
    """

    # LimitValueVariationPoint method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 7.15, p.241
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getIntervalType   [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] setIntervalType   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This specifies the type of the interval.
        self.intervalType: Optional[IntervalTypeEnum] = None

    def getIntervalType(self) -> Optional[IntervalTypeEnum]:
        """This specifies the type of the interval."""
        return self.intervalType

    def setIntervalType(self, value: Optional[IntervalTypeEnum]) -> LimitValueVariationPoint:
        """This specifies the type of the interval. A None value is a no-op and does not overwrite an existing intervalType."""
        if value is not None:
            self.intervalType = value
        return self


class BooleanValueVariationPoint(AttributeValueVariationPoint):
    """
    This class represents an attribute value variation point for Boolean attributes. Note that this class might be used in the extended meta-model on

    Package: M2::AUTOSARTemplates::GenericStructure::VariantHandling::AttributeValueVariationPoints
    Base: ARObject, AttributeValueVariationPoint, FormulaExpression, SwSystemconstDependentFormula
    Stereotypes: atpMixedString
    """

    # BooleanValueVariationPoint method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 7.12, p.240
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class FloatValueVariationPoint(AttributeValueVariationPoint):
    """
    This class represents an attribute value variation point for Float attributes. Note that this class might be used in the extended meta-model only.

    Package: M2::AUTOSARTemplates::GenericStructure::VariantHandling::AttributeValueVariationPoints
    Base: ARObject, AttributeValueVariationPoint, FormulaExpression, SwSystemconstDependentFormula
    Stereotypes: atpMixedString
    """

    # FloatValueVariationPoint method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 7.13, p.240
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class IntegerValueVariationPoint(AttributeValueVariationPoint):
    """
    This class represents an attribute value variation point for Integer attributes. Note that this class might be used in the extended meta-model only.

    Package: M2::AUTOSARTemplates::GenericStructure::VariantHandling::AttributeValueVariationPoints
    Base: ARObject, AttributeValueVariationPoint, FormulaExpression, SwSystemconstDependentFormula
    Stereotypes: atpMixedString
    """

    # IntegerValueVariationPoint method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 7.14, p.241
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class PositiveIntegerValueVariationPoint(AttributeValueVariationPoint):
    """
    This class represents an attribute value variation point for positive Integer attributes.
    Note that this class might be used in the extended meta-model only.

    Package: M2::AUTOSARTemplates::GenericStructure::VariantHandling::AttributeValueVariationPoints
    Base: ARObject, AttributeValueVariationPoint, FormulaExpression, SwSystemconstDependentFormula
    Stereotypes: atpMixedString
    """

    # PositiveIntegerValueVariationPoint method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 7.17, p.241
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class UnlimitedIntegerValueVariationPoint(AttributeValueVariationPoint):
    """
    This class represents an attribute value variation point for unlimited Integer attributes. Note that this class might be used in the extended meta-model only.

    Package: M2::AUTOSARTemplates::GenericStructure::VariantHandling::AttributeValueVariationPoints
    Base: ARObject, AttributeValueVariationPoint, FormulaExpression, SwSystemconstDependentFormula
    Stereotypes: atpMixedString
    """

    # UnlimitedIntegerValueVariationPoint method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 7.18, p.242
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class TimeValueValueVariationPoint(AttributeValueVariationPoint):
    """
    This class represents the ability to express a formula for a numerical time value.

    Package: M2::AUTOSARTemplates::GenericStructure::VariantHandling::AttributeValueVariationPoints
    Base: ARObject, AttributeValueVariationPoint, FormulaExpression, SwSystemconstDependentFormula
    Stereotypes: atpMixedString
    """

    # TimeValueValueVariationPoint method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 7.19, p.242
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class NameTokenValueVariationPoint(AttributeValueVariationPoint):
    """
    This class represents the ability to express a formula for a name token.
    """

    # NameTokenValueVariationPoint method parity checklist:
    # Spec: AUTOSAR_TPS_GenericStructureTemplate.pdf (R19-11), Table 7.22, p.232; R23-11 XSD AUTOSAR_00052.xsd L84049 (external R19-11 PDF-only corpus — no repo markdown; caption verified by pdf_page.py --root)
    # Spec verified: R19-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__   [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R19-11

    def __init__(self):
        super().__init__()
