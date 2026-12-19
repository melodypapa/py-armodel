"""Model tests for SignalIPduCounter (legacy; R4.3.1 AUTOSAR_TPS_SystemTemplate.pdf Table 6.22, p.225; R23-11 XSD SIGNAL-I-PDU-COUNTER, atp.Status="removed")."""

import inspect

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Integer
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import SignalIPduCounter

CLASS_NOTE = (
    "A PduCounter is included in a predefined set of Pdus and used to ensure that a sequence of Pdus is maintained. "
    "The counter is incremented when a Pdu is transmitted. The receivers check if the received Pdu is the next one in sequence."
)
SIZE_NOTE = "Size of PduCounter expressed in bits. Range: 1..8"
START_POSITION_NOTE = "Position of PduCounter expressed in bits. Note that PduCounter is not allowed to cross a byte border."
THRESHOLD_NOTE = "Threshold value of IPduCounter algorithm. See AUTOSAR COM Spec for more details."


class TestSignalIPduCounter:
    def test_class_docstring_note(self):
        assert inspect.cleandoc(SignalIPduCounter.__doc__) == CLASS_NOTE

    def test_init_has_no_docstring(self):
        assert SignalIPduCounter.__init__.__doc__ is None

    def test_member_docstrings_verbatim(self):
        for method_name, note in (
            ("getPduCounterSize", SIZE_NOTE),
            ("setPduCounterSize", SIZE_NOTE),
            ("getPduCounterStartPosition", START_POSITION_NOTE),
            ("setPduCounterStartPosition", START_POSITION_NOTE),
            ("getPduCounterThreshold", THRESHOLD_NOTE),
            ("setPduCounterThreshold", THRESHOLD_NOTE),
        ):
            doc = inspect.cleandoc(getattr(SignalIPduCounter, method_name).__doc__)
            assert doc.splitlines()[0] == note, method_name

    def test_inheritance(self):
        assert issubclass(SignalIPduCounter, ARObject)
        assert not issubclass(SignalIPduCounter, Identifiable)

    def test_concrete_instantiation(self):
        counter = SignalIPduCounter()
        assert isinstance(counter, ARObject)

    def test_initialization_defaults(self):
        counter = SignalIPduCounter()
        assert counter.getPduCounterSize() is None
        assert counter.getPduCounterStartPosition() is None
        assert counter.getPduCounterThreshold() is None

    def test_get_set_pdu_counter_size(self):
        counter = SignalIPduCounter()
        value = Integer().setValue("8")
        assert counter.setPduCounterSize(value) is counter
        assert counter.getPduCounterSize() is value
        assert counter.getPduCounterSize().getValue() == 8
        counter.setPduCounterSize(None)
        assert counter.getPduCounterSize() is value

    def test_get_set_pdu_counter_start_position(self):
        counter = SignalIPduCounter()
        value = Integer().setValue("16")
        assert counter.setPduCounterStartPosition(value) is counter
        assert counter.getPduCounterStartPosition() is value
        assert counter.getPduCounterStartPosition().getValue() == 16
        counter.setPduCounterStartPosition(None)
        assert counter.getPduCounterStartPosition() is value

    def test_get_set_pdu_counter_threshold(self):
        counter = SignalIPduCounter()
        value = Integer().setValue("3")
        assert counter.setPduCounterThreshold(value) is counter
        assert counter.getPduCounterThreshold() is value
        assert counter.getPduCounterThreshold().getValue() == 3
        counter.setPduCounterThreshold(None)
        assert counter.getPduCounterThreshold() is value
