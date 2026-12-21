"""Writer/reader round-trip tests for NameTokenValueVariationPoint (XSD-only;
R23-11 XSD NAME-TOKEN-VALUE-VARIATION-POINT, atp.Status="removed").

writeNameTokenValueVariationPoint delegates to writeAttributeValueVariationPoint
(writeARObject once + inherited AVP XML attributes + mixed-string text) and takes
the element tag so the DiagnosticIumprGroup.groupIdentifier combine member can
emit GROUP-IDENTIFIER.
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import DiagnosticIumprGroup
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Enumerations import BindingTimeEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PrimitiveIdentifier
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling.AttributeValueVariationPoints import NameTokenValueVariationPoint
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def writer():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    return ARXMLWriterR4_0_3()


@pytest.fixture
def parser():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    return ARXMLParser()


def _with_ns(element):
    inner = ET.tostring(element).decode("utf-8")
    return ET.fromstring(f"<AUTOSAR xmlns='{NS}'>{inner}</AUTOSAR>")[0]


class TestWriteNameTokenValueVariationPoint:
    def test_write_all_fields(self, writer):
        obj = NameTokenValueVariationPoint()
        binding_time = BindingTimeEnum()
        binding_time.setValue("PRE-COMPILE-TIME")
        obj.setBindingTime(binding_time)
        obj.setShortLabel(PrimitiveIdentifier().setValue("SL1"))
        obj.setMixedString("token-value")
        parent = ET.Element("AR-PACKAGE")
        writer.writeNameTokenValueVariationPoint(parent, obj)

        el = parent.find("NAME-TOKEN-VALUE-VARIATION-POINT")
        assert el.attrib["BINDING-TIME"] == "PRE-COMPILE-TIME"
        assert el.attrib["SHORT-LABEL"] == "SL1"
        assert el.text == "token-value"

    def test_write_empty_omits_attributes(self, writer):
        parent = ET.Element("AR-PACKAGE")
        writer.writeNameTokenValueVariationPoint(parent, NameTokenValueVariationPoint())

        el = parent.find("NAME-TOKEN-VALUE-VARIATION-POINT")
        assert el is not None
        assert "BINDING-TIME" not in el.attrib
        assert "SHORT-LABEL" not in el.attrib
        assert el.text is None

    def test_write_diagnostic_iumpr_group_dispatch(self, writer):
        group = DiagnosticIumprGroup(AUTOSAR.getInstance(), "IUM1")
        identifier = NameTokenValueVariationPoint()
        identifier.setMixedString("group-token")
        group.setGroupIdentifier(identifier)
        parent = ET.Element("ELEMENTS")
        writer.writeDiagnosticIumprGroup(parent, group)

        el = parent.find("DIAGNOSTIC-IUMPR-GROUP/GROUP-IDENTIFIER")
        assert el is not None
        assert el.text == "group-token"


class TestNameTokenValueVariationPointRoundTrip:
    def test_write_read_round_trip(self, writer, parser):
        obj = NameTokenValueVariationPoint()
        obj.setMixedString("token-value")
        parent = ET.Element("AR-PACKAGE")
        writer.writeNameTokenValueVariationPoint(parent, obj)

        reloaded = NameTokenValueVariationPoint()
        parser.readNameTokenValueVariationPoint(_with_ns(parent.find("NAME-TOKEN-VALUE-VARIATION-POINT")), reloaded)

        assert reloaded.getMixedString() == "token-value"
