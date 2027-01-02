"""
This module contains comprehensive tests for the PortInterface module in SWComponentTemplate.
Tests cover all classes and methods in the __init__.py file to achieve 100% test coverage.
"""

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.AbstractStructure import AtpClassifier, AtpType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable, Referrable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ARLiteral, Integer, RefType
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import SymbolProps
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
    InvalidationPolicy,
    MetaDataItem,
    MetaDataItemSet,
    ModeDeclarationMapping,
    ModeDeclarationMappingSet,
    ModeInterfaceMapping,
    ModeSwitchInterface,
    NvDataInterface,
    ParameterInterface,
    PortInterface,
    PortInterfaceMapping,
    PortInterfaceMappingSet,
    SenderReceiverInterface,
    ServerArgumentImplPolicyEnum,
    TextTableMapping,
    TriggerInterface,
    TriggerInterfaceMapping,
    VariableAndParameterInterfaceMapping,
)


class TestPortInterface:
    """Test class for PortInterface abstract class."""

    def test_port_interface_initialization(self):
        """Test PortInterface initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        with pytest.raises(TypeError):
            PortInterface(ar_root, "TestPortInterface")

    def test_r26_11_spec_provenance_and_verbatim_docstrings(self):
        import inspect

        class_note = "Abstract base class for an interface that is either provided or required by a port of a software component."
        is_service_note = (
            "This flag is set if the PortInterface is to be used for communication between an "
            "• ApplicationSwComponentType or • ServiceProxySwComponentType or • SensorActuatorSwComponentType or "
            "• ComplexDeviceDriverSwComponentType • ServiceSwComponentType • EcuAbstractionSwComponentType and a "
            "ServiceSwComponentType (namely an AUTOSAR Service) located on the same ECU. Otherwise the flag is not set. "
            "Stereotypes: atpVariation Tags: vh.latestBindingTime=blueprintDerivationTime "
            "This Attribute is only used by the AUTOSAR Classic Platform."
        )
        service_kind_note = "This attribute provides further details about the nature of the applied service. This Attribute is only used by the AUTOSAR Classic Platform."
        namespace_note = (
            "This represents the SymbolProps used for the definition of a hierarchical namespace applicable for the "
            "generation of code artifacts out of the definition of a ServiceInterface. "
            "This Attribute is only used by the AUTOSAR Adaptive Platform."
        )
        src = inspect.getsource(PortInterface)

        assert inspect.cleandoc(PortInterface.__doc__ or "") == class_note
        assert "# Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.1, p.88" in src
        assert "# Spec: AUTOSAR_AP_TPS_ManifestSpecification.pdf, Table 4.7, p.164" in src
        assert "# Releases: R2.0 - R26-11" in src
        for note in (is_service_note, service_kind_note, namespace_note):
            assert "# " + note in src
        assert inspect.cleandoc(PortInterface.getIsService.__doc__ or "") == is_service_note
        assert inspect.cleandoc(PortInterface.getServiceKind.__doc__ or "") == service_kind_note
        assert inspect.cleandoc(PortInterface.getNamespaces.__doc__ or "") == namespace_note
        assert inspect.cleandoc(PortInterface.createNamespace.__doc__ or "") == namespace_note
        assert inspect.cleandoc(PortInterface.getNamespace.__doc__ or "") == namespace_note
        assert inspect.cleandoc(PortInterface.setIsService.__doc__ or "") == is_service_note + " A None value is a no-op and does not overwrite an existing isService."
        assert inspect.cleandoc(PortInterface.setServiceKind.__doc__ or "") == service_kind_note + " A None value is a no-op and does not overwrite an existing serviceKind."

    def test_namespace_accessors(self):
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        interface = NvDataInterface(ar_root, "NsIf")
        assert interface.getNamespaces() == []
        first = interface.createNamespace("ns1")
        assert isinstance(first, SymbolProps)
        assert first.parent is interface
        assert interface.getNamespaces() == [first]
        assert interface.getNamespace("ns1") is first
        assert interface.createNamespace("ns1") is first
        assert len(interface.getNamespaces()) == 1
        second = interface.createNamespace("ns2")
        assert interface.getNamespaces() == [first, second]

    def test_namespace_field_is_annotated_list(self):
        import typing

        assert typing.get_type_hints(PortInterface.getNamespaces)["return"] == typing.List[SymbolProps]
        assert typing.get_type_hints(PortInterface.createNamespace)["short_name"] is str
        assert typing.get_type_hints(PortInterface.createNamespace)["return"] is SymbolProps
        assert typing.get_type_hints(PortInterface.getNamespace)["return"] is SymbolProps

    def test_heritage_direct_base_is_arelement(self):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement

        assert PortInterface.__mro__[1] is ARElement
        assert issubclass(PortInterface, ARElement)
        assert AtpType not in PortInterface.__mro__


class TestDataInterface:
    """Test class for DataInterface abstract class."""

    def test_data_interface_initialization(self):
        """Test DataInterface initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        with pytest.raises(TypeError):
            DataInterface(ar_root, "TestDataInterface")

    def test_data_interface_matches_spec(self):
        """DataInterface is an abstract PortInterface shell with no own members."""
        assert DataInterface.__mro__[1] is PortInterface
        assert DataInterface.__doc__ == (
            "The purpose of this meta-class is to act as an abstract base class for subclasses " "that share the semantics of being concerned about data (as opposed to e.g. operations)."
        )
        assert {name for name in DataInterface.__dict__ if not name.startswith("_")} == set()

    def test_r26_11_spec_provenance(self):
        import inspect

        src = inspect.getsource(DataInterface)
        assert "# Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.2, p.88" in src
        assert "# Releases: R4.0.3 - R26-11" in src
        assert "# [x] __init__ [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11" in src


class TestNvDataInterface:
    """Test class for NvDataInterface class."""

    def test_nv_data_interface_initialization(self):
        """Test NvDataInterface initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        nv_interface = NvDataInterface(ar_root, "TestNvDataInterface")

        assert nv_interface.parent == ar_root
        assert nv_interface.shortName == "TestNvDataInterface"
        assert nv_interface.isService is None
        assert nv_interface.serviceKind is None
        assert nv_interface.getNvDatas() == []

        # Test nvDatas methods
        var_data = nv_interface.createNvData("TestVarData")
        assert var_data in nv_interface.getNvDatas()
        assert nv_interface.getNvData("TestVarData") == var_data
        assert nv_interface.createNvData("TestVarData") is var_data
        assert len(nv_interface.getNvDatas()) == 1

    def test_r26_11_spec_provenance_and_verbatim_docstrings(self):
        import inspect

        spec_note = "A non volatile data interface declares a number of VariableDataPrototype s to be exchanged between non volatile block components and atomic software components. Tags: atp.recommendedPackage=PortInterfaces"
        nv_data_note = "The VariableDataPrototype of this nv data interface. Tags: atp.Splitkey=nvData, nvData.shortName"
        src = inspect.getsource(NvDataInterface)

        assert inspect.cleandoc(NvDataInterface.__doc__ or "") == spec_note
        assert "# Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 11.5, p.696" in src
        assert "# Releases: R3.2.2 - R26-11" in src
        assert "# [x] __init__" in src and "R26-11" in src
        assert "# " + nv_data_note in src
        for accessor in (NvDataInterface.getNvDatas, NvDataInterface.createNvData, NvDataInterface.getNvData):
            assert inspect.cleandoc(accessor.__doc__ or "") == nv_data_note


class TestParameterInterface:
    """Test class for ParameterInterface class."""

    def test_parameter_interface_initialization(self):
        """Test ParameterInterface initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        param_interface = ParameterInterface(ar_root, "TestParameterInterface")

        assert param_interface.parent == ar_root
        assert param_interface.shortName == "TestParameterInterface"
        assert param_interface.isService is None
        assert param_interface.serviceKind is None
        assert param_interface.parameters == []

        # Test parameters methods
        param_data = param_interface.createParameterDataPrototype("TestParamData")
        assert param_data is not None
        assert param_data.shortName == "TestParamData"
        assert param_data in param_interface.getParameters()
        assert param_interface.createParameterDataPrototype("TestParamData") is param_data
        assert len(param_interface.getParameters()) == 1

    def test_r26_11_spec_provenance_and_verbatim_docstrings(self):
        import inspect

        spec_note = "A parameter interface declares a number of parameter and characteristic values to be exchanged between parameter components and software components. Tags: atp.recommendedPackage=PortInterfaces"
        parameter_note = "The ParameterDataPrototype of this ParameterInterface. Tags: atp.Splitkey=parameter, parameter.shortName"
        src = inspect.getsource(ParameterInterface)

        assert inspect.cleandoc(ParameterInterface.__doc__ or "") == spec_note
        assert "# Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 2.2, p.44" in src
        assert "# Releases: R4.0.3 - R26-11" in src
        assert "# [x] __init__" in src and "R26-11" in src
        assert "# " + parameter_note in src
        assert inspect.cleandoc(ParameterInterface.getParameters.__doc__ or "") == parameter_note
        assert inspect.cleandoc(ParameterInterface.createParameterDataPrototype.__doc__ or "") == parameter_note


class TestInvalidationPolicy:
    """Test class for InvalidationPolicy class."""

    def test_invalidation_policy_initialization(self):
        """Test InvalidationPolicy initialization and methods."""
        policy = InvalidationPolicy()

        assert policy.dataElementRef is None
        assert policy.handleInvalid is None

        # Test dataElementRef methods
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

        ref = RefType()
        ref.setValue("/Data/Element/Ref")
        policy.setDataElementRef(ref)
        assert policy.getDataElementRef() == ref

        # Test handleInvalid methods
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ARLiteral

        handle = ARLiteral()
        handle.setValue("test_handle")
        policy.setHandleInvalid(handle)
        assert policy.getHandleInvalid() == handle

    def test_set_data_element_ref_none_is_noop(self):
        policy = InvalidationPolicy()
        ref = RefType()
        ref.setValue("/Data/Element/Ref")
        policy.setDataElementRef(ref)
        policy.setDataElementRef(None)
        assert policy.getDataElementRef() == ref

    def test_set_handle_invalid_none_is_noop(self):
        policy = InvalidationPolicy()
        handle = ARLiteral()
        handle.setValue("test_handle")
        policy.setHandleInvalid(handle)
        policy.setHandleInvalid(None)
        assert policy.getHandleInvalid() == handle

    def test_setters_return_self_for_chaining(self):
        policy = InvalidationPolicy()
        ref = RefType()
        ref.setValue("/Data/Element/Ref")
        handle = ARLiteral()
        handle.setValue("test_handle")
        assert policy.setDataElementRef(ref) is policy
        assert policy.setHandleInvalid(handle) is policy

    def test_class_docstring_matches_spec_note(self):
        expected = (
            "Specifies whether the component can actively invalidate a particular dataElement. "
            "If no invalidationPolicy points to a dataElement this is considered to yield the identical "
            "result as if the handleInvalid attribute was set to dontInvalidate."
        )
        assert InvalidationPolicy.__doc__ == expected

    def test_r26_11_spec_provenance_and_verbatim_docstrings(self):
        import inspect

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Communication import HandleInvalidEnum

        data_element_note = "Reference to the dataElement for which the InvalidationPolicy applies. Tags: atp.Splitkey=dataElement"
        handle_invalid_note = "This attribute controls how invalidation is applied to the dataElement."
        src = inspect.getsource(InvalidationPolicy)

        assert "# Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.5, p.97" in src
        assert "# Releases: R4.0.3 - R26-11" in src
        assert "# " + data_element_note in src
        assert "# " + handle_invalid_note in src
        for accessor, note in (
            (InvalidationPolicy.getDataElementRef, data_element_note),
            (InvalidationPolicy.setDataElementRef, data_element_note),
            (InvalidationPolicy.getHandleInvalid, handle_invalid_note),
            (InvalidationPolicy.setHandleInvalid, handle_invalid_note),
        ):
            assert inspect.cleandoc(accessor.__doc__ or "") == note or inspect.cleandoc(accessor.__doc__ or "").startswith(note + " A None value is a no-op")

        policy = InvalidationPolicy()
        ref = RefType()
        ref.setValue("/Data/Element/Ref")
        handle = HandleInvalidEnum()
        handle.setValue(HandleInvalidEnum.DONT_INVALIDATE)
        assert policy.setDataElementRef(ref).setHandleInvalid(handle) is policy
        assert policy.getDataElementRef() is ref
        assert policy.getHandleInvalid() is handle


class TestMetaDataItem:
    """Test class for MetaDataItem class."""

    def test_meta_data_item_initialization(self):
        """Test MetaDataItem initialization and methods."""
        item = MetaDataItem()

        assert item.length is None
        assert item.metaDataItemType is None

        # Test length methods
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger

        length = PositiveInteger()
        length.setValue(10)
        item.setLength(length)
        assert item.getLength() == length

        # Test metaDataItemType methods
        from armodel.models.M2.AUTOSARTemplates.CommonStructure import TextValueSpecification

        text_spec = TextValueSpecification()
        item.setMetaDataItemType(text_spec)
        assert item.getMetaDataItemType() == text_spec


class TestMetaDataItemSet:
    """Test class for MetaDataItemSet class."""

    def test_meta_data_item_set_initialization(self):
        """Test MetaDataItemSet initialization and methods."""
        item_set = MetaDataItemSet()

        assert item_set.dataElementRefs == []
        assert item_set.metaDataItems == []

        # Test dataElementRefs methods
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

        ref = RefType()
        ref.setValue("/Data/Element/Ref")
        item_set.addDataElementRef(ref)
        assert ref in item_set.getDataElementRefs()

        # Test metaDataItems methods
        meta_item = MetaDataItem()
        item_set.addMetaDataItem(meta_item)
        assert meta_item in item_set.getMetaDataItems()


class TestSenderReceiverInterface:
    """Test class for SenderReceiverInterface class."""

    def test_sender_receiver_interface_initialization(self):
        """Test SenderReceiverInterface initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        sr_interface = SenderReceiverInterface(ar_root, "TestSenderReceiverInterface")

        assert sr_interface.parent == ar_root
        assert sr_interface.shortName == "TestSenderReceiverInterface"
        assert sr_interface.isService is None
        assert sr_interface.serviceKind is None
        assert sr_interface.invalidationPolicies == []
        assert sr_interface.metaDataItemSets == []

        # Test invalidationPolicies methods
        policy = InvalidationPolicy()
        sr_interface.addInvalidationPolicy(policy)
        assert policy in sr_interface.getInvalidationPolicies()

        # Test metaDataItemSets methods
        meta_set = MetaDataItemSet()
        sr_interface.addMetaDataItemSet(meta_set)
        assert meta_set in sr_interface.getMetaDataItemSets()

        # Test dataElement methods
        data_element = sr_interface.createDataElement("TestDataElement")
        assert data_element is not None
        assert data_element.shortName == "TestDataElement"
        assert data_element in sr_interface.getDataElements()

        # Test invalidation policy creation
        policy_created = sr_interface.createInvalidationPolicy()
        assert policy_created is not None
        assert policy_created in sr_interface.getInvalidationPolicies()

    def test_r26_11_spec_provenance_and_verbatim_docstrings(self):
        import inspect

        class_note = "A sender/receiver interface declares a number of data elements to be sent and received. Tags: atp.recommendedPackage=PortInterfaces"
        data_element_note = "The data elements of this SenderReceiverInterface. Tags: atp.Splitkey=dataElement, dataElement.shortName"
        invalidation_note = "InvalidationPolicy for a particular dataElement Tags: atp.Splitkey=invalidationPolicy"
        metadata_note = "This aggregation defines fixed sets of meta-data items associated with dataElement s of the enclosing SenderReceiverInterface Tags: atp.Splitkey=metaDataItemSet"
        src = inspect.getsource(SenderReceiverInterface)

        assert inspect.cleandoc(SenderReceiverInterface.__doc__ or "") == class_note
        assert "# Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.4, p.94" in src
        assert "# Releases: R2.0 - R26-11" in src
        for note in (data_element_note, invalidation_note, metadata_note):
            assert "# " + note in src
        for accessor, note in (
            (SenderReceiverInterface.createDataElement, data_element_note),
            (SenderReceiverInterface.getDataElements, data_element_note),
            (SenderReceiverInterface.getDataElement, data_element_note),
            (SenderReceiverInterface.addInvalidationPolicy, invalidation_note),
            (SenderReceiverInterface.createInvalidationPolicy, invalidation_note),
            (SenderReceiverInterface.getInvalidationPolicies, invalidation_note),
            (SenderReceiverInterface.getMetaDataItemSets, metadata_note),
        ):
            assert inspect.cleandoc(accessor.__doc__ or "") == note or inspect.cleandoc(accessor.__doc__ or "").startswith(note + " A None value is a no-op")
        assert inspect.cleandoc(SenderReceiverInterface.addMetaDataItemSet.__doc__ or "").startswith(metadata_note + " A None value is a no-op")


class TestServerArgumentImplPolicyEnum:
    """Test class for ServerArgumentImplPolicyEnum class."""

    def test_server_argument_impl_policy_enum_initialization(self):
        """Test ServerArgumentImplPolicyEnum initialization."""
        enum = ServerArgumentImplPolicyEnum()

        assert enum.getEnumValues() == ("USE-ARGUMENT-TYPE", "USE-ARRAY-BASE-TYPE", "USE-VOID")

        arg_type_enum = ServerArgumentImplPolicyEnum()
        arg_type_enum.setValue(ServerArgumentImplPolicyEnum.USE_ARGUMENT_TYPE)
        assert arg_type_enum.getValue() == ServerArgumentImplPolicyEnum.USE_ARGUMENT_TYPE

        void_enum = ServerArgumentImplPolicyEnum()
        void_enum.setValue(ServerArgumentImplPolicyEnum.USE_VOID)
        assert void_enum.getValue() == ServerArgumentImplPolicyEnum.USE_VOID


class TestArgumentDataPrototype:
    """Test class for ArgumentDataPrototype class."""

    def test_argument_data_prototype_initialization(self):
        """Test ArgumentDataPrototype initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        arg_proto = ArgumentDataPrototype(ar_root, "TestArgumentDataPrototype")

        assert arg_proto.parent == ar_root
        assert arg_proto.shortName == "TestArgumentDataPrototype"
        assert arg_proto.direction is None
        assert arg_proto.serverArgumentImplPolicy is None

        # Test direction methods
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ArgumentDirectionEnum

        direction = ArgumentDirectionEnum()
        direction.setValue("IN")
        arg_proto.setDirection(direction)
        assert arg_proto.getDirection() == direction

        # Test serverArgumentImplPolicy methods
        policy = ServerArgumentImplPolicyEnum()
        policy.setValue(ServerArgumentImplPolicyEnum.USE_ARGUMENT_TYPE)
        arg_proto.setServerArgumentImplPolicy(policy)
        assert arg_proto.getServerArgumentImplPolicy() == policy


class TestApplicationError:
    """Test class for ApplicationError class."""

    def test_application_error_initialization(self):
        """Test ApplicationError initialization."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        app_error = ApplicationError(ar_root, "TestApplicationError")

        assert app_error.parent == ar_root
        assert app_error.shortName == "TestApplicationError"
        assert app_error.getErrorCode() is None

    def test_application_error_get_set_error_code(self):
        """Test errorCode getter and setter with round-trip and None no-op."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        app_error = ApplicationError(ar_root, "TestApplicationError")

        error_code = Integer()
        error_code.setValue("42")
        result = app_error.setErrorCode(error_code)
        assert result is app_error
        assert app_error.getErrorCode() == error_code

        app_error.setErrorCode(None)
        assert app_error.getErrorCode() == error_code


class TestClientServerOperation:
    """Test class for ClientServerOperation class."""

    def test_client_server_operation_initialization(self):
        """Test ClientServerOperation initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        operation = ClientServerOperation(ar_root, "TestClientServerOperation")

        assert operation.parent == ar_root
        assert operation.shortName == "TestClientServerOperation"
        assert operation.arguments == []
        assert operation.possibleErrorRefs == []

        # Test arguments methods
        arg_proto = operation.createArgumentDataPrototype("TestArg")
        assert arg_proto is not None
        assert arg_proto in operation.getArguments()

        # Test possibleErrorRefs methods
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

        ref = RefType()
        ref.setValue("/Error/Ref")
        operation.addPossibleErrorRef(ref)
        assert ref in operation.getPossibleErrorRefs()


class TestClientServerInterface:
    """Test class for ClientServerInterface class."""

    def test_client_server_interface_initialization(self):
        """Test ClientServerInterface initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        cs_interface = ClientServerInterface(ar_root, "TestClientServerInterface")

        assert cs_interface.parent == ar_root
        assert cs_interface.shortName == "TestClientServerInterface"
        assert cs_interface.isService is None
        assert cs_interface.serviceKind is None

        # Test operation methods
        operation = cs_interface.createOperation("TestOperation")
        assert operation is not None
        assert operation.shortName == "TestOperation"
        assert operation in cs_interface.getOperations()

        # Test application error methods
        app_error = cs_interface.createApplicationError("TestAppError")
        assert app_error is not None
        assert app_error.shortName == "TestAppError"
        assert app_error in cs_interface.getPossibleErrors()


class TestTriggerInterface:
    """Test class for TriggerInterface class."""

    def test_trigger_interface_initialization(self):
        """Test TriggerInterface initialization."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        trigger_interface = TriggerInterface(ar_root, "TestTriggerInterface")

        assert trigger_interface.parent == ar_root
        assert trigger_interface.shortName == "TestTriggerInterface"
        assert trigger_interface.isService is None
        assert trigger_interface.serviceKind is None
        assert trigger_interface.getTriggers() == []

    def test_r26_11_spec_provenance_and_verbatim_docstrings(self):
        import inspect

        class_note = "A trigger interface declares a number of triggers that can be sent by an trigger source. Tags: atp.recommendedPackage=PortInterfaces"
        trigger_note = "The Trigger of this trigger interface. Tags: atp.Splitkey=trigger, trigger.shortName"
        src = inspect.getsource(TriggerInterface)

        assert inspect.cleandoc(TriggerInterface.__doc__ or "") == class_note
        assert "# Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.15, p.109" in src
        assert "# Releases: R4.0.3 - R26-11" in src
        assert "# " + trigger_note in src
        for accessor in (TriggerInterface.createTrigger, TriggerInterface.getTriggers):
            assert inspect.cleandoc(accessor.__doc__ or "") == trigger_note

        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        trigger_interface = TriggerInterface(ar_root, "TestTriggerInterface")
        trigger = trigger_interface.createTrigger("T1")
        assert trigger_interface.getTriggers() == [trigger]
        assert trigger_interface.createTrigger("T1") is trigger


class TestModeSwitchInterface:
    """Test class for ModeSwitchInterface class."""

    def test_mode_switch_interface_initialization(self):
        """Test ModeSwitchInterface initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        mode_interface = ModeSwitchInterface(ar_root, "TestModeSwitchInterface")

        assert mode_interface.parent == ar_root
        assert mode_interface.shortName == "TestModeSwitchInterface"
        assert mode_interface.isService is None
        assert mode_interface.serviceKind is None
        assert mode_interface.getModeGroup() is None

    def test_mode_switch_interface_create_mode_group(self):
        """Test createModeGroup creates the single modeGroup and returns it."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        mode_interface = ModeSwitchInterface(ar_root, "TestModeSwitchInterface")

        mode_group = mode_interface.createModeGroup("TestModeGroup")
        assert mode_group is not None
        assert mode_group.shortName == "TestModeGroup"
        assert mode_interface.getModeGroup() is mode_group

    def test_mode_switch_interface_create_mode_group_duplicate(self):
        """Test createModeGroup returns the existing prototype for a duplicate short name."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        mode_interface = ModeSwitchInterface(ar_root, "TestModeSwitchInterface")

        mode_group = mode_interface.createModeGroup("TestModeGroup")
        assert mode_interface.createModeGroup("TestModeGroup") is mode_group


class TestPortInterfaceMapping:
    """Test class for PortInterfaceMapping abstract class."""

    def test_port_interface_mapping_initialization(self):
        """Test PortInterfaceMapping initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        with pytest.raises(TypeError):
            PortInterfaceMapping(ar_root, "TestPortInterfaceMapping")


class TestClientServerApplicationErrorMapping:
    """Test class for ClientServerApplicationErrorMapping class."""

    def test_client_server_application_error_mapping_initialization(self):
        """Test ClientServerApplicationErrorMapping initialization and methods."""
        error_mapping = ClientServerApplicationErrorMapping()

        assert error_mapping.firstApplicationErrorRef is None
        assert error_mapping.secondApplicationErrorRef is None

        # Test firstApplicationErrorRef methods
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

        first_ref = RefType()
        first_ref.setValue("/First/Error/Ref")
        error_mapping.setFirstApplicationErrorRef(first_ref)
        assert error_mapping.getFirstApplicationErrorRef() == first_ref

        # Test secondApplicationErrorRef methods
        second_ref = RefType()
        second_ref.setValue("/Second/Error/Ref")
        error_mapping.setSecondApplicationErrorRef(second_ref)
        assert error_mapping.getSecondApplicationErrorRef() == second_ref


class TestClientServerOperationMapping:
    """Test class for ClientServerOperationMapping class."""

    def test_client_server_operation_mapping_initialization(self):
        """Test ClientServerOperationMapping initialization and methods."""
        op_mapping = ClientServerOperationMapping()

        assert op_mapping.argumentMappings == []
        assert op_mapping.firstOperationRef is None
        assert op_mapping.firstToSecondDataTransformationRef is None
        assert op_mapping.secondOperationRef is None

        # Test argumentMappings methods
        data_mapping = DataPrototypeMapping()
        op_mapping.addArgumentMapping(data_mapping)
        assert data_mapping in op_mapping.getArgumentMappings()

        # Test firstOperationRef methods
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

        first_ref = RefType()
        first_ref.setValue("/First/Op/Ref")
        op_mapping.setFirstOperationRef(first_ref)
        assert op_mapping.getFirstOperationRef() == first_ref

        # Test firstToSecondDataTransformationRef methods
        transform_ref = RefType()
        transform_ref.setValue("/Transform/Ref")
        op_mapping.setFirstToSecondDataTransformationRef(transform_ref)
        assert op_mapping.getFirstToSecondDataTransformationRef() == transform_ref

        # Test secondOperationRef methods
        second_ref = RefType()
        second_ref.setValue("/Second/Op/Ref")
        op_mapping.setSecondOperationRef(second_ref)
        assert op_mapping.getSecondOperationRef() == second_ref


class TestDataPrototypeMapping:
    """Test class for DataPrototypeMapping class."""

    def test_data_prototype_mapping_initialization(self):
        """Test DataPrototypeMapping initialization and methods."""
        data_mapping = DataPrototypeMapping()

        assert data_mapping.firstDataPrototypeRef is None
        assert data_mapping.firstToSecondDataTransformationRef is None
        assert data_mapping.secondDataPrototypeRef is None
        assert data_mapping.secondToFirstDataTransformationRef is None
        assert data_mapping.subElementMappings == []
        assert data_mapping.textTableMappings == []

        # Test firstDataPrototypeRef methods
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

        first_ref = RefType()
        first_ref.setValue("/First/Data/Ref")
        data_mapping.setFirstDataPrototypeRef(first_ref)
        assert data_mapping.getFirstDataPrototypeRef() == first_ref

        # Test firstToSecondDataTransformationRef methods
        transform_ref = RefType()
        transform_ref.setValue("/Transform/Ref")
        data_mapping.setFirstToSecondDataTransformationRef(transform_ref)
        assert data_mapping.getFirstToSecondDataTransformationRef() == transform_ref

        # Test secondDataPrototypeRef methods
        second_ref = RefType()
        second_ref.setValue("/Second/Data/Ref")
        data_mapping.setSecondDataPrototypeRef(second_ref)
        assert data_mapping.getSecondDataPrototypeRef() == second_ref

        # Test secondToFirstDataTransformationRef methods
        second_transform_ref = RefType()
        second_transform_ref.setValue("/Second/Transform/Ref")
        data_mapping.setSecondToFirstDataTransformationRef(second_transform_ref)
        assert data_mapping.getSecondToFirstDataTransformationRef() == second_transform_ref

        # Test subElementMappings methods
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import SubElementMapping

        sub_element = SubElementMapping()
        data_mapping.addSubElementMapping(sub_element)
        assert data_mapping.getSubElementMappings() == [sub_element]

        # Test textTableMappings methods
        text_table_mapping = TextTableMapping()
        data_mapping.addTextTableMapping(text_table_mapping)
        assert text_table_mapping in data_mapping.getTextTableMappings()


class TestClientServerInterfaceMapping:
    """Test class for ClientServerInterfaceMapping class."""

    def test_client_server_interface_mapping_initialization(self):
        """Test ClientServerInterfaceMapping initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        cs_mapping = ClientServerInterfaceMapping(ar_root, "TestClientServerInterfaceMapping")

        assert cs_mapping.parent == ar_root
        assert cs_mapping.shortName == "TestClientServerInterfaceMapping"
        assert cs_mapping.errorMappings == []
        assert cs_mapping.operationMappings == []

        # Test errorMappings methods
        error_mapping = ClientServerApplicationErrorMapping()
        cs_mapping.addErrorMapping(error_mapping)
        assert error_mapping in cs_mapping.getErrorMappings()

        # Test operationMappings methods
        op_mapping = ClientServerOperationMapping()
        cs_mapping.addOperationMapping(op_mapping)
        assert op_mapping in cs_mapping.getOperationMappings()


class TestVariableAndParameterInterfaceMapping:
    """Test class for VariableAndParameterInterfaceMapping class."""

    def test_variable_and_parameter_interface_mapping_initialization(self):
        """Test VariableAndParameterInterfaceMapping initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        vp_mapping = VariableAndParameterInterfaceMapping(ar_root, "TestVariableAndParameterInterfaceMapping")

        assert vp_mapping.parent == ar_root
        assert vp_mapping.shortName == "TestVariableAndParameterInterfaceMapping"
        assert vp_mapping.dataMappings == []

        # Test dataMappings methods
        data_mapping = DataPrototypeMapping()
        vp_mapping.addDataMapping(data_mapping)
        assert data_mapping in vp_mapping.getDataMappings()


class TestModeInterfaceMapping:
    """Test class for ModeInterfaceMapping class."""

    def test_mode_interface_mapping_initialization(self):
        """Test ModeInterfaceMapping initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        mode_mapping = ModeInterfaceMapping(ar_root, "TestModeInterfaceMapping")

        assert mode_mapping.parent == ar_root
        assert mode_mapping.shortName == "TestModeInterfaceMapping"
        assert mode_mapping.modeMapping is None

        # Test modeMapping methods
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ModeDeclaration import ModeDeclarationGroupPrototypeMapping

        mode_group_mapping = ModeDeclarationGroupPrototypeMapping()
        mode_mapping.setModeMapping(mode_group_mapping)
        assert mode_mapping.getModeMapping() == mode_group_mapping


class TestTriggerInterfaceMapping:
    """Test class for TriggerInterfaceMapping class."""

    def test_trigger_interface_mapping_initialization(self):
        """Test TriggerInterfaceMapping initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        trigger_mapping = TriggerInterfaceMapping(ar_root, "TestTriggerInterfaceMapping")

        assert trigger_mapping.parent == ar_root
        assert trigger_mapping.shortName == "TestTriggerInterfaceMapping"
        assert trigger_mapping.triggerMappings == []

        # Test triggerMapping methods
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.TriggerDeclaration import TriggerMapping

        trigger_map = TriggerMapping()
        trigger_mapping.addTriggerMapping(trigger_map)
        assert trigger_map in trigger_mapping.getTriggerMappings()


class TestModeDeclarationMapping:
    """Test class for ModeDeclarationMapping class."""

    def test_mode_declaration_mapping_initialization(self):
        """Test ModeDeclarationMapping initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        mode_decl_mapping = ModeDeclarationMapping(ar_root, "TestModeDeclarationMapping")

        assert mode_decl_mapping.parent == ar_root
        assert mode_decl_mapping.shortName == "TestModeDeclarationMapping"
        assert mode_decl_mapping.firstModeRefs == []
        assert mode_decl_mapping.secondModeRef is None

        # Test firstModeRefs methods
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

        first_ref = RefType()
        first_ref.setValue("/First/Mode/Ref")
        mode_decl_mapping.addFirstModeRef(first_ref)
        assert first_ref in mode_decl_mapping.getFirstModeRefs()

        # Test secondModeRef methods
        second_ref = RefType()
        second_ref.setValue("/Second/Mode/Ref")
        mode_decl_mapping.setSecondModeRef(second_ref)
        assert second_ref == mode_decl_mapping.getSecondModeRef()


class TestModeDeclarationMappingSet:
    """Test class for ModeDeclarationMappingSet class (Table 4.28, p.132)."""

    SPEC_NOTE = "This meta-class implements a container for ModeDeclarationGroupMappings"

    def test_mode_declaration_mapping_set_concrete(self):
        """ModeDeclarationMappingSet is concrete (Table 4.28 header) — instantiable."""
        mode_decl_mapping_set = ModeDeclarationMappingSet(AUTOSAR.getInstance(), "mapping_set")

        assert isinstance(mode_decl_mapping_set, ModeDeclarationMappingSet)

    def test_mode_declaration_mapping_set_heritage(self):
        """Most-derived direct base is AtpType (Table 4.28 Base chain)."""
        mode_decl_mapping_set = ModeDeclarationMappingSet(AUTOSAR.getInstance(), "mapping_set")

        assert type(mode_decl_mapping_set).__bases__ == (AtpType,)
        for ancestor in (AtpType, AtpClassifier, Identifiable, Referrable, ARObject):
            assert isinstance(mode_decl_mapping_set, ancestor)

    def test_mode_declaration_mapping_set_class_docstring_verbatim(self):
        """Class docstring must be the spec Note verbatim (Table 4.28)."""
        assert ModeDeclarationMappingSet.__doc__.strip() == self.SPEC_NOTE

    def test_mode_declaration_mapping_set_initialization(self):
        """Test ModeDeclarationMappingSet initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        mode_decl_mapping_set = ModeDeclarationMappingSet(ar_root, "TestModeDeclarationMappingSet")

        assert mode_decl_mapping_set.parent == ar_root
        assert mode_decl_mapping_set.getShortName() == "TestModeDeclarationMappingSet"
        assert mode_decl_mapping_set.modeDeclarationMappings == []

        # Test modeDeclarationMappings methods
        mode_decl_mapping = mode_decl_mapping_set.createModeDeclarationMapping("TestModeDeclMapping")
        assert mode_decl_mapping is not None
        assert mode_decl_mapping.shortName == "TestModeDeclMapping"
        assert mode_decl_mapping in mode_decl_mapping_set.getModeDeclarationMappings()

    def test_mode_declaration_mapping_set_create_duplicate_protection(self):
        """createModeDeclarationMapping is duplicate-protected — same short name returns the same instance."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        mode_decl_mapping_set = ModeDeclarationMappingSet(ar_root, "TestModeDeclarationMappingSet")

        first = mode_decl_mapping_set.createModeDeclarationMapping("TestModeDeclMapping")
        second = mode_decl_mapping_set.createModeDeclarationMapping("TestModeDeclMapping")

        assert second is first
        assert len(mode_decl_mapping_set.getModeDeclarationMappings()) == 1


class TestPortInterfaceMappingSet:
    """Test class for PortInterfaceMappingSet class."""

    def test_port_interface_mapping_set_initialization(self):
        """Test PortInterfaceMappingSet initialization and methods."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        mapping_set = PortInterfaceMappingSet(ar_root, "TestPortInterfaceMappingSet")

        assert mapping_set.parent == ar_root
        assert mapping_set.shortName == "TestPortInterfaceMappingSet"
        assert mapping_set.portInterfaceMappings == []

        # Test various mapping creation methods
        vp_mapping = mapping_set.createVariableAndParameterInterfaceMapping("TestVPMapping")
        assert vp_mapping is not None
        assert vp_mapping.shortName == "TestVPMapping"
        assert vp_mapping in mapping_set.getPortInterfaceMappings()

        cs_mapping = mapping_set.createClientServerInterfaceMapping("TestCSMapping")
        assert cs_mapping is not None
        assert cs_mapping.shortName == "TestCSMapping"
        assert cs_mapping in mapping_set.getPortInterfaceMappings()

        mode_mapping = mapping_set.createModeInterfaceMapping("TestModeMapping")
        assert mode_mapping is not None
        assert mode_mapping.shortName == "TestModeMapping"
        assert mode_mapping in mapping_set.getPortInterfaceMappings()

        trigger_mapping = mapping_set.createTriggerInterfaceMapping("TestTriggerMapping")
        assert trigger_mapping is not None
        assert trigger_mapping.shortName == "TestTriggerMapping"
        assert trigger_mapping in mapping_set.getPortInterfaceMappings()


class TestTextTableMapping:
    """Test class for TextTableMapping class."""

    def test_text_table_mapping_initialization(self):
        """Test TextTableMapping initialization and methods."""
        text_mapping = TextTableMapping()

        assert text_mapping.bitfieldTextTableMaskFirst is None
        assert text_mapping.bitfieldTextTableMaskSecond is None
        assert text_mapping.identicalMapping is None
        assert text_mapping.mappingDirection is None
        assert text_mapping.valuePairs == []

        # Test bitfieldTextTableMaskFirst methods
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger

        mask_first = PositiveInteger()
        mask_first.setValue(0xFF)
        text_mapping.setBitfieldTextTableMaskFirst(mask_first)
        assert text_mapping.getBitfieldTextTableMaskFirst() == mask_first

        # Test bitfieldTextTableMaskSecond methods
        mask_second = PositiveInteger()
        mask_second.setValue(0xF0)
        text_mapping.setBitfieldTextTableMaskSecond(mask_second)
        assert text_mapping.getBitfieldTextTableMaskSecond() == mask_second

        # Test identicalMapping methods
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean

        identical = Boolean()
        identical.setValue(True)
        text_mapping.setIdenticalMapping(identical)
        assert text_mapping.getIdenticalMapping() == identical

        # Test mappingDirection methods
        direction = "test_direction"
        text_mapping.setMappingDirection(direction)
        assert text_mapping.getMappingDirection() == direction

        # Test valuePairs methods
        value_pair = "test_value_pair"
        text_mapping.addValuePair(value_pair)
        assert value_pair in text_mapping.getValuePairs()
