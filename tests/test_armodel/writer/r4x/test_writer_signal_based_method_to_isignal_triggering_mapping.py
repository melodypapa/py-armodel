"""Writer round-trip tests for SignalBasedMethodToISignalTriggeringMapping (legacy;
R22-11 AUTOSAR_TPS_ManifestSpecification.pdf Table 13.6, p.684; R23-11 XSD
SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING, atp.Status="removed").

Serialized through writeSignalBasedMethodToISignalTriggeringMapping; XSD group order
(AUTOSAR_00052.xsd, l.106864) is CALL-SIGNAL-TRIGGERING-REF → METHOD-REF →
RETURN-SIGNAL-TRIGGERING-REF. writeSignalBasedMethodToISignalTriggeringMapping must
call writeIdentifiable exactly once for the Identifiable level (S/T, UUID, SHORT-NAME).
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.SignalBasedCommunication import (
    SignalBasedMethodToISignalTriggeringMapping,
)
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    DateTime,
    RefType,
    String,
)
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"

UUID_VALUE = "4f4a5b6c-7d8e-49a0-b1c2-3d4e5f6a7b8d"

XSD_CHILD_ORDER = [
    "CALL-SIGNAL-TRIGGERING-REF",
    "METHOD-REF",
    "RETURN-SIGNAL-TRIGGERING-REF",
]


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _with_ns(parent: ET.Element) -> ET.Element:
    return ET.fromstring(
        ET.tostring(parent)
        .decode("utf-8")
        .replace(
            "<SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING>",
            "<SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING xmlns='%s'>" % NS,
            1,
        )
    )


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _populate(mapping: SignalBasedMethodToISignalTriggeringMapping):
    mapping.setCallSignalTriggeringRef(_ref("I-SIGNAL-TRIGGERING", "/Triggerings/Call"))
    mapping.setMethodRef(_ref("CLIENT-SERVER-OPERATION", "/Interfaces/Svc/Operations/op"))
    mapping.setReturnSignalTriggeringRef(_ref("I-SIGNAL-TRIGGERING", "/Triggerings/Return"))


def _write(mapping: SignalBasedMethodToISignalTriggeringMapping) -> ET.Element:
    parent = ET.Element("PARENT")
    ARXMLWriterR4_0_3().writeSignalBasedMethodToISignalTriggeringMapping(parent, mapping)
    return parent.find("SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING")


class TestWriteSignalBasedMethodToISignalTriggeringMapping:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_empty(self):
        mapping = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        node = _write(mapping)

        for tag in XSD_CHILD_ORDER:
            assert node.find(tag) is None, tag

    def test_write_full_child_order_matches_xsd(self):
        mapping = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        _populate(mapping)

        node = _write(mapping)
        tags = [child.tag for child in node]
        assert [tag for tag in tags if tag in XSD_CHILD_ORDER] == XSD_CHILD_ORDER

    def test_write_full_field_values(self):
        mapping = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        _populate(mapping)

        node = _write(mapping)
        assert node.find("CALL-SIGNAL-TRIGGERING-REF").text == "/Triggerings/Call"
        assert node.find("CALL-SIGNAL-TRIGGERING-REF").attrib["DEST"] == "I-SIGNAL-TRIGGERING"
        assert node.find("METHOD-REF").text == "/Interfaces/Svc/Operations/op"
        assert node.find("RETURN-SIGNAL-TRIGGERING-REF").text == "/Triggerings/Return"

    def test_round_trip_full(self):
        mapping = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        _populate(mapping)

        node = _write(mapping)
        reloaded = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        ARXMLParser().readSignalBasedMethodToISignalTriggeringMapping(_with_ns(node), reloaded)

        assert reloaded.getShortName() == "Mapping1"
        assert reloaded.getCallSignalTriggeringRef().getValue() == "/Triggerings/Call"
        assert reloaded.getMethodRef().getValue() == "/Interfaces/Svc/Operations/op"
        assert reloaded.getReturnSignalTriggeringRef().getValue() == "/Triggerings/Return"

    def test_round_trip_base_level_attributes(self):
        mapping = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        mapping.setUuid(String().setValue(UUID_VALUE))
        mapping.setChecksum(String().setValue("5"))
        mapping.setTimestamp(DateTime().setValue("2025-04-04T00:00:00Z"))

        node = _write(mapping)
        assert node.attrib["UUID"] == UUID_VALUE
        assert node.attrib["S"] == "5"
        assert node.attrib["T"] == "2025-04-04T00:00:00Z"

        reloaded = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        ARXMLParser().readSignalBasedMethodToISignalTriggeringMapping(_with_ns(node), reloaded)
        assert reloaded.getUuid().getValue() == UUID_VALUE
        assert reloaded.getChecksum().getValue() == "5"
        assert reloaded.getTimestamp().getValue() == "2025-04-04T00:00:00Z"

    def test_round_trip_empty(self):
        mapping = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")

        node = _write(mapping)
        reloaded = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        ARXMLParser().readSignalBasedMethodToISignalTriggeringMapping(_with_ns(node), reloaded)

        assert reloaded.getCallSignalTriggeringRef() is None
        assert reloaded.getMethodRef() is None
        assert reloaded.getReturnSignalTriggeringRef() is None
