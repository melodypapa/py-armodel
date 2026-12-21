"""Parser tests for SignalBasedMethodToISignalTriggeringMapping (legacy; R22-11
AUTOSAR_TPS_ManifestSpecification.pdf Table 13.6, p.684; R23-11 XSD
SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING, atp.Status="removed").

The R23-11 XSD group (AUTOSAR_00052.xsd, l.106864) carries CALL-SIGNAL-TRIGGERING-REF,
METHOD-REF, RETURN-SIGNAL-TRIGGERING-REF (all refs) in that order.
readSignalBasedMethodToISignalTriggeringMapping must call readIdentifiable exactly
once for the Identifiable level (S/T, UUID, SHORT-NAME).
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.SignalBasedCommunication import (
    SignalBasedMethodToISignalTriggeringMapping,
)
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"

UUID_VALUE = "4f4a5b6c-7d8e-49a0-b1c2-3d4e5f6a7b8d"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


class TestReadSignalBasedMethodToISignalTriggeringMapping:
    def test_read_full(self):
        xml = f"""<SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING xmlns='{NS}'>
            <SHORT-NAME>Mapping1</SHORT-NAME>
            <CALL-SIGNAL-TRIGGERING-REF DEST='I-SIGNAL-TRIGGERING'>/Triggerings/Call</CALL-SIGNAL-TRIGGERING-REF>
            <METHOD-REF DEST='CLIENT-SERVER-OPERATION'>/Interfaces/Svc/Operations/op</METHOD-REF>
            <RETURN-SIGNAL-TRIGGERING-REF DEST='I-SIGNAL-TRIGGERING'>/Triggerings/Return</RETURN-SIGNAL-TRIGGERING-REF>
        </SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING>"""
        mapping = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        ARXMLParser().readSignalBasedMethodToISignalTriggeringMapping(ET.fromstring(xml), mapping)

        assert mapping.getShortName() == "Mapping1"
        assert mapping.getCallSignalTriggeringRef().getValue() == "/Triggerings/Call"
        assert mapping.getCallSignalTriggeringRef().getDest() == "I-SIGNAL-TRIGGERING"
        assert mapping.getMethodRef().getValue() == "/Interfaces/Svc/Operations/op"
        assert mapping.getMethodRef().getDest() == "CLIENT-SERVER-OPERATION"
        assert mapping.getReturnSignalTriggeringRef().getValue() == "/Triggerings/Return"
        assert mapping.getReturnSignalTriggeringRef().getDest() == "I-SIGNAL-TRIGGERING"

    def test_read_base_level_attributes(self):
        xml = f"""<SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING xmlns='{NS}' UUID='{UUID_VALUE}' S='5' T='2025-04-04T00:00:00Z'>
            <SHORT-NAME>Mapping1</SHORT-NAME>
        </SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING>"""
        mapping = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        ARXMLParser().readSignalBasedMethodToISignalTriggeringMapping(ET.fromstring(xml), mapping)

        assert mapping.getUuid().getValue() == UUID_VALUE
        assert mapping.getChecksum().getValue() == "5"
        assert mapping.getTimestamp().getValue() == "2025-04-04T00:00:00Z"

    def test_read_minimal(self):
        xml = f"""<SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING xmlns='{NS}'>
            <SHORT-NAME>Mapping1</SHORT-NAME>
        </SIGNAL-BASED-METHOD-TO-I-SIGNAL-TRIGGERING-MAPPING>"""
        mapping = SignalBasedMethodToISignalTriggeringMapping(AUTOSAR.getInstance(), "Mapping1")
        ARXMLParser().readSignalBasedMethodToISignalTriggeringMapping(ET.fromstring(xml), mapping)

        assert mapping.getCallSignalTriggeringRef() is None
        assert mapping.getMethodRef() is None
        assert mapping.getReturnSignalTriggeringRef() is None
