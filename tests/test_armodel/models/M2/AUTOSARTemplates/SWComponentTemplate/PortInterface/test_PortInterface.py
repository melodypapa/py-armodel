import inspect
from typing import List, Optional, get_type_hints

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import TextValueSpecification
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ModeDeclaration import ModeDeclarationGroupPrototypeMapping
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import ServiceProviderEnum
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import AtpBlueprint, AtpBlueprintable
from armodel.models.M2.AUTOSARTemplates.CommonStructure.TriggerDeclaration import Trigger
from armodel.models.M2.AUTOSARTemplates.GenericStructure.AbstractStructure import AtpClassifier, AtpFeature, AtpStructureElement, AtpType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable, MultilanguageReferrable, Referrable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ArgumentDirectionEnum, Boolean, Integer, PositiveInteger, RefType
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import (
    AtpPrototype,
    AutosarDataPrototype,
    DataPrototype,
    ParameterDataPrototype,
    VariableDataPrototype,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import (
    ApplicationError,
    ArgumentDataPrototype,
    ClientServerApplicationErrorMapping,
    ClientServerInterface,
    ClientServerInterfaceMapping,
    ClientServerOperation,
    ClientServerOperationMapping,
    DataInterface,
    DataPrototypeMapping,
    MetaDataItem,
    MetaDataItemSet,
    ModeInterfaceMapping,
    NvDataInterface,
    ParameterInterface,
    PortInterface,
    PortInterfaceMapping,
    PortInterfaceMappingSet,
    SenderReceiverInterface,
    ServerArgumentImplPolicyEnum,
    TriggerInterface,
    TriggerInterfaceMapping,
    VariableAndParameterInterfaceMapping,
)

SPEC_NOTE_TRIGGER_INTERFACE = "A trigger interface declares a number of triggers that can be sent by an trigger source. Tags: atp.recommendedPackage=PortInterfaces"


class Test_M2_AUTOSARTemplates_SWComponentTemplate_PortInterface:

    def test_PortInterfaceMapping_abstract(self):
        """
        PortInterfaceMapping is abstract (R26-11 Table 4.23) — direct instantiation fails.

        Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.23, p.120 (R26-11)
        """
        with pytest.raises(TypeError) as err:
            PortInterfaceMapping(AUTOSAR.getInstance(), "PortInterfaceMapping")
        assert str(err.value) == "PortInterfaceMapping is an abstract class."

    def test_PortInterfaceMapping_class_docstring_verbatim_r26_11(self):
        """Rule 0012.2.4: class docstring == R26-11 Table 4.23 Note verbatim."""
        assert PortInterfaceMapping.__doc__.strip() == (
            "Specifies one PortInterfaceMapping to support the connection of Ports typed by two different PortInterfaces "
            "with PortInterface elements having unequal names and/or unequal semantic (resolution or range)."
        )

    def test_PortInterfaceMapping_concrete_subclass_inheritance(self):
        """
        Concrete subclasses derive from PortInterfaceMapping (R26-11 Table 4.23 Base
        chain: ARObject, AtpBlueprint, Identifiable, MultilanguageReferrable, Referrable —
        Python base = AtpBlueprint role branch; AtpBlueprintable dropped in R26-11).

        Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.23, p.120 (R26-11)
        """
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        mapping = ClientServerInterfaceMapping(ar_root, "cs_mapping")

        assert isinstance(mapping, ARObject)
        assert isinstance(mapping, AtpBlueprint)
        assert not isinstance(mapping, AtpBlueprintable)
        assert isinstance(mapping, Identifiable)
        assert isinstance(mapping, MultilanguageReferrable)
        assert isinstance(mapping, Referrable)
        assert isinstance(mapping, PortInterfaceMapping)

        assert mapping.parent == ar_root
        assert mapping.shortName == "cs_mapping"

    def test_PortInterface(self):
        with pytest.raises(TypeError) as err:
            PortInterface(AUTOSAR.getInstance(), "PortInterface")
        assert str(err.value) == "PortInterface is an abstract class."

    def test_DataInterface(self):
        with pytest.raises(TypeError) as err:
            DataInterface(AUTOSAR.getInstance(), "DataInterface")
        assert str(err.value) == "DataInterface is an abstract class."

    def test_NvDataInterface(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        data_if = NvDataInterface(ar_root, "NvDataInterface")

        assert isinstance(data_if, ARObject)
        assert isinstance(data_if, ARElement)
        assert isinstance(data_if, DataInterface)
        assert isinstance(data_if, Identifiable)
        assert isinstance(data_if, MultilanguageReferrable)
        assert isinstance(data_if, PortInterface)
        assert isinstance(data_if, Referrable)
        assert isinstance(data_if, NvDataInterface)

        assert data_if.parent == ar_root
        assert data_if.shortName == "NvDataInterface"

    def test_NvDataInterface_nv_datas_are_typed_and_idempotent(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        data_if = NvDataInterface(ar_root, "NvDataInterface")

        assert data_if.getNvDatas() == []

        prototype = data_if.createNvData("nv_data")
        assert isinstance(prototype, VariableDataPrototype)
        assert data_if.nvDatas == [prototype]
        assert data_if.getNvDatas() == [prototype]
        assert prototype.parent == data_if

        duplicate = data_if.createNvData("nv_data")
        assert duplicate is prototype
        assert data_if.nvDatas == [prototype]
        assert data_if.getNvDatas() == [prototype]

    def test_ParameterInterface(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        data_if = ParameterInterface(ar_root, "ParameterInterface")

        assert isinstance(data_if, ARObject)
        assert isinstance(data_if, ARElement)
        assert isinstance(data_if, DataInterface)
        assert isinstance(data_if, Identifiable)
        assert isinstance(data_if, MultilanguageReferrable)
        assert isinstance(data_if, PortInterface)
        assert isinstance(data_if, Referrable)
        assert isinstance(data_if, ParameterInterface)

        assert data_if.parent == ar_root
        assert data_if.shortName == "ParameterInterface"

    def test_ParameterInterface_parameters(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        data_if = ParameterInterface(ar_root, "parameter_interface")

        assert data_if.getParameters() == []

        parameter = data_if.createParameterDataPrototype("parameter")
        assert isinstance(parameter, ParameterDataPrototype)
        assert data_if.getParameters() == [parameter]
        assert parameter.parent == data_if

        duplicate = data_if.createParameterDataPrototype("parameter")
        assert duplicate is parameter
        assert data_if.getParameters() == [parameter]

    def test_SenderReceiverInterface(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        sr_if = SenderReceiverInterface(ar_root, "sr_if")

        assert isinstance(sr_if, ARObject)
        assert isinstance(sr_if, ARElement)
        assert isinstance(sr_if, DataInterface)
        assert isinstance(sr_if, Identifiable)
        assert isinstance(sr_if, MultilanguageReferrable)
        assert isinstance(sr_if, PortInterface)
        assert isinstance(sr_if, Referrable)
        assert isinstance(sr_if, SenderReceiverInterface)

        assert sr_if.getShortName() == "sr_if"
        assert sr_if.parent == ar_root
        assert len(sr_if.getDataElements()) == 0

        element = sr_if.createDataElement("element")
        assert isinstance(element, VariableDataPrototype)
        assert element.getShortName() == "element"
        assert len(sr_if.getDataElements()) == 1

        element2 = sr_if.getDataElement("element")
        assert element == element2

    def test_ArgumentDataPrototype(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        prototype = ArgumentDataPrototype(ar_root, "ArgumentDataPrototype")

        assert isinstance(prototype, ARObject)
        assert isinstance(prototype, AtpPrototype)
        assert isinstance(prototype, AutosarDataPrototype)
        assert isinstance(prototype, DataPrototype)
        assert isinstance(prototype, Identifiable)
        assert isinstance(prototype, MultilanguageReferrable)
        assert isinstance(prototype, Referrable)
        assert isinstance(prototype, ArgumentDataPrototype)

        assert prototype.getParent() == ar_root
        assert prototype.getShortName() == "ArgumentDataPrototype"
        assert prototype.getDirection() is None
        assert prototype.getServerArgumentImplPolicy() is None

    def test_ApplicationError(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        app_error = ApplicationError(ar_root, "ApplicationError")

        assert isinstance(app_error, ARObject)
        assert isinstance(app_error, Identifiable)
        assert isinstance(app_error, MultilanguageReferrable)
        assert isinstance(app_error, Referrable)
        assert isinstance(app_error, ApplicationError)

        assert app_error.parent == ar_root
        assert app_error.shortName == "ApplicationError"

    def test_ClientServerOperation(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        operation = ClientServerOperation(ar_root, "client_server_operation")
        assert isinstance(operation, ARObject)
        # SWCT Table 4.7 Base closure = ARObject, AtpClassifier, AtpFeature,
        # AtpStructureElement, Identifiable, MultilanguageReferrable, Referrable
        # (AtpBlueprintable is NOT in the closure).
        assert isinstance(operation, AtpClassifier)
        assert isinstance(operation, AtpFeature)
        assert isinstance(operation, AtpStructureElement)
        assert isinstance(operation, Identifiable)
        assert isinstance(operation, MultilanguageReferrable)
        assert isinstance(operation, Referrable)
        assert isinstance(operation, ClientServerOperation)
        assert operation.shortName == "client_server_operation"

        assert operation.getDiagArgIntegrity() is None

        prototype = operation.createArgumentDataPrototype("argument_data_prototype1")
        assert prototype.shortName == "argument_data_prototype1"

        assert len(operation.getArguments()) == 1
        assert operation.getArguments()[0] == prototype

        # creating an existing argument returns the existing instance
        prototype2 = operation.createArgumentDataPrototype("argument_data_prototype1")
        assert prototype2 == prototype
        assert len(operation.getArguments()) == 1

        refType = RefType()
        refType.dest = "APPLICATION-ERROR"
        refType.value = "/AUTOSAR_NvM/PortInterfaces/NvMService/E_NOT_OK"
        operation.addPossibleErrorRef(refType)

        assert len(operation.getPossibleErrorRefs()) == 1
        assert operation.getPossibleErrorRefs()[0] == refType

    def test_ClientServerOperation_diagArgIntegrity(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        operation = ClientServerOperation(ar_root, "client_server_operation")

        bool_true = Boolean()
        bool_true.value = True
        assert operation.setDiagArgIntegrity(bool_true) == operation
        assert operation.getDiagArgIntegrity() == bool_true

        # None is a no-op: existing value is preserved
        operation.setDiagArgIntegrity(None)
        assert operation.getDiagArgIntegrity() == bool_true

        bool_false = Boolean()
        bool_false.value = False
        operation.setDiagArgIntegrity(bool_false)
        assert operation.getDiagArgIntegrity() == bool_false

    def test_ClientServerInterface(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        cs_if = ClientServerInterface(ar_root, "client_server_interface")
        assert isinstance(cs_if, ARObject)
        assert isinstance(cs_if, ARElement)
        assert isinstance(cs_if, Identifiable)
        assert isinstance(cs_if, MultilanguageReferrable)
        assert isinstance(cs_if, PortInterface)
        assert isinstance(cs_if, Referrable)
        assert cs_if.getOperations() == []
        assert cs_if.getPossibleErrors() == []

        element = cs_if.createOperation("operation")
        assert isinstance(element, ClientServerOperation)
        assert element.shortName == "operation"
        assert len(cs_if.getOperations()) == 1

        element2 = cs_if.getOperations()[0]
        assert element == element2

        element = cs_if.createApplicationError("error")
        assert isinstance(element, ApplicationError)
        assert element.shortName == "error"
        assert len(cs_if.getPossibleErrors()) == 1

        element2 = cs_if.getPossibleErrors()[0]
        assert element == element2

    def test_PortInterface_isService(self):
        """PortInterface.isService: default None, setter chains, value round-trips, None no-op."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        pi = NvDataInterface(ar_root, "NvDataInterface")

        assert pi.getIsService() is None

        is_service = Boolean()
        is_service.setValue("true")
        assert pi.setIsService(is_service) is pi
        assert pi.getIsService() is is_service
        assert pi.getIsService().getValue() is True

        # None is a no-op: existing value is preserved
        pi.setIsService(None)
        assert pi.getIsService() is is_service

        is_service_false = Boolean()
        is_service_false.setValue("false")
        pi.setIsService(is_service_false)
        assert pi.getIsService() is is_service_false

    def test_PortInterface_serviceKind(self):
        """PortInterface.serviceKind: default None, setter chains, value round-trips, None no-op."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        pi = NvDataInterface(ar_root, "NvDataInterface")

        assert pi.getServiceKind() is None

        service_kind = ServiceProviderEnum().setValue(ServiceProviderEnum.COM_MANAGER)
        assert pi.setServiceKind(service_kind) is pi
        assert pi.getServiceKind() is service_kind
        assert pi.getServiceKind().getValue() == ServiceProviderEnum.COM_MANAGER

        # None is a no-op: existing value is preserved
        pi.setServiceKind(None)
        assert pi.getServiceKind() is service_kind

        service_kind2 = ServiceProviderEnum().setValue(ServiceProviderEnum.DEFAULT_ERROR_TRACER)
        pi.setServiceKind(service_kind2)
        assert pi.getServiceKind() is service_kind2


class TestPortInterfaceMappingSet:
    """
    Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.19, p.119 (R23-11)
    portInterfaceMapping is a * aggr of PortInterfaceMapping (concrete subclasses).
    """

    def test_initialization(self):
        obj = PortInterfaceMappingSet(AUTOSAR.getInstance(), "pim_set")

        assert obj.parent == AUTOSAR.getInstance()
        assert obj.shortName == "pim_set"
        assert obj.getPortInterfaceMappings() == []

        # Base chain (Table 4.19): most-derived model base = ARElement
        assert isinstance(obj, ARElement)
        assert isinstance(obj, ARObject)
        assert isinstance(obj, Identifiable)
        assert isinstance(obj, MultilanguageReferrable)
        assert isinstance(obj, Referrable)

    def test_heritage_matches_xsd_parent_group(self):
        obj = PortInterfaceMappingSet(AUTOSAR.getInstance(), "pim_set")

        assert PortInterfaceMappingSet.__bases__[0] is AtpBlueprintable
        assert ARElement in PortInterfaceMappingSet.__bases__
        assert isinstance(obj, AtpBlueprintable)
        assert isinstance(obj, ARElement)

    def test_create_mappings(self):
        ar_root = AUTOSAR.getInstance()
        obj = PortInterfaceMappingSet(ar_root, "pim_set")

        cs = obj.createClientServerInterfaceMapping("cs_mapping")
        assert isinstance(cs, ClientServerInterfaceMapping)
        assert cs.parent is obj
        assert cs.shortName == "cs_mapping"

        vp = obj.createVariableAndParameterInterfaceMapping("vp_mapping")
        assert isinstance(vp, VariableAndParameterInterfaceMapping)

        mode = obj.createModeInterfaceMapping("mode_mapping")
        assert isinstance(mode, ModeInterfaceMapping)

        trig = obj.createTriggerInterfaceMapping("trig_mapping")
        assert isinstance(trig, TriggerInterfaceMapping)

        mappings = obj.getPortInterfaceMappings()
        assert len(mappings) == 4
        assert mappings[0] is cs
        assert mappings[1] is vp
        assert mappings[2] is mode
        assert mappings[3] is trig

    def test_create_duplicate_returns_existing(self):
        ar_root = AUTOSAR.getInstance()
        obj = PortInterfaceMappingSet(ar_root, "pim_set")

        first = obj.createClientServerInterfaceMapping("cs_mapping")
        second = obj.createClientServerInterfaceMapping("cs_mapping")
        assert second is first
        assert len(obj.getPortInterfaceMappings()) == 1

    def test_polymorphic_list(self):
        """
        All created mappings are PortInterfaceMapping subtypes (Table 4.20 abstract base).
        """
        ar_root = AUTOSAR.getInstance()
        obj = PortInterfaceMappingSet(ar_root, "pim_set")

        obj.createClientServerInterfaceMapping("cs_mapping")
        obj.createVariableAndParameterInterfaceMapping("vp_mapping")

        for mapping in obj.getPortInterfaceMappings():
            assert isinstance(mapping, PortInterfaceMapping)


class TestMetaDataItem:
    """
    Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.4, p.98 (R23-11)
    length is a 0..1 attr (PositiveInteger); metaDataItemType is a 0..1 aggr (TextValueSpecification).
    """

    def test_initialization(self):
        obj = MetaDataItem()

        assert obj.getLength() is None
        assert obj.getMetaDataItemType() is None

        # Base chain (Table 4.4): most-derived model base = ARObject (no SHORT-NAME)
        assert isinstance(obj, ARObject)
        assert not isinstance(obj, Referrable)

    def test_length_round_trip(self):
        obj = MetaDataItem()

        length = PositiveInteger().setValue(8)
        assert obj.setLength(length) is obj
        assert obj.getLength() is length

    def test_length_none_no_op(self):
        obj = MetaDataItem()
        obj.setLength(PositiveInteger().setValue(8))

        obj.setLength(None)

        assert obj.getLength() is not None
        assert obj.getLength().getValue() == 8

    def test_meta_data_item_type_round_trip(self):
        obj = MetaDataItem()

        value_spec = TextValueSpecification()
        assert obj.setMetaDataItemType(value_spec) is obj
        assert obj.getMetaDataItemType() is value_spec

    def test_meta_data_item_type_none_no_op(self):
        obj = MetaDataItem()
        obj.setMetaDataItemType(TextValueSpecification())

        obj.setMetaDataItemType(None)

        assert obj.getMetaDataItemType() is not None


class TestMetaDataItemSet:
    """
    Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.5, p.99 (R23-11)
    dataElement is a * ref (VariableDataPrototype); metaDataItem is a * ordered aggr of MetaDataItem.
    """

    def test_initialization(self):
        obj = MetaDataItemSet()

        assert obj.getDataElementRefs() == []
        assert obj.getMetaDataItems() == []

        # Base chain (Table 4.5): most-derived model base = ARObject (no SHORT-NAME)
        assert isinstance(obj, ARObject)
        assert not isinstance(obj, Referrable)

    def test_add_data_element_refs(self):
        obj = MetaDataItemSet()

        ref1 = RefType()
        ref1.setValue("/pkg/sr_iface/de1")
        ref2 = RefType()
        ref2.setValue("/pkg/sr_iface/de2")

        assert obj.addDataElementRef(ref1) is obj
        obj.addDataElementRef(ref2)

        refs = obj.getDataElementRefs()
        assert len(refs) == 2
        assert refs[0] is ref1
        assert refs[0].getValue() == "/pkg/sr_iface/de1"
        assert refs[1] is ref2
        assert refs[1].getValue() == "/pkg/sr_iface/de2"

    def test_add_meta_data_items_ordered(self):
        obj = MetaDataItemSet()

        item1 = MetaDataItem()
        item2 = MetaDataItem()

        assert obj.addMetaDataItem(item1) is obj
        obj.addMetaDataItem(item2)

        items = obj.getMetaDataItems()
        assert len(items) == 2
        # Table 4.5 metaDataItem is ordered — insertion order is preserved
        assert items[0] is item1
        assert items[1] is item2


class TestTriggerInterface:
    """
    Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.12, p.109 (R23-11)
    """

    def _make(self, short_name: str) -> TriggerInterface:
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        pkg = ar_root.createARPackage("TriggerInterfaces")
        return TriggerInterface(pkg, short_name)

    def test_initialization(self):
        """Test TriggerInterface initialization defaults (Table 4.12)"""
        trigger_if = self._make("TestTriggerInterface")

        assert trigger_if is not None
        assert trigger_if.getShortName() == "TestTriggerInterface"
        assert trigger_if.getTriggers() == []

    def test_heritage_direct_base_is_port_interface(self):
        """TriggerInterface's most-derived spec base is PortInterface (Table 4.12)"""
        assert TriggerInterface.__bases__[0] is PortInterface
        assert issubclass(TriggerInterface, PortInterface)
        assert issubclass(TriggerInterface, Identifiable)

    def test_class_docstring_matches_spec_note(self):
        """The class docstring must be the verbatim Table 4.12 Note"""
        trigger_if = self._make("TestTriggerInterface")
        assert trigger_if.__doc__ == SPEC_NOTE_TRIGGER_INTERFACE

    def test_create_trigger(self):
        """createTrigger appends a Trigger to the dedicated typed list"""
        trigger_if = self._make("TestTriggerInterface")

        trigger = trigger_if.createTrigger("trig1")
        assert isinstance(trigger, Trigger)
        assert trigger.getShortName() == "trig1"
        assert trigger_if.getTriggers() == [trigger]

    def test_create_trigger_duplicate_returns_existing(self):
        """createTrigger with an existing short name returns the existing Trigger"""
        trigger_if = self._make("TestTriggerInterface")

        trigger = trigger_if.createTrigger("trig1")
        duplicate = trigger_if.createTrigger("trig1")
        assert duplicate is trigger
        assert len(trigger_if.getTriggers()) == 1

    def test_create_trigger_ordered(self):
        """createTrigger preserves insertion order"""
        trigger_if = self._make("TestTriggerInterface")

        trigger1 = trigger_if.createTrigger("trig1")
        trigger2 = trigger_if.createTrigger("trig2")
        triggers = trigger_if.getTriggers()
        assert len(triggers) == 2
        assert triggers[0] is trigger1
        assert triggers[1] is trigger2


class TestClientServerApplicationErrorMapping:
    CLASS_NOTE = "This meta-class represents the ability to map ApplicationErrors onto each other."
    FIRST_ERROR_NOTE = "This represents the first ApplicationError in the context of the ClientServerApplicationErrorMapping."
    SECOND_ERROR_NOTE = "This represents the second ApplicationError in the context of the ClientServerApplicationErrorMapping."

    def test_initialization(self):
        """Test ClientServerApplicationErrorMapping initialization defaults (Table 4.25, all attrs 0..1)"""
        mapping = ClientServerApplicationErrorMapping()
        assert mapping is not None
        assert mapping.firstApplicationErrorRef is None
        assert mapping.secondApplicationErrorRef is None

    def test_base_shape(self):
        """ClientServerApplicationErrorMapping shall derive from ARObject (Table 4.25 Base row)"""
        mapping = ClientServerApplicationErrorMapping()
        assert isinstance(mapping, ARObject)

    def test_get_set_first_application_error_ref(self):
        """Test firstApplicationErrorRef round-trip, chaining and None no-op (Table 4.25 firstApplicationError)"""
        mapping = ClientServerApplicationErrorMapping()
        assert mapping.getFirstApplicationErrorRef() is None
        test_value = RefType().setValue("/PortInterfaces/ClientServerInterface1/ApplicationError1")
        assert mapping.setFirstApplicationErrorRef(test_value) is mapping
        assert mapping.getFirstApplicationErrorRef() is test_value
        mapping.setFirstApplicationErrorRef(None)
        assert mapping.getFirstApplicationErrorRef() is test_value

    def test_get_set_second_application_error_ref(self):
        """Test secondApplicationErrorRef round-trip, chaining and None no-op (Table 4.25 secondApplicationError)"""
        mapping = ClientServerApplicationErrorMapping()
        assert mapping.getSecondApplicationErrorRef() is None
        test_value = RefType().setValue("/PortInterfaces/ClientServerInterface2/ApplicationError2")
        assert mapping.setSecondApplicationErrorRef(test_value) is mapping
        assert mapping.getSecondApplicationErrorRef() is test_value
        mapping.setSecondApplicationErrorRef(None)
        assert mapping.getSecondApplicationErrorRef() is test_value

    def test_accessor_annotations(self):
        """Accessors shall carry Optional[RefType] hints; setters shall chain ClientServerApplicationErrorMapping (Table 4.25, 0..1 refs)"""
        for suffix in ("FirstApplicationErrorRef", "SecondApplicationErrorRef"):
            getter_hints = get_type_hints(getattr(ClientServerApplicationErrorMapping, "get%s" % suffix))
            assert getter_hints["return"] == Optional[RefType]
            setter_hints = get_type_hints(getattr(ClientServerApplicationErrorMapping, "set%s" % suffix))
            assert setter_hints["value"] == Optional[RefType]
            assert setter_hints["return"] == ClientServerApplicationErrorMapping

    def test_spec_note(self):
        """Test the Table 4.25 class note, constr_1238 and per-attribute notes (verbatim from the markdown)"""
        class_doc = ClientServerApplicationErrorMapping.__doc__.strip()
        assert self.CLASS_NOTE in class_doc
        assert "[constr_1238] Scope of mapped ApplicationErrors in the context of a ClientServerOperationMapping:" in class_doc
        assert ClientServerApplicationErrorMapping.__init__.__doc__ is None
        init_source = inspect.getsource(ClientServerApplicationErrorMapping.__init__)
        assert self.FIRST_ERROR_NOTE in init_source
        assert self.SECOND_ERROR_NOTE in init_source
        for method, note in (
            ("getFirstApplicationErrorRef", self.FIRST_ERROR_NOTE),
            ("setFirstApplicationErrorRef", self.FIRST_ERROR_NOTE),
            ("getSecondApplicationErrorRef", self.SECOND_ERROR_NOTE),
            ("setSecondApplicationErrorRef", self.SECOND_ERROR_NOTE),
        ):
            doc = getattr(ClientServerApplicationErrorMapping, method).__doc__.strip()
            assert note in doc, "%s docstring must carry the spec Note verbatim" % method
            if method.startswith("set"):
                attr = method[3].lower() + method[4:]
                assert "A None value is a no-op and does not overwrite an existing %s." % attr in doc


class TestClientServerOperationMapping:
    CLASS_NOTE = "Defines the mapping of two particular ClientServerOperations in context of two different ClientServerInterfaces."
    ARGUMENT_NOTE = "Defines the mapping of two particular ArgumentDataPrototypes with unequal names or unequal semantic (resolution or range) in context of Operations."
    FIRST_OP_NOTE = "First to-be-mapped ClientServerOperation of a ClientServerInterface."
    TRANSFORMATION_NOTE = "This reference indicates that a DataTransformation is intended in the context of the ClientServerOperationMapping."
    SECOND_OP_NOTE = "Second to-be-mapped ClientServerOperation of a ClientServerInterface."
    CONSTR_ROWS = (
        "[constr_1237] Scope of mapped ClientServerOperations in the context of a ClientServerOperationMapping:",
        "[constr_1240] Consistency of ArgumentDataPrototypes within the context of a ClientServerOperationMapping:",
        "[constr_1268] ArgumentDataPrototype.direction shall be preserved in a ClientServerOperationMapping:",
        "[constr_1269] Number of arguments shall be preserved in a ClientServerOperationMapping:",
        "[constr_1270] ArgumentDataPrototype shall be mapped only once in a ClientServerOperationMapping:",
        "[constr_1875] Existence of reference ClientServerOperationMapping.firstOperation:",
        "[constr_1876] Existence of reference ClientServerOperationMapping.secondOperation:",
    )

    def test_initialization(self):
        """Test ClientServerOperationMapping initialization defaults (Table 4.24, argumentMapping `*` + 3 refs 0..1)"""
        mapping = ClientServerOperationMapping()
        assert mapping is not None
        assert mapping.argumentMappings == []
        assert mapping.firstOperationRef is None
        assert mapping.firstToSecondDataTransformationRef is None
        assert mapping.secondOperationRef is None

    def test_base_shape(self):
        """ClientServerOperationMapping shall derive from ARObject (Table 4.24 Base row)"""
        mapping = ClientServerOperationMapping()
        assert isinstance(mapping, ARObject)

    def test_add_get_argument_mappings(self):
        """Test argumentMappings list round-trip, chaining and None no-op (Table 4.24 argumentMapping, `*` aggr)"""
        mapping = ClientServerOperationMapping()
        assert mapping.getArgumentMappings() == []
        item = DataPrototypeMapping()
        assert mapping.addArgumentMapping(item) is mapping
        assert mapping.getArgumentMappings() == [item]
        mapping.addArgumentMapping(None)
        assert mapping.getArgumentMappings() == [item]

    def test_get_set_first_operation_ref(self):
        """Test firstOperationRef round-trip, chaining and None no-op (Table 4.24 firstOperation)"""
        mapping = ClientServerOperationMapping()
        assert mapping.getFirstOperationRef() is None
        test_value = RefType().setValue("/PortInterfaces/ClientServerInterface1/Operation1")
        assert mapping.setFirstOperationRef(test_value) is mapping
        assert mapping.getFirstOperationRef() is test_value
        mapping.setFirstOperationRef(None)
        assert mapping.getFirstOperationRef() is test_value

    def test_get_set_first_to_second_data_transformation_ref(self):
        """Test firstToSecondDataTransformationRef round-trip, chaining and None no-op (Table 4.24 firstToSecondDataTransformation)"""
        mapping = ClientServerOperationMapping()
        assert mapping.getFirstToSecondDataTransformationRef() is None
        test_value = RefType().setValue("/Transformations/DataTransformation1")
        assert mapping.setFirstToSecondDataTransformationRef(test_value) is mapping
        assert mapping.getFirstToSecondDataTransformationRef() is test_value
        mapping.setFirstToSecondDataTransformationRef(None)
        assert mapping.getFirstToSecondDataTransformationRef() is test_value

    def test_get_set_second_operation_ref(self):
        """Test secondOperationRef round-trip, chaining and None no-op (Table 4.24 secondOperation)"""
        mapping = ClientServerOperationMapping()
        assert mapping.getSecondOperationRef() is None
        test_value = RefType().setValue("/PortInterfaces/ClientServerInterface2/Operation2")
        assert mapping.setSecondOperationRef(test_value) is mapping
        assert mapping.getSecondOperationRef() is test_value
        mapping.setSecondOperationRef(None)
        assert mapping.getSecondOperationRef() is test_value

    def test_argument_mapping_annotations_are_bare(self):
        assert ClientServerOperationMapping.addArgumentMapping.__annotations__["value"] == "Optional[DataPrototypeMapping]"
        assert ClientServerOperationMapping.getArgumentMappings.__annotations__["return"] == "List[DataPrototypeMapping]"
        init_source = inspect.getsource(ClientServerOperationMapping.__init__)
        assert "self.argumentMappings: List[DataPrototypeMapping] = []" in init_source

    def test_accessor_annotations(self):
        """Accessors shall carry Optional[RefType]/List[DataPrototypeMapping] hints; setters shall chain ClientServerOperationMapping (Table 4.24 mults)"""
        for suffix in ("FirstOperationRef", "FirstToSecondDataTransformationRef", "SecondOperationRef"):
            getter_hints = get_type_hints(getattr(ClientServerOperationMapping, "get%s" % suffix))
            assert getter_hints["return"] == Optional[RefType]
            setter_hints = get_type_hints(getattr(ClientServerOperationMapping, "set%s" % suffix))
            assert setter_hints["value"] == Optional[RefType]
            assert setter_hints["return"] == ClientServerOperationMapping
        add_hints = get_type_hints(ClientServerOperationMapping.addArgumentMapping)
        assert add_hints["value"] == Optional[DataPrototypeMapping]
        assert add_hints["return"] == ClientServerOperationMapping
        get_hints = get_type_hints(ClientServerOperationMapping.getArgumentMappings)
        assert get_hints["return"] == List[DataPrototypeMapping]

    def test_spec_note(self):
        """Test the Table 4.24 class note, constr rows and per-attribute notes (verbatim from the markdown)"""
        class_doc = ClientServerOperationMapping.__doc__.strip()
        assert self.CLASS_NOTE in class_doc
        for constr in self.CONSTR_ROWS:
            assert constr in class_doc
        assert ClientServerOperationMapping.__init__.__doc__ is None
        init_source = inspect.getsource(ClientServerOperationMapping.__init__)
        for note in (self.ARGUMENT_NOTE, self.FIRST_OP_NOTE, self.TRANSFORMATION_NOTE, self.SECOND_OP_NOTE):
            assert note in init_source
        for method, note in (
            ("getArgumentMappings", self.ARGUMENT_NOTE),
            ("addArgumentMapping", self.ARGUMENT_NOTE),
            ("getFirstOperationRef", self.FIRST_OP_NOTE),
            ("setFirstOperationRef", self.FIRST_OP_NOTE),
            ("getFirstToSecondDataTransformationRef", self.TRANSFORMATION_NOTE),
            ("setFirstToSecondDataTransformationRef", self.TRANSFORMATION_NOTE),
            ("getSecondOperationRef", self.SECOND_OP_NOTE),
            ("setSecondOperationRef", self.SECOND_OP_NOTE),
        ):
            doc = getattr(ClientServerOperationMapping, method).__doc__.strip()
            assert note in doc, "%s docstring must carry the spec Note verbatim" % method
            if method.startswith("set"):
                attr = method[3].lower() + method[4:]
                assert "A None value is a no-op and does not overwrite an existing %s." % attr in doc
            if method == "addArgumentMapping":
                assert "A None value is a no-op and does not append anything." in doc


class TestClientServerInterfaceMappingSpecContract:
    CLASS_NOTE = "Defines the mapping of ClientServerOperations in context of two different ClientServerInterfaces."
    ERROR_NOTE = "Map two different ApplicationErrors defined in the context of two different ClientServerInterfaces."
    OPERATION_NOTE = "Mapping of two ClientServerOperations in two different ClientServerInterfaces Stereotypes: atpSplitable Tags: atp.Splitkey=operationMapping"

    def _make(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        return ClientServerInterfaceMapping(ar_root, "cs_interface_mapping")

    def test_initialization(self):
        """Test ClientServerInterfaceMapping initialization defaults (Table 4.23, two `*` aggr lists)"""
        mapping = self._make()
        assert mapping is not None
        assert mapping.errorMappings == []
        assert mapping.operationMappings == []

    def test_base_shape(self):
        """ClientServerInterfaceMapping shall derive from PortInterfaceMapping (Table 4.23 Base row, most-derived provided base)"""
        mapping = self._make()
        assert isinstance(mapping, PortInterfaceMapping)
        assert isinstance(mapping, Referrable)
        assert isinstance(mapping, MultilanguageReferrable)
        assert isinstance(mapping, Identifiable)
        assert isinstance(mapping, AtpBlueprint)
        assert isinstance(mapping, ARObject)

    def test_add_get_error_mappings(self):
        """Test errorMappings list round-trip, chaining and None no-op (Table 4.23 errorMapping, `*` aggr)"""
        mapping = self._make()
        assert mapping.getErrorMappings() == []
        item = ClientServerApplicationErrorMapping()
        assert mapping.addErrorMapping(item) is mapping
        assert mapping.getErrorMappings() == [item]
        mapping.addErrorMapping(None)
        assert mapping.getErrorMappings() == [item]

    def test_add_get_operation_mappings(self):
        """Test operationMappings list round-trip, chaining and None no-op (Table 4.23 operationMapping, `*` aggr)"""
        mapping = self._make()
        assert mapping.getOperationMappings() == []
        item = ClientServerOperationMapping()
        assert mapping.addOperationMapping(item) is mapping
        assert mapping.getOperationMappings() == [item]
        mapping.addOperationMapping(None)
        assert mapping.getOperationMappings() == [item]

    def test_accessor_annotations(self):
        """Accessors shall carry List[...] hints; adders shall chain ClientServerInterfaceMapping (Table 4.23 mults)"""
        add_hints = get_type_hints(ClientServerInterfaceMapping.addErrorMapping)
        assert add_hints["value"] == Optional[ClientServerApplicationErrorMapping]
        assert add_hints["return"] == ClientServerInterfaceMapping
        get_hints = get_type_hints(ClientServerInterfaceMapping.getErrorMappings)
        assert get_hints["return"] == List[ClientServerApplicationErrorMapping]
        add_hints = get_type_hints(ClientServerInterfaceMapping.addOperationMapping)
        assert add_hints["value"] == Optional[ClientServerOperationMapping]
        assert add_hints["return"] == ClientServerInterfaceMapping
        get_hints = get_type_hints(ClientServerInterfaceMapping.getOperationMappings)
        assert get_hints["return"] == List[ClientServerOperationMapping]

    def test_spec_note(self):
        """Test the Table 4.23 class note and per-attribute notes (verbatim from the markdown)"""
        class_doc = ClientServerInterfaceMapping.__doc__.strip()
        assert self.CLASS_NOTE in class_doc
        assert ClientServerInterfaceMapping.__init__.__doc__ is None
        init_source = inspect.getsource(ClientServerInterfaceMapping.__init__)
        assert self.ERROR_NOTE in init_source
        assert self.OPERATION_NOTE in init_source
        for method, note in (
            ("getErrorMappings", self.ERROR_NOTE),
            ("addErrorMapping", self.ERROR_NOTE),
            ("getOperationMappings", self.OPERATION_NOTE),
            ("addOperationMapping", self.OPERATION_NOTE),
        ):
            doc = getattr(ClientServerInterfaceMapping, method).__doc__.strip()
            assert note in doc, "%s docstring must carry the spec Note verbatim" % method
            if method.startswith("add"):
                assert "A None value is a no-op and does not append anything." in doc


class TestModeInterfaceMappingSpecContract:
    CLASS_NOTE = "Defines the mapping of ModeDeclarationGroupPrototypes in context of two different ModeInterfaces."
    MODE_MAPPING_NOTE = "Mapping of two ModeDeclarationGroupPrototypes in two different ModeInterfaces"

    def _make(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        return ModeInterfaceMapping(ar_root, "mode_interface_mapping")

    def test_initialization(self):
        """Test ModeInterfaceMapping initialization defaults (Table 4.26, single 0..1 aggr)"""
        mapping = self._make()
        assert mapping is not None
        assert mapping.getModeMapping() is None

    def test_base_shape(self):
        """ModeInterfaceMapping shall derive from PortInterfaceMapping (Table 4.26 Base row, most-derived provided base)"""
        mapping = self._make()
        assert isinstance(mapping, PortInterfaceMapping)
        assert isinstance(mapping, Referrable)
        assert isinstance(mapping, MultilanguageReferrable)
        assert isinstance(mapping, Identifiable)
        assert isinstance(mapping, AtpBlueprint)
        assert isinstance(mapping, ARObject)

    def test_get_set_mode_mapping(self):
        """Test modeMapping round-trip, chaining and None no-op (Table 4.26 modeMapping, 0..1 aggr)"""
        mapping = self._make()
        item = ModeDeclarationGroupPrototypeMapping()
        assert mapping.setModeMapping(item) is mapping
        assert mapping.getModeMapping() is item
        assert mapping.setModeMapping(None) is mapping
        assert mapping.getModeMapping() is item

    def test_accessor_annotations(self):
        """Accessors shall carry Optional[ModeDeclarationGroupPrototypeMapping]; setter shall chain ModeInterfaceMapping (Table 4.26 mult)"""
        set_hints = get_type_hints(ModeInterfaceMapping.setModeMapping)
        assert set_hints["value"] == Optional[ModeDeclarationGroupPrototypeMapping]
        assert set_hints["return"] == ModeInterfaceMapping
        get_hints = get_type_hints(ModeInterfaceMapping.getModeMapping)
        assert get_hints["return"] == Optional[ModeDeclarationGroupPrototypeMapping]

    def test_spec_note(self):
        """Test the Table 4.26 class note and per-attribute note (verbatim from the markdown)"""
        class_doc = ModeInterfaceMapping.__doc__.strip()
        assert self.CLASS_NOTE in class_doc
        assert ModeInterfaceMapping.__init__.__doc__ is None
        init_source = inspect.getsource(ModeInterfaceMapping.__init__)
        assert self.MODE_MAPPING_NOTE in init_source
        for method in ("getModeMapping", "setModeMapping"):
            doc = getattr(ModeInterfaceMapping, method).__doc__.strip()
            assert self.MODE_MAPPING_NOTE in doc, "%s docstring must carry the spec Note verbatim" % method
        assert "A None value is a no-op and does not overwrite an existing modeMapping." in ModeInterfaceMapping.setModeMapping.__doc__.strip()


class TestVariableAndParameterInterfaceMappingSpecContract:
    CLASS_NOTE = "Defines the mapping of VariableDataPrototypes or ParameterDataPrototypes in context of two different SenderReceiverInterfaces, NvDataInterfaces or ParameterInterfaces."
    DATA_MAPPING_NOTE = "Defines the mapping of two particular VariableDataPrototypes or ParameterDataPrototypes with unequal names and/or unequal semantic (resolution or range) in context of two different SenderReceiverInterfaces, NvDataInterfaces or ParameterInterfaces Stereotypes: atpSplitable Tags: atp.Splitkey=dataMapping"

    def _make(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        return VariableAndParameterInterfaceMapping(ar_root, "vapim")

    def test_initialization(self):
        """Test VariableAndParameterInterfaceMapping initialization defaults (Table 4.21, single `*` aggr)"""
        mapping = self._make()
        assert mapping is not None
        assert mapping.getDataMappings() == []

    def test_base_shape(self):
        """VariableAndParameterInterfaceMapping shall derive from PortInterfaceMapping (Table 4.21 Base row, most-derived provided base)"""
        mapping = self._make()
        assert isinstance(mapping, PortInterfaceMapping)
        assert isinstance(mapping, Referrable)
        assert isinstance(mapping, MultilanguageReferrable)
        assert isinstance(mapping, Identifiable)
        assert isinstance(mapping, AtpBlueprint)
        assert isinstance(mapping, ARObject)

    def test_add_get_data_mappings(self):
        """Test dataMappings list round-trip, chaining and None no-op (Table 4.21 dataMapping, `*` aggr)"""
        mapping = self._make()
        assert mapping.getDataMappings() == []
        item = DataPrototypeMapping()
        assert mapping.addDataMapping(item) is mapping
        assert mapping.getDataMappings() == [item]
        mapping.addDataMapping(None)
        assert mapping.getDataMappings() == [item]

    def test_accessor_annotations(self):
        """Accessors shall carry List[...]/Optional[...] hints; adder shall chain VariableAndParameterInterfaceMapping (Table 4.21 mults)"""
        add_hints = get_type_hints(VariableAndParameterInterfaceMapping.addDataMapping)
        assert add_hints["value"] == Optional[DataPrototypeMapping]
        assert add_hints["return"] == VariableAndParameterInterfaceMapping
        get_hints = get_type_hints(VariableAndParameterInterfaceMapping.getDataMappings)
        assert get_hints["return"] == List[DataPrototypeMapping]

    def test_spec_note(self):
        """Test the Table 4.21 class note and per-attribute note (verbatim from the markdown, mid-word splits de-split per the XSD doc wording)"""
        class_doc = VariableAndParameterInterfaceMapping.__doc__.strip()
        assert self.CLASS_NOTE in class_doc
        assert VariableAndParameterInterfaceMapping.__init__.__doc__ is None
        init_source = inspect.getsource(VariableAndParameterInterfaceMapping.__init__)
        assert self.DATA_MAPPING_NOTE in init_source
        for method in ("getDataMappings", "addDataMapping"):
            doc = getattr(VariableAndParameterInterfaceMapping, method).__doc__.strip()
            assert self.DATA_MAPPING_NOTE in doc, "%s docstring must carry the spec Note verbatim" % method
        assert "A None value is a no-op and does not append anything." in VariableAndParameterInterfaceMapping.addDataMapping.__doc__.strip()


class TestPortInterfaceSpecSync:
    """Spec-sync pins for the abstract PortInterface base (CP_TPS_SoftwareComponentTemplate Table 3.18, p.87)."""

    IS_SERVICE_NOTE = (
        "This flag is set if the PortInterface is to be used for communication between an "
        "• ApplicationSwComponentType or • ServiceProxySwComponentType or • SensorActuatorSwComponentType or "
        "• ComplexDeviceDriverSwComponentType • ServiceSwComponentType • EcuAbstractionSwComponentType and a "
        "ServiceSwComponentType (namely an AUTOSAR Service) located on the same ECU. Otherwise the flag is not set. "
        "Stereotypes: atpVariation Tags: vh.latestBindingTime=blueprintDerivationTime "
        "This Attribute is only used by the AUTOSAR Classic Platform."
    )
    SERVICE_KIND_NOTE = "This attribute provides further details about the nature of the applied service. This Attribute is only used by the AUTOSAR Classic Platform."
    CLASS_NOTE = "Abstract base class for an interface that is either provided or required by a port of a software component."

    def test_class_docstring_matches_spec_note(self):
        assert PortInterface.__doc__.strip() == self.CLASS_NOTE

    def test_base_is_most_derived_arelement_branch(self):
        assert issubclass(PortInterface, ARElement)
        assert AtpType not in PortInterface.__mro__

    def test_field_annotations_match_spec_multiplicity(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        pi = TriggerInterface(ar_root, "PI")
        assert pi.isService is None
        assert pi.serviceKind is None

    def test_accessor_annotations(self):
        import typing

        assert typing.get_type_hints(PortInterface.getIsService)["return"] == Optional[Boolean]
        assert typing.get_type_hints(PortInterface.setIsService)["value"] == Optional[Boolean]
        assert typing.get_type_hints(PortInterface.setIsService)["return"] == PortInterface
        assert typing.get_type_hints(PortInterface.getServiceKind)["return"] == Optional[ServiceProviderEnum]
        assert typing.get_type_hints(PortInterface.setServiceKind)["value"] == Optional[ServiceProviderEnum]
        assert typing.get_type_hints(PortInterface.setServiceKind)["return"] == PortInterface

    def test_docstrings_are_spec_notes_verbatim(self):
        assert PortInterface.__init__.__doc__ is None
        assert PortInterface.getIsService.__doc__.strip() == self.IS_SERVICE_NOTE
        assert self.IS_SERVICE_NOTE in PortInterface.setIsService.__doc__.strip()
        assert "A None value is a no-op and does not overwrite an existing isService." in PortInterface.setIsService.__doc__.strip()
        assert PortInterface.getServiceKind.__doc__.strip() == self.SERVICE_KIND_NOTE
        assert self.SERVICE_KIND_NOTE in PortInterface.setServiceKind.__doc__.strip()
        assert "A None value is a no-op and does not overwrite an existing serviceKind." in PortInterface.setServiceKind.__doc__.strip()

    def test_init_member_comments_are_spec_notes_verbatim(self):
        init_source = inspect.getsource(PortInterface.__init__)
        assert self.IS_SERVICE_NOTE in init_source
        assert self.SERVICE_KIND_NOTE in init_source


class TestClientServerInterfaceSpecSync:
    """Spec-sync pins for ClientServerInterface (CP_TPS_SoftwareComponentTemplate Table 4.6, p.101)."""

    CLASS_NOTE = "A client/server interface declares a number of operations that can be invoked on a server by a client."
    OPERATION_NOTE = "ClientServerOperation(s) of this ClientServerInterface."
    POSSIBLE_ERROR_NOTE = "Application errors that are defined as part of this interface."

    def test_class_docstring_matches_spec_note(self):
        assert ClientServerInterface.__doc__.strip() == self.CLASS_NOTE

    def test_base_is_port_interface(self):
        assert issubclass(ClientServerInterface, PortInterface)

    def test_initialization_defaults(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        cs = ClientServerInterface(ar_root, "CS")
        assert cs.getOperations() == []
        assert cs.getPossibleErrors() == []

    def test_create_operation_appends_and_duplicate_returns_existing(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        cs = ClientServerInterface(ar_root, "CS")
        operation = cs.createOperation("Op")
        assert isinstance(operation, ClientServerOperation)
        assert operation.parent is cs
        assert cs.getOperations() == [operation]
        assert cs.createOperation("Op") is operation
        assert len(cs.getOperations()) == 1

    def test_create_application_error_appends_and_duplicate_returns_existing(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        cs = ClientServerInterface(ar_root, "CS")
        error = cs.createApplicationError("E1")
        assert isinstance(error, ApplicationError)
        assert error.parent is cs
        assert cs.getPossibleErrors() == [error]
        assert cs.createApplicationError("E1") is error
        assert len(cs.getPossibleErrors()) == 1

    def test_accessor_annotations(self):
        import typing

        assert typing.get_type_hints(ClientServerInterface.createOperation)["short_name"] is str
        assert typing.get_type_hints(ClientServerInterface.createOperation)["return"] == ClientServerOperation
        assert typing.get_type_hints(ClientServerInterface.getOperations)["return"] == List[ClientServerOperation]
        assert typing.get_type_hints(ClientServerInterface.createApplicationError)["return"] == ApplicationError
        assert typing.get_type_hints(ClientServerInterface.getPossibleErrors)["return"] == List[ApplicationError]

    def test_docstrings_are_spec_notes_verbatim(self):
        assert ClientServerInterface.__init__.__doc__ is None
        for method in ("createOperation", "getOperations"):
            assert getattr(ClientServerInterface, method).__doc__.strip() == self.OPERATION_NOTE, method
        for method in ("createApplicationError", "getPossibleErrors"):
            assert getattr(ClientServerInterface, method).__doc__.strip() == self.POSSIBLE_ERROR_NOTE, method

    def test_init_member_comments_are_spec_notes_verbatim(self):
        init_source = inspect.getsource(ClientServerInterface.__init__)
        assert self.OPERATION_NOTE in init_source
        assert self.POSSIBLE_ERROR_NOTE in init_source
        assert "Stereotypes" not in init_source


class TestClientServerOperationSpecSync:
    """Spec-sync pins for ClientServerOperation (CP_TPS_SoftwareComponentTemplate Table 4.7, p.102)."""

    CLASS_NOTE = "An operation declared within the scope of a client/server interface."
    ARGUMENT_NOTE = "An argument of this ClientServerOperation"
    DIAG_NOTE_PREFIX = "This attribute shall only be used in the implementation of diagnostic routines"
    POSSIBLE_ERROR_NOTE = "Possible errors that may by raised by the referring operation."

    def test_class_docstring_matches_spec_note(self):
        assert ClientServerOperation.__doc__.strip() == self.CLASS_NOTE

    def test_base_is_atp_structure_element_and_vp_capable(self):
        assert issubclass(ClientServerOperation, AtpStructureElement)
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable

        assert issubclass(ClientServerOperation, VariationPointCapable)

    def test_initialization_defaults(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        operation = ClientServerOperation(ar_root, "Op")
        assert operation.getArguments() == []
        assert operation.getDiagArgIntegrity() is None
        assert operation.getPossibleErrorRefs() == []

    def test_create_argument_data_prototype_appends_and_duplicate_returns_existing(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        operation = ClientServerOperation(ar_root, "Op")
        argument = operation.createArgumentDataPrototype("Arg")
        assert isinstance(argument, ArgumentDataPrototype)
        assert argument.parent is operation
        assert operation.getArguments() == [argument]
        assert operation.createArgumentDataPrototype("Arg") is argument
        assert len(operation.getArguments()) == 1

    def test_get_set_diag_arg_integrity(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        operation = ClientServerOperation(ar_root, "Op")
        value = Boolean()
        value.setValue("true")
        assert operation.setDiagArgIntegrity(value) is operation
        assert operation.getDiagArgIntegrity() is value
        operation.setDiagArgIntegrity(None)
        assert operation.getDiagArgIntegrity() is value

    def test_add_possible_error_ref(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        operation = ClientServerOperation(ar_root, "Op")
        ref = RefType()
        ref.setValue("/Pkg/CSI/E1")
        assert operation.addPossibleErrorRef(ref) is operation
        assert operation.getPossibleErrorRefs() == [ref]
        operation.addPossibleErrorRef(None)
        assert operation.getPossibleErrorRefs() == [ref]

    def test_accessor_annotations(self):
        import typing

        assert typing.get_type_hints(ClientServerOperation.createArgumentDataPrototype)["return"] == ArgumentDataPrototype
        assert typing.get_type_hints(ClientServerOperation.getArguments)["return"] == List[ArgumentDataPrototype]
        assert typing.get_type_hints(ClientServerOperation.getDiagArgIntegrity)["return"] == Optional[Boolean]
        assert typing.get_type_hints(ClientServerOperation.setDiagArgIntegrity)["value"] == Optional[Boolean]
        assert typing.get_type_hints(ClientServerOperation.addPossibleErrorRef)["value"] == Optional[RefType]
        assert typing.get_type_hints(ClientServerOperation.getPossibleErrorRefs)["return"] == List[RefType]

    def test_docstrings_are_spec_notes_verbatim(self):
        assert ClientServerOperation.__init__.__doc__ is None
        for method in ("createArgumentDataPrototype", "getArguments"):
            assert getattr(ClientServerOperation, method).__doc__.strip() == self.ARGUMENT_NOTE, method
        assert self.DIAG_NOTE_PREFIX in ClientServerOperation.getDiagArgIntegrity.__doc__.strip()
        assert "A None value is a no-op and does not overwrite an existing diagArgIntegrity." in ClientServerOperation.setDiagArgIntegrity.__doc__.strip()
        for method in ("addPossibleErrorRef", "getPossibleErrorRefs"):
            assert getattr(ClientServerOperation, method).__doc__.strip().startswith(self.POSSIBLE_ERROR_NOTE), method

    def test_init_member_comments_are_spec_notes_verbatim(self):
        init_source = inspect.getsource(ClientServerOperation.__init__)
        assert self.ARGUMENT_NOTE in init_source
        assert self.POSSIBLE_ERROR_NOTE in init_source
        assert "Stereotypes" not in init_source
        assert "Tags" not in init_source


class TestArgumentDataPrototypeSpecSync:
    """Spec-sync pins for ArgumentDataPrototype (CP_TPS_SoftwareComponentTemplate Table 4.8, p.103)."""

    CLASS_NOTE = "An argument of an operation, much like a data element, but also carries direction information and is owned by a particular ClientServerOperation."
    DIRECTION_NOTE = "This attribute specifies the direction of the argument prototype."
    POLICY_NOTE = "This defines how the argument type of the servers RunnableEntity is implemented. If the attribute is not defined this has the same semantics as if the attribute is set to the value useArgumentType for primitive arguments and structures."

    def test_class_docstring_matches_spec_note(self):
        assert ArgumentDataPrototype.__doc__.strip() == self.CLASS_NOTE

    def test_base_is_autosar_data_prototype_and_vp_capable(self):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import AutosarDataPrototype

        assert issubclass(ArgumentDataPrototype, AutosarDataPrototype)
        assert issubclass(ArgumentDataPrototype, VariationPointCapable)

    def test_initialization_defaults(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        prototype = ArgumentDataPrototype(ar_root, "Arg")
        assert prototype.getDirection() is None
        assert prototype.getServerArgumentImplPolicy() is None

    def test_get_set_direction(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        prototype = ArgumentDataPrototype(ar_root, "Arg")
        direction = ArgumentDirectionEnum().setValue(ArgumentDirectionEnum.INOUT)
        assert prototype.setDirection(direction) is prototype
        assert prototype.getDirection() is direction
        assert prototype.getDirection().getValue() == ArgumentDirectionEnum.INOUT
        prototype.setDirection(None)
        assert prototype.getDirection() is direction

    def test_get_set_server_argument_impl_policy(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        prototype = ArgumentDataPrototype(ar_root, "Arg")
        policy = ServerArgumentImplPolicyEnum().setValue(ServerArgumentImplPolicyEnum.USE_ARGUMENT_TYPE)
        assert prototype.setServerArgumentImplPolicy(policy) is prototype
        assert prototype.getServerArgumentImplPolicy() is policy
        assert prototype.getServerArgumentImplPolicy().getValue() == ServerArgumentImplPolicyEnum.USE_ARGUMENT_TYPE
        prototype.setServerArgumentImplPolicy(None)
        assert prototype.getServerArgumentImplPolicy() is policy

    def test_accessor_annotations(self):
        import typing

        assert typing.get_type_hints(ArgumentDataPrototype.getDirection)["return"] == Optional[ArgumentDirectionEnum]
        assert typing.get_type_hints(ArgumentDataPrototype.setDirection)["value"] == Optional[ArgumentDirectionEnum]
        assert typing.get_type_hints(ArgumentDataPrototype.setDirection)["return"] == ArgumentDataPrototype
        assert typing.get_type_hints(ArgumentDataPrototype.getServerArgumentImplPolicy)["return"] == Optional[ServerArgumentImplPolicyEnum]
        assert typing.get_type_hints(ArgumentDataPrototype.setServerArgumentImplPolicy)["value"] == Optional[ServerArgumentImplPolicyEnum]

    def test_docstrings_are_spec_notes_verbatim(self):
        assert ArgumentDataPrototype.__init__.__doc__ is None
        assert ArgumentDataPrototype.getDirection.__doc__.strip() == self.DIRECTION_NOTE
        assert self.DIRECTION_NOTE in ArgumentDataPrototype.setDirection.__doc__.strip()
        assert "A None value is a no-op and does not overwrite an existing direction." in ArgumentDataPrototype.setDirection.__doc__.strip()
        assert ArgumentDataPrototype.getServerArgumentImplPolicy.__doc__.strip() == self.POLICY_NOTE
        assert self.POLICY_NOTE in ArgumentDataPrototype.setServerArgumentImplPolicy.__doc__.strip()
        assert "A None value is a no-op and does not overwrite an existing serverArgumentImplPolicy." in ArgumentDataPrototype.setServerArgumentImplPolicy.__doc__.strip()

    def test_init_member_comments_are_spec_notes_verbatim(self):
        init_source = inspect.getsource(ArgumentDataPrototype.__init__)
        assert self.DIRECTION_NOTE in init_source
        assert self.POLICY_NOTE in init_source


class TestServerArgumentImplPolicyEnumSpecSync:
    """Spec-sync pins for ServerArgumentImplPolicyEnum (CP_TPS_SoftwareComponentTemplate Table 4.10, p.105)."""

    def test_literals_match_spec_table_exactly(self):
        """Union of R4.3.1 and R23-11: useArgumentType (0), useArrayBaseType (1), useVoid (2)"""
        assert ServerArgumentImplPolicyEnum.USE_ARGUMENT_TYPE == "USE-ARGUMENT-TYPE"
        assert ServerArgumentImplPolicyEnum.USE_ARRAY_BASE_TYPE == "USE-ARRAY-BASE-TYPE"
        assert ServerArgumentImplPolicyEnum.USE_VOID == "USE-VOID"

    def test_enum_values_in_spec_display_order(self):
        enum = ServerArgumentImplPolicyEnum()
        assert enum.getEnumValues() == (
            ServerArgumentImplPolicyEnum.USE_ARGUMENT_TYPE,
            ServerArgumentImplPolicyEnum.USE_ARRAY_BASE_TYPE,
            ServerArgumentImplPolicyEnum.USE_VOID,
        )
        assert enum.enumValues == (ServerArgumentImplPolicyEnum.USE_ARGUMENT_TYPE, ServerArgumentImplPolicyEnum.USE_ARRAY_BASE_TYPE, ServerArgumentImplPolicyEnum.USE_VOID)

    def test_no_extra_members(self):
        members = {name for name, value in vars(ServerArgumentImplPolicyEnum).items() if name.isupper()}
        assert members == {"USE_ARGUMENT_TYPE", "USE_ARRAY_BASE_TYPE", "USE_VOID"}

    def test_instantiation_set_value(self):
        enum = ServerArgumentImplPolicyEnum()
        result = enum.setValue(ServerArgumentImplPolicyEnum.USE_VOID)
        assert result is enum
        assert enum.getValue() == ServerArgumentImplPolicyEnum.USE_VOID

    def test_class_docstring_matches_spec_note(self):
        assert ServerArgumentImplPolicyEnum.__doc__.strip() == "This defines how the argument type of the servers RunnableEntity is implemented."

    def test_literal_comments_carry_spec_descriptions(self):
        import inspect

        source = inspect.getsource(ServerArgumentImplPolicyEnum)
        assert "The argument type of the RunnableEntity is derived from the AutosarDataType of the Argument Prototype. Tags: atp.EnumerationLiteralIndex=0" in source
        assert (
            "The argument type of the RunnableEntity is derived from the AutosarDataType of the elements of the array that corresponds to the ArgumentPrototype. This represents the base type of the array in C. Tags: atp.EnumerationLiteralIndex=1"
            in source
        )
        assert "The argument type of the RunnableEntity is void. Tags: atp.EnumerationLiteralIndex=2" in source


class TestApplicationErrorSpecSync:
    """Spec-sync pins for ApplicationError (CP_TPS_SoftwareComponentTemplate Table 4.11, p.108)."""

    CLASS_NOTE = "This is a user-defined error that is associated with an element of an AUTOSAR interface. It is specific for the particular functionality or service provided by the AUTOSAR software component."
    ERROR_CODE_NOTE = "The RTE generator is forced to assign this value to the corresponding error symbol. Note that for error codes certain ranges are predefined (see RTE specification)."

    def test_class_docstring_matches_spec_note(self):
        assert ApplicationError.__doc__.strip() == self.CLASS_NOTE

    def test_base_is_identifiable(self):
        assert issubclass(ApplicationError, Identifiable)

    def test_initialization_default(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        error = ApplicationError(ar_root, "E1")
        assert error.getErrorCode() is None

    def test_get_set_error_code(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        error = ApplicationError(ar_root, "E1")
        code = Integer()
        code.setValue("42")
        assert error.setErrorCode(code) is error
        assert error.getErrorCode() is code
        assert error.getErrorCode().getValue() == 42
        error.setErrorCode(None)
        assert error.getErrorCode() is code

    def test_accessor_annotations(self):
        import typing

        assert typing.get_type_hints(ApplicationError.getErrorCode)["return"] == Optional[Integer]
        assert typing.get_type_hints(ApplicationError.setErrorCode)["value"] == Optional[Integer]
        assert typing.get_type_hints(ApplicationError.setErrorCode)["return"] == ApplicationError

    def test_docstrings_are_spec_notes_verbatim(self):
        assert ApplicationError.__init__.__doc__ is None
        assert ApplicationError.getErrorCode.__doc__.strip() == self.ERROR_CODE_NOTE
        assert self.ERROR_CODE_NOTE in ApplicationError.setErrorCode.__doc__.strip()
        assert "A None value is a no-op and does not overwrite an existing error code." in ApplicationError.setErrorCode.__doc__.strip()

    def test_init_member_comment_is_spec_note_verbatim(self):
        init_source = inspect.getsource(ApplicationError.__init__)
        assert self.ERROR_CODE_NOTE in init_source
