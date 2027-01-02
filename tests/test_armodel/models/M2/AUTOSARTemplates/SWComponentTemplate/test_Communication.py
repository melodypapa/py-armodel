"""
This module contains comprehensive tests for the Communication module in SWComponentTemplate.
Tests cover all classes and methods in the Communication.py file to achieve 100% test coverage.
"""

import inspect
from typing import List, Optional

import pytest

from armodel.models.M2.AUTOSARTemplates.CommonStructure import TextValueSpecification
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Filter import DataFilter
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Describable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, CategoryString, PositiveInteger, RefType, TimeValue
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Communication import (
    ClientComSpec,
    CompositeNetworkRepresentation,
    HandleInvalidEnum,
    HandleOutOfRangeEnum,
    HandleOutOfRangeStatusEnum,
    HandleTimeoutEnum,
    ModeSwitchedAckRequest,
    ModeSwitchReceiverComSpec,
    ModeSwitchSenderComSpec,
    NonqueuedReceiverComSpec,
    NonqueuedSenderComSpec,
    NvProvideComSpec,
    NvRequireComSpec,
    ParameterProvideComSpec,
    ParameterRequireComSpec,
    PPortComSpec,
    QueuedReceiverComSpec,
    QueuedSenderComSpec,
    ReceiverComSpec,
    ReceptionComSpecProps,
    RPortComSpec,
    SenderComSpec,
    ServerComSpec,
    TransformationComSpecProps,
    TransmissionAcknowledgementRequest,
    TransmissionComSpecProps,
    TransmissionModeDefinitionEnum,
    UserDefinedTransformationComSpecProps,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface.InstanceRefs import ApplicationCompositeElementInPortInterfaceInstanceRef
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import EndToEndTransformationComSpecProps
from armodel.models.M2.MSR.AsamHdo.AdminData import AdminData
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultiLanguageOverviewParagraph


class TestHandleInvalidEnum:
    """Test class for HandleInvalidEnum class."""

    def test_handle_invalid_enum_initialization(self):
        """Test HandleInvalidEnum initialization and values."""
        enum = HandleInvalidEnum()
        assert enum.DONT_INVALIDATE == "DONT-INVALIDATE"
        assert enum.EXTERNAL_REPLACEMENT == "EXTERNAL-REPLACEMENT"
        assert enum.KEEP == "KEEP"
        assert enum.REPLACE == "REPLACE"
        assert enum.getEnumValues() == (
            HandleInvalidEnum.DONT_INVALIDATE,
            HandleInvalidEnum.EXTERNAL_REPLACEMENT,
            HandleInvalidEnum.KEEP,
            HandleInvalidEnum.REPLACE,
        )

    def test_handle_invalid_enum_spec_note(self):
        """Test the R26-11 Table 4.6 class note."""
        assert HandleInvalidEnum.__doc__.strip() == "Strategies of handling the reception of invalidValue."

    def test_r26_11_spec_provenance_and_verbatim_literal_comments(self):
        import inspect

        src = inspect.getsource(HandleInvalidEnum)
        assert "# Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.6, p.97" in src
        assert "# Releases: 4.0.3 - R26-11" in src
        assert "# [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11" in src

        provenance = (
            "# AUTOSAR releases: R22-11, R23-11, R26-11 (active PDF literal); 3.0.7, 3.1.5, 3.2.1-R26-11 XSD (active).",
            "# AUTOSAR releases: R22-11, R23-11, R26-11 (active PDF literal); 4.2.1-R26-11 XSD (active).",
            "# AUTOSAR releases: R22-11, R23-11, R26-11 (active PDF literal); 2.1.18-R26-11 XSD (active).",
            "# AUTOSAR releases: R22-11, R23-11, R26-11 (active PDF literal); 2.1.18-R26-11 XSD (active).",
        )
        descriptions = (
            "# Invalidation is switched off. Tags: atp.EnumerationLiteralIndex=0",
            "# Replace a received invalidValue. The replacement value is sourced from the aggregation in the role replaceWith. Tags: atp.EnumerationLiteralIndex=1",
            "# The application software is supposed to handle signal invalidation on RTE API level either by Data ReceiveErrorEvent or check of error code on read access. Tags: atp.EnumerationLiteralIndex=2",
            "# Replace a received invalidValue. The replacement value is specified by the initValue. Tags: atp.EnumerationLiteralIndex=3",
        )
        for prov, desc in zip(provenance, descriptions):
            assert prov in src
            assert desc in src


class TestPPortComSpec:
    """Test class for PPortComSpec abstract class (Table 4.58)."""

    def test_spec_note_is_verbatim(self):
        """Class docstring must be the Table 4.58 Note copied verbatim."""
        assert (
            PPortComSpec.__doc__.strip()
            == "Communication attributes of a provided PortPrototype. This class will contain attributes that are valid for all kinds of provide ports, independent of client-server or sender-receiver communication patterns."
        )

    def test_pport_com_spec_abstract(self):
        """Test that PPortComSpec is an abstract class that raises NotImplementedError when instantiated."""
        with pytest.raises(TypeError):
            PPortComSpec()

    def test_concrete_subclass_is_instantiable(self):
        """A concrete subclass (Base = ARObject, no own attributes) instantiates cleanly."""
        com_spec = ServerComSpec()
        assert isinstance(com_spec, PPortComSpec)
        assert isinstance(com_spec, ARObject)


class TestRPortComSpec:
    """Test class for RPortComSpec abstract class (Table 4.59)."""

    def test_spec_note_is_verbatim(self):
        """Class docstring must be the Table 4.59 Note copied verbatim."""
        assert (
            RPortComSpec.__doc__.strip()
            == "Communication attributes of a required PortPrototype. This class will contain attributes that are valid for all kinds of require-ports, independent of client-server or sender-receiver communication patterns."
        )

    def test_rport_com_spec_abstract(self):
        """Test that RPortComSpec is an abstract class that raises NotImplementedError when instantiated."""
        with pytest.raises(TypeError):
            RPortComSpec()

    def test_concrete_subclass_is_instantiable(self):
        """A concrete subclass (Base = ARObject, no own attributes) instantiates cleanly."""
        com_spec = ClientComSpec()
        assert isinstance(com_spec, RPortComSpec)
        assert isinstance(com_spec, ARObject)


class TestCompositeNetworkRepresentation:
    """Test class for CompositeNetworkRepresentation class (Table 4.74)."""

    def test_spec_notes_are_verbatim(self):
        """Class and member docstrings must be the Table 4.74 Notes copied verbatim."""
        assert CompositeNetworkRepresentation.__doc__.strip() == "This meta-class is used to define the network representation of leaf elements of composite application data types."
        leaf_element_note = "This represents that leaf element of an application composite data type. " "InstanceRef implemented by: ApplicationCompositeElementInPortInterfaceInstanceRef"
        assert CompositeNetworkRepresentation.getLeafElementIRef.__doc__.strip() == leaf_element_note
        assert CompositeNetworkRepresentation.setLeafElementIRef.__doc__.strip() == leaf_element_note + ". A None value is a no-op and does not overwrite an existing leafElementIRef."
        network_representation_note = (
            "The SwDataDefProps owned by the CompositeNetworkRepresentation are used to define the network representation " "of the leaf element of an ApplicationCompositeDataType."
        )
        assert CompositeNetworkRepresentation.getNetworkRepresentation.__doc__.strip() == network_representation_note
        assert (
            CompositeNetworkRepresentation.setNetworkRepresentation.__doc__.strip()
            == network_representation_note + " A None value is a no-op and does not overwrite an existing networkRepresentation."
        )

    def test_base_and_inheritance_shape(self):
        """Spec Base = ARObject — Python base is ARObject; setter return annotations resolve to the class (PEP 563 bare names, Rule 0003)."""
        assert issubclass(CompositeNetworkRepresentation, ARObject)
        for name in ("setLeafElementIRef", "setNetworkRepresentation"):
            assert CompositeNetworkRepresentation.__dict__[name].__annotations__["return"] == "CompositeNetworkRepresentation"

    def test_initialization_defaults(self):
        representation = CompositeNetworkRepresentation()
        assert representation.leafElementIRef is None
        assert representation.networkRepresentation is None
        assert representation.getLeafElementIRef() is None
        assert representation.getNetworkRepresentation() is None

    def test_get_set_leaf_element_iref(self):
        representation = CompositeNetworkRepresentation()
        iref = ApplicationCompositeElementInPortInterfaceInstanceRef()
        root_ref = RefType()
        root_ref.setValue("/Composite/Root")
        iref.setRootDataPrototypeRef(root_ref)
        target_ref = RefType()
        target_ref.setValue("/Composite/Leaf")
        iref.setTargetDataPrototypeRef(target_ref)
        result = representation.setLeafElementIRef(iref)
        assert result is representation
        assert representation.getLeafElementIRef() is iref
        assert representation.getLeafElementIRef().getRootDataPrototypeRef().getValue() == "/Composite/Root"
        assert representation.getLeafElementIRef().getTargetDataPrototypeRef().getValue() == "/Composite/Leaf"
        representation.setLeafElementIRef(None)
        assert representation.getLeafElementIRef() is iref

    def test_get_set_network_representation(self):
        representation = CompositeNetworkRepresentation()
        value = SwDataDefProps()
        result = representation.setNetworkRepresentation(value)
        assert result is representation
        assert representation.getNetworkRepresentation() is value
        representation.setNetworkRepresentation(None)
        assert representation.getNetworkRepresentation() is value


class TestTransmissionAcknowledgementRequest:
    """Test class for TransmissionAcknowledgementRequest class (Table 4.71)."""

    def test_spec_note_is_verbatim(self):
        """Class docstring must be the Table 4.71 Note copied verbatim with the class-level constraint appended."""
        note = "Requests transmission acknowledgement that data has been sent successfully. Success/failure is reported via a SendPoint of a RunnableEntity."
        constraint = "[constr_1892] Existence of attribute TransmissionAcknowledgementRequest . timeout: For each TransmissionAcknowledgementRequest, attribute timeout shall exist at the time when the contract phase generation is executed. ()"
        assert inspect.cleandoc(TransmissionAcknowledgementRequest.__doc__) == inspect.cleandoc(note + "\n\n    " + constraint)
        timeout_note = "Number of seconds before an error is reported or in case of allowed redundancy, the value is sent again."
        assert TransmissionAcknowledgementRequest.getTimeout.__doc__.strip() == timeout_note
        assert TransmissionAcknowledgementRequest.setTimeout.__doc__.strip() == timeout_note + " A None value is a no-op and does not overwrite an existing timeout."

    def test_base_and_inheritance_shape(self):
        """Base = ARObject (Table 4.71); the class is concrete and instantiable."""
        request = TransmissionAcknowledgementRequest()
        assert isinstance(request, ARObject)

    def test_initialization(self):
        """Test TransmissionAcknowledgementRequest field defaults."""
        request = TransmissionAcknowledgementRequest()
        assert request.timeout is None
        assert request.getTimeout() is None

    def test_get_set_timeout(self):
        """Test setTimeout returns self, value round-trips, None is a no-op."""
        request = TransmissionAcknowledgementRequest()
        timeout = TimeValue()
        timeout.setValue("0.5")
        assert request.setTimeout(timeout) is request
        assert request.getTimeout() is timeout
        request.setTimeout(None)
        assert request.getTimeout() is timeout


class TestSenderComSpec:
    """Test class for SenderComSpec abstract class (base accessors via NonqueuedSenderComSpec)."""

    def test_spec_notes_are_verbatim(self):
        """Class and accessor docstrings must be the Table 4.67 Notes copied verbatim."""
        assert SenderComSpec.__doc__.strip() == "Communication attributes for a sender port (PPortPrototype typed by SenderReceiverInterface)."
        add_note = "This represents a CompositeNetworkRepresentation defined in the context of a SenderComSpec. Stereotypes: atpSplitable Tags: atp.Splitkey=compositeNetworkRepresentation"
        assert SenderComSpec.addCompositeNetworkRepresentation.__doc__.strip() == add_note + " A None value is a no-op and does not append anything."
        assert SenderComSpec.getCompositeNetworkRepresentations.__doc__.strip() == add_note
        data_element_note = "Data element these quality of service attributes apply to."
        assert SenderComSpec.getDataElementRef.__doc__.strip() == data_element_note
        assert SenderComSpec.setDataElementRef.__doc__.strip() == data_element_note + " A None value is a no-op and does not overwrite an existing dataElementRef."
        handle_out_of_range_note = "This attribute controls how out-of-range values shall be dealt with."
        assert SenderComSpec.getHandleOutOfRange.__doc__.strip() == handle_out_of_range_note
        assert SenderComSpec.setHandleOutOfRange.__doc__.strip() == handle_out_of_range_note + " A None value is a no-op and does not overwrite an existing handleOutOfRange."
        network_representation_note = (
            "A networkRepresentation is used to define how the data Element is mapped to a communication bus. Stereotypes: atpSplitable Tags: atp.Splitkey=networkRepresentation"
        )
        assert SenderComSpec.getNetworkRepresentation.__doc__.strip() == network_representation_note
        assert SenderComSpec.setNetworkRepresentation.__doc__.strip() == network_representation_note + " A None value is a no-op and does not overwrite an existing networkRepresentation."
        acknowledge_note = "Requested transmission acknowledgement for data element."
        assert SenderComSpec.getTransmissionAcknowledge.__doc__.strip() == acknowledge_note
        assert SenderComSpec.setTransmissionAcknowledge.__doc__.strip() == acknowledge_note + " A None value is a no-op and does not overwrite an existing transmissionAcknowledge."
        transmission_props_note = "This aggregation represents the definition transmission props in the context of the enclosing SenderComSpec."
        assert SenderComSpec.getTransmissionProps.__doc__.strip() == transmission_props_note
        assert SenderComSpec.setTransmissionProps.__doc__.strip() == transmission_props_note + " A None value is a no-op and does not overwrite an existing transmissionProps."
        uses_e2e_note = "This indicates whether the corresponding dataElement shall be transmitted using end-to-end protection. Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime"
        assert SenderComSpec.getUsesEndToEndProtection.__doc__.strip() == uses_e2e_note
        assert SenderComSpec.setUsesEndToEndProtection.__doc__.strip() == uses_e2e_note + " A None value is a no-op and does not overwrite an existing usesEndToEndProtection."

    def test_sender_com_spec_abstract(self):
        """Test that SenderComSpec is an abstract class that raises TypeError when instantiated."""
        with pytest.raises(TypeError):
            SenderComSpec()

    def test_sender_com_spec_base_properties(self):
        """Test all SenderComSpec base accessors through a concrete subclass."""
        sender = NonqueuedSenderComSpec()
        assert sender.compositeNetworkRepresentations == []
        assert sender.dataElementRef is None
        assert sender.handleOutOfRange is None
        assert sender.networkRepresentation is None
        assert sender.transmissionAcknowledge is None
        assert sender.transmissionProps is None
        assert sender.usesEndToEndProtection is None

        from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps

        representation = CompositeNetworkRepresentation()
        assert sender.addCompositeNetworkRepresentation(representation) is sender
        assert sender.getCompositeNetworkRepresentations() == [representation]
        sender.addCompositeNetworkRepresentation(None)
        assert len(sender.getCompositeNetworkRepresentations()) == 1

        ref = RefType()
        ref.setValue("/if/DataElement")
        assert sender.setDataElementRef(ref) is sender
        assert sender.getDataElementRef() is ref
        sender.setDataElementRef(None)
        assert sender.getDataElementRef() is ref

        handle_out_of_range = HandleOutOfRangeEnum().setValue(HandleOutOfRangeEnum.NONE)
        assert sender.setHandleOutOfRange(handle_out_of_range) is sender
        assert sender.getHandleOutOfRange() is handle_out_of_range
        sender.setHandleOutOfRange(None)
        assert sender.getHandleOutOfRange() is handle_out_of_range

        network_representation = SwDataDefProps()
        assert sender.setNetworkRepresentation(network_representation) is sender
        assert sender.getNetworkRepresentation() is network_representation
        sender.setNetworkRepresentation(None)
        assert sender.getNetworkRepresentation() is network_representation

        acknowledge = TransmissionAcknowledgementRequest()
        assert sender.setTransmissionAcknowledge(acknowledge) is sender
        assert sender.getTransmissionAcknowledge() is acknowledge
        sender.setTransmissionAcknowledge(None)
        assert sender.getTransmissionAcknowledge() is acknowledge

        transmission_props = TransmissionComSpecProps()
        assert sender.setTransmissionProps(transmission_props) is sender
        assert sender.getTransmissionProps() is transmission_props
        sender.setTransmissionProps(None)
        assert sender.getTransmissionProps() is transmission_props

        uses_e2e = Boolean()
        uses_e2e.setValue(True)
        assert sender.setUsesEndToEndProtection(uses_e2e) is sender
        assert sender.getUsesEndToEndProtection() is uses_e2e
        sender.setUsesEndToEndProtection(None)
        assert sender.getUsesEndToEndProtection() is uses_e2e


class TestQueuedSenderComSpec:
    """Test class for QueuedSenderComSpec class."""

    def test_queued_sender_com_spec_initialization(self):
        """Test QueuedSenderComSpec initialization and basic methods."""
        sender = QueuedSenderComSpec()
        assert sender.compositeNetworkRepresentations == []
        assert sender.dataElementRef is None
        assert sender.networkRepresentation is None
        assert sender.handleOutOfRange is None
        assert sender.transmissionAcknowledge is None
        assert sender.usesEndToEndProtection is None

        # Test addCompositeNetworkRepresentation method to cover line 115 in Communication.py
        representation = CompositeNetworkRepresentation()
        sender.addCompositeNetworkRepresentation(representation)
        assert representation in sender.getCompositeNetworkRepresentations()

        # Test getter methods to cover lines 121, 128, 135, 142, 149
        assert sender.getDataElementRef() is None
        assert sender.getNetworkRepresentation() is None
        assert sender.getHandleOutOfRange() is None
        assert sender.getTransmissionAcknowledge() is None
        assert sender.getUsesEndToEndProtection() is None

        # Test setter methods to cover lines 124-125, 131-132, 138-139, 145-146, 152-153, 171-172
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
        from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps

        ref = RefType()
        sender.setDataElementRef(ref)
        assert sender.getDataElementRef() == ref
        assert sender == sender.setDataElementRef(ref)  # Test method chaining

        network_rep = SwDataDefProps()
        sender.setNetworkRepresentation(network_rep)
        assert sender.getNetworkRepresentation() == network_rep
        assert sender == sender.setNetworkRepresentation(network_rep)  # Test method chaining

        handle_out_of_range = HandleOutOfRangeEnum().setValue(HandleOutOfRangeEnum.SATURATE)
        sender.setHandleOutOfRange(handle_out_of_range)
        assert sender.getHandleOutOfRange() == handle_out_of_range
        assert sender == sender.setHandleOutOfRange(handle_out_of_range)  # Test method chaining

    def test_queued_sender_com_spec_spec_base(self):
        """QueuedSenderComSpec is a concrete subclass of SenderComSpec (Table 4.68 Base row)."""
        assert issubclass(QueuedSenderComSpec, SenderComSpec)
        assert issubclass(QueuedSenderComSpec, PPortComSpec)
        assert issubclass(QueuedSenderComSpec, ARObject)

        com_spec = QueuedSenderComSpec()
        assert isinstance(com_spec, QueuedSenderComSpec)
        assert isinstance(com_spec, SenderComSpec)

    def test_queued_sender_com_spec_class_docstring_note(self):
        """Class docstring is the spec Note verbatim (Table 4.68, p.179)."""
        note = 'Communication attributes specific to distribution of events (PPortPrototype, SenderReceiverInterface and dataElement carries an "event").'
        assert inspect.cleandoc(QueuedSenderComSpec.__doc__) == note

    def test_queued_sender_com_spec_init_docless(self):
        """__init__ carries no docstring (Rule 0012.2.4)."""
        assert QueuedSenderComSpec.__init__.__doc__ is None


class TestNonqueuedSenderComSpec:
    """Test class for NonqueuedSenderComSpec class (Table 4.69)."""

    def test_spec_notes_are_verbatim(self):
        """Class and accessor docstrings must be the Table 4.69 Notes copied verbatim."""
        assert NonqueuedSenderComSpec.__doc__.strip() == "Communication attributes for non-queued sender/receiver communication (sender side)"
        data_filter_note = "The applicable filter algorithm for filtering the value of the corresponding dataElement."
        assert NonqueuedSenderComSpec.getDataFilter.__doc__.strip() == data_filter_note
        assert NonqueuedSenderComSpec.setDataFilter.__doc__.strip() == data_filter_note + " A None value is a no-op and does not overwrite an existing dataFilter."
        init_value_note = "Initial value to be sent if sender component is not yet fully initialized, but receiver needs data already."
        assert NonqueuedSenderComSpec.getInitValue.__doc__.strip() == init_value_note
        assert NonqueuedSenderComSpec.setInitValue.__doc__.strip() == init_value_note + " A None value is a no-op and does not overwrite an existing initValue."

    def test_base_and_inheritance_shape(self):
        """Spec Base = ARObject + PPortComSpec + SenderComSpec — Python base is SenderComSpec (most-derived, Table 4.67); inherited members are not flattened onto the subclass; setter return annotations resolve to the class (PEP 563 bare names, Rule 0003)."""
        assert issubclass(NonqueuedSenderComSpec, SenderComSpec)
        assert issubclass(NonqueuedSenderComSpec, PPortComSpec)
        assert issubclass(NonqueuedSenderComSpec, ARObject)
        assert "dataElementRef" not in NonqueuedSenderComSpec.__dict__ and "transmissionProps" not in NonqueuedSenderComSpec.__dict__
        assert NonqueuedSenderComSpec.__dict__["setDataFilter"].__annotations__["return"] == "NonqueuedSenderComSpec"

    def test_nonqueued_sender_com_spec_initialization(self):
        """Test NonqueuedSenderComSpec initialization and methods."""
        sender = NonqueuedSenderComSpec()
        assert sender.dataFilter is None
        assert sender.initValue is None
        assert sender.compositeNetworkRepresentations == []
        assert sender.dataElementRef is None

    def test_get_set_data_filter(self):
        """Test dataFilter accessor pair and None no-op."""
        sender = NonqueuedSenderComSpec()
        data_filter = DataFilter()
        assert sender.setDataFilter(data_filter) is sender
        assert sender.getDataFilter() is data_filter
        sender.setDataFilter(None)
        assert sender.getDataFilter() is data_filter

    def test_get_set_init_value(self):
        """Test initValue accessor pair and None no-op."""
        sender = NonqueuedSenderComSpec()
        init_value = TextValueSpecification()
        assert sender.setInitValue(init_value) is sender
        assert sender.getInitValue() is init_value
        sender.setInitValue(None)
        assert sender.getInitValue() is init_value


class TestClientComSpec:
    """Test class for ClientComSpec class (Table 4.77)."""

    def test_spec_notes_are_verbatim(self):
        """Class and accessor docstrings must be the Table 4.77 Notes copied verbatim."""
        assert ClientComSpec.__doc__.strip() == "Client-specific communication attributes (RPortPrototype typed by ClientServerInterface)."
        timeout_note = "This attribute defines the maximum time interval in which the application shall expect the servers's response (time between the sending of the call invocation until the arrival of the server's response)."
        assert ClientComSpec.getEndToEndCallResponseTimeout.__doc__.strip() == timeout_note
        assert ClientComSpec.setEndToEndCallResponseTimeout.__doc__.strip() == timeout_note + " A None value is a no-op and does not overwrite an existing endToEndCallResponseTimeout."
        operation_note = "This represents the corresponding ClientServerOperation."
        assert ClientComSpec.getOperationRef.__doc__.strip() == operation_note
        assert ClientComSpec.setOperationRef.__doc__.strip() == operation_note + " A None value is a no-op and does not overwrite an existing operationRef."
        transformation_note = "This references the TransformationComSpecProps which define port-specific configuration for data transformation."
        assert ClientComSpec.addTransformationComSpecProps.__doc__.strip() == transformation_note + " A None value is a no-op and does not append anything."
        assert ClientComSpec.getTransformationComSpecProps.__doc__.strip() == transformation_note

    def test_base_and_inheritance_shape(self):
        """Base = ARObject, RPortComSpec (Table 4.77); most-derived base RPortComSpec."""
        com_spec = ClientComSpec()
        assert isinstance(com_spec, RPortComSpec)
        assert isinstance(com_spec, ARObject)

    def test_client_com_spec_initialization(self):
        """Test ClientComSpec initialization and methods."""
        client = ClientComSpec()
        assert client.endToEndCallResponseTimeout is None
        assert client.operationRef is None
        assert client.transformationComSpecProps == []

    def test_get_set_end_to_end_call_response_timeout(self):
        """Test endToEndCallResponseTimeout accessor pair and None no-op."""
        client = ClientComSpec()
        timeout = TimeValue()
        timeout.setValue("1.0")
        assert client.setEndToEndCallResponseTimeout(timeout) is client
        assert client.getEndToEndCallResponseTimeout() is timeout
        client.setEndToEndCallResponseTimeout(None)
        assert client.getEndToEndCallResponseTimeout() is timeout

    def test_get_set_operation_ref(self):
        """Test operationRef accessor pair and None no-op."""
        client = ClientComSpec()
        ref = RefType()
        ref.setValue("/Test/Operation")
        assert client.setOperationRef(ref) is client
        assert client.getOperationRef() is ref
        client.setOperationRef(None)
        assert client.getOperationRef() is ref

    def test_add_transformation_com_spec_props(self):
        """Test transformationComSpecProps add/get and None no-op."""
        client = ClientComSpec()
        props = UserDefinedTransformationComSpecProps()
        assert client.addTransformationComSpecProps(props) is client
        assert client.getTransformationComSpecProps() == [props]
        client.addTransformationComSpecProps(None)
        assert len(client.getTransformationComSpecProps()) == 1


class TestModeSwitchReceiverComSpec:
    """Test class for ModeSwitchReceiverComSpec class (Table 4.81)."""

    def test_spec_notes_are_verbatim(self):
        """Class and member docstrings must be the Table 4.81 Notes copied verbatim."""
        assert ModeSwitchReceiverComSpec.__doc__.strip() == "Communication attributes of RPortPrototypes with respect to mode communication"
        enhanced_note = 'This controls the creation of the enhanced mode API that returns information about the previous mode and the next mode. If set to "true" the enhanced mode API is supposed to be generated. For more details please refer to the SWS_RTE.'
        assert ModeSwitchReceiverComSpec.getEnhancedModeApi.__doc__.strip() == enhanced_note
        assert ModeSwitchReceiverComSpec.setEnhancedModeApi.__doc__.strip() == enhanced_note + " A None value is a no-op and does not overwrite an existing enhancedModeApi."
        mode_group_note = "ModeDeclarationGroupPrototype (of the same PortInterface) to which these communication attributes apply. [constr_1896]"
        assert ModeSwitchReceiverComSpec.getModeGroupRef.__doc__.strip() == mode_group_note
        assert ModeSwitchReceiverComSpec.setModeGroupRef.__doc__.strip() == mode_group_note + " A None value is a no-op and does not overwrite an existing modeGroupRef."
        async_note = "This attribute controls the behavior of the corresponding RPortPrototype with respect to the question whether it can deal with asynchronous mode switch requests, i.e. if set to true, the RPortPrototype is able to deal with an asynchronous mode switch request."
        assert ModeSwitchReceiverComSpec.getSupportsAsynchronousModeSwitch.__doc__.strip() == async_note
        assert ModeSwitchReceiverComSpec.setSupportsAsynchronousModeSwitch.__doc__.strip() == async_note + " A None value is a no-op and does not overwrite an existing supportsAsynchronousModeSwitch."

    def test_base_and_inheritance_shape(self):
        """Spec Base = ARObject + RPortComSpec — Python base is RPortComSpec (most-derived, Table 4.59); setter return annotations resolve to the class (PEP 563 bare names, Rule 0003)."""
        assert issubclass(ModeSwitchReceiverComSpec, RPortComSpec)
        assert issubclass(ModeSwitchReceiverComSpec, ARObject)
        assert ModeSwitchReceiverComSpec.__dict__["setEnhancedModeApi"].__annotations__["return"] == "ModeSwitchReceiverComSpec"
        assert ModeSwitchReceiverComSpec.__dict__["setModeGroupRef"].__annotations__["return"] == "ModeSwitchReceiverComSpec"
        assert ModeSwitchReceiverComSpec.__dict__["setSupportsAsynchronousModeSwitch"].__annotations__["return"] == "ModeSwitchReceiverComSpec"

    def test_initialization_defaults(self):
        """Test ModeSwitchReceiverComSpec field defaults."""
        com_spec = ModeSwitchReceiverComSpec()
        assert com_spec.enhancedModeApi is None
        assert com_spec.modeGroupRef is None
        assert com_spec.supportsAsynchronousModeSwitch is None

    def test_get_set_enhanced_mode_api(self):
        """Test enhancedModeApi accessor pair, chaining and None no-op."""
        com_spec = ModeSwitchReceiverComSpec()
        value = Boolean()
        value.setValue(True)
        result = com_spec.setEnhancedModeApi(value)
        assert result is com_spec
        assert com_spec.getEnhancedModeApi() is value
        com_spec.setEnhancedModeApi(None)
        assert com_spec.getEnhancedModeApi() is value

    def test_get_set_mode_group_ref(self):
        """Test modeGroupRef accessor pair, chaining and None no-op."""
        com_spec = ModeSwitchReceiverComSpec()
        value = RefType()
        value.setValue("/ModeDcl/Group")
        result = com_spec.setModeGroupRef(value)
        assert result is com_spec
        assert com_spec.getModeGroupRef() is value
        com_spec.setModeGroupRef(None)
        assert com_spec.getModeGroupRef() is value

    def test_get_set_supports_asynchronous_mode_switch(self):
        """Test supportsAsynchronousModeSwitch accessor pair, chaining and None no-op."""
        com_spec = ModeSwitchReceiverComSpec()
        value = Boolean()
        value.setValue(False)
        result = com_spec.setSupportsAsynchronousModeSwitch(value)
        assert result is com_spec
        assert com_spec.getSupportsAsynchronousModeSwitch() is value
        com_spec.setSupportsAsynchronousModeSwitch(None)
        assert com_spec.getSupportsAsynchronousModeSwitch() is value


class TestNvRequireComSpec:
    """Test class for NvRequireComSpec class (Table 4.84)."""

    def test_spec_notes_are_verbatim(self):
        """Class and member docstrings must be the Table 4.84 Notes copied verbatim."""
        assert NvRequireComSpec.__doc__.strip() == "Communication attributes of RPortPrototypes with respect to Nv data communication on the required side."
        init_value_note = "The initial value owned by the NvComSpec"
        assert NvRequireComSpec.getInitValue.__doc__.strip() == init_value_note
        assert NvRequireComSpec.setInitValue.__doc__.strip() == init_value_note + " A None value is a no-op and does not overwrite an existing initValue."
        variable_note = "The VariableDataPrototype the ComSpec applies for. [constr_1899]"
        assert NvRequireComSpec.getVariableRef.__doc__.strip() == variable_note
        assert NvRequireComSpec.setVariableRef.__doc__.strip() == variable_note + " A None value is a no-op and does not overwrite an existing variableRef."

    def test_base_and_inheritance_shape(self):
        """Spec Base = ARObject + RPortComSpec — Python base is RPortComSpec (most-derived, Table 4.59); setter return annotations resolve to the class (PEP 563 bare names, Rule 0003)."""
        assert issubclass(NvRequireComSpec, RPortComSpec)
        assert issubclass(NvRequireComSpec, ARObject)
        assert NvRequireComSpec.__dict__["setInitValue"].__annotations__["return"] == "NvRequireComSpec"
        assert NvRequireComSpec.__dict__["setVariableRef"].__annotations__["return"] == "NvRequireComSpec"

    def test_initialization_defaults(self):
        """Test NvRequireComSpec field defaults."""
        nv_req = NvRequireComSpec()
        assert nv_req.initValue is None
        assert nv_req.variableRef is None

    def test_get_set_init_value(self):
        """Test initValue accessor pair, chaining and None no-op."""
        nv_req = NvRequireComSpec()
        value = TextValueSpecification()
        result = nv_req.setInitValue(value)
        assert result is nv_req
        assert nv_req.getInitValue() is value
        nv_req.setInitValue(None)
        assert nv_req.getInitValue() is value

    def test_get_set_variable_ref(self):
        """Test variableRef accessor pair, chaining and None no-op."""
        nv_req = NvRequireComSpec()
        value = RefType()
        value.setValue("/NvDataInterface/Variable")
        result = nv_req.setVariableRef(value)
        assert result is nv_req
        assert nv_req.getVariableRef() is value
        nv_req.setVariableRef(None)
        assert nv_req.getVariableRef() is value


class TestParameterRequireComSpec:
    """Test class for ParameterRequireComSpec class (Table 4.83)."""

    def test_spec_notes_are_verbatim(self):
        """Class and member docstrings must be the Table 4.83 Notes copied verbatim."""
        assert ParameterRequireComSpec.__doc__.strip() == '"Communication" specification that applies to parameters on the required side of a connection.'
        init_value_note = "The initial value applicable for the corresponding ParameterDataPrototype."
        assert ParameterRequireComSpec.getInitValue.__doc__.strip() == init_value_note
        assert ParameterRequireComSpec.setInitValue.__doc__.strip() == init_value_note + " A None value is a no-op and does not overwrite an existing initValue."
        parameter_note = "The ParameterDataPrototype to which the ParameterRequireComSpec applies. [constr_1898]"
        assert ParameterRequireComSpec.getParameterRef.__doc__.strip() == parameter_note
        assert ParameterRequireComSpec.setParameterRef.__doc__.strip() == parameter_note + " A None value is a no-op and does not overwrite an existing parameterRef."

    def test_base_and_inheritance_shape(self):
        """Spec Base = ARObject + RPortComSpec — Python base is RPortComSpec (most-derived, Table 4.59); setter return annotations resolve to the class (PEP 563 bare names, Rule 0003)."""
        assert issubclass(ParameterRequireComSpec, RPortComSpec)
        assert issubclass(ParameterRequireComSpec, ARObject)
        assert ParameterRequireComSpec.__dict__["setInitValue"].__annotations__["return"] == "ParameterRequireComSpec"
        assert ParameterRequireComSpec.__dict__["setParameterRef"].__annotations__["return"] == "ParameterRequireComSpec"

    def test_initialization_defaults(self):
        """Test ParameterRequireComSpec field defaults."""
        param_req = ParameterRequireComSpec()
        assert param_req.initValue is None
        assert param_req.parameterRef is None

    def test_get_set_init_value(self):
        """Test initValue accessor pair, chaining and None no-op."""
        param_req = ParameterRequireComSpec()
        value = TextValueSpecification()
        result = param_req.setInitValue(value)
        assert result is param_req
        assert param_req.getInitValue() is value
        param_req.setInitValue(None)
        assert param_req.getInitValue() is value

    def test_get_set_parameter_ref(self):
        """Test parameterRef accessor pair, chaining and None no-op."""
        param_req = ParameterRequireComSpec()
        value = RefType()
        value.setValue("/ParamInterface/Parameter")
        result = param_req.setParameterRef(value)
        assert result is param_req
        assert param_req.getParameterRef() is value
        param_req.setParameterRef(None)
        assert param_req.getParameterRef() is value


class TestReceiverComSpec:
    """Test class for ReceiverComSpec class (Table 4.60)."""

    def test_spec_notes_are_verbatim(self):
        """Class and member docstrings must be the Table 4.60 Notes copied verbatim (Stereotypes/Tags tails dropped)."""
        assert ReceiverComSpec.__doc__.strip() == "Receiver-specific communication attributes (RPortPrototype typed by SenderReceiverInterface)."
        composite_network_representation_note = (
            "This represents a CompositeNetworkRepresentation defined in the context of a ReceiverComSpec. The purpose of this aggregation is to be able to specify "
            "the network representation of leaf elements of Application CompositeDataTypes."
        )
        assert ReceiverComSpec.addCompositeNetworkRepresentation.__doc__.strip() == composite_network_representation_note + " A None value is a no-op and does not append anything."
        assert ReceiverComSpec.getCompositeNetworkRepresentations.__doc__.strip() == composite_network_representation_note
        data_element_note = "Data element these attributes belong to."
        assert ReceiverComSpec.getDataElementRef.__doc__.strip() == data_element_note
        assert ReceiverComSpec.setDataElementRef.__doc__.strip() == data_element_note + " A None value is a no-op and does not overwrite an existing dataElementRef."
        handle_out_of_range_note = "This attribute controls how values that are out of the specified range are handled according to the values of HandleOutOfRangeEnum."
        assert ReceiverComSpec.getHandleOutOfRange.__doc__.strip() == handle_out_of_range_note
        assert ReceiverComSpec.setHandleOutOfRange.__doc__.strip() == handle_out_of_range_note + " A None value is a no-op and does not overwrite an existing handleOutOfRange."
        handle_out_of_range_status_note = "Control the way how return values are created in case of an out-of-range situation."
        assert ReceiverComSpec.getHandleOutOfRangeStatus.__doc__.strip() == handle_out_of_range_status_note
        assert ReceiverComSpec.setHandleOutOfRangeStatus.__doc__.strip() == handle_out_of_range_status_note + " A None value is a no-op and does not overwrite an existing handleOutOfRangeStatus."
        max_delta_counter_init_note = (
            "Initial maximum allowed gap between two counter values of two consecutively received valid Data, i.e. how many subsequent lost data is accepted. "
            "For example, if the receiver gets Data with counter 1 and MaxDeltaCounterInit is 1, then at the next reception the receiver can accept Counters with "
            "values 2 and 3, but not 4. Note that if the receiver does not receive new Data at a consecutive read, then the receiver increments the tolerance by 1. "
            "Caveat: The E2E wrapper approach involves technologies that are not subjected to the AUTOSAR standard and is superseded by the superior E2E transformer "
            "approach (which is fully standardized by AUTOSAR). Hence, new projects (without legacy constraints due to carry-over parts) shall use the fully "
            "standardized E2E transformer approach."
        )
        assert ReceiverComSpec.getMaxDeltaCounterInit.__doc__.strip() == max_delta_counter_init_note
        assert ReceiverComSpec.setMaxDeltaCounterInit.__doc__.strip() == max_delta_counter_init_note + " A None value is a no-op and does not overwrite an existing maxDeltaCounterInit."
        max_no_new_or_repeated_data_note = (
            "The maximum amount of missing or repeated Data which the receiver does not expect to exceed under normal communication conditions. "
            "Caveat: The E2E wrapper approach involves technologies that are not subjected to the AUTOSAR standard and is superseded by the superior E2E transformer "
            "approach (which is fully standardized by AUTOSAR). Hence, new projects (without legacy constraints due to carry-over parts) shall use the fully "
            "standardized E2E transformer approach."
        )
        assert ReceiverComSpec.getMaxNoNewOrRepeatedData.__doc__.strip() == max_no_new_or_repeated_data_note
        assert ReceiverComSpec.setMaxNoNewOrRepeatedData.__doc__.strip() == max_no_new_or_repeated_data_note + " A None value is a no-op and does not overwrite an existing maxNoNewOrRepeatedData."
        network_representation_note = "A networkRepresentation is used to define how the data Element is mapped to a communication bus."
        assert ReceiverComSpec.getNetworkRepresentation.__doc__.strip() == network_representation_note
        assert ReceiverComSpec.setNetworkRepresentation.__doc__.strip() == network_representation_note + " A None value is a no-op and does not overwrite an existing networkRepresentation."
        reception_props_note = "This aggregation represents the definition transmission props in the context of the enclosing ReceiverComSpec."
        assert ReceiverComSpec.getReceptionProps.__doc__.strip() == reception_props_note
        assert ReceiverComSpec.setReceptionProps.__doc__.strip() == reception_props_note + " A None value is a no-op and does not overwrite an existing receptionProps."
        replace_with_note = "This aggregation is used to identify the AutosarData Prototype to be taken for sourcing an external replacement in the out-of-range and invalidValue handling."
        assert ReceiverComSpec.getReplaceWith.__doc__.strip() == replace_with_note
        assert ReceiverComSpec.createReplaceWith.__doc__.strip().startswith(replace_with_note)
        sync_counter_init_note = (
            "Number of Data required for validating the consistency of the counter that shall be received with a valid counter (i.e. counter within the allowed "
            "lock-in range) after the detection of an unexpected behavior of a received counter. "
            "Caveat: The E2E wrapper approach involves technologies that are not subjected to the AUTOSAR standard and is superseded by the superior E2E transformer "
            "approach (which is fully standardized by AUTOSAR). Hence, new projects (without legacy constraints due to carry-over parts) shall use the fully "
            "standardized E2E transformer approach."
        )
        assert ReceiverComSpec.getSyncCounterInit.__doc__.strip() == sync_counter_init_note
        assert ReceiverComSpec.setSyncCounterInit.__doc__.strip() == sync_counter_init_note + " A None value is a no-op and does not overwrite an existing syncCounterInit."
        transformation_com_spec_props_note = "This references the TransformationComSpecProps which define port-specific configuration for data transformation."
        assert ReceiverComSpec.addTransformationComSpecProps.__doc__.strip() == transformation_com_spec_props_note + " A None value is a no-op and does not append anything."
        assert ReceiverComSpec.getTransformationComSpecProps.__doc__.strip() == transformation_com_spec_props_note
        uses_end_to_end_protection_note = (
            "This indicates whether the corresponding dataElement shall be transmitted using end-to-end protection. "
            "Caveat: The E2E wrapper approach involves technologies that are not subjected to the AUTOSAR standard and is superseded by the superior E2E transformer "
            "approach (which is fully standardized by AUTOSAR). Hence, new projects (without legacy constraints due to carry-over parts) shall use the fully "
            "standardized E2E transformer approach."
        )
        assert ReceiverComSpec.getUsesEndToEndProtection.__doc__.strip() == uses_end_to_end_protection_note
        assert ReceiverComSpec.setUsesEndToEndProtection.__doc__.strip() == uses_end_to_end_protection_note + " A None value is a no-op and does not overwrite an existing usesEndToEndProtection."

    def test_type_hints_resolve(self):
        """get_type_hints resolves every accessor annotation to real classes (PEP 563 bare names, Rule 0003)."""
        import typing

        hints = typing.get_type_hints(ReceiverComSpec.setDataElementRef)
        assert hints["value"] == Optional[RefType]
        assert hints["return"] == ReceiverComSpec
        hints = typing.get_type_hints(ReceiverComSpec.getDataElementRef)
        assert hints["return"] == Optional[RefType]
        hints = typing.get_type_hints(ReceiverComSpec.addCompositeNetworkRepresentation)
        assert hints["representation"] == CompositeNetworkRepresentation
        hints = typing.get_type_hints(ReceiverComSpec.getCompositeNetworkRepresentations)
        assert hints["return"] == List[CompositeNetworkRepresentation]

    def test_base_and_inheritance_shape(self):
        """Spec Base = ARObject + RPortComSpec — Python base is RPortComSpec (most-derived, Table 4.59); setter return annotations resolve to the class (PEP 563 bare names, Rule 0003)."""
        assert issubclass(ReceiverComSpec, RPortComSpec)
        assert issubclass(ReceiverComSpec, ARObject)
        assert ReceiverComSpec.__dict__["setDataElementRef"].__annotations__["return"] == "ReceiverComSpec"

    def test_abstract_class_cannot_be_instantiated(self):
        """Test that ReceiverComSpec abstract class cannot be instantiated directly."""
        with pytest.raises(TypeError, match="ReceiverComSpec is an abstract class"):
            ReceiverComSpec()

    def test_concrete_subclass_initialization(self):
        """Test that a concrete subclass of ReceiverComSpec can be instantiated."""
        receiver = NonqueuedReceiverComSpec()
        assert receiver.compositeNetworkRepresentations == []
        assert receiver.dataElementRef is None
        assert receiver.networkRepresentation is None
        assert receiver.handleOutOfRange is None
        assert receiver.handleOutOfRangeStatus is None
        assert receiver.maxDeltaCounterInit is None
        assert receiver.maxNoNewOrRepeatedData is None
        assert receiver.usesEndToEndProtection is None

        # Test setters and getters
        ref = RefType()
        ref.setValue("/Test/DataElement")
        receiver.setDataElementRef(ref)
        assert receiver.getDataElementRef() == ref

        from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps

        network_rep = SwDataDefProps()
        receiver.setNetworkRepresentation(network_rep)
        assert receiver.getNetworkRepresentation() == network_rep

        handle_out = "test_handle"
        receiver.setHandleOutOfRange(handle_out)
        assert receiver.getHandleOutOfRange() == handle_out

        status = "test_status"
        receiver.setHandleOutOfRangeStatus(status)
        assert receiver.getHandleOutOfRangeStatus() == status

        max_delta = PositiveInteger()
        max_delta.setValue(10)
        receiver.setMaxDeltaCounterInit(max_delta)
        assert receiver.getMaxDeltaCounterInit() == max_delta

        max_new = PositiveInteger()
        max_new.setValue(20)
        receiver.setMaxNoNewOrRepeatedData(max_new)
        assert receiver.getMaxNoNewOrRepeatedData() == max_new

        e2e = Boolean()
        e2e.setValue(True)
        receiver.setUsesEndToEndProtection(e2e)
        assert receiver.getUsesEndToEndProtection() == e2e

        # Test composite network representation methods
        comp_rep = CompositeNetworkRepresentation()
        receiver.addCompositeNetworkRepresentation(comp_rep)
        assert comp_rep in receiver.getCompositeNetworkRepresentations()

    def test_reception_props(self):
        """Test receptionProps getter and setter with round-trip and None no-op."""
        receiver = NonqueuedReceiverComSpec()
        assert receiver.getReceptionProps() is None

        props = ReceptionComSpecProps()
        result = receiver.setReceptionProps(props)
        assert result is receiver
        assert receiver.getReceptionProps() == props

        receiver.setReceptionProps(None)
        assert receiver.getReceptionProps() == props

    def test_replace_with(self):
        """Test replaceWith getter and create factory with round-trip."""
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements import VariableAccess

        receiver = NonqueuedReceiverComSpec()
        assert receiver.getReplaceWith() is None

        access = receiver.createReplaceWith("TestAccess")
        assert isinstance(access, VariableAccess)
        assert receiver.getReplaceWith() == access

        assert receiver.createReplaceWith("TestAccess") is access
        assert receiver.getReplaceWith() == access

    def test_sync_counter_init(self):
        """Test syncCounterInit getter and setter with round-trip and None no-op."""
        receiver = NonqueuedReceiverComSpec()
        assert receiver.getSyncCounterInit() is None

        value = PositiveInteger()
        value.setValue(3)
        result = receiver.setSyncCounterInit(value)
        assert result is receiver
        assert receiver.getSyncCounterInit() == value

        receiver.setSyncCounterInit(None)
        assert receiver.getSyncCounterInit() == value

    def test_transformation_com_spec_props(self):
        """Test transformationComSpecProps add and get with None no-op."""
        receiver = NonqueuedReceiverComSpec()
        assert receiver.getTransformationComSpecProps() == []

        props = EndToEndTransformationComSpecProps()
        result = receiver.addTransformationComSpecProps(props)
        assert result is receiver
        assert receiver.getTransformationComSpecProps() == [props]

        receiver.addTransformationComSpecProps(None)
        assert receiver.getTransformationComSpecProps() == [props]


class TestModeSwitchedAckRequest:
    """Test class for ModeSwitchedAckRequest class (Table 4.80)."""

    def test_spec_notes_are_verbatim(self):
        """Class and member docstrings must be the Table 4.80 Notes copied verbatim."""
        assert ModeSwitchedAckRequest.__doc__.strip() == "Requests acknowledgements that a mode switch has been proceeded successfully"
        timeout_note = "Number of seconds before an error is reported or in case of allowed redundancy, the value is sent again."
        assert ModeSwitchedAckRequest.getTimeout.__doc__.strip() == timeout_note
        assert ModeSwitchedAckRequest.setTimeout.__doc__.strip() == timeout_note + " A None value is a no-op and does not overwrite an existing timeout."

    def test_base_and_inheritance_shape(self):
        """Spec Base = ARObject — Python base is ARObject; setter return annotation resolves to the class (PEP 563 bare names, Rule 0003)."""
        assert issubclass(ModeSwitchedAckRequest, ARObject)
        assert ModeSwitchedAckRequest.__dict__["setTimeout"].__annotations__["return"] == "ModeSwitchedAckRequest"

    def test_initialization_defaults(self):
        ack = ModeSwitchedAckRequest()
        assert ack.timeout is None
        assert ack.getTimeout() is None

    def test_get_set_timeout(self):
        ack = ModeSwitchedAckRequest()
        value = TimeValue()
        value.setValue(5.0)
        result = ack.setTimeout(value)
        assert result is ack
        assert ack.getTimeout() is value
        ack.setTimeout(None)
        assert ack.getTimeout() is value


class TestModeSwitchSenderComSpec:
    """Test class for ModeSwitchSenderComSpec class (Table 4.79)."""

    def test_spec_notes_are_verbatim(self):
        """Class and member docstrings must be the Table 4.79 Notes copied verbatim."""
        assert ModeSwitchSenderComSpec.__doc__.strip() == "Communication attributes of PPortPrototypes with respect to mode communication"
        enhanced_note = 'This controls the creation of the enhanced mode API that returns information about the previous mode and the next mode. If set to "true" the enhanced mode API is supposed to be generated. For more details please refer to the SWS_RTE.'
        assert ModeSwitchSenderComSpec.getEnhancedModeApi.__doc__.strip() == enhanced_note
        assert ModeSwitchSenderComSpec.setEnhancedModeApi.__doc__.strip() == enhanced_note + " A None value is a no-op and does not overwrite an existing enhancedModeApi."
        mode_group_note = "ModeDeclarationGroupPrototype (of the same PortInterface) to which these communication attributes apply. [constr_1895]"
        assert ModeSwitchSenderComSpec.getModeGroupRef.__doc__.strip() == mode_group_note
        assert ModeSwitchSenderComSpec.setModeGroupRef.__doc__.strip() == mode_group_note + " A None value is a no-op and does not overwrite an existing modeGroupRef."
        ack_note = "If this aggregation exists an acknowledgement for the successful processing of the mode switch request is required."
        assert ModeSwitchSenderComSpec.getModeSwitchedAck.__doc__.strip() == ack_note
        assert ModeSwitchSenderComSpec.setModeSwitchedAck.__doc__.strip() == ack_note + " A None value is a no-op and does not overwrite an existing modeSwitchedAck."
        queue_note = "Length of call queue on the mode user side. The queue is implemented by the RTE. The value shall be greater or equal to 1. Setting the value of queueLength to 1 implies that incoming requests are rejected while another request that arrived earlier is being processed. [constr_1894]"
        assert ModeSwitchSenderComSpec.getQueueLength.__doc__.strip() == queue_note
        assert ModeSwitchSenderComSpec.setQueueLength.__doc__.strip() == queue_note + " A None value is a no-op and does not overwrite an existing queueLength."

    def test_base_and_inheritance_shape(self):
        """Spec Base = ARObject + PPortComSpec — Python base is PPortComSpec (most-derived, Table 4.58); setter return annotations resolve to the class (PEP 563 bare names, Rule 0003)."""
        assert issubclass(ModeSwitchSenderComSpec, PPortComSpec)
        assert issubclass(ModeSwitchSenderComSpec, ARObject)
        assert ModeSwitchSenderComSpec.__dict__["setEnhancedModeApi"].__annotations__["return"] == "ModeSwitchSenderComSpec"
        assert ModeSwitchSenderComSpec.__dict__["setModeGroupRef"].__annotations__["return"] == "ModeSwitchSenderComSpec"
        assert ModeSwitchSenderComSpec.__dict__["setModeSwitchedAck"].__annotations__["return"] == "ModeSwitchSenderComSpec"
        assert ModeSwitchSenderComSpec.__dict__["setQueueLength"].__annotations__["return"] == "ModeSwitchSenderComSpec"

    def test_initialization_defaults(self):
        """Test ModeSwitchSenderComSpec field defaults."""
        sender = ModeSwitchSenderComSpec()
        assert sender.enhancedModeApi is None
        assert sender.modeGroupRef is None
        assert sender.modeSwitchedAck is None
        assert sender.queueLength is None

    def test_get_set_enhanced_mode_api(self):
        """Test enhancedModeApi accessor pair, chaining and None no-op."""
        sender = ModeSwitchSenderComSpec()
        value = Boolean()
        value.setValue(True)
        result = sender.setEnhancedModeApi(value)
        assert result is sender
        assert sender.getEnhancedModeApi() is value
        sender.setEnhancedModeApi(None)
        assert sender.getEnhancedModeApi() is value

    def test_get_set_mode_group_ref(self):
        """Test modeGroupRef accessor pair, chaining and None no-op."""
        sender = ModeSwitchSenderComSpec()
        value = RefType()
        value.setValue("/ModeDcl/Group")
        result = sender.setModeGroupRef(value)
        assert result is sender
        assert sender.getModeGroupRef() is value
        sender.setModeGroupRef(None)
        assert sender.getModeGroupRef() is value

    def test_get_set_mode_switched_ack(self):
        """Test modeSwitchedAck accessor pair, chaining and None no-op."""
        sender = ModeSwitchSenderComSpec()
        value = ModeSwitchedAckRequest()
        result = sender.setModeSwitchedAck(value)
        assert result is sender
        assert sender.getModeSwitchedAck() is value
        sender.setModeSwitchedAck(None)
        assert sender.getModeSwitchedAck() is value

    def test_get_set_queue_length(self):
        """Test queueLength accessor pair, chaining and None no-op."""
        sender = ModeSwitchSenderComSpec()
        value = PositiveInteger()
        value.setValue(5)
        result = sender.setQueueLength(value)
        assert result is sender
        assert sender.getQueueLength() is value
        sender.setQueueLength(None)
        assert sender.getQueueLength() is value


class TestParameterProvideComSpec:
    """Test class for ParameterProvideComSpec class (Table 4.82)."""

    def test_spec_notes_are_verbatim(self):
        """Class and accessor docstrings must be the Table 4.82 Notes copied verbatim."""
        assert ParameterProvideComSpec.__doc__.strip() == '"Communication" specification that applies to parameters on the provided side of a connection.'
        init_value_note = "The initial value applicable for the corresponding ParameterDataPrototype."
        assert ParameterProvideComSpec.getInitValue.__doc__.strip() == init_value_note
        assert ParameterProvideComSpec.setInitValue.__doc__.strip() == init_value_note + " A None value is a no-op and does not overwrite an existing initValue."
        parameter_note = "The ParameterDataPrototype to which the Parameter ComSpec applies."
        assert ParameterProvideComSpec.getParameterRef.__doc__.strip() == parameter_note
        assert ParameterProvideComSpec.setParameterRef.__doc__.strip() == parameter_note + " A None value is a no-op and does not overwrite an existing parameterRef."

    def test_base_and_inheritance_shape(self):
        """Base = ARObject, PPortComSpec (Table 4.82); most-derived base PPortComSpec."""
        com_spec = ParameterProvideComSpec()
        assert isinstance(com_spec, PPortComSpec)
        assert isinstance(com_spec, ARObject)

    def test_parameter_provide_com_spec_initialization(self):
        """Test ParameterProvideComSpec field defaults."""
        com_spec = ParameterProvideComSpec()
        assert com_spec.initValue is None
        assert com_spec.parameterRef is None

    def test_get_set_init_value(self):
        """Test initValue accessor pair and None no-op."""
        com_spec = ParameterProvideComSpec()
        init_value = TextValueSpecification()
        assert com_spec.setInitValue(init_value) is com_spec
        assert com_spec.getInitValue() is init_value
        com_spec.setInitValue(None)
        assert com_spec.getInitValue() is init_value

    def test_get_set_parameter_ref(self):
        """Test parameterRef accessor pair and None no-op."""
        com_spec = ParameterProvideComSpec()
        ref = RefType()
        ref.setValue("/if/Parameter")
        assert com_spec.setParameterRef(ref) is com_spec
        assert com_spec.getParameterRef() is ref
        com_spec.setParameterRef(None)
        assert com_spec.getParameterRef() is ref


class TestTransmissionComSpecProps:
    """Test class for TransmissionComSpecProps class (Table 4.70)."""

    def test_spec_notes_are_verbatim(self):
        """Class and accessor docstrings must be the Table 4.70 Notes copied verbatim."""
        assert TransmissionComSpecProps.__doc__.strip() == "This meta-class defines a set of transmission attributes which the application software is assumed to implement."
        data_update_period_note = "This attribute defines the period in which the application is assumed to transmit the respective data."
        assert TransmissionComSpecProps.getDataUpdatePeriod.__doc__.strip() == data_update_period_note
        assert TransmissionComSpecProps.setDataUpdatePeriod.__doc__.strip() == data_update_period_note + " A None value is a no-op and does not overwrite an existing dataUpdatePeriod."
        minimum_send_interval_note = "This attribute defines the minimum interval between two consecutive transmissions of the respective data the application is assumed to ensure."
        assert TransmissionComSpecProps.getMinimumSendInterval.__doc__.strip() == minimum_send_interval_note
        assert TransmissionComSpecProps.setMinimumSendInterval.__doc__.strip() == minimum_send_interval_note + " A None value is a no-op and does not overwrite an existing minimumSendInterval."
        transmission_mode_note = "The attribute defines the mode in which the application is assumed to transmit the respective data."
        assert TransmissionComSpecProps.getTransmissionMode.__doc__.strip() == transmission_mode_note
        assert TransmissionComSpecProps.setTransmissionMode.__doc__.strip() == transmission_mode_note + " A None value is a no-op and does not overwrite an existing transmissionMode."

    def test_base_and_inheritance_shape(self):
        """Base = ARObject (Table 4.70); the class is concrete and instantiable."""
        props = TransmissionComSpecProps()
        assert isinstance(props, ARObject)

    def test_initialization(self):
        """Test TransmissionComSpecProps field defaults."""
        props = TransmissionComSpecProps()
        assert props.dataUpdatePeriod is None
        assert props.minimumSendInterval is None
        assert props.transmissionMode is None

    def test_get_set_data_update_period(self):
        """Test dataUpdatePeriod accessor pair and None no-op."""
        props = TransmissionComSpecProps()
        period = TimeValue()
        period.setValue("0.01")
        assert props.setDataUpdatePeriod(period) is props
        assert props.getDataUpdatePeriod() is period
        props.setDataUpdatePeriod(None)
        assert props.getDataUpdatePeriod() is period

    def test_get_set_minimum_send_interval(self):
        """Test minimumSendInterval accessor pair and None no-op."""
        props = TransmissionComSpecProps()
        interval = TimeValue()
        interval.setValue("0.1")
        assert props.setMinimumSendInterval(interval) is props
        assert props.getMinimumSendInterval() is interval
        props.setMinimumSendInterval(None)
        assert props.getMinimumSendInterval() is interval

    def test_get_set_transmission_mode(self):
        """Test transmissionMode accessor pair and None no-op."""
        props = TransmissionComSpecProps()
        mode = TransmissionModeDefinitionEnum().setValue(TransmissionModeDefinitionEnum.TRIGGERED)
        assert props.setTransmissionMode(mode) is props
        assert props.getTransmissionMode() is mode
        props.setTransmissionMode(None)
        assert props.getTransmissionMode() is mode


class TestTransmissionModeDefinitionEnum:
    """Test class for TransmissionModeDefinitionEnum class (Table 4.73)."""

    def test_spec_note_is_verbatim(self):
        """Class docstring must be the Table 4.73 Note copied verbatim."""
        assert TransmissionModeDefinitionEnum.__doc__.strip() == "This meta-class defines possible settings for the transmission mode."

    def test_members(self):
        """Test TransmissionModeDefinitionEnum member values and registration order (Literal rows in displayed order)."""
        enum = TransmissionModeDefinitionEnum()
        values = enum.getEnumValues()
        assert list(values) == [
            TransmissionModeDefinitionEnum.CYCLIC,
            TransmissionModeDefinitionEnum.CYCLIC_AND_ON_CHANGE,
            TransmissionModeDefinitionEnum.TRIGGERED,
        ]
        assert TransmissionModeDefinitionEnum.CYCLIC == "CYCLIC"
        assert TransmissionModeDefinitionEnum.CYCLIC_AND_ON_CHANGE == "CYCLIC-AND-ON-CHANGE"
        assert TransmissionModeDefinitionEnum.TRIGGERED == "TRIGGERED"
        assert len(values) == 3

    def test_instantiable(self):
        """Test that the enum can be instantiated and hold a value."""
        enum = TransmissionModeDefinitionEnum()
        enum.setValue(TransmissionModeDefinitionEnum.CYCLIC_AND_ON_CHANGE)
        assert enum.getValue() == TransmissionModeDefinitionEnum.CYCLIC_AND_ON_CHANGE


class TestTransformationComSpecProps:
    """Test class for TransformationComSpecProps abstract class (Table 4.86)."""

    def test_spec_note_is_verbatim(self):
        """Class docstring must be the Table 4.86 Note copied verbatim."""
        assert TransformationComSpecProps.__doc__.strip() == "TransformationComSpecProps holds all the attributes for transformers that are port specific."

    def test_transformation_com_spec_props_abstract(self):
        """Test that TransformationComSpecProps is an abstract class that raises TypeError when instantiated."""
        with pytest.raises(TypeError):
            TransformationComSpecProps()

    def test_base_and_inheritance_shape(self):
        """Base = ARObject, Describable (Table 4.86); most-derived base Describable; no own attributes (XSD group is an empty sequence)."""
        props = UserDefinedTransformationComSpecProps()
        assert isinstance(props, TransformationComSpecProps)
        assert isinstance(props, Describable)
        assert isinstance(props, ARObject)

    def test_base_properties_via_concrete_subclass(self):
        """Abstract class: the Describable base accessors exercised through a concrete subclass."""
        props = UserDefinedTransformationComSpecProps()
        desc = MultiLanguageOverviewParagraph()
        assert props.setDesc(desc) is props
        assert props.getDesc() is desc
        props.setDesc(None)
        assert props.getDesc() is desc

        category = CategoryString()
        category.setValue("customTransformer")
        assert props.setCategory(category) is props
        assert props.getCategory() is category
        props.setCategory(None)
        assert props.getCategory() is category

        introduction = DocumentationBlock()
        assert props.setIntroduction(introduction) is props
        assert props.getIntroduction() is introduction
        props.setIntroduction(None)
        assert props.getIntroduction() is introduction

        admin_data = AdminData()
        assert props.setAdminData(admin_data) is props
        assert props.getAdminData() is admin_data
        props.removeAdminData()
        assert props.getAdminData() is None


class TestEndToEndTransformationComSpecProps:
    """Test class for EndToEndTransformationComSpecProps class."""

    def test_end_to_end_transformation_com_spec_props_initialization(self):
        """Test EndToEndTransformationComSpecProps initialization and methods."""
        e2e = EndToEndTransformationComSpecProps()
        assert e2e.clearFromValidToInvalid is None
        assert e2e.disableEndToEndCheck is None
        assert e2e.disableEndToEndStateMachine is None
        assert e2e.e2eProfileCompatibilityPropsRef is None
        assert e2e.maxDeltaCounter is None
        assert e2e.maxErrorStateInit is None
        assert e2e.maxErrorStateInvalid is None
        assert e2e.maxErrorStateValid is None
        assert e2e.maxNoNewOrRepeatedData is None
        assert e2e.minOkStateInit is None
        assert e2e.minOkStateInvalid is None
        assert e2e.minOkStateValid is None
        assert e2e.syncCounterInit is None
        assert e2e.windowSizeInit is None
        assert e2e.windowSizeInvalid is None
        assert e2e.windowSizeValid is None

        # Test setters and getters
        clear_valid = Boolean()
        clear_valid.setValue(True)
        e2e.setClearFromValidToInvalid(clear_valid)
        assert e2e.getClearFromValidToInvalid() == clear_valid

        disable_check = Boolean()
        disable_check.setValue(False)
        e2e.setDisableEndToEndCheck(disable_check)
        assert e2e.getDisableEndToEndCheck() == disable_check

        disable_sm = Boolean()
        disable_sm.setValue(True)
        e2e.setDisableEndToEndStateMachine(disable_sm)
        assert e2e.getDisableEndToEndStateMachine() == disable_sm

        ref = RefType()
        ref.setValue("/Test/E2EProfile")
        e2e.setE2eProfileCompatibilityPropsRef(ref)
        assert e2e.getE2eProfileCompatibilityPropsRef() == ref

        max_delta = PositiveInteger()
        max_delta.setValue(10)
        e2e.setMaxDeltaCounter(max_delta)
        assert e2e.getMaxDeltaCounter() == max_delta

        max_error_init = PositiveInteger()
        max_error_init.setValue(15)
        e2e.setMaxErrorStateInit(max_error_init)
        assert e2e.getMaxErrorStateInit() == max_error_init

        max_error_invalid = PositiveInteger()
        max_error_invalid.setValue(20)
        e2e.setMaxErrorStateInvalid(max_error_invalid)
        assert e2e.getMaxErrorStateInvalid() == max_error_invalid

        max_error_valid = PositiveInteger()
        max_error_valid.setValue(25)
        e2e.setMaxErrorStateValid(max_error_valid)
        assert e2e.getMaxErrorStateValid() == max_error_valid

        max_new = PositiveInteger()
        max_new.setValue(30)
        e2e.setMaxNoNewOrRepeatedData(max_new)
        assert e2e.getMaxNoNewOrRepeatedData() == max_new

        min_ok_init = PositiveInteger()
        min_ok_init.setValue(35)
        e2e.setMinOkStateInit(min_ok_init)
        assert e2e.getMinOkStateInit() == min_ok_init

        min_ok_invalid = PositiveInteger()
        min_ok_invalid.setValue(40)
        e2e.setMinOkStateInvalid(min_ok_invalid)
        assert e2e.getMinOkStateInvalid() == min_ok_invalid

        min_ok_valid = PositiveInteger()
        min_ok_valid.setValue(45)
        e2e.setMinOkStateValid(min_ok_valid)
        assert e2e.getMinOkStateValid() == min_ok_valid

        sync_counter = PositiveInteger()
        sync_counter.setValue(50)
        e2e.setSyncCounterInit(sync_counter)
        assert e2e.getSyncCounterInit() == sync_counter

        window_init = PositiveInteger()
        window_init.setValue(55)
        e2e.setWindowSizeInit(window_init)
        assert e2e.getWindowSizeInit() == window_init

        window_invalid = PositiveInteger()
        window_invalid.setValue(60)
        e2e.setWindowSizeInvalid(window_invalid)
        assert e2e.getWindowSizeInvalid() == window_invalid

        window_valid = PositiveInteger()
        window_valid.setValue(65)
        e2e.setWindowSizeValid(window_valid)
        assert e2e.getWindowSizeValid() == window_valid


class TestUserDefinedTransformationComSpecProps:
    """Test class for UserDefinedTransformationComSpecProps class."""

    def test_user_defined_transformation_com_spec_props_initialization(self):
        """Test UserDefinedTransformationComSpecProps initialization."""
        _user_def = UserDefinedTransformationComSpecProps()
        # Just verify it can be initialized

    def test_user_defined_transformation_com_spec_props_spec_base(self):
        """UserDefinedTransformationComSpecProps is a concrete subclass of TransformationComSpecProps (Table 4.91 Base row)."""
        assert issubclass(UserDefinedTransformationComSpecProps, TransformationComSpecProps)
        assert issubclass(UserDefinedTransformationComSpecProps, ARObject)

        props = UserDefinedTransformationComSpecProps()
        assert isinstance(props, UserDefinedTransformationComSpecProps)
        assert isinstance(props, TransformationComSpecProps)

    def test_user_defined_transformation_com_spec_props_class_docstring_note(self):
        """Class docstring is the spec Note verbatim (Table 4.91, p.200)."""
        note = "The UserDefinedTransformationComSpecProps is used to specify port specific configuration properties for custom transformers."
        assert inspect.cleandoc(UserDefinedTransformationComSpecProps.__doc__) == note

    def test_user_defined_transformation_com_spec_props_init_docless(self):
        """__init__ carries no docstring (Rule 0012.2.4)."""
        assert UserDefinedTransformationComSpecProps.__init__.__doc__ is None


class TestServerComSpec:
    """Test class for ServerComSpec class (Table 4.78)."""

    def test_spec_notes_are_verbatim(self):
        """Class and accessor docstrings must be the Table 4.78 Notes copied verbatim."""
        assert ServerComSpec.__doc__.strip() == "Communication attributes for a server port (PPortPrototype and ClientServerInterface)."
        operation_note = "Operation these communication attributes apply to."
        assert ServerComSpec.getOperationRef.__doc__.strip() == operation_note
        assert ServerComSpec.setOperationRef.__doc__.strip() == operation_note + " A None value is a no-op and does not overwrite an existing operationRef."
        queue_note = "Length of call queue on the server side. The queue is implemented by the RTE. The value shall be greater or equal to 1. Setting the value of queueLength to 1 implies that incoming requests are rejected while another request that arrived earlier is being processed."
        assert ServerComSpec.getQueueLength.__doc__.strip() == queue_note
        assert ServerComSpec.setQueueLength.__doc__.strip() == queue_note + " A None value is a no-op and does not overwrite an existing queueLength."
        transformation_note = "This references the TransformationComSpecProps which define port-specific configuration for data transformation."
        assert ServerComSpec.addTransformationComSpecProps.__doc__.strip() == transformation_note + " A None value is a no-op and does not append anything."
        assert ServerComSpec.getTransformationComSpecProps.__doc__.strip() == transformation_note

    def test_base_and_inheritance_shape(self):
        """Base = ARObject, PPortComSpec (Table 4.78); most-derived base PPortComSpec."""
        com_spec = ServerComSpec()
        assert isinstance(com_spec, PPortComSpec)
        assert isinstance(com_spec, ARObject)

    def test_server_com_spec_initialization(self):
        """Test ServerComSpec field defaults."""
        server = ServerComSpec()
        assert server.operationRef is None
        assert server.queueLength is None
        assert server.transformationComSpecProps == []

    def test_get_set_operation_ref(self):
        """Test operationRef accessor pair and None no-op."""
        server = ServerComSpec()
        ref = RefType()
        ref.setValue("/Test/Operation")
        assert server.setOperationRef(ref) is server
        assert server.getOperationRef() is ref
        server.setOperationRef(None)
        assert server.getOperationRef() is ref

    def test_get_set_queue_length(self):
        """Test queueLength accessor pair and None no-op."""
        server = ServerComSpec()
        queue_len = PositiveInteger()
        queue_len.setValue(10)
        assert server.setQueueLength(queue_len) is server
        assert server.getQueueLength() is queue_len
        server.setQueueLength(None)
        assert server.getQueueLength() is queue_len

    def test_add_transformation_com_spec_props(self):
        """Test transformationComSpecProps add/get and None no-op."""
        server = ServerComSpec()
        e2e_props = EndToEndTransformationComSpecProps()
        assert server.addTransformationComSpecProps(e2e_props) is server
        assert server.getTransformationComSpecProps() == [e2e_props]
        server.addTransformationComSpecProps(None)
        assert len(server.getTransformationComSpecProps()) == 1


class TestNvProvideComSpec:
    """Test class for NvProvideComSpec class (Table 4.85)."""

    def test_spec_notes_are_verbatim(self):
        """Class and member docstrings must be the Table 4.85 Notes copied verbatim."""
        assert NvProvideComSpec.__doc__.strip() == "Communication attributes of PPortPrototypes with respect to Nv data communication on the provided side."
        ram_note = "This represents the initial value of the RAM Block that corresponds to the referenced variable."
        assert NvProvideComSpec.getRamBlockInitValue.__doc__.strip() == ram_note
        assert NvProvideComSpec.setRamBlockInitValue.__doc__.strip() == ram_note + " A None value is a no-op and does not overwrite an existing ramBlockInitValue."
        rom_note = "This represents the initial value of the ROM block that corresponds to the referenced variable."
        assert NvProvideComSpec.getRomBlockInitValue.__doc__.strip() == rom_note
        assert NvProvideComSpec.setRomBlockInitValue.__doc__.strip() == rom_note + " A None value is a no-op and does not overwrite an existing romBlockInitValue."
        variable_note = "This represents the variable for which the ComSpec is specified. [constr_1900]"
        assert NvProvideComSpec.getVariableRef.__doc__.strip() == variable_note
        assert NvProvideComSpec.setVariableRef.__doc__.strip() == variable_note + " A None value is a no-op and does not overwrite an existing variableRef."

    def test_base_and_inheritance_shape(self):
        """Spec Base = ARObject + PPortComSpec — Python base is PPortComSpec (most-derived, Table 4.58); setter return annotations resolve to the class (PEP 563 bare names, Rule 0003)."""
        assert issubclass(NvProvideComSpec, PPortComSpec)
        assert issubclass(NvProvideComSpec, ARObject)
        assert NvProvideComSpec.__dict__["setRamBlockInitValue"].__annotations__["return"] == "NvProvideComSpec"
        assert NvProvideComSpec.__dict__["setRomBlockInitValue"].__annotations__["return"] == "NvProvideComSpec"
        assert NvProvideComSpec.__dict__["setVariableRef"].__annotations__["return"] == "NvProvideComSpec"

    def test_initialization_defaults(self):
        """Test NvProvideComSpec field defaults."""
        nv_prov = NvProvideComSpec()
        assert nv_prov.ramBlockInitValue is None
        assert nv_prov.romBlockInitValue is None
        assert nv_prov.variableRef is None

    def test_get_set_ram_block_init_value(self):
        """Test ramBlockInitValue accessor pair, chaining and None no-op."""
        nv_prov = NvProvideComSpec()
        value = TextValueSpecification()
        result = nv_prov.setRamBlockInitValue(value)
        assert result is nv_prov
        assert nv_prov.getRamBlockInitValue() is value
        nv_prov.setRamBlockInitValue(None)
        assert nv_prov.getRamBlockInitValue() is value

    def test_get_set_rom_block_init_value(self):
        """Test romBlockInitValue accessor pair, chaining and None no-op."""
        nv_prov = NvProvideComSpec()
        value = TextValueSpecification()
        result = nv_prov.setRomBlockInitValue(value)
        assert result is nv_prov
        assert nv_prov.getRomBlockInitValue() is value
        nv_prov.setRomBlockInitValue(None)
        assert nv_prov.getRomBlockInitValue() is value

    def test_get_set_variable_ref(self):
        """Test variableRef accessor pair, chaining and None no-op."""
        nv_prov = NvProvideComSpec()
        value = RefType()
        value.setValue("/NvDataInterface/Variable")
        result = nv_prov.setVariableRef(value)
        assert result is nv_prov
        assert nv_prov.getVariableRef() is value
        nv_prov.setVariableRef(None)
        assert nv_prov.getVariableRef() is value


class TestNonqueuedReceiverComSpec:
    """Test class for NonqueuedReceiverComSpec class (Table 4.62)."""

    def test_spec_notes_are_verbatim(self):
        """Class and accessor docstrings must be the Table 4.62 Notes copied verbatim."""
        assert NonqueuedReceiverComSpec.__doc__.strip() == "Communication attributes specific to non-queued receiving."
        alive_timeout_note = "Specify the amount of time (in seconds) after which the software component (via the RTE) needs to be notified if the corresponding data item have not been received according to the specified timing description. If the aliveTimeout attribute is 0 no timeout monitoring shall be performed."
        assert NonqueuedReceiverComSpec.getAliveTimeout.__doc__.strip() == alive_timeout_note
        assert NonqueuedReceiverComSpec.setAliveTimeout.__doc__.strip() == alive_timeout_note + " A None value is a no-op and does not overwrite an existing aliveTimeout."
        enable_update_note = "This attribute controls whether application code is entitled to check whether the value of the corresponding Variable DataPrototype has been updated."
        assert NonqueuedReceiverComSpec.getEnableUpdate.__doc__.strip() == enable_update_note
        assert NonqueuedReceiverComSpec.setEnableUpdate.__doc__.strip() == enable_update_note + " A None value is a no-op and does not overwrite an existing enableUpdate."
        filter_note = "The applicable filter algorithm for filtering the value of the corresponding dataElement."
        assert NonqueuedReceiverComSpec.getFilter.__doc__.strip() == filter_note
        assert NonqueuedReceiverComSpec.setFilter.__doc__.strip() == filter_note + " A None value is a no-op and does not overwrite an existing filter."
        handle_data_status_note = "If this attribute is set to true, then the Rte_IStatus API shall exist. If the attribute does not exist or is set to false, then the Rte_IStatus API may still exist in response to the existence of further conditions."
        assert NonqueuedReceiverComSpec.getHandleDataStatus.__doc__.strip() == handle_data_status_note
        assert NonqueuedReceiverComSpec.setHandleDataStatus.__doc__.strip() == handle_data_status_note + " A None value is a no-op and does not overwrite an existing handleDataStatus."
        handle_never_received_note = 'This attribute specifies whether for the corresponding VariableDataPrototype the "never received" flag is available. If yes, the RTE is supposed to assume that initially the VariableDataPrototype has not been received before. After the first reception of the corresponding VariableDataPrototype the flag is cleared. • If the value of this attribute is set to "true" the flag is required. • If set to "false", the RTE shall not support the "never received" functionality for the corresponding Variable DataPrototype.'
        assert NonqueuedReceiverComSpec.getHandleNeverReceived.__doc__.strip() == handle_never_received_note
        assert NonqueuedReceiverComSpec.setHandleNeverReceived.__doc__.strip() == handle_never_received_note + " A None value is a no-op and does not overwrite an existing handleNeverReceived."
        handle_timeout_type_note = "This attribute controls the behavior with respect to the handling of timeouts."
        assert NonqueuedReceiverComSpec.getHandleTimeoutType.__doc__.strip() == handle_timeout_type_note
        assert NonqueuedReceiverComSpec.setHandleTimeoutType.__doc__.strip() == handle_timeout_type_note + " A None value is a no-op and does not overwrite an existing handleTimeoutType."
        init_value_note = "Initial value to be used in case the sending component is not yet initialized. If the sender also specifies an initial value, then the receiver's value will be used."
        assert NonqueuedReceiverComSpec.getInitValue.__doc__.strip() == init_value_note
        assert NonqueuedReceiverComSpec.setInitValue.__doc__.strip() == init_value_note + " A None value is a no-op and does not overwrite an existing initValue."
        timeout_substitution_value_note = "This attribute represents the substitution value applicable in the case of a timeout."
        assert NonqueuedReceiverComSpec.getTimeoutSubstitutionValue.__doc__.strip() == timeout_substitution_value_note
        assert (
            NonqueuedReceiverComSpec.setTimeoutSubstitutionValue.__doc__.strip()
            == timeout_substitution_value_note + " A None value is a no-op and does not overwrite an existing timeoutSubstitutionValue."
        )

    def test_base_and_inheritance_shape(self):
        """Spec Base = ARObject + RPortComSpec + ReceiverComSpec — Python base is ReceiverComSpec (most-derived, Table 4.60); inherited members are not flattened onto the subclass; setter return annotations resolve to the class (PEP 563 bare names, Rule 0003)."""
        assert issubclass(NonqueuedReceiverComSpec, ReceiverComSpec)
        assert issubclass(NonqueuedReceiverComSpec, RPortComSpec)
        assert issubclass(NonqueuedReceiverComSpec, ARObject)
        assert "dataElementRef" not in NonqueuedReceiverComSpec.__dict__ and "compositeNetworkRepresentations" not in NonqueuedReceiverComSpec.__dict__
        assert NonqueuedReceiverComSpec.__dict__["setAliveTimeout"].__annotations__["return"] == "NonqueuedReceiverComSpec"

    def test_initialization_defaults(self):
        """Test NonqueuedReceiverComSpec field defaults, including inherited base members."""
        receiver = NonqueuedReceiverComSpec()
        assert receiver.aliveTimeout is None
        assert receiver.enableUpdate is None
        assert receiver.filter is None
        assert receiver.handleDataStatus is None
        assert receiver.handleNeverReceived is None
        assert receiver.handleTimeoutType is None
        assert receiver.initValue is None
        assert receiver.timeoutSubstitutionValue is None
        assert receiver.compositeNetworkRepresentations == []
        assert receiver.dataElementRef is None

    def test_get_set_alive_timeout(self):
        """Test aliveTimeout accessor pair, chaining and None no-op."""
        receiver = NonqueuedReceiverComSpec()
        alive_timeout = TimeValue().setValue("10.5")
        assert receiver.setAliveTimeout(alive_timeout) is receiver
        assert receiver.getAliveTimeout() is alive_timeout
        receiver.setAliveTimeout(None)
        assert receiver.getAliveTimeout() is alive_timeout

    def test_get_set_enable_update(self):
        """Test enableUpdate accessor pair, chaining and None no-op."""
        receiver = NonqueuedReceiverComSpec()
        enable_update = Boolean().setValue(True)
        assert receiver.setEnableUpdate(enable_update) is receiver
        assert receiver.getEnableUpdate() is enable_update
        receiver.setEnableUpdate(None)
        assert receiver.getEnableUpdate() is enable_update

    def test_get_set_filter(self):
        """Test filter accessor pair, chaining and None no-op."""
        receiver = NonqueuedReceiverComSpec()
        filter_value = DataFilter()
        assert receiver.setFilter(filter_value) is receiver
        assert receiver.getFilter() is filter_value
        receiver.setFilter(None)
        assert receiver.getFilter() is filter_value

    def test_get_set_handle_data_status(self):
        """Test handleDataStatus accessor pair, chaining and None no-op."""
        receiver = NonqueuedReceiverComSpec()
        handle_data_status = Boolean().setValue(True)
        assert receiver.setHandleDataStatus(handle_data_status) is receiver
        assert receiver.getHandleDataStatus() is handle_data_status
        receiver.setHandleDataStatus(None)
        assert receiver.getHandleDataStatus() is handle_data_status

    def test_get_set_handle_never_received(self):
        """Test handleNeverReceived accessor pair, chaining and None no-op."""
        receiver = NonqueuedReceiverComSpec()
        handle_never_received = Boolean().setValue(False)
        assert receiver.setHandleNeverReceived(handle_never_received) is receiver
        assert receiver.getHandleNeverReceived() is handle_never_received
        receiver.setHandleNeverReceived(None)
        assert receiver.getHandleNeverReceived() is handle_never_received

    def test_get_set_handle_timeout_type(self):
        """Test handleTimeoutType accessor pair, chaining and None no-op."""
        receiver = NonqueuedReceiverComSpec()
        timeout_type = HandleTimeoutEnum().setValue(HandleTimeoutEnum.REPLACE)
        assert receiver.setHandleTimeoutType(timeout_type) is receiver
        assert receiver.getHandleTimeoutType() is timeout_type
        receiver.setHandleTimeoutType(None)
        assert receiver.getHandleTimeoutType() is timeout_type

    def test_get_set_init_value(self):
        """Test initValue accessor pair, chaining and None no-op."""
        receiver = NonqueuedReceiverComSpec()
        init_value = TextValueSpecification()
        assert receiver.setInitValue(init_value) is receiver
        assert receiver.getInitValue() is init_value
        receiver.setInitValue(None)
        assert receiver.getInitValue() is init_value

    def test_get_set_timeout_substitution_value(self):
        """Test timeoutSubstitutionValue accessor pair, chaining and None no-op."""
        receiver = NonqueuedReceiverComSpec()
        timeout_substitution_value = TextValueSpecification()
        assert receiver.setTimeoutSubstitutionValue(timeout_substitution_value) is receiver
        assert receiver.getTimeoutSubstitutionValue() is timeout_substitution_value
        receiver.setTimeoutSubstitutionValue(None)
        assert receiver.getTimeoutSubstitutionValue() is timeout_substitution_value


class TestHandleOutOfRangeStatusEnum:
    """Test cases for HandleOutOfRangeStatusEnum class (Table 4.61)."""

    def test_spec_note_is_verbatim(self):
        """Class docstring must be the Table 4.61 Note copied verbatim."""
        assert HandleOutOfRangeStatusEnum.__doc__.strip() == "This enumeration defines how the RTE handles values that are out of range."

    def test_members(self):
        """Test HandleOutOfRangeStatusEnum member values and registration order (Literal rows in displayed order)."""
        enum = HandleOutOfRangeStatusEnum()
        values = enum.getEnumValues()
        assert list(values) == [HandleOutOfRangeStatusEnum.INDICATE, HandleOutOfRangeStatusEnum.SILENT]
        assert HandleOutOfRangeStatusEnum.INDICATE == "INDICATE"
        assert HandleOutOfRangeStatusEnum.SILENT == "SILENT"

    def test_set_value_round_trip(self):
        """The enum is instantiable and takes its own members via setValue."""
        enum = HandleOutOfRangeStatusEnum()
        enum.setValue(HandleOutOfRangeStatusEnum.SILENT)
        assert enum.getValue() == "SILENT"


class TestHandleTimeoutEnum:
    """Test cases for HandleTimeoutEnum class (Table 4.65)."""

    def test_spec_note_is_verbatim(self):
        """Class docstring must be the Table 4.65 Note copied verbatim."""
        assert HandleTimeoutEnum.__doc__.strip() == "Strategies of handling a reception timeout violation."

    def test_members(self):
        """Test HandleTimeoutEnum member values and registration order (Literal rows in displayed order)."""
        enum = HandleTimeoutEnum()
        values = enum.getEnumValues()
        assert list(values) == [
            HandleTimeoutEnum.NONE,
            HandleTimeoutEnum.REPLACE,
            HandleTimeoutEnum.REPLACE_BY_TIMEOUT_SUBSTITUTION_VALUE,
        ]
        assert HandleTimeoutEnum.NONE == "NONE"
        assert HandleTimeoutEnum.REPLACE == "REPLACE"
        assert HandleTimeoutEnum.REPLACE_BY_TIMEOUT_SUBSTITUTION_VALUE == "REPLACE-BY-TIMEOUT-SUBSTITUTION-VALUE"

    def test_set_value_round_trip(self):
        """The enum is instantiable and takes its own members via setValue."""
        enum = HandleTimeoutEnum()
        enum.setValue(HandleTimeoutEnum.REPLACE_BY_TIMEOUT_SUBSTITUTION_VALUE)
        assert enum.getValue() == HandleTimeoutEnum.REPLACE_BY_TIMEOUT_SUBSTITUTION_VALUE


class TestQueuedReceiverComSpec:
    """Test class for QueuedReceiverComSpec class (Table 4.63)."""

    def test_spec_notes_are_verbatim(self):
        """Class and member docstrings must be the Table 4.63 Notes copied verbatim."""
        assert QueuedReceiverComSpec.__doc__.strip() == "Communication attributes specific to queued receiving."
        queue_length_note = "Length of queue for received events. [constr_1889]"
        assert QueuedReceiverComSpec.getQueueLength.__doc__.strip() == queue_length_note
        assert QueuedReceiverComSpec.setQueueLength.__doc__.strip() == queue_length_note + " A None value is a no-op and does not overwrite an existing queueLength."

    def test_base_and_inheritance_shape(self):
        """Spec Base = ARObject + RPortComSpec + ReceiverComSpec — Python base is ReceiverComSpec (most-derived, Table 4.60); inherited members are not flattened onto the subclass; setter return annotations resolve to the class (PEP 563 bare names, Rule 0003)."""
        assert issubclass(QueuedReceiverComSpec, ReceiverComSpec)
        assert issubclass(QueuedReceiverComSpec, RPortComSpec)
        assert issubclass(QueuedReceiverComSpec, ARObject)
        assert "dataElementRef" not in QueuedReceiverComSpec.__dict__ and "compositeNetworkRepresentations" not in QueuedReceiverComSpec.__dict__
        assert QueuedReceiverComSpec.__dict__["setQueueLength"].__annotations__["return"] == "QueuedReceiverComSpec"

    def test_initialization_defaults(self):
        """Test QueuedReceiverComSpec field defaults, including inherited base members."""
        receiver = QueuedReceiverComSpec()
        assert receiver.queueLength is None
        assert receiver.compositeNetworkRepresentations == []
        assert receiver.dataElementRef is None

    def test_get_set_queue_length(self):
        """Test queueLength accessor pair, chaining and None no-op."""
        receiver = QueuedReceiverComSpec()
        value = PositiveInteger()
        value.setValue("5")
        result = receiver.setQueueLength(value)
        assert result is receiver
        assert receiver.getQueueLength() is value
        receiver.setQueueLength(None)
        assert receiver.getQueueLength() is value


class TestHandleOutOfRangeEnum:
    """Test cases for HandleOutOfRangeEnum class (Table 4.72)."""

    def test_spec_note_is_verbatim(self):
        """Class docstring must be the Table 4.72 Note copied verbatim."""
        assert HandleOutOfRangeEnum.__doc__.strip() == "A value of this type is taken for controlling the range checking behavior of the AUTOSAR RTE."

    def test_members(self):
        """Test HandleOutOfRangeEnum member values and registration order (Literal rows in displayed order)."""
        enum = HandleOutOfRangeEnum()
        values = enum.getEnumValues()
        assert list(values) == [
            HandleOutOfRangeEnum.DEFAULT,
            HandleOutOfRangeEnum.EXTERNAL_REPLACEMENT,
            HandleOutOfRangeEnum.IGNORE,
            HandleOutOfRangeEnum.INVALID,
            HandleOutOfRangeEnum.NONE,
            HandleOutOfRangeEnum.SATURATE,
        ]
        assert HandleOutOfRangeEnum.DEFAULT == "DEFAULT"
        assert HandleOutOfRangeEnum.EXTERNAL_REPLACEMENT == "EXTERNAL-REPLACEMENT"
        assert HandleOutOfRangeEnum.IGNORE == "IGNORE"
        assert HandleOutOfRangeEnum.INVALID == "INVALID"
        assert HandleOutOfRangeEnum.NONE == "NONE"
        assert HandleOutOfRangeEnum.SATURATE == "SATURATE"

    def test_set_value_round_trip(self):
        """The enum is instantiable and takes its own members via setValue."""
        enum = HandleOutOfRangeEnum()
        enum.setValue(HandleOutOfRangeEnum.SATURATE)
        assert enum.getValue() == HandleOutOfRangeEnum.SATURATE


class TestReceptionComSpecProps:
    """Test class for ReceptionComSpecProps class (Table 4.64)."""

    def test_spec_notes_are_verbatim(self):
        """Class and member docstrings must be the Table 4.64 Notes copied verbatim."""
        assert ReceptionComSpecProps.__doc__.strip() == "This meta-class defines a set of reception attributes which the application software is assumed to implement."
        data_update_period_note = (
            "This attribute defines the period in which the application shall check for updated data. This attribute is used for the configuration "
            "of the E2E protection, but may also indicate a general data reception period."
        )
        assert ReceptionComSpecProps.getDataUpdatePeriod.__doc__.strip() == data_update_period_note
        assert ReceptionComSpecProps.setDataUpdatePeriod.__doc__.strip() == data_update_period_note + " A None value is a no-op and does not overwrite an existing dataUpdatePeriod."
        timeout_note = (
            "This attribute defines the time interval after which the application shall assume that the to be received data reception has timed out, "
            "i.e. the respective data has not been received for that amount of time."
        )
        assert ReceptionComSpecProps.getTimeout.__doc__.strip() == timeout_note
        assert ReceptionComSpecProps.setTimeout.__doc__.strip() == timeout_note + " A None value is a no-op and does not overwrite an existing timeout."

    def test_base_and_inheritance_shape(self):
        """Spec Base = ARObject — Python base is ARObject; setter return annotations resolve to the class (PEP 563 bare names, Rule 0003)."""
        assert issubclass(ReceptionComSpecProps, ARObject)
        for name in ("setDataUpdatePeriod", "setTimeout"):
            assert ReceptionComSpecProps.__dict__[name].__annotations__["return"] == "ReceptionComSpecProps"

    def test_initialization_defaults(self):
        props = ReceptionComSpecProps()
        assert props.dataUpdatePeriod is None
        assert props.timeout is None
        assert props.getDataUpdatePeriod() is None
        assert props.getTimeout() is None

    def test_get_set_data_update_period(self):
        props = ReceptionComSpecProps()
        value = TimeValue()
        value.setValue(0.02)
        result = props.setDataUpdatePeriod(value)
        assert result is props
        assert props.getDataUpdatePeriod() is value
        props.setDataUpdatePeriod(None)
        assert props.getDataUpdatePeriod() is value

    def test_get_set_timeout(self):
        props = ReceptionComSpecProps()
        value = TimeValue()
        value.setValue(2.5)
        result = props.setTimeout(value)
        assert result is props
        assert props.getTimeout() is value
        props.setTimeout(None)
        assert props.getTimeout() is value
