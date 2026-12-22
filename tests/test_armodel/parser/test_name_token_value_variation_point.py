"""Parser tests for NameTokenValueVariationPoint (legacy; R19-11 AUTOSAR_TPS_GenericStructureTemplate.pdf Table 7.22, p.232 (external PDF-only corpus; removed in R23-11)).

readNameTokenValueVariationPoint delegates to readAttributeValueVariationPoint
(readARObject once + the inherited AVP XML attributes + mixed-string text). The
class is consumed by DiagnosticIumprGroup.groupIdentifier (XSD l.38735).
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import DiagnosticIumprGroup
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling.AttributeValueVariationPoints import NameTokenValueVariationPoint
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


class TestReadNameTokenValueVariationPoint:
    def test_read_full(self):
        xml = f"""<NAME-TOKEN-VALUE-VARIATION-POINT xmlns='{NS}'
            BINDING-TIME='PRE-COMPILE-TIME' SHORT-LABEL='SL1' S='5'>token-value</NAME-TOKEN-VALUE-VARIATION-POINT>"""
        obj = NameTokenValueVariationPoint()
        ARXMLParser().readNameTokenValueVariationPoint(ET.fromstring(xml), obj)

        assert obj.getBindingTime().getValue() == "PRE-COMPILE-TIME"
        assert obj.getShortLabel().getValue() == "SL1"
        assert obj.getChecksum().getValue() == "5"
        assert obj.getMixedString() == "token-value"

    def test_read_minimal(self):
        xml = f"""<NAME-TOKEN-VALUE-VARIATION-POINT xmlns='{NS}'/>"""
        obj = NameTokenValueVariationPoint()
        ARXMLParser().readNameTokenValueVariationPoint(ET.fromstring(xml), obj)

        assert obj.getBindingTime() is None
        assert obj.getMixedString() is None

    def test_read_diagnostic_iumpr_group_dispatch(self):
        xml = f"""<DIAGNOSTIC-IUMPR-GROUP xmlns='{NS}'><SHORT-NAME>IUM1</SHORT-NAME>
            <GROUP-IDENTIFIER>group-token</GROUP-IDENTIFIER>
        </DIAGNOSTIC-IUMPR-GROUP>"""
        group = DiagnosticIumprGroup(AUTOSAR.getInstance(), "IUM1")
        ARXMLParser().readDiagnosticIumprGroup(ET.fromstring(xml), group)

        identifier = group.getGroupIdentifier()
        assert isinstance(identifier, NameTokenValueVariationPoint)
        assert identifier.getMixedString() == "group-token"
