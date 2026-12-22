"""Model tests for DiagnosticCommonElement (Table 4.1, p.33) and DiagnosticDataIdentifier (Table 4.2, p.34)."""

import typing

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ImplementationDataTypes import ArraySizeSemanticsEnum
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonDiagnostics import (
    DiagnosticAbstractDataIdentifier,
    DiagnosticAbstractParameter,
    DiagnosticCommonElement,
    DiagnosticDataElement,
    DiagnosticDataIdentifier,
    DiagnosticDynamicDataIdentifier,
    DiagnosticParameter,
    DiagnosticParameterElement,
    DiagnosticParameterIdent,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.AbstractStructure import AtpStructureElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject, DiagnosticParameterSupportInfo, DiagnosticSupportInfoByte
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable, Referrable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, PositiveInteger
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.RPTScenario import IdentCaption
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps

NOTE = "This meta-class represents a common base class for all diagnostic elements. It does not contribute any specific functionality other than the ability to become the target of a reference."


def _pkg():
    return AUTOSAR.getInstance().createARPackage("DiagPkg")


class ConcreteDiagnosticCommonElement(DiagnosticCommonElement):
    def __init__(self, parent, short_name):
        super().__init__(parent, short_name)


class TestDiagnosticCommonElement:
    """Test cases for DiagnosticCommonElement class (Table 4.1, p.33)."""

    def test_is_abstract(self):
        try:
            DiagnosticCommonElement(_pkg(), "Dce")
            assert False, "DiagnosticCommonElement should not be instantiable"
        except TypeError:
            pass

    def test_is_arelement_subclass(self):
        assert issubclass(DiagnosticCommonElement, ARElement)
        assert issubclass(DiagnosticCommonElement, Identifiable)

    def test_concrete_subclass_initialization(self):
        obj = ConcreteDiagnosticCommonElement(_pkg(), "TestName")
        assert obj.getShortName() == "TestName"

    def test_class_docstring_is_spec_note_verbatim(self):
        assert DiagnosticCommonElement.__doc__ == NOTE

    def test_init_has_no_docstring(self):
        assert DiagnosticCommonElement.__init__.__doc__ is None

    def test_has_no_spec_attributes(self):
        obj = ConcreteDiagnosticCommonElement(_pkg(), "TestName")
        assert not hasattr(obj, "getDiagnosticCommonElements")
        assert not hasattr(obj, "addDiagnosticCommonElement")


class TestDiagnosticParameter:
    """
    Test class for DiagnosticParameter functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.5, p.36
    (Base DiagnosticAbstractParameter is an un-synced stub queued for a later
    batch — only DiagnosticParameter's own Table 4.5 rows are exercised here.)
    """

    def _create_parameter(self) -> DiagnosticParameter:
        return DiagnosticParameter()

    def test_initialization(self):
        """
        Test that DiagnosticParameter is initialized with the spec defaults.
        """
        obj = self._create_parameter()

        assert obj.getIdent() is None
        assert obj.getSupportInfo() is None

    def test_create_ident(self):
        """
        Test createIdent creates, returns self-contained ident and returns the existing one for a duplicate short name.
        """
        obj = self._create_parameter()

        ident = obj.createIdent("Pid1")
        assert ident is not None
        assert ident.getShortName() == "Pid1"
        assert obj.getIdent() is ident

        duplicate = obj.createIdent("Pid1")
        assert duplicate is ident  # duplicate short name returns the existing ident

    def test_get_set_support_info(self):
        """
        Test getSupportInfo and setSupportInfo round-trip and None no-op.
        """
        obj = self._create_parameter()

        support_info = DiagnosticParameterSupportInfo()
        result = obj.setSupportInfo(support_info)
        assert result is obj  # method chaining
        assert obj.getSupportInfo() is support_info

        result = obj.setSupportInfo(None)
        assert result is obj  # method chaining with None
        assert obj.getSupportInfo() is support_info  # None is a no-op

    def test_variation_point_mixin(self):
        """
        Test the VariationPointCapable mixin accessors (VP-capable per Rule 0020: XSD group DIAGNOSTIC-PARAMETER carries VARIATION-POINT).
        """
        obj = self._create_parameter()

        assert obj.getVariationPoint() is None


class TestDiagnosticParameterElement:
    """
    Test class for DiagnosticParameterElement functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.6, p.36
    (Base DiagnosticAbstractParameter is an un-synced stub queued within this
    batch — only DiagnosticParameterElement's own Table 4.6 rows are exercised
    here.)
    """

    def _make_obj(self) -> DiagnosticParameterElement:
        parent = AUTOSAR.getInstance()
        return DiagnosticParameterElement(parent, "Elem1")

    def test_initialization_defaults(self):
        """
        Test that DiagnosticParameterElement is initialized with the spec defaults.
        """
        obj = self._make_obj()

        assert obj.getShortName() == "Elem1"
        assert obj.getArraySize() is None
        assert obj.getSubElements() == []

    def test_get_set_array_size(self):
        """
        Round-trips arraySize; None is a no-op.
        """
        obj = self._make_obj()

        value = PositiveInteger()
        value.setValue("8")
        result = obj.setArraySize(value)
        assert result is obj  # method chaining
        assert obj.getArraySize() is value
        assert obj.getArraySize().getValue() == 8

        obj.setArraySize(None)
        assert obj.getArraySize() is value  # None is a no-op

    def test_get_set_array_size_type_hints(self):
        """
        Pin the accessor annotations to the spec type (Rule 0003).
        """
        getter_hints = typing.get_type_hints(DiagnosticParameterElement.getArraySize)
        assert getter_hints.get("return") == typing.Optional[PositiveInteger]

        setter_hints = typing.get_type_hints(DiagnosticParameterElement.setArraySize)
        assert setter_hints.get("value") == typing.Optional[PositiveInteger]
        assert setter_hints.get("return") is DiagnosticParameterElement

    def test_create_sub_element(self):
        """
        Test createSubElement creates, appends and returns the existing one for a duplicate short name.
        """
        obj = self._make_obj()

        sub_element = obj.createSubElement("Sub1")
        assert sub_element is not None
        assert sub_element.getShortName() == "Sub1"
        assert sub_element.getParent() is obj
        assert obj.getSubElements() == [sub_element]

        duplicate = obj.createSubElement("Sub1")
        assert duplicate is sub_element  # duplicate short name returns the existing element
        assert len(obj.getSubElements()) == 1

        second = obj.createSubElement("Sub2")
        assert obj.getSubElements() == [sub_element, second]

    def test_get_sub_elements_default(self):
        """
        Test that getSubElements returns an empty list by default and None add is a no-op via the factory contract.
        """
        obj = self._make_obj()

        assert obj.getSubElements() == []

    def test_get_sub_elements_type_hints(self):
        """
        Pin the subElement aggregation annotations to the spec types (Rule 0003).
        """
        getter_hints = typing.get_type_hints(DiagnosticParameterElement.getSubElements)
        assert getter_hints.get("return") == typing.List[DiagnosticParameterElement]

        factory_hints = typing.get_type_hints(DiagnosticParameterElement.createSubElement)
        assert factory_hints.get("short_name") is str
        assert factory_hints.get("return") is DiagnosticParameterElement


class TestDiagnosticParameterIdent:
    """Test class for DiagnosticParameterIdent class (Table 4.7, p.37, R23-11)."""

    SPEC_NOTE = "This meta-class has been created to introduce the ability to become referenced into the meta-class AbstractDiagnosticParameter without breaking backwards compatibility."

    def test_diagnostic_parameter_ident_concrete(self):
        """DiagnosticParameterIdent is concrete (Table 4.7 header) — instantiable."""
        ident = DiagnosticParameterIdent(AUTOSAR.getInstance(), "ident")

        assert isinstance(ident, DiagnosticParameterIdent)

    def test_diagnostic_parameter_ident_heritage(self):
        """Most-derived direct base is IdentCaption (Table 4.7 Base chain)."""
        ident = DiagnosticParameterIdent(AUTOSAR.getInstance(), "ident")

        assert type(ident).__bases__ == (IdentCaption,)
        for ancestor in (IdentCaption, AtpStructureElement, Identifiable, Referrable, ARObject):
            assert isinstance(ident, ancestor)

    def test_diagnostic_parameter_ident_class_docstring_verbatim(self):
        """Class docstring must be the spec Note verbatim (Table 4.7)."""
        assert DiagnosticParameterIdent.__doc__.strip() == self.SPEC_NOTE

    def test_initialization_defaults(self):
        """Test that DiagnosticParameterIdent is initialized with the spec defaults."""
        ident = DiagnosticParameterIdent(AUTOSAR.getInstance(), "ident")

        assert ident.getShortName() == "ident"
        assert ident.getSubElements() == []

    def test_create_sub_element(self):
        """Test createSubElement creates, appends and returns the existing one for a duplicate short name."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        ident = DiagnosticParameterIdent(ar_root, "ident")

        sub_element = ident.createSubElement("Sub1")
        assert sub_element is not None
        assert sub_element.getShortName() == "Sub1"
        assert sub_element.getParent() is ident
        assert isinstance(sub_element, DiagnosticParameterElement)
        assert ident.getSubElements() == [sub_element]

        duplicate = ident.createSubElement("Sub1")
        assert duplicate is sub_element  # duplicate short name returns the existing element
        assert len(ident.getSubElements()) == 1

        second = ident.createSubElement("Sub2")
        assert ident.getSubElements() == [sub_element, second]

    def test_get_sub_elements_type_hints(self):
        """Pin the subElement aggregation annotations to the spec types (Rule 0003)."""
        getter_hints = typing.get_type_hints(DiagnosticParameterIdent.getSubElements)
        assert getter_hints.get("return") == typing.List[DiagnosticParameterElement]

        factory_hints = typing.get_type_hints(DiagnosticParameterIdent.createSubElement)
        assert factory_hints.get("short_name") is str
        assert factory_hints.get("return") is DiagnosticParameterElement


class TestDiagnosticAbstractParameter:
    """
    Test class for DiagnosticAbstractParameter functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.8, p.37
    (abstract; subclasses DiagnosticParameter and DiagnosticParameterElement —
    base accessors exercised through DiagnosticParameter per the abstract-class
    test convention.)
    """

    def test_abstract_initialization(self):
        """
        DiagnosticAbstractParameter is abstract and cannot be instantiated directly.
        """
        with pytest.raises(TypeError):
            DiagnosticAbstractParameter()

    def test_base_properties(self):
        """
        Exercises every base getter/setter through the concrete DiagnosticParameter:
        chaining, round-trip, and a final None no-op for the whole set.
        """
        obj = DiagnosticParameter()

        assert obj.getBitOffset() is None
        assert obj.getDataElement() is None
        assert obj.getParameterSize() is None

        bit_offset = PositiveInteger()
        bit_offset.setValue("8")
        assert obj.setBitOffset(bit_offset) is obj
        assert obj.getBitOffset() is bit_offset

        data_element = obj.createDataElement("De1")
        assert data_element is not None
        assert data_element.getShortName() == "De1"
        assert data_element.getParent() is obj
        assert obj.getDataElement() is data_element

        parameter_size = PositiveInteger()
        parameter_size.setValue("16")
        assert obj.setParameterSize(parameter_size) is obj
        assert obj.getParameterSize() is parameter_size

        obj.setBitOffset(None)
        assert obj.getBitOffset() is bit_offset  # None is a no-op
        obj.setParameterSize(None)
        assert obj.getParameterSize() is parameter_size  # None is a no-op

    def test_create_data_element_duplicate(self):
        """
        Test createDataElement returns the existing element for a duplicate short name.
        """
        obj = DiagnosticParameter()

        data_element = obj.createDataElement("De1")
        duplicate = obj.createDataElement("De1")
        assert duplicate is data_element  # duplicate short name returns the existing element

        replaced = obj.createDataElement("De2")
        assert replaced is not data_element
        assert obj.getDataElement() is replaced

    def test_get_set_bit_offset_type_hints(self):
        """
        Pin the bitOffset accessor annotations to the spec type (Rule 0003).
        """
        getter_hints = typing.get_type_hints(DiagnosticAbstractParameter.getBitOffset)
        assert getter_hints.get("return") == typing.Optional[PositiveInteger]

        setter_hints = typing.get_type_hints(DiagnosticAbstractParameter.setBitOffset)
        assert setter_hints.get("value") == typing.Optional[PositiveInteger]
        assert setter_hints.get("return") is DiagnosticAbstractParameter

    def test_get_set_parameter_size_type_hints(self):
        """
        Pin the parameterSize accessor annotations to the spec type (Rule 0003).
        """
        getter_hints = typing.get_type_hints(DiagnosticAbstractParameter.getParameterSize)
        assert getter_hints.get("return") == typing.Optional[PositiveInteger]

        setter_hints = typing.get_type_hints(DiagnosticAbstractParameter.setParameterSize)
        assert setter_hints.get("value") == typing.Optional[PositiveInteger]
        assert setter_hints.get("return") is DiagnosticAbstractParameter

    def test_subclass_inherits_base_fields(self):
        """
        Both subclasses initialize the inherited base fields via their __init__ chains.
        """
        parameter = DiagnosticParameter()
        assert parameter.getBitOffset() is None
        assert parameter.getDataElement() is None
        assert parameter.getParameterSize() is None

        element = DiagnosticParameterElement(AUTOSAR.getInstance(), "Elem1")
        assert element.getBitOffset() is None
        assert element.getDataElement() is None
        assert element.getParameterSize() is None
        assert element.getShortName() == "Elem1"


class TestDiagnosticAbstractDataIdentifier:
    """
    Test class for DiagnosticAbstractDataIdentifier functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.4, p.34
    (abstract base; exercised through the concrete subclass DiagnosticDataIdentifier)
    """

    def _create_did(self) -> DiagnosticDataIdentifier:
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        return DiagnosticDataIdentifier(ar_root, "TestDid")

    def test_initialization(self):
        """
        Test that DiagnosticAbstractDataIdentifier is initialized with the spec defaults.
        """
        obj = self._create_did()

        assert obj.getShortName() == "TestDid"
        assert isinstance(obj, DiagnosticAbstractDataIdentifier)
        assert isinstance(obj, DiagnosticCommonElement)
        assert isinstance(obj, ARElement)
        assert obj.getId() is None

    def test_abstract_instantiation_raises(self):
        """
        Test that the abstract DiagnosticAbstractDataIdentifier cannot be instantiated directly.
        """
        with pytest.raises(TypeError):
            DiagnosticAbstractDataIdentifier(AUTOSAR.getInstance(), "DirectInstance")

    def test_get_set_id(self):
        """
        Test getId and setId round-trip and None no-op.
        """
        obj = self._create_did()

        id_value = PositiveInteger()
        id_value.setValue("4")
        result = obj.setId(id_value)
        assert result is obj  # method chaining
        assert obj.getId() is id_value
        assert obj.getId().getValue() == 4

        result = obj.setId(None)
        assert result is obj  # method chaining with None
        assert obj.getId() is id_value  # None is a no-op


class TestDiagnosticDataIdentifier:
    """
    Test class for DiagnosticDataIdentifier functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.2, p.34
    """

    def _create_did(self) -> DiagnosticDataIdentifier:
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        return DiagnosticDataIdentifier(ar_root, "TestDid")

    def test_initialization(self):
        """
        Test that DiagnosticDataIdentifier is initialized with the spec defaults.
        """
        obj = self._create_did()

        assert obj.getShortName() == "TestDid"
        assert isinstance(obj, DiagnosticAbstractDataIdentifier)
        assert obj.getId() is None
        assert obj.getDataElements() == []
        assert obj.getDidSize() is None
        assert obj.getRepresentsVin() is None
        assert obj.getSupportInfoByte() is None

    def test_add_data_element(self):
        """
        Test addDataElement appends, returns self and ignores None.
        """
        obj = self._create_did()

        data_element = DiagnosticParameter()
        result = obj.addDataElement(data_element)
        assert result is obj  # method chaining
        assert obj.getDataElements() == [data_element]

        result = obj.addDataElement(None)
        assert result is obj  # method chaining with None
        assert obj.getDataElements() == [data_element]  # None is a no-op

    def test_get_set_did_size(self):
        """
        Test getDidSize and setDidSize round-trip and None no-op.
        """
        obj = self._create_did()

        did_size = PositiveInteger()
        did_size.setValue("8")
        result = obj.setDidSize(did_size)
        assert result is obj  # method chaining
        assert obj.getDidSize() is did_size
        assert obj.getDidSize().getValue() == 8

        result = obj.setDidSize(None)
        assert result is obj  # method chaining with None
        assert obj.getDidSize() is did_size  # None is a no-op

    def test_get_set_represents_vin(self):
        """
        Test getRepresentsVin and setRepresentsVin round-trip and None no-op.
        """
        obj = self._create_did()

        represents_vin = Boolean()
        represents_vin.setValue(True)
        result = obj.setRepresentsVin(represents_vin)
        assert result is obj  # method chaining
        assert obj.getRepresentsVin() is represents_vin

        result = obj.setRepresentsVin(None)
        assert result is obj  # method chaining with None
        assert obj.getRepresentsVin() is represents_vin  # None is a no-op

    def test_get_set_support_info_byte(self):
        """
        Test getSupportInfoByte and setSupportInfoByte round-trip and None no-op.
        """
        obj = self._create_did()

        support_info_byte = DiagnosticSupportInfoByte()
        result = obj.setSupportInfoByte(support_info_byte)
        assert result is obj  # method chaining
        assert obj.getSupportInfoByte() is support_info_byte

        result = obj.setSupportInfoByte(None)
        assert result is obj  # method chaining with None
        assert obj.getSupportInfoByte() is support_info_byte  # None is a no-op


class TestDiagnosticDynamicDataIdentifier:
    """
    Test class for DiagnosticDynamicDataIdentifier functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.3, p.34
    (no own attributes; base members exercised through the inherited accessors)
    """

    NOTE = "This meta-class represents the ability to define a diagnostic data identifier (DID) at run-time. Tags: atp.recommendedPackage=DiagnosticDataIdentifiers"

    def _create_did(self) -> DiagnosticDynamicDataIdentifier:
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        return DiagnosticDynamicDataIdentifier(ar_root, "TestDynamicDid")

    def test_initialization(self):
        """
        Test that DiagnosticDynamicDataIdentifier is initialized with the spec defaults.
        """
        obj = self._create_did()

        assert obj.getShortName() == "TestDynamicDid"
        assert isinstance(obj, DiagnosticAbstractDataIdentifier)
        assert obj.getId() is None

    def test_base_accessors(self):
        """
        Test that the inherited DiagnosticAbstractDataIdentifier accessors work.
        """
        obj = self._create_did()

        id_value = PositiveInteger()
        id_value.setValue("7")
        result = obj.setId(id_value)
        assert result is obj  # method chaining
        assert obj.getId() is id_value
        assert obj.getId().getValue() == 7

        obj.setId(None)
        assert obj.getId() is id_value  # None is a no-op

    def test_class_docstring_is_spec_note_verbatim(self):
        assert DiagnosticDynamicDataIdentifier.__doc__ == self.NOTE

    def test_init_has_no_docstring(self):
        assert DiagnosticDynamicDataIdentifier.__init__.__doc__ is None


class TestDiagnosticDataElement:
    """
    Test class for DiagnosticDataElement functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.9, p.41
    """

    def _make_obj(self) -> DiagnosticDataElement:
        parent = AUTOSAR.getInstance()
        return DiagnosticDataElement(parent, "De1")

    def test_initialization_defaults(self):
        """
        Test that DiagnosticDataElement is initialized with the spec defaults.
        """
        obj = self._make_obj()

        assert obj.getShortName() == "De1"
        assert obj.getArraySizeSemantics() is None
        assert obj.getMaxNumberOfElements() is None
        assert obj.getScalingInfoSize() is None
        assert obj.getSwDataDefProps() is None
        assert obj.getVariationPoint() is None

    def test_get_set_array_size_semantics(self):
        """
        Round-trips arraySizeSemantics; None is a no-op.
        """
        obj = self._make_obj()

        value = ArraySizeSemanticsEnum().setValue(ArraySizeSemanticsEnum.FIXED_SIZE)
        result = obj.setArraySizeSemantics(value)
        assert result is obj  # method chaining
        assert obj.getArraySizeSemantics() is value

        obj.setArraySizeSemantics(None)
        assert obj.getArraySizeSemantics() is value  # None is a no-op

    def test_get_set_max_number_of_elements(self):
        """
        Round-trips maxNumberOfElements; None is a no-op.
        """
        obj = self._make_obj()

        value = PositiveInteger()
        value.setValue("4")
        result = obj.setMaxNumberOfElements(value)
        assert result is obj  # method chaining
        assert obj.getMaxNumberOfElements() is value
        assert obj.getMaxNumberOfElements().getValue() == 4

        obj.setMaxNumberOfElements(None)
        assert obj.getMaxNumberOfElements() is value  # None is a no-op

    def test_get_set_scaling_info_size(self):
        """
        Round-trips scalingInfoSize; None is a no-op.
        """
        obj = self._make_obj()

        value = PositiveInteger()
        value.setValue("8")
        result = obj.setScalingInfoSize(value)
        assert result is obj  # method chaining
        assert obj.getScalingInfoSize() is value

        obj.setScalingInfoSize(None)
        assert obj.getScalingInfoSize() is value  # None is a no-op

    def test_get_set_sw_data_def_props(self):
        """
        Round-trips swDataDefProps; None is a no-op.
        """
        obj = self._make_obj()

        value = SwDataDefProps()
        result = obj.setSwDataDefProps(value)
        assert result is obj  # method chaining
        assert obj.getSwDataDefProps() is value

        obj.setSwDataDefProps(None)
        assert obj.getSwDataDefProps() is value  # None is a no-op

    def test_variation_point_mixin(self):
        """
        Test the VariationPointCapable mixin accessors (VP-capable per Rule 0020: XSD group DIAGNOSTIC-DATA-ELEMENT carries VARIATION-POINT, Applicable for DiagnosticAbstractParameter.dataElement).
        """
        obj = self._make_obj()

        assert obj.getVariationPoint() is None

    def test_get_set_max_number_of_elements_type_hints(self):
        """
        Pin the PositiveInteger accessor annotations to the spec type (Rule 0003).
        (arraySizeSemantics / swDataDefProps are TYPE_CHECKING cross-package names —
        nothing pins those two annotations at runtime; see the class checklist.)
        """
        getter_hints = typing.get_type_hints(DiagnosticDataElement.getMaxNumberOfElements)
        assert getter_hints.get("return") == typing.Optional[PositiveInteger]

        setter_hints = typing.get_type_hints(DiagnosticDataElement.setMaxNumberOfElements)
        assert setter_hints.get("value") == typing.Optional[PositiveInteger]
        assert setter_hints.get("return") is DiagnosticDataElement

        getter_hints = typing.get_type_hints(DiagnosticDataElement.getScalingInfoSize)
        assert getter_hints.get("return") == typing.Optional[PositiveInteger]

        setter_hints = typing.get_type_hints(DiagnosticDataElement.setScalingInfoSize)
        assert setter_hints.get("value") == typing.Optional[PositiveInteger]
        assert setter_hints.get("return") is DiagnosticDataElement
