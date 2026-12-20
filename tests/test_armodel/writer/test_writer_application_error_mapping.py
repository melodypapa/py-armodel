"""Writer tests for ApplicationErrorMapping (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf
Table 5.24, p.135; R23-11 XSD APPLICATION-ERROR-MAPPING, atp.Status="removed").

SYSTEM-SIGNAL-REF is emitted in XSD group order. Validation is ON for both save
and load; the ARObject base state is written via writeARObject.
"""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ApplicationErrorMapping
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _populated_mapping() -> ApplicationErrorMapping:
    mapping = ApplicationErrorMapping()
    mapping.setSystemSignal(_ref("SYSTEM-SIGNAL", "/AUTOSAR/System/MySystem/MySystemSignal"))
    return mapping


class TestWriteApplicationErrorMapping:
    """Field-value tests for writeApplicationErrorMapping."""

    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_field_values_in_xsd_order(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeApplicationErrorMapping(parent, "APPLICATION-ERROR", _populated_mapping())
        mapping_element = parent.find("APPLICATION-ERROR")
        assert mapping_element is not None
        assert [child.tag for child in mapping_element] == ["SYSTEM-SIGNAL-REF"]
        ref = mapping_element.find("SYSTEM-SIGNAL-REF")
        assert ref.attrib["DEST"] == "SYSTEM-SIGNAL"
        assert ref.text == "/AUTOSAR/System/MySystem/MySystemSignal"

    def test_write_unset_field_omits_tag(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeApplicationErrorMapping(parent, "APPLICATION-ERROR", ApplicationErrorMapping())
        mapping_element = parent.find("APPLICATION-ERROR")
        assert mapping_element is not None
        assert len(list(mapping_element)) == 0

    def test_write_then_read_preserves_field_values(self):
        parent = ET.Element("PARENT", {"xmlns": NS})
        ARXMLWriterR4_0_3().writeApplicationErrorMapping(parent, "APPLICATION-ERROR", _populated_mapping())
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        mapping = ARXMLParser().readApplicationErrorMapping(reparsed.find("{%s}APPLICATION-ERROR" % NS))
        assert mapping.getSystemSignal().getDest() == "SYSTEM-SIGNAL"
        assert mapping.getSystemSignal().getValue() == "/AUTOSAR/System/MySystem/MySystemSignal"
