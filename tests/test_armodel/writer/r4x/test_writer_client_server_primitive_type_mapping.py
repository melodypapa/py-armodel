"""Writer tests for ClientServerPrimitiveTypeMapping (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf
Table 5.26, p.136; R23-11 XSD CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING, atp.Status="removed").

Elements are emitted in XSD group order. Validation is ON for both save and load.
"""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerPrimitiveTypeMapping
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _populated() -> ClientServerPrimitiveTypeMapping:
    mapping = ClientServerPrimitiveTypeMapping()
    mapping.setArgument(_ref("ARGUMENT-DATA-PROTOTYPE", "/AUTOSAR/PortInterfaces/I/Op/arg"))
    mapping.setSystemSignal(_ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/Sig"))
    return mapping


class TestWriteClientServerPrimitiveTypeMapping:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_in_xsd_order(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeClientServerPrimitiveTypeMapping(parent, "CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING", _populated())
        element = parent.find("CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING")
        assert [child.tag for child in element] == ["ARGUMENT-REF", "SYSTEM-SIGNAL-REF"]
        assert element.find("ARGUMENT-REF").attrib["DEST"] == "ARGUMENT-DATA-PROTOTYPE"
        assert element.find("SYSTEM-SIGNAL-REF").attrib["DEST"] == "SYSTEM-SIGNAL"

    def test_write_unset_fields_omit_tags(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeClientServerPrimitiveTypeMapping(parent, "CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING", ClientServerPrimitiveTypeMapping())
        assert len(list(parent.find("CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING"))) == 0

    def test_write_then_read_preserves_field_values(self):
        parent = ET.Element("PARENT", {"xmlns": NS})
        ARXMLWriterR4_0_3().writeClientServerPrimitiveTypeMapping(parent, "CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING", _populated())
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        mapping = ARXMLParser().readClientServerPrimitiveTypeMapping(reparsed.find("{%s}CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING" % NS))
        assert mapping.getArgument().getDest() == "ARGUMENT-DATA-PROTOTYPE"
        assert mapping.getArgument().getValue() == "/AUTOSAR/PortInterfaces/I/Op/arg"
        assert mapping.getSystemSignal().getDest() == "SYSTEM-SIGNAL"
        assert mapping.getSystemSignal().getValue() == "/AUTOSAR/System/S/Sig"
