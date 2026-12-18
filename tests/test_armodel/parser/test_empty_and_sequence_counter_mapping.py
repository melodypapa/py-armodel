"""Parser tests for EmptySignalMapping (Table 5.25) and SequenceCounterMapping
(Table 5.23), both R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf; R23-11 XSD
EMPTY-SIGNAL-MAPPING / SEQUENCE-COUNTER-MAPPING with atp.Status="removed").
"""

from tests.test_armodel.parser._helpers import _snip


class TestReadEmptySignalMapping:
    def test_reads_field_values(self, parser):
        inner = '<SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/Sig</SYSTEM-SIGNAL-REF>'
        mapping = parser.readEmptySignalMapping(_snip(inner, root_tag="EMPTY-SIGNAL"))
        assert type(mapping).__name__ == "EmptySignalMapping"
        assert mapping.getSystemSignal().getDest() == "SYSTEM-SIGNAL"
        assert mapping.getSystemSignal().getValue() == "/AUTOSAR/System/S/Sig"

    def test_empty_element_leaves_field_unset(self, parser):
        mapping = parser.readEmptySignalMapping(_snip("", root_tag="EMPTY-SIGNAL"))
        assert mapping.getSystemSignal() is None


class TestReadSequenceCounterMapping:
    def test_reads_field_values(self, parser):
        inner = '<SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/AUTOSAR/System/S/Sig</SYSTEM-SIGNAL-REF>'
        mapping = parser.readSequenceCounterMapping(_snip(inner, root_tag="SEQUENCE-COUNTER"))
        assert type(mapping).__name__ == "SequenceCounterMapping"
        assert mapping.getSystemSignal().getDest() == "SYSTEM-SIGNAL"
        assert mapping.getSystemSignal().getValue() == "/AUTOSAR/System/S/Sig"

    def test_empty_element_leaves_field_unset(self, parser):
        mapping = parser.readSequenceCounterMapping(_snip("", root_tag="SEQUENCE-COUNTER"))
        assert mapping.getSystemSignal() is None
