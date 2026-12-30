"""
This module contains classes for representing AUTOSAR value specification structures
in the CommonStructure module. Value specifications define how values are specified
for initializing data objects in AUTOSAR models, including various forms like
numerical, text, array, record, and application-specific value specifications.
"""

from __future__ import annotations
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable

from abc import ABC
from typing import List, Optional
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Numerical, RefType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    AREnum as AREnum,
    Identifier,
    Integer,
    PositiveInteger,
    String,
    VerbatimString,
)


class ValueSpecification(ARObject, VariationPointCapable, ABC):
    """
    Base class for expressions leading to a value which can be used to initialize a data object.
    """

    # ValueSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.109, p.433
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getShortLabel  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setShortLabel  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        if type(self) is ValueSpecification:
            raise TypeError("ValueSpecification is an abstract class.")

        super().__init__()

        # This can be used to identify particular value specifications for human readers, for example elements of a record type.
        self.shortLabel: Optional[Identifier] = None

    def getShortLabel(self) -> Optional[Identifier]:
        """
        This can be used to identify particular value specifications for human readers, for example elements of a record type.
        """
        return self.shortLabel

    def setShortLabel(self, value: Optional[Identifier]) -> ValueSpecification:
        """
        This can be used to identify particular value specifications for human readers, for example elements of a record type.
        A None value is a no-op and does not overwrite an existing shortLabel.
        """
        if value is not None:
            self.shortLabel = value
        return self


class CompositeValueSpecification(ValueSpecification, ABC):
    """This abstract meta-class acts a base for ValueSpecifications that have a composite form."""

    # Spec verified: R23-11

    # CompositeValueSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.110, p.434
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        if type(self) is CompositeValueSpecification:
            raise TypeError("CompositeValueSpecification is an abstract class.")

        super().__init__()


class AbstractRuleBasedValueSpecification(ValueSpecification, ABC):
    """
    This represents an abstract base class for all rule-based value specifications.

    [constr_1779] Scope of the definition of an AbstractRuleBasedValueSpecification: An AbstractRuleBasedValueSpecification shall only be defined in the context of an ArrayValueSpecification or a ConstantSpecification. If the AbstractRuleBasedValueSpecification is defined in the context of a ConstantSpecification then a reference to this ConstantSpecification shall only be created in the context of an ArrayValueSpecification.
    """

    # AbstractRuleBasedValueSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.128, p.462
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        if type(self) is AbstractRuleBasedValueSpecification:
            raise TypeError("AbstractRuleBasedValueSpecification is an abstract class.")
        super().__init__()


class CompositeRuleBasedValueArgument(ARObject, ABC):
    """This meta-class has the ability to serve as the abstract base class for ValueSpecifications that can be used for compound primitive data types."""

    # CompositeRuleBasedValueArgument method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.136, p.473
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        if type(self) is CompositeRuleBasedValueArgument:
            raise TypeError("CompositeRuleBasedValueArgument is an abstract class.")

        super().__init__()


class ApplicationValueSpecification(CompositeRuleBasedValueArgument, ValueSpecification):
    """
    This meta-class represents values for DataPrototypes typed by ApplicationDataTypes (this includes in particular compound primitives). For further details refer to ASAM CDF 2.0. This meta-class corresponds to some extent with SW-INSTANCE in ASAM CDF 2.0.

    [constr_10503] ApplicationValueSpecification where attribute category is set to MAP, CUBOID, CUBE_4, or CUBE_5 and ROW_DIR SwRecordLayout: In the context of an ApplicationValueSpecification where attribute category is set to MAP, CUBOID, CUBE_4, or CUBE_5 that is applied to a DataPrototype typed by an ApplicationPrimitiveDataType where the swDataDefProps.swRecordLayout refers to a SwRecordLayout with a ROW_DIR approach, the value of ApplicationValueSpecification.swValueCont.swArraysize.v[i] (i.e., counting up from the first element of swArraysize.v) shall be identical to the number of axis points of the respective SwCalprmAxisSet.swCalprmAxis where attribute swAxisIndex is set to i.

    [constr_10504] ApplicationValueSpecification where attribute category is set to VAL_BLK and ApplicationPrimitiveDataType.swDataDefProps.swValueBlockSizeMult exists for ROW_DIR SwRecordLayout: If the attribute ApplicationPrimitiveDataType.swDataDefProps.swValueBlockSizeMult exists, then the value of ApplicationValueSpecification.swValueCont.swArraysize can be identical to the value of ApplicationPrimitiveDataType.swDataDefProps.swValueBlockSizeMult if the referenced ApplicationPrimitiveDataType.swDataDefProps.swRecordLayout defines a rowfirst ROW_DIR layout at the time when the ValueSpecification is applied.

    [constr_10505] ApplicationValueSpecification where attribute category is set to MAP, CUBOID, CUBE_4, or CUBE_5 and COLUMN_DIR SwRecordLayout: In the context of an ApplicationValueSpecification where attribute category is set to MAP, CUBOID, CUBE_4, or CUBE_5 that is applied to a DataPrototype typed by an ApplicationPrimitiveDataType where the swDataDefProps.swRecordLayout refers to a SwRecordLayout with a COLUMN_DIR approach, the value of ApplicationValueSpecification.swValueCont.swArraysize.v[-i] (i.e., counting down from the last element of swArraysize.v) shall be identical to the number of axis points of the respective SwCalprmAxisSet.swCalprmAxis where attribute swAxisIndex is set to i.

    [constr_10506] ApplicationValueSpecification where attribute category is set to VAL_BLK and ApplicationPrimitiveDataType.swDataDefProps.swValueBlockSizeMult exists for COLUMN_DIR SwRecordLayout: If the attribute ApplicationPrimitiveDataType.swDataDefProps.swValueBlockSizeMult exists, then the value of ApplicationValueSpecification.swValueCont.swArraysize can be taken over from the reversed values of ApplicationPrimitiveDataType.swDataDefProps.swValueBlockSizeMult if the referenced ApplicationPrimitiveDataType.swDataDefProps.swRecordLayout defines a column-first COLUMN_DIR layout at the time when the ValueSpecification is applied.

    [constr_10507] ApplicationValueSpecification where attribute category is set to VAL_BLK and ApplicationPrimitiveDataType.swDataDefProps.swValueBlockSize exists: If the attribute ApplicationPrimitiveDataType.swDataDefProps.swValueBlockSize exists, then the value of ApplicationValueSpecification.swValueCont.swArraysize shall contain a single v and the value of v shall be identical to the value of attribute swValueBlockSize at the time when the ValueSpecification is applied.

    [constr_2052] Values of swArraysize and the number of values provided by swValuesPhys shall be consistent: swValuesPhys shall define as many values as the attribute swArraysize (if this attribute exists) defines.
    """

    # ApplicationValueSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.122, p.455
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCategory     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCategory     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addSwAxisCont   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwAxisConts  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getSwValueCont  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwValueCont  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        CompositeRuleBasedValueArgument.__init__(self)
        ValueSpecification.__init__(self)

        # Specifies to which category of ApplicationDataType this ApplicationValueSpecification can be applied (e.g. as an initial value), thus imposing constraints on the structure and semantics of the contained values, see [constr_1006] and [constr_2051].
        self.category: Optional[Identifier] = None

        # This represents the axis values of a Compound Primitive Data Type (curve or map). The first swAxisCont describes the x-axis, the second sw AxisCont describes the y-axis, the third swAxisCont describes the z-axis. In addition to this, the axis can be denoted in swAxisIndex.
        self.swAxisConts: List[SwAxisCont] = []

        # This represents the values of a Compound Primitive Data Type.
        self.swValueCont: Optional[SwValueCont] = None

    def getCategory(self) -> Optional[Identifier]:
        """
        Specifies to which category of ApplicationDataType this ApplicationValueSpecification can be applied (e.g. as an initial value), thus imposing constraints on the structure and semantics of the contained values, see [constr_1006] and [constr_2051].
        """
        return self.category

    def setCategory(self, value: Optional[Identifier]) -> ApplicationValueSpecification:
        """
        Specifies to which category of ApplicationDataType this ApplicationValueSpecification can be applied (e.g. as an initial value), thus imposing constraints on the structure and semantics of the contained values, see [constr_1006] and [constr_2051].
        A None value is a no-op and does not overwrite an existing category.
        """
        if value is not None:
            self.category = value
        return self

    def addSwAxisCont(self, value: Optional[SwAxisCont]) -> ApplicationValueSpecification:
        """
        This represents the axis values of a Compound Primitive Data Type (curve or map). The first swAxisCont describes the x-axis, the second sw AxisCont describes the y-axis, the third swAxisCont describes the z-axis. In addition to this, the axis can be denoted in swAxisIndex.
        A None value is a no-op and does not append to swAxisConts.
        """
        if value is not None:
            self.swAxisConts.append(value)
        return self

    def getSwAxisConts(self) -> List[SwAxisCont]:
        """
        This represents the axis values of a Compound Primitive Data Type (curve or map). The first swAxisCont describes the x-axis, the second sw AxisCont describes the y-axis, the third swAxisCont describes the z-axis. In addition to this, the axis can be denoted in swAxisIndex.
        """
        return self.swAxisConts

    def getSwValueCont(self) -> Optional[SwValueCont]:
        """
        This represents the values of a Compound Primitive Data Type.
        """
        return self.swValueCont

    def setSwValueCont(self, value: Optional[SwValueCont]) -> ApplicationValueSpecification:
        """
        This represents the values of a Compound Primitive Data Type.
        A None value is a no-op and does not overwrite an existing swValueCont.
        """
        if value is not None:
            self.swValueCont = value
        return self


class RecordValueSpecification(CompositeValueSpecification):
    """Specifies the values for a record."""

    # RecordValueSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.112, p.435
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addField                     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getFields                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()

        # The value for a single record field. This could also be mapped explicitly to a record element of the data type using the shortName of the ValueSpecification. But this would introduce a relationship to the data type that is too strong. As of now, it is only important that the structure of the data type matches the structure of the ValueSpecification independently of the shortNames. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=field, field.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        self.fields: List[ValueSpecification] = []

    def addField(self, field: Optional[ValueSpecification]) -> RecordValueSpecification:
        """
        The value for a single record field. This could also be mapped explicitly to a record element of the data type using the shortName of the ValueSpecification. But this would introduce a relationship to the data type that is too strong. As of now, it is only important that the structure of the data type matches the structure of the ValueSpecification independently of the shortNames. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=field, field.variationPoint.shortLabel vh.latestBindingTime=preCompileTime

        A None value is a no-op and does not extend the fields list.

        Returns:
            self for method chaining
        """
        if field is not None:
            self.fields.append(field)
        return self

    def getFields(self) -> List[ValueSpecification]:
        """
        The value for a single record field. This could also be mapped explicitly to a record element of the data type using the shortName of the ValueSpecification. But this would introduce a relationship to the data type that is too strong. As of now, it is only important that the structure of the data type matches the structure of the ValueSpecification independently of the shortNames. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=field, field.variationPoint.shortLabel vh.latestBindingTime=preCompileTime

        Returns:
            The value specifications that constitute the fields of the record
        """
        return self.fields


class TextValueSpecification(ValueSpecification):
    """
    The purpose of TextValueSpecification is to define the labels that correspond to enumeration values.
    """

    # TextValueSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.113, p.436
    # Spec verified: R23-11 (2026-09-27, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getValue     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setValue     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This is the value itself. Note that vt uses the | operator to separate the values for the different bitfield masks in case that the semantics of the related DataPrototype is described by means of a BITFIELD_TEXTTABLE in the associated CompuMethod.
        self.value: Optional[VerbatimString] = None

    def getValue(self) -> Optional[VerbatimString]:
        """
        This is the value itself. Note that vt uses the | operator to separate the values for the different bitfield masks in case that the semantics of the related DataPrototype is described by means of a BITFIELD_TEXTTABLE in the associated CompuMethod.
        """
        return self.value

    def setValue(self, value: Optional[VerbatimString]) -> TextValueSpecification:
        """
        This is the value itself. Note that vt uses the | operator to separate the values for the different bitfield masks in case that the semantics of the related DataPrototype is described by means of a BITFIELD_TEXTTABLE in the associated CompuMethod.
        A None value is a no-op and does not overwrite an existing value.
        """
        if value is not None:
            self.value = value
        return self


class NumericalValueSpecification(ValueSpecification):
    """
    A numerical ValueSpecification which is intended to be assigned to a Primitive data element. Note that the numerical value is a variant, it can be computed by a formula.
    """

    # NumericalValueSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.114, p.436
    # Spec verified: R23-11 (2026-09-27, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getValue     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setValue     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This is the value itself. Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime
        self.value: Optional[Numerical] = None

    def getValue(self) -> Optional[Numerical]:
        """
        This is the value itself. Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime.
        """
        return self.value

    def setValue(self, value: Optional[Numerical]) -> NumericalValueSpecification:
        """
        This is the value itself. Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime.
        A None value is a no-op and does not overwrite an existing value.
        """
        if value is not None:
            self.value = value
        return self


class ArrayValueSpecification(CompositeValueSpecification):
    """Specifies the values for an array."""

    # ArrayValueSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.111, p.434
    # Spec verified: R23-11 (2026-09-26, user 9b re-confirmation accepting the
    # `element` singular backing-field naming deviation — see Step 8 of its tracker row)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addElement                            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getElements                           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getIntendedPartialInitializationCount [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIntendedPartialInitializationCount [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This is one of the values of the array. Tags: xml.roleElement=true xml.roleWrapperElement=true xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false
        self.element: List[ValueSpecification] = []

        # This is the number of elements which are intended to be initialized partially. Tags: xml.sequenceOffset=30
        self.intendedPartialInitializationCount: Optional[PositiveInteger] = None

    def getElements(self) -> List[ValueSpecification]:
        """This is one of the values of the array. Tags: xml.roleElement=true xml.roleWrapperElement=true xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false."""
        return self.element

    def addElement(self, element: Optional[ValueSpecification]) -> ArrayValueSpecification:
        """This is one of the values of the array. Tags: xml.roleElement=true xml.roleWrapperElement=true xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false. None leaves the current list unchanged."""
        if element is not None:
            self.element.append(element)
        return self

    def getIntendedPartialInitializationCount(self) -> Optional[PositiveInteger]:
        """This is the number of elements which are intended to be initialized partially. Tags: xml.sequenceOffset=30."""
        return self.intendedPartialInitializationCount

    def setIntendedPartialInitializationCount(self, value: Optional[PositiveInteger]) -> ArrayValueSpecification:
        """This is the number of elements which are intended to be initialized partially. Tags: xml.sequenceOffset=30. None leaves the current value unchanged."""
        if value is not None:
            self.intendedPartialInitializationCount = value
        return self


class ConstantSpecification(ARElement):
    """
    Specification of a constant that can be part of a package, i.e. it can be defined stand-alone. Tags: atp.recommendedPackage=ConstantSpecifications
    """

    # ConstantSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.108, p.433
    # Spec verified: R23-11 (2026-09-27, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getValueSpec   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setValueSpec   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent, short_name):
        super().__init__(parent, short_name)

        # Specification of an expression leading to a value for this constant. Stereotypes: atpSplitable Tags: atp.Splitkey=valueSpec
        self.valueSpec: Optional[ValueSpecification] = None

    def getValueSpec(self) -> Optional[ValueSpecification]:
        """
        Specification of an expression leading to a value for this constant. Stereotypes: atpSplitable Tags: atp.Splitkey=valueSpec.
        """
        return self.valueSpec

    def setValueSpec(self, value: Optional[ValueSpecification]) -> ConstantSpecification:
        """
        Specification of an expression leading to a value for this constant. Stereotypes: atpSplitable Tags: atp.Splitkey=valueSpec.
        A None value is a no-op and does not overwrite an existing valueSpec.
        """
        if value is not None:
            self.valueSpec = value
        return self


class ConstantReference(ValueSpecification):
    """
    Instead of defining this value inline, a constant is referenced.
    """

    # ConstantReference method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.117, p.441
    # Spec verified: R23-11 (2026-09-27, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getConstantRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setConstantRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # The referenced constant.
        self.constantRef: Optional[RefType] = None

    def getConstantRef(self) -> Optional[RefType]:
        """
        The referenced constant.
        """
        return self.constantRef

    def setConstantRef(self, value: Optional[RefType]) -> ConstantReference:
        """
        The referenced constant.
        A None value is a no-op and does not overwrite an existing constantRef.
        """
        if value is not None:
            self.constantRef = value
        return self


class ApplicationRuleBasedValueSpecification(CompositeRuleBasedValueArgument, AbstractRuleBasedValueSpecification):
    """
    This meta-class represents rule based values for DataPrototypes typed by ApplicationDataTypes (ApplicationArrayDataType or a compound ApplicationPrimitiveDataType which also boils down to an array-nature).

    [constr_1922] Existence of ApplicationRuleBasedValueSpecification.category: For each ApplicationRuleBasedValueSpecification, attribute category shall exist at the time when the RTE is generated.
    """

    # ApplicationRuleBasedValueSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.129, p.463
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCategory     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCategory     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addSwAxisCont   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwAxisConts  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getSwValueCont  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwValueCont  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        CompositeRuleBasedValueArgument.__init__(self)
        AbstractRuleBasedValueSpecification.__init__(self)

        # This represents the category of the RuleBasedValue Specification Tags: xml.sequenceOffset=-20
        self.category: Optional[Identifier] = None

        # This represents the axis values of a Compound Primitive Data Type (curve or map). The first swAxisCont describes the x-axis, the second sw AxisCont describes the y-axis, the third swAxisCont describes the z-axis. In addition to this, the axis can be denoted in swAxisIndex.
        self.swAxisConts: List[RuleBasedAxisCont] = []

        # This represents the values of an array or Compound Primitive Data Type. Stereotypes: atpSplitable Tags: atp.Splitkey=swValueCont
        self.swValueCont: Optional[RuleBasedValueCont] = None

    def getCategory(self) -> Optional[Identifier]:
        """
        This represents the category of the RuleBasedValue Specification Tags: xml.sequenceOffset=-20
        """
        return self.category

    def setCategory(self, value: Optional[Identifier]) -> ApplicationRuleBasedValueSpecification:
        """
        This represents the category of the RuleBasedValue Specification Tags: xml.sequenceOffset=-20
        A None value is a no-op and does not overwrite an existing category.
        """
        if value is not None:
            self.category = value
        return self

    def addSwAxisCont(self, value: Optional[RuleBasedAxisCont]) -> ApplicationRuleBasedValueSpecification:
        """
        This represents the axis values of a Compound Primitive Data Type (curve or map). The first swAxisCont describes the x-axis, the second sw AxisCont describes the y-axis, the third swAxisCont describes the z-axis. In addition to this, the axis can be denoted in swAxisIndex.
        A None value is a no-op and does not append to swAxisConts.
        """
        if value is not None:
            self.swAxisConts.append(value)
        return self

    def getSwAxisConts(self) -> List[RuleBasedAxisCont]:
        """
        This represents the axis values of a Compound Primitive Data Type (curve or map). The first swAxisCont describes the x-axis, the second sw AxisCont describes the y-axis, the third swAxisCont describes the z-axis. In addition to this, the axis can be denoted in swAxisIndex.
        """
        return self.swAxisConts

    def getSwValueCont(self) -> Optional[RuleBasedValueCont]:
        """
        This represents the values of an array or Compound Primitive Data Type. Stereotypes: atpSplitable Tags: atp.Splitkey=swValueCont
        """
        return self.swValueCont

    def setSwValueCont(self, value: Optional[RuleBasedValueCont]) -> ApplicationRuleBasedValueSpecification:
        """
        This represents the values of an array or Compound Primitive Data Type. Stereotypes: atpSplitable Tags: atp.Splitkey=swValueCont
        A None value is a no-op and does not overwrite an existing swValueCont.
        """
        if value is not None:
            self.swValueCont = value
        return self


class CompositeRuleBasedValueSpecification(AbstractRuleBasedValueSpecification):
    """This meta-class represents rule-based values for DataPrototypes typed by composite AutosarDataTypes."""

    # CompositeRuleBasedValueSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.135, p.471
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addArgument                     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getArguments                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addCompoundPrimitiveArgument    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getCompoundPrimitiveArguments   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getMaxSizeToFill                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxSizeToFill                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRule                         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRule                         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This represents the collection of aggregated Value Specifications. The last ValueSpecification in the collection shall be taken to execute the filling rule. Tags: xml.sequenceOffset=30
        self.arguments: List[CompositeValueSpecification] = []

        # This represents the collection of aggregated Value Specifications for compound primitive data type. The last ValueSpecification in the collection shall be taken to execute the filling rule. Tags: xml.sequenceOffset=35
        self.compoundPrimitiveArguments: List[CompositeRuleBasedValueArgument] = []

        # If a rule is chosen which does not fill until the end, this determines until which size the rule shall fill the values. Tags: xml.sequenceOffset=40
        self.maxSizeToFill: Optional[PositiveInteger] = None

        # This denotes the name of the rule of the RuleBasedValue Specification. The rule determines the calculation specification according which the arguments are used to calculated the values. Tags: xml.sequenceOffset=20
        self.rule: Optional[Identifier] = None

    def addArgument(self, argument: CompositeValueSpecification) -> CompositeRuleBasedValueSpecification:
        """
        This represents the collection of aggregated Value Specifications. The last ValueSpecification in the collection shall be taken to execute the filling rule. Tags: xml.sequenceOffset=30
        A None value is a no-op and does not append anything.
        """
        if argument is not None:
            self.arguments.append(argument)
        return self

    def getArguments(self) -> List[CompositeValueSpecification]:
        """
        This represents the collection of aggregated Value Specifications. The last ValueSpecification in the collection shall be taken to execute the filling rule. Tags: xml.sequenceOffset=30
        """
        return self.arguments

    def addCompoundPrimitiveArgument(self, argument: CompositeRuleBasedValueArgument) -> CompositeRuleBasedValueSpecification:
        """
        This represents the collection of aggregated Value Specifications for compound primitive data type. The last ValueSpecification in the collection shall be taken to execute the filling rule. Tags: xml.sequenceOffset=35
        A None value is a no-op and does not append anything.
        """
        if argument is not None:
            self.compoundPrimitiveArguments.append(argument)
        return self

    def getCompoundPrimitiveArguments(self) -> List[CompositeRuleBasedValueArgument]:
        """
        This represents the collection of aggregated Value Specifications for compound primitive data type. The last ValueSpecification in the collection shall be taken to execute the filling rule. Tags: xml.sequenceOffset=35
        """
        return self.compoundPrimitiveArguments

    def getMaxSizeToFill(self) -> Optional[PositiveInteger]:
        """
        If a rule is chosen which does not fill until the end, this determines until which size the rule shall fill the values. Tags: xml.sequenceOffset=40
        """
        return self.maxSizeToFill

    def setMaxSizeToFill(self, value: Optional[PositiveInteger]) -> CompositeRuleBasedValueSpecification:
        """
        If a rule is chosen which does not fill until the end, this determines until which size the rule shall fill the values. Tags: xml.sequenceOffset=40
        A None value is a no-op and does not overwrite an existing maxSizeToFill.
        """
        if value is not None:
            self.maxSizeToFill = value
        return self

    def getRule(self) -> Optional[Identifier]:
        """
        This denotes the name of the rule of the RuleBasedValue Specification. The rule determines the calculation specification according which the arguments are used to calculated the values. Tags: xml.sequenceOffset=20
        """
        return self.rule

    def setRule(self, value: Optional[Identifier]) -> CompositeRuleBasedValueSpecification:
        """
        This denotes the name of the rule of the RuleBasedValue Specification. The rule determines the calculation specification according which the arguments are used to calculated the values. Tags: xml.sequenceOffset=20
        A None value is a no-op and does not overwrite an existing rule.
        """
        if value is not None:
            self.rule = value
        return self


class ConstantSpecificationMapping(ARObject):
    """
    This meta-class is used to create an association of two ConstantSpecifications. One Constant Specification is supposed to be defined in the application domain while the other should be defined in the implementation domain. Hence the ConstantSpecificationMapping needs to be used where a ConstantSpecification defined in one domain needs to be associated to a ConstantSpecification in the other domain. This information is crucial for the RTE generator.
    """

    # ConstantSpecificationMapping method parity checklist:
    # Spec: R26-11/AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.119, p.461
    # Spec verified: R26-11
    # Releases: R4.0.3 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getApplConstantRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setApplConstantRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getImplConstantRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setImplConstantRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # A ConstantSpecification defined in the application domain. Tags: atp.Splitkey=applConstant
        self.applConstantRef: Optional[RefType] = None

        # A ConstantSpecification defined in the implementation domain. Tags: atp.Splitkey=implConstant
        self.implConstantRef: Optional[RefType] = None

    def getApplConstantRef(self) -> Optional[RefType]:
        """
        A ConstantSpecification defined in the application domain. Tags: atp.Splitkey=applConstant
        """
        return self.applConstantRef

    def setApplConstantRef(self, value: Optional[RefType]) -> ConstantSpecificationMapping:
        """
        A ConstantSpecification defined in the application domain. Tags: atp.Splitkey=applConstant
        A None value is a no-op and does not overwrite an existing applConstantRef.
        """
        if value is not None:
            self.applConstantRef = value
        return self

    def getImplConstantRef(self) -> Optional[RefType]:
        """
        A ConstantSpecification defined in the implementation domain. Tags: atp.Splitkey=implConstant
        """
        return self.implConstantRef

    def setImplConstantRef(self, value: Optional[RefType]) -> ConstantSpecificationMapping:
        """
        A ConstantSpecification defined in the implementation domain. Tags: atp.Splitkey=implConstant
        A None value is a no-op and does not overwrite an existing implConstantRef.
        """
        if value is not None:
            self.implConstantRef = value
        return self


class ConstantSpecificationMappingSet(ARElement):
    """
    This meta-class represents the ability to map two ConstantSpecifications to each others. One Constant Specification is supposed to be described in the application domain and the other should be described in the implementation domain. Tags: atp.recommendedPackage=ConstantSpecificationMappingSets
    """

    # ConstantSpecificationMappingSet method parity checklist:
    # Spec: R26-11/AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.120, p.462
    # Spec verified: R26-11
    # Releases: R4.0.3 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] addMapping   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getMappings  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # ConstantSpecificationMappings owned by the Constant SpecificationMappingSet. Tags: atp.Splitkey=mapping
        self.mappings: List[ConstantSpecificationMapping] = []

    def addMapping(self, mapping: Optional[ConstantSpecificationMapping]) -> ConstantSpecificationMappingSet:
        """
        ConstantSpecificationMappings owned by the Constant SpecificationMappingSet. Tags: atp.Splitkey=mapping
        A None value is a no-op and does not append anything.

        Args:
            mapping: ConstantSpecificationMappings owned by the Constant SpecificationMappingSet. Tags: atp.Splitkey=mapping to set

        Returns:
            ConstantSpecificationMappingSet: self for method chaining
        """
        if mapping is not None:
            self.mappings.append(mapping)
        return self

    def getMappings(self) -> List[ConstantSpecificationMapping]:
        """
        ConstantSpecificationMappings owned by the Constant SpecificationMappingSet. Tags: atp.Splitkey=mapping

        Returns:
            List[ConstantSpecificationMapping]: ConstantSpecificationMappings owned by the Constant SpecificationMappingSet. Tags: atp.Splitkey=mapping
        """
        return self.mappings


class NotAvailableValueSpecification(ValueSpecification):
    """
    This meta-class provides the ability to specify a ValueSpecification to state that the respective element is not available. This ability is needed to support the existence of ApplicationRecordElements where attribute isOptional ist set to the value true.
    """

    # NotAvailableValueSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.116, p.440
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDefaultPattern  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDefaultPattern  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # The content of this attribute shall be used to initialize gaps in the memory occupied by a structured data type in the case that an NotAvailableValueSpecification is used. Note that this pattern is only applied during initialization!
        self.defaultPattern: Optional[PositiveInteger] = None

    def getDefaultPattern(self) -> Optional[PositiveInteger]:
        """
        The content of this attribute shall be used to initialize gaps in the memory occupied by a structured data type in the case that an NotAvailableValueSpecification is used. Note that this pattern is only applied during initialization!
        """
        return self.defaultPattern

    def setDefaultPattern(self, value: Optional[PositiveInteger]) -> NotAvailableValueSpecification:
        """
        The content of this attribute shall be used to initialize gaps in the memory occupied by a structured data type in the case that an NotAvailableValueSpecification is used. Note that this pattern is only applied during initialization!
        A None value is a no-op and does not overwrite an existing defaultPattern.
        """
        if value is not None:
            self.defaultPattern = value
        return self


class NumericalOrText(ARObject, VariationPointCapable):
    """
    This meta-class represents the ability to yield either a numerical or a string. A typical use case is that two or more instances of this meta-class are aggregated with a VariationPoint where some instances yield strings while other instances yield numerical depending on the resolution of the binding expression.

    [constr_1243] NumericalOrText shall either define vf or vt: Within the context of one NumericalOrText, either the attribute vf or the attribute vt shall be defined. The existence of both attributes at the same time is not permitted.
    """

    # NumericalOrText method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.123, p.456
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getVf      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setVf      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getVt      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setVt      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This attribute represents the ability to provide a numerical value. The latest binding time of the VariationPoint shall be preCompileTime. Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime xml.sequenceOffset=10
        self.vf: Optional[Numerical] = None

        # This attribute represents the ability to provide a textual value. Tags: xml.sequenceOffset=20
        self.vt: Optional[String] = None

    def getVf(self) -> Optional[Numerical]:
        """
        This attribute represents the ability to provide a numerical value. The latest binding time of the VariationPoint shall be preCompileTime. Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime xml.sequenceOffset=10
        """
        return self.vf

    def setVf(self, value: Optional[Numerical]) -> NumericalOrText:
        """
        This attribute represents the ability to provide a numerical value. The latest binding time of the VariationPoint shall be preCompileTime. Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime xml.sequenceOffset=10
        A None value is a no-op and does not overwrite an existing vf.
        """
        if value is not None:
            self.vf = value
        return self

    def getVt(self) -> Optional[String]:
        """
        This attribute represents the ability to provide a textual value. Tags: xml.sequenceOffset=20
        """
        return self.vt

    def setVt(self, value: Optional[String]) -> NumericalOrText:
        """
        This attribute represents the ability to provide a textual value. Tags: xml.sequenceOffset=20
        A None value is a no-op and does not overwrite an existing vt.
        """
        if value is not None:
            self.vt = value
        return self


class NumericalRuleBasedValueSpecification(AbstractRuleBasedValueSpecification):
    """
    This meta-class is used to support a rule-based initialization approach for data types with an array-nature (ImplementationDataType of category ARRAY).

    [constr_1925] Existence of NumericalRuleBasedValueSpecification.ruleBasedValues: For each NumericalRuleBasedValueSpecification, attribute ruleBasedValues shall exist at the time when the contract phase generation is executed.
    """

    # NumericalRuleBasedValueSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.132, p.467
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getRuleBasedValues  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRuleBasedValues  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This represents the rule based value specification for the array. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.typeWrapperElement=false
        self.ruleBasedValues: Optional[RuleBasedValueSpecification] = None

    def getRuleBasedValues(self) -> Optional[RuleBasedValueSpecification]:
        """
        This represents the rule based value specification for the array. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.typeWrapperElement=false
        """
        return self.ruleBasedValues

    def setRuleBasedValues(self, value: Optional[RuleBasedValueSpecification]) -> NumericalRuleBasedValueSpecification:
        """
        This represents the rule based value specification for the array. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.typeWrapperElement=false
        A None value is a no-op and does not overwrite an existing ruleBasedValues.
        """
        if value is not None:
            self.ruleBasedValues = value
        return self


class ReferenceValueSpecification(ValueSpecification):
    """
    Specifies a reference to a data prototype to be used as an initial value for a pointer in the software.
    """

    # ReferenceValueSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.115, p.437
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getReferenceValueRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setReferenceValueRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # The referenced data prototype.
        self.referenceValueRef: Optional[RefType] = None

    def getReferenceValueRef(self) -> Optional[RefType]:
        """
        The referenced data prototype.
        """
        return self.referenceValueRef

    def setReferenceValueRef(self, value: Optional[RefType]) -> ReferenceValueSpecification:
        """
        The referenced data prototype.
        A None value is a no-op and does not overwrite an existing referenceValueRef.
        """
        if value is not None:
            self.referenceValueRef = value
        return self


class RuleArguments(ARObject, VariationPointCapable):
    """
    This represents the arguments for a rule-based value specification.
    """

    # RuleArguments method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.134, p.470
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getV       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setV       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getVf      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setVf      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getVt      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setVt      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getVtf     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setVtf     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This represents a numerical value for the RuleBased ValueSpecification.
        self.v: Optional[Numerical] = None

        # This represents a numerical value for the RuleBased ValueSpecification which may subject to variability. The latest binding time of the VariationPoint shall be pre CompileTime. Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime
        self.vf: Optional[Numerical] = None

        # This represents a textual value for the RuleBasedValue Specification.
        self.vt: Optional[VerbatimString] = None

        # This aggregation represents the ability to provide a value that is either numerical or text which existence is subject to variability. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=vtf, vtf.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        self.vtf: Optional[NumericalOrText] = None

    def getV(self) -> Optional[Numerical]:
        """
        This represents a numerical value for the RuleBased ValueSpecification.
        """
        return self.v

    def setV(self, value: Optional[Numerical]) -> RuleArguments:
        """
        This represents a numerical value for the RuleBased ValueSpecification.
        A None value is a no-op and does not overwrite an existing v.
        """
        if value is not None:
            self.v = value
        return self

    def getVf(self) -> Optional[Numerical]:
        """
        This represents a numerical value for the RuleBased ValueSpecification which may subject to variability. The latest binding time of the VariationPoint shall be pre CompileTime. Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime
        """
        return self.vf

    def setVf(self, value: Optional[Numerical]) -> RuleArguments:
        """
        This represents a numerical value for the RuleBased ValueSpecification which may subject to variability. The latest binding time of the VariationPoint shall be pre CompileTime. Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not overwrite an existing vf.
        """
        if value is not None:
            self.vf = value
        return self

    def getVt(self) -> Optional[VerbatimString]:
        """
        This represents a textual value for the RuleBasedValue Specification.
        """
        return self.vt

    def setVt(self, value: Optional[VerbatimString]) -> RuleArguments:
        """
        This represents a textual value for the RuleBasedValue Specification.
        A None value is a no-op and does not overwrite an existing vt.
        """
        if value is not None:
            self.vt = value
        return self

    def getVtf(self) -> Optional[NumericalOrText]:
        """
        This aggregation represents the ability to provide a value that is either numerical or text which existence is subject to variability. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=vtf, vtf.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        """
        return self.vtf

    def setVtf(self, value: Optional[NumericalOrText]) -> RuleArguments:
        """
        This aggregation represents the ability to provide a value that is either numerical or text which existence is subject to variability. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=vtf, vtf.variationPoint.shortLabel vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not overwrite an existing vtf.
        """
        if value is not None:
            self.vtf = value
        return self


class RuleBasedAxisCont(ARObject):
    """
    This represents the values for the axis of a compound primitive (curve, map). For standard and fix axes, SwAxisCont contains the values of the axis directly. The axis values of SwAxisCont with the category COM_AXIS, RES_AXIS are for display only. For editing and processing, only the values in the related GroupAxis are binding.

    [constr_1923] Existence of RuleBasedAxisCont.ruleBasedValues: For each RuleBasedAxisCont, attribute ruleBasedValues shall exist at the time when the contract phase generation is executed.

    [constr_2057] Mandatory information of a RuleBasedAxisCont: If the attribute swAxisCont is defined for an ApplicationRuleBasedValueSpecification the RuleBasedAxisCont shall define one swAxisIndex value and one swArraysize value per dimension, even in the case when the owning ApplicationRuleBasedValueSpecification defines only the content of a single dimensional object like a CURVE.
    """

    # RuleBasedAxisCont method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.130, p.464
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCategory         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCategory         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRuleBasedValues  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRuleBasedValues  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwArraysize      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwArraysize      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwAxisIndex      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwAxisIndex      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getUnitRef          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setUnitRef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This category specifies the particular axis types: • STD_AXIS • COM_AXIS • RES_AXIS (swArraysize necessary) Tags: xml.sequenceOffset=20
        self.category: Optional[CalprmAxisCategoryEnum] = None

        # This represents the rule based value specification for the axis of a compound primitive (curve, map). Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=80 xml.typeWrapperElement=false
        self.ruleBasedValues: Optional[RuleBasedValueSpecification] = None

        # For multidimensional compound primitives (curve, map ...) it is necessary to know the dimensions.They are specified using swArraySize. Tags: xml.sequenceOffset=40
        self.swArraysize: Optional[ValueList] = None

        # This property allows to explicitly assign the axis contents to a particular axis. It is specified by numbers where 1 corresponds to the x-axis. It is also possible to derive the axis association from the sequence of the parent. Tags: xml.sequenceOffset=50
        self.swAxisIndex: Optional[AxisIndexType] = None

        # This represents the physical unit of the provided values. Tags: xml.sequenceOffset=30
        self.unitRef: Optional[RefType] = None

    def getCategory(self) -> Optional[CalprmAxisCategoryEnum]:
        """
        This category specifies the particular axis types: • STD_AXIS • COM_AXIS • RES_AXIS (swArraysize necessary) Tags: xml.sequenceOffset=20
        """
        return self.category

    def setCategory(self, value: Optional[CalprmAxisCategoryEnum]) -> RuleBasedAxisCont:
        """
        This category specifies the particular axis types: • STD_AXIS • COM_AXIS • RES_AXIS (swArraysize necessary) Tags: xml.sequenceOffset=20
        A None value is a no-op and does not overwrite an existing category.
        """
        if value is not None:
            self.category = value
        return self

    def getRuleBasedValues(self) -> Optional[RuleBasedValueSpecification]:
        """
        This represents the rule based value specification for the axis of a compound primitive (curve, map). Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=80 xml.typeWrapperElement=false
        """
        return self.ruleBasedValues

    def setRuleBasedValues(self, value: Optional[RuleBasedValueSpecification]) -> RuleBasedAxisCont:
        """
        This represents the rule based value specification for the axis of a compound primitive (curve, map). Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=80 xml.typeWrapperElement=false
        A None value is a no-op and does not overwrite an existing ruleBasedValues.
        """
        if value is not None:
            self.ruleBasedValues = value
        return self

    def getSwArraysize(self) -> Optional[ValueList]:
        """
        For multidimensional compound primitives (curve, map ...) it is necessary to know the dimensions.They are specified using swArraySize. Tags: xml.sequenceOffset=40
        """
        return self.swArraysize

    def setSwArraysize(self, value: Optional[ValueList]) -> RuleBasedAxisCont:
        """
        For multidimensional compound primitives (curve, map ...) it is necessary to know the dimensions.They are specified using swArraySize. Tags: xml.sequenceOffset=40
        A None value is a no-op and does not overwrite an existing swArraysize.
        """
        if value is not None:
            self.swArraysize = value
        return self

    def getSwAxisIndex(self) -> Optional[AxisIndexType]:
        """
        This property allows to explicitly assign the axis contents to a particular axis. It is specified by numbers where 1 corresponds to the x-axis. It is also possible to derive the axis association from the sequence of the parent. Tags: xml.sequenceOffset=50
        """
        return self.swAxisIndex

    def setSwAxisIndex(self, value: Optional[AxisIndexType]) -> RuleBasedAxisCont:
        """
        This property allows to explicitly assign the axis contents to a particular axis. It is specified by numbers where 1 corresponds to the x-axis. It is also possible to derive the axis association from the sequence of the parent. Tags: xml.sequenceOffset=50
        A None value is a no-op and does not overwrite an existing swAxisIndex.
        """
        if value is not None:
            self.swAxisIndex = value
        return self

    def getUnitRef(self) -> Optional[RefType]:
        """
        This represents the physical unit of the provided values. Tags: xml.sequenceOffset=30
        """
        return self.unitRef

    def setUnitRef(self, value: Optional[RefType]) -> RuleBasedAxisCont:
        """
        This represents the physical unit of the provided values. Tags: xml.sequenceOffset=30
        A None value is a no-op and does not overwrite an existing unitRef.
        """
        if value is not None:
            self.unitRef = value
        return self


class RuleBasedValueCont(ARObject):
    """
    This represents the values of a compound primitive (CURVE, MAP, CUBOID, CUBE_4, CUBE_5, BLK) or an array.

    [constr_1924] Existence of RuleBasedValueCont.ruleBasedValues: For each RuleBasedValueCont, attribute ruleBasedValues shall exist at the time when the contract phase generation is executed.

    [constr_2058] Mandatory information of a RuleBasedValueCont: If the attribute swValueCont is defined for an ApplicationRuleBasedValueSpecification the RuleBasedValueCont shall always define the attribute swArraysize if the ApplicationRuleBasedValueSpecification is of category CURVE, MAP, CUBOID, CUBE_4, CUBE_5, COM_AXIS, RES_AXIS, or VAL_BLK.
    """

    # RuleBasedValueCont method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.131, p.465
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getRuleBasedValues  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRuleBasedValues  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwArraysize      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwArraysize      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getUnitRef          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setUnitRef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This represents the rule based value specification for the array or compound primitive (CURVE, MAP, CUBOID, CUBE_4, CUBE_5, VAL_BLK). Stereotypes: atpSplitable Tags: atp.Splitkey=ruleBasedValues xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=80 xml.typeWrapperElement=false
        self.ruleBasedValues: Optional[RuleBasedValueSpecification] = None

        # This attribute defines the size of each dimension for compound primitives CURVE, MAP, CUBOID, CUBE_4, CUBE_5, COM_AXIS, RES_AXIS, VAL_BLK. For each dimension one value has to be defined, e.g. one in case of COM_AXIS and two or more in case of MAP. Tags: xml.sequenceOffset=40
        self.swArraysize: Optional[ValueList] = None

        # This represents the physical unit of the provided values. Tags: xml.sequenceOffset=30
        self.unitRef: Optional[RefType] = None

    def getRuleBasedValues(self) -> Optional[RuleBasedValueSpecification]:
        """
        This represents the rule based value specification for the array or compound primitive (CURVE, MAP, CUBOID, CUBE_4, CUBE_5, VAL_BLK). Stereotypes: atpSplitable Tags: atp.Splitkey=ruleBasedValues xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=80 xml.typeWrapperElement=false
        """
        return self.ruleBasedValues

    def setRuleBasedValues(self, value: Optional[RuleBasedValueSpecification]) -> RuleBasedValueCont:
        """
        This represents the rule based value specification for the array or compound primitive (CURVE, MAP, CUBOID, CUBE_4, CUBE_5, VAL_BLK). Stereotypes: atpSplitable Tags: atp.Splitkey=ruleBasedValues xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=80 xml.typeWrapperElement=false
        A None value is a no-op and does not overwrite an existing ruleBasedValues.
        """
        if value is not None:
            self.ruleBasedValues = value
        return self

    def getSwArraysize(self) -> Optional[ValueList]:
        """
        This attribute defines the size of each dimension for compound primitives CURVE, MAP, CUBOID, CUBE_4, CUBE_5, COM_AXIS, RES_AXIS, VAL_BLK. For each dimension one value has to be defined, e.g. one in case of COM_AXIS and two or more in case of MAP. Tags: xml.sequenceOffset=40
        """
        return self.swArraysize

    def setSwArraysize(self, value: Optional[ValueList]) -> RuleBasedValueCont:
        """
        This attribute defines the size of each dimension for compound primitives CURVE, MAP, CUBOID, CUBE_4, CUBE_5, COM_AXIS, RES_AXIS, VAL_BLK. For each dimension one value has to be defined, e.g. one in case of COM_AXIS and two or more in case of MAP. Tags: xml.sequenceOffset=40
        A None value is a no-op and does not overwrite an existing swArraysize.
        """
        if value is not None:
            self.swArraysize = value
        return self

    def getUnitRef(self) -> Optional[RefType]:
        """
        This represents the physical unit of the provided values. Tags: xml.sequenceOffset=30
        """
        return self.unitRef

    def setUnitRef(self, value: Optional[RefType]) -> RuleBasedValueCont:
        """
        This represents the physical unit of the provided values. Tags: xml.sequenceOffset=30
        A None value is a no-op and does not overwrite an existing unitRef.
        """
        if value is not None:
            self.unitRef = value
        return self


class RuleBasedValueSpecification(ARObject):
    """
    This meta-class is used to support a rule-based initialization approach for data types with an array-nature (ApplicationArrayDataType and ImplementationDataType of category ARRAY) or a compound Application PrimitiveDataType (which also boils down to an array-nature).

    [constr_1926] Existence of RuleBasedValueSpecification.rule: For each RuleBasedValueSpecification, attribute rule shall exist at the time when the contract phase generation is executed.

    [constr_1927] Existence of RuleBasedValueSpecification.arguments: For each RuleBasedValueSpecification, the aggregation of RuleArguments in the role arguments shall exist at the time when the contract phase generation is executed.
    """

    # RuleBasedValueSpecification method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.133, p.469
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addArgument       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getArguments      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getMaxSizeToFill  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxSizeToFill  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRule           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRule           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This represents the arguments for the RuleBasedValue Specification. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=arguments, arguments.variationPoint.short Label vh.latestBindingTime=preCompileTime xml.sequenceOffset=30
        self.arguments: List[RuleArguments] = []

        # If a rule is chosen which does not fill until the end, this determines until which size the rule shall fill the values. Tags: xml.sequenceOffset=40
        self.maxSizeToFill: Optional[Integer] = None

        # This denotes the name of the rule of the RuleBasedValue Specification. The rule determines the calculation specification according which the arguments are used to calculated the values. Tags: xml.sequenceOffset=20
        self.rule: Optional[Identifier] = None

    def addArgument(self, argument: RuleArguments) -> RuleBasedValueSpecification:
        """
        This represents the arguments for the RuleBasedValue Specification. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=arguments, arguments.variationPoint.short Label vh.latestBindingTime=preCompileTime xml.sequenceOffset=30
        A None value is a no-op and does not append to arguments.
        """
        if argument is not None:
            self.arguments.append(argument)
        return self

    def getArguments(self) -> List[RuleArguments]:
        """
        This represents the arguments for the RuleBasedValue Specification. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=arguments, arguments.variationPoint.short Label vh.latestBindingTime=preCompileTime xml.sequenceOffset=30
        """
        return self.arguments

    def getMaxSizeToFill(self) -> Optional[Integer]:
        """
        If a rule is chosen which does not fill until the end, this determines until which size the rule shall fill the values. Tags: xml.sequenceOffset=40
        """
        return self.maxSizeToFill

    def setMaxSizeToFill(self, value: Optional[Integer]) -> RuleBasedValueSpecification:
        """
        If a rule is chosen which does not fill until the end, this determines until which size the rule shall fill the values. Tags: xml.sequenceOffset=40
        A None value is a no-op and does not overwrite an existing maxSizeToFill.
        """
        if value is not None:
            self.maxSizeToFill = value
        return self

    def getRule(self) -> Optional[Identifier]:
        """
        This denotes the name of the rule of the RuleBasedValue Specification. The rule determines the calculation specification according which the arguments are used to calculated the values. Tags: xml.sequenceOffset=20
        """
        return self.rule

    def setRule(self, value: Optional[Identifier]) -> RuleBasedValueSpecification:
        """
        This denotes the name of the rule of the RuleBasedValue Specification. The rule determines the calculation specification according which the arguments are used to calculated the values. Tags: xml.sequenceOffset=20
        A None value is a no-op and does not overwrite an existing rule.
        """
        if value is not None:
            self.rule = value
        return self


# Cycle-breaker imports: DataDefProperties needs ValueSpecification (defined above) at runtime for
# its annotations, and the DataDictionary imports below are annotation targets consumed through the
# CalibrationParameter/DataDefProperties import chains, so they must run after this module's class
# definitions; placed at the bottom so both sides of each cycle are fully initialized (Rule 0005).
from armodel.models.M2.MSR.CalibrationData.CalibrationValue import SwAxisCont, SwValueCont  # noqa: E402
from armodel.models.M2.MSR.DataDictionary.CalibrationParameter import CalprmAxisCategoryEnum  # noqa: E402
from armodel.models.M2.MSR.DataDictionary.RecordLayout import AxisIndexType  # noqa: E402
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import ValueList  # noqa: E402
