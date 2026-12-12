"""Model tests for DiagnosticServiceTable (Table 4.16, p.59)."""

import inspect

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonDiagnostics import DiagnosticCommonElement
from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.DiagnosticContribution import DiagnosticContributionSet, DiagnosticProtocol, DiagnosticServiceTable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import DiagnosticCommonProps
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, NameToken, PositiveInteger, RefType

NOTE = "This meta-class represents a model of a diagnostic service table, i.e. the UDS services applicable for a given ECU. Tags: atp.recommendedPackage=DiagnosticServiceTables"
DIAGNOSTIC_CONNECTION_NOTE = (
    "This represents the DiagnosticConnection that is taken for handling the data transmission for the enclosing DiagnosticServiceTable. "
    "It is possible to refer to more than one diagnostic Connections in order to support more than one diagnostic tester. "
    "Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=diagnosticConnection.diagnosticConnection, diagnosticConnection.variationPoint.shortLabel vh.latestBindingTime=postBuild"
)
ECU_INSTANCE_NOTE = "This represents the applicable EcuInstance for this DiagnosticServiceTable. Stereotypes: atpSplitable Tags: atp.Splitkey=ecuInstance"
PROTOCOL_KIND_NOTE = "This identifies the applicable protocol."
SERVICE_INSTANCE_NOTE = (
    "This represents the collection of DiagnosticService Instances to be considered in the scope of this Diagnostic ServiceTable, " "Stereotypes: atpSplitable Tags: atp.Splitkey=serviceInstance"
)


def _ref(dest, value):
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _table():
    parent = AUTOSAR.getInstance()
    ar_root = parent.createARPackage("DiagPkg")
    return DiagnosticServiceTable(ar_root, "TestDiagnosticTable")


class TestDiagnosticServiceTable:
    """Test cases for DiagnosticServiceTable class (Table 4.16, p.59)."""

    def test_is_diagnostic_common_element_subclass(self):
        assert issubclass(DiagnosticServiceTable, DiagnosticCommonElement)
        assert issubclass(DiagnosticServiceTable, Identifiable)

    def test_class_docstring_is_spec_note_verbatim(self):
        assert DiagnosticServiceTable.__doc__ == NOTE

    def test_init_has_no_docstring(self):
        assert DiagnosticServiceTable.__init__.__doc__ is None

    def test_defaults_in_spec_displayed_order(self):
        table = _table()
        assert list(table.__dict__)[-4:] == ["diagnosticConnectionRefs", "ecuInstanceRef", "protocolKind", "serviceInstanceRefs"]
        assert table.getDiagnosticConnectionRefs() == []
        assert table.getEcuInstanceRef() is None
        assert table.getProtocolKind() is None
        assert table.getServiceInstanceRefs() == []

    def test_member_comments_are_spec_notes_verbatim(self):
        source = inspect.getsource(DiagnosticServiceTable.__init__)
        assert "# " + DIAGNOSTIC_CONNECTION_NOTE in source
        assert "# " + ECU_INSTANCE_NOTE in source
        assert "# " + PROTOCOL_KIND_NOTE in source
        assert "# " + SERVICE_INSTANCE_NOTE in source

    def test_add_diagnostic_connection_ref_appends_none_no_op_returns_self(self):
        table = _table()
        ref1 = _ref("DIAGNOSTIC-CONNECTION", "/Diag/Conns/Dc1")
        ref2 = _ref("DIAGNOSTIC-CONNECTION", "/Diag/Conns/Dc2")
        assert table.addDiagnosticConnectionRef(ref1) is table
        table.addDiagnosticConnectionRef(ref2)
        assert table.getDiagnosticConnectionRefs() == [ref1, ref2]
        assert table.addDiagnosticConnectionRef(None) is table
        assert table.getDiagnosticConnectionRefs() == [ref1, ref2]

    def test_ecu_instance_ref_round_trip(self):
        table = _table()
        ref = _ref("ECU-INSTANCE", "/System/EcuInstances/EcuInst1")
        assert table.setEcuInstanceRef(ref) is table
        assert table.getEcuInstanceRef() is ref

    def test_ecu_instance_ref_setter_none_is_no_op(self):
        table = _table()
        ref = _ref("ECU-INSTANCE", "/System/EcuInstances/EcuInst1")
        table.setEcuInstanceRef(ref)
        assert table.setEcuInstanceRef(None) is table
        assert table.getEcuInstanceRef() is ref

    def test_protocol_kind_round_trip(self):
        table = _table()
        kind = NameToken().setValue("UDS")
        assert table.setProtocolKind(kind) is table
        assert table.getProtocolKind() is kind

    def test_protocol_kind_setter_none_is_no_op(self):
        table = _table()
        kind = NameToken().setValue("UDS")
        table.setProtocolKind(kind)
        assert table.setProtocolKind(None) is table
        assert table.getProtocolKind() is kind

    def test_add_service_instance_ref_appends_none_no_op_returns_self(self):
        table = _table()
        ref1 = _ref("DIAGNOSTIC-ECU-RESET", "/Diag/Instances/Der1")
        ref2 = _ref("DIAGNOSTIC-SESSION-CONTROL", "/Diag/Instances/Dsc1")
        assert table.addServiceInstanceRef(ref1) is table
        table.addServiceInstanceRef(ref2)
        assert table.getServiceInstanceRefs() == [ref1, ref2]
        assert table.addServiceInstanceRef(None) is table
        assert table.getServiceInstanceRefs() == [ref1, ref2]

    def test_accessor_docstrings_are_spec_notes_verbatim(self):
        import inspect

        assert inspect.cleandoc(DiagnosticServiceTable.getDiagnosticConnectionRefs.__doc__) == DIAGNOSTIC_CONNECTION_NOTE
        assert inspect.cleandoc(DiagnosticServiceTable.addDiagnosticConnectionRef.__doc__) == (DIAGNOSTIC_CONNECTION_NOTE + "\n\nA None value does not extend the diagnosticConnectionRefs list.")
        assert inspect.cleandoc(DiagnosticServiceTable.getEcuInstanceRef.__doc__) == ECU_INSTANCE_NOTE
        assert inspect.cleandoc(DiagnosticServiceTable.setEcuInstanceRef.__doc__) == (ECU_INSTANCE_NOTE + "\n\nA None value is a no-op and does not overwrite an existing ecuInstanceRef.")
        assert inspect.cleandoc(DiagnosticServiceTable.getProtocolKind.__doc__) == PROTOCOL_KIND_NOTE
        assert inspect.cleandoc(DiagnosticServiceTable.setProtocolKind.__doc__) == (PROTOCOL_KIND_NOTE + "\n\nA None value is a no-op and does not overwrite an existing protocolKind.")
        assert inspect.cleandoc(DiagnosticServiceTable.getServiceInstanceRefs.__doc__) == SERVICE_INSTANCE_NOTE
        assert inspect.cleandoc(DiagnosticServiceTable.addServiceInstanceRef.__doc__) == (SERVICE_INSTANCE_NOTE + "\n\nA None value does not extend the serviceInstanceRefs list.")


class TestDiagnosticContributionSet:
    """
    Test class for DiagnosticContributionSet functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.14, p.57
    """

    def _create_set(self) -> DiagnosticContributionSet:
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        return DiagnosticContributionSet(ar_root, "TestContributionSet")

    def test_initialization(self):
        """
        Test that DiagnosticContributionSet is initialized with the spec defaults.
        """
        obj = self._create_set()

        assert obj.getShortName() == "TestContributionSet"
        assert isinstance(obj, ARElement)
        assert obj.getCommonProperties() is None
        assert obj.getElementRefs() == []
        assert obj.getServiceTableRefs() == []

    def test_get_set_common_properties(self):
        """
        Test getCommonProperties and setCommonProperties round-trip and None no-op.
        """
        obj = self._create_set()

        common_properties = DiagnosticCommonProps()
        result = obj.setCommonProperties(common_properties)
        assert result is obj  # method chaining
        assert obj.getCommonProperties() is common_properties

        result = obj.setCommonProperties(None)
        assert result is obj  # method chaining with None
        assert obj.getCommonProperties() is common_properties  # None is a no-op

    def test_add_element_ref(self):
        """
        Test addElementRef appends, returns self and ignores None.
        """
        obj = self._create_set()

        ref = RefType()
        ref.setDest("DIAGNOSTIC-COMMON-ELEMENT")
        ref.setValue("/AUTOSAR/DiagnosticCommonElements/Did")
        result = obj.addElementRef(ref)
        assert result is obj  # method chaining
        assert obj.getElementRefs() == [ref]

        result = obj.addElementRef(None)
        assert result is obj  # method chaining with None
        assert obj.getElementRefs() == [ref]  # None is a no-op

    def test_add_service_table_ref(self):
        """
        Test addServiceTableRef appends, returns self and ignores None.
        """
        obj = self._create_set()

        ref = RefType()
        ref.setDest("DIAGNOSTIC-SERVICE-TABLE")
        ref.setValue("/AUTOSAR/DiagnosticServiceTables/Table")
        result = obj.addServiceTableRef(ref)
        assert result is obj  # method chaining
        assert obj.getServiceTableRefs() == [ref]

        result = obj.addServiceTableRef(None)
        assert result is obj  # method chaining with None
        assert obj.getServiceTableRefs() == [ref]  # None is a no-op


class TestDiagnosticProtocol:
    """
    Test class for DiagnosticProtocol functionality.

    Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.15, p.58
    """

    def _create_protocol(self) -> DiagnosticProtocol:
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        return DiagnosticProtocol(ar_root, "TestProtocol")

    def test_initialization(self):
        """
        Test that DiagnosticProtocol is initialized with the spec defaults.
        """
        obj = self._create_protocol()

        assert obj.getShortName() == "TestProtocol"
        assert isinstance(obj, DiagnosticCommonElement)
        assert isinstance(obj, ARElement)
        assert obj.getDiagnosticConnectionRefs() == []
        assert obj.getPriority() is None
        assert obj.getProtocolKind() is None
        assert obj.getSendRespPendOnTransToBoot() is None
        assert obj.getServiceTableRef() is None

    def test_add_diagnostic_connection_ref(self):
        """
        Test addDiagnosticConnectionRef appends, returns self and ignores None.
        """
        obj = self._create_protocol()

        ref = RefType()
        ref.setDest("DIAGNOSTIC-CONNECTION")
        ref.setValue("/AUTOSAR/DiagnosticConnections/Conn")
        result = obj.addDiagnosticConnectionRef(ref)
        assert result is obj  # method chaining
        assert obj.getDiagnosticConnectionRefs() == [ref]

        result = obj.addDiagnosticConnectionRef(None)
        assert result is obj  # method chaining with None
        assert obj.getDiagnosticConnectionRefs() == [ref]  # None is a no-op

    def test_get_set_priority(self):
        """
        Test getPriority and setPriority round-trip and None no-op.
        """
        obj = self._create_protocol()

        priority = PositiveInteger()
        priority.setValue("5")
        result = obj.setPriority(priority)
        assert result is obj  # method chaining
        assert obj.getPriority() is priority
        assert obj.getPriority().getValue() == 5

        result = obj.setPriority(None)
        assert result is obj  # method chaining with None
        assert obj.getPriority() is priority  # None is a no-op

    def test_get_set_protocol_kind(self):
        """
        Test getProtocolKind and setProtocolKind round-trip and None no-op.
        """
        obj = self._create_protocol()

        protocol_kind = NameToken()
        protocol_kind.setValue("UDS")
        result = obj.setProtocolKind(protocol_kind)
        assert result is obj  # method chaining
        assert obj.getProtocolKind() is protocol_kind
        assert obj.getProtocolKind().getValue() == "UDS"

        result = obj.setProtocolKind(None)
        assert result is obj  # method chaining with None
        assert obj.getProtocolKind() is protocol_kind  # None is a no-op

    def test_get_set_send_resp_pend_on_trans_to_boot(self):
        """
        Test getSendRespPendOnTransToBoot and setSendRespPendOnTransToBoot round-trip and None no-op.
        """
        obj = self._create_protocol()

        send_resp_pend = Boolean()
        send_resp_pend.setValue(True)
        result = obj.setSendRespPendOnTransToBoot(send_resp_pend)
        assert result is obj  # method chaining
        assert obj.getSendRespPendOnTransToBoot() is send_resp_pend

        result = obj.setSendRespPendOnTransToBoot(None)
        assert result is obj  # method chaining with None
        assert obj.getSendRespPendOnTransToBoot() is send_resp_pend  # None is a no-op

    def test_get_set_service_table_ref(self):
        """
        Test getServiceTableRef and setServiceTableRef round-trip and None no-op.
        """
        obj = self._create_protocol()

        ref = RefType()
        ref.setDest("DIAGNOSTIC-SERVICE-TABLE")
        ref.setValue("/AUTOSAR/DiagnosticServiceTables/Table")
        result = obj.setServiceTableRef(ref)
        assert result is obj  # method chaining
        assert obj.getServiceTableRef() is ref

        result = obj.setServiceTableRef(None)
        assert result is obj  # method chaining with None
        assert obj.getServiceTableRef() is ref  # None is a no-op
