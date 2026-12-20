"""Writer tests for EmptySignalMapping (Table 5.25) and SequenceCounterMapping
(Table 5.23), both R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf. SYSTEM-SIGNAL-REF emitted
in XSD group order; validation ON for save/load.
"""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import EmptySignalMapping, SequenceCounterMapping
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


def _ref(value: str) -> RefType:
    ref = RefType()
    ref.setDest("SYSTEM-SIGNAL")
    ref.setValue(value)
    return ref


class TestWriteEmptyAndSequenceCounterMapping:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_empty_signal_mapping(self):
        parent = ET.Element("PARENT")
        mapping = EmptySignalMapping()
        mapping.setSystemSignal(_ref("/AUTOSAR/System/S/Sig"))
        ARXMLWriterR4_0_3().writeEmptySignalMapping(parent, "EMPTY-SIGNAL", mapping)
        element = parent.find("EMPTY-SIGNAL")
        assert [child.tag for child in element] == ["SYSTEM-SIGNAL-REF"]
        assert element.find("SYSTEM-SIGNAL-REF").attrib["DEST"] == "SYSTEM-SIGNAL"

    def test_write_sequence_counter_mapping(self):
        parent = ET.Element("PARENT")
        mapping = SequenceCounterMapping()
        mapping.setSystemSignal(_ref("/AUTOSAR/System/S/Sig"))
        ARXMLWriterR4_0_3().writeSequenceCounterMapping(parent, "SEQUENCE-COUNTER", mapping)
        element = parent.find("SEQUENCE-COUNTER")
        assert [child.tag for child in element] == ["SYSTEM-SIGNAL-REF"]
        assert element.find("SYSTEM-SIGNAL-REF").attrib["DEST"] == "SYSTEM-SIGNAL"

    def test_write_empty_omits_tag(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeEmptySignalMapping(parent, "EMPTY-SIGNAL", EmptySignalMapping())
        assert len(list(parent.find("EMPTY-SIGNAL"))) == 0

    def test_round_trip_empty_signal(self):
        parent = ET.Element("PARENT", {"xmlns": NS})
        mapping = EmptySignalMapping()
        mapping.setSystemSignal(_ref("/AUTOSAR/System/S/Sig"))
        ARXMLWriterR4_0_3().writeEmptySignalMapping(parent, "EMPTY-SIGNAL", mapping)
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        result = ARXMLParser().readEmptySignalMapping(reparsed.find("{%s}EMPTY-SIGNAL" % NS))
        assert result.getSystemSignal().getValue() == "/AUTOSAR/System/S/Sig"

    def test_round_trip_sequence_counter(self):
        parent = ET.Element("PARENT", {"xmlns": NS})
        mapping = SequenceCounterMapping()
        mapping.setSystemSignal(_ref("/AUTOSAR/System/S/Sig"))
        ARXMLWriterR4_0_3().writeSequenceCounterMapping(parent, "SEQUENCE-COUNTER", mapping)
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        result = ARXMLParser().readSequenceCounterMapping(reparsed.find("{%s}SEQUENCE-COUNTER" % NS))
        assert result.getSystemSignal().getValue() == "/AUTOSAR/System/S/Sig"
