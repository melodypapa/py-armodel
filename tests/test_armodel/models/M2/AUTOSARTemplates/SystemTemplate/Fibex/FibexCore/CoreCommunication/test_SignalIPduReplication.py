"""Model tests for SignalIPduReplication (legacy; R4.3.1 AUTOSAR_TPS_SystemTemplate.pdf Table 6.23, p.225; R23-11 XSD SIGNAL-I-PDU-REPLICATION, atp.Status="removed")."""

import inspect

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Integer, RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import SignalIPduReplication


def _ref(value: str) -> RefType:
    ref = RefType()
    ref.setDest("I-SIGNAL-I-PDU")
    ref.setValue(value)
    return ref


CLASS_NOTE = (
    "PduReplication is a form of redundancy where the data content of one ISignalIPdu (source) is transmitted inside "
    "a set of replica ISignalIPdus. These ISignalIPdus (copies) have different Pdu IDs, identical PduCounters, "
    "identical data content and are transmitted with the same frequency."
)
VOTING_NOTE = "Number of identical IPdus needed for successful voting (1-3)."
REPLICA_NOTE = "Reference to replica Pdus of this IPdu."


class TestSignalIPduReplication:
    MEMBERS = ["pduReplicationVoting", "replicaPdusRefs"]

    def test_class_docstring_note(self):
        assert inspect.cleandoc(SignalIPduReplication.__doc__) == CLASS_NOTE

    def test_init_has_no_docstring(self):
        assert SignalIPduReplication.__init__.__doc__ is None

    def test_member_docstrings_verbatim(self):
        for method_name, note in (
            ("getPduReplicationVoting", VOTING_NOTE),
            ("setPduReplicationVoting", VOTING_NOTE),
            ("addReplicaPdusRef", REPLICA_NOTE),
            ("getReplicaPdusRefs", REPLICA_NOTE),
        ):
            doc = inspect.cleandoc(getattr(SignalIPduReplication, method_name).__doc__)
            assert doc.splitlines()[0] == note, method_name

    def test_inheritance(self):
        assert issubclass(SignalIPduReplication, ARObject)
        assert not issubclass(SignalIPduReplication, Identifiable)

    def test_concrete_instantiation(self):
        replication = SignalIPduReplication()
        assert isinstance(replication, ARObject)

    def test_initialization_defaults(self):
        replication = SignalIPduReplication()
        assert replication.getPduReplicationVoting() is None
        assert replication.getReplicaPdusRefs() == []

    def test_get_set_pdu_replication_voting(self):
        replication = SignalIPduReplication()

        voting = Integer().setValue("2")
        assert replication.setPduReplicationVoting(voting) is replication
        assert replication.getPduReplicationVoting() is voting
        assert replication.getPduReplicationVoting().getValue() == 2
        replication.setPduReplicationVoting(None)
        assert replication.getPduReplicationVoting() is voting

    def test_add_get_replica_pdus_refs(self):
        replication = SignalIPduReplication()

        ref1 = _ref("/Pdu1")
        ref2 = _ref("/Pdu2")
        assert replication.addReplicaPdusRef(ref1) is replication
        assert replication.addReplicaPdusRef(ref2) is replication
        assert replication.getReplicaPdusRefs() == [ref1, ref2]
        replication.addReplicaPdusRef(None)
        assert replication.getReplicaPdusRefs() == [ref1, ref2]
