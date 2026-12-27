"""Legacy 2.x/3.x writer activation for ApplicationErrorMapping (R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf
Table 5.24, p.135).

The class is first declared by the R2.1.18 XSD; R2.0 has no declaration and its writer must
refuse activation (Rule 0039.3). Active legacy releases emit the legacy wrapper shape
``APPLICATION-ERRORS`` / ``APPLICATION-ERROR-MAPPING`` / ``SYSTEM-SIGNAL-REF``.
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ApplicationErrorMapping
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.legacy.arxml_writer_r2_0 import ARXMLWriterR2_0
from armodel.writer.legacy.arxml_writer_r2_1_18 import ARXMLWriterR2_1_18
from armodel.writer.legacy.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3

NS = "http://autosar.org/schema/r4.0"


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _populated_mapping() -> ApplicationErrorMapping:
    mapping = ApplicationErrorMapping()
    mapping.setSystemSignal(_ref("SYSTEM-SIGNAL", "/AUTOSAR/System/S/AppErr"))
    return mapping


class TestLegacyWriteApplicationErrorMapping:
    """Field-value tests for the legacy writer activation of ApplicationErrorMapping."""

    def test_r2_0_refuses_activation(self):
        with pytest.raises(NotImplementedError):
            ARXMLWriterR2_0().writeApplicationErrorMapping(ET.Element("PARENT"), _populated_mapping())

    def test_r2_1_18_emits_legacy_wrapper(self):
        parent = ET.Element("PARENT", {"xmlns": NS})
        ARXMLWriterR2_1_18().writeApplicationErrorMapping(parent, _populated_mapping())
        error = parent.find("APPLICATION-ERRORS/APPLICATION-ERROR-MAPPING")
        assert error is not None
        ref = error.find("SYSTEM-SIGNAL-REF")
        assert ref.attrib["DEST"] == "SYSTEM-SIGNAL"
        assert ref.text == "/AUTOSAR/System/S/AppErr"

    def test_r3_2_3_inherits_real_body(self):
        parent = ET.Element("PARENT", {"xmlns": NS})
        ARXMLWriterR3_2_3().writeApplicationErrorMapping(parent, _populated_mapping())
        assert parent.find("APPLICATION-ERRORS/APPLICATION-ERROR-MAPPING/SYSTEM-SIGNAL-REF") is not None

    def test_write_then_read_preserves_field_values(self):
        parent = ET.Element("PARENT", {"xmlns": NS})
        ARXMLWriterR3_2_3().writeApplicationErrorMapping(parent, _populated_mapping())
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        mapping = ARXMLParser().readApplicationErrorMapping(reparsed.find("{%s}APPLICATION-ERRORS/{%s}APPLICATION-ERROR-MAPPING" % (NS, NS)))
        assert mapping.getSystemSignal().getDest() == "SYSTEM-SIGNAL"
        assert mapping.getSystemSignal().getValue() == "/AUTOSAR/System/S/AppErr"
