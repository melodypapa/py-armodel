"""Writer/parser tests for SwPointerTargetProps (CP_TPS_BSWModuleDescriptionTemplate, Table 4.7)."""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, Identifier, RefType
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps, SwPointerTargetProps
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"
T = "2024-01-01T00:00:00+00:00"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _build_full_props() -> SwPointerTargetProps:
    props = SwPointerTargetProps()
    props.setTimestamp(DateTime().setValue(T))
    props.setTargetCategory(Identifier().setValue("DATA"))
    props.setSwDataDefProps(SwDataDefProps())
    ref = RefType().setValue("AUTOSAR/FunctionPointerSignatures/fps")
    ref.setDest("BSW-MODULE-ENTRY")
    props.setFunctionPointerSignatureRef(ref)
    return props


def _parse(element: ET.Element) -> SwPointerTargetProps:
    written = element.find("SW-POINTER-TARGET-PROPS")
    assert written is not None
    written.attrib["xmlns"] = NS
    return ARXMLParser().getSwPointerTargetProps(ET.fromstring(ET.tostring(element, encoding="unicode")), "SW-POINTER-TARGET-PROPS")


class TestSwPointerTargetPropsWriter:
    def test_write_arobject_level(self):
        """XSD complexType SW-POINTER-TARGET-PROPS includes group AR-OBJECT, so S/T must be emitted on the element itself."""
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setSwPointerTargetProps(element, "SW-POINTER-TARGET-PROPS", _build_full_props())

        written = element.find("SW-POINTER-TARGET-PROPS")
        assert written is not None
        assert written.attrib.get("T") == T

    def test_incoming_timestamp_is_read(self):
        element = ET.fromstring(f'<PARENT xmlns="{NS}"><SW-POINTER-TARGET-PROPS T="{T}"><TARGET-CATEGORY>DATA</TARGET-CATEGORY></SW-POINTER-TARGET-PROPS></PARENT>')

        result = ARXMLParser().getSwPointerTargetProps(element, "SW-POINTER-TARGET-PROPS")

        assert result is not None
        assert result.getTimestamp() is not None
        assert result.getTimestamp().getValue() == T

    def test_read_sw_pointer_target_props_timestamp_is_read(self):
        """The secondary reader entry point must apply readARObject to the instance it constructs, too."""
        element = ET.fromstring(f'<PARENT xmlns="{NS}"><SW-POINTER-TARGET-PROPS T="{T}"/></PARENT>')
        parent = SwDataDefProps()

        ARXMLParser().readSwPointerTargetPropsGroup(element, parent)

        result = parent.getSwPointerTargetProps()
        assert result is not None
        assert result.getTimestamp() is not None
        assert result.getTimestamp().getValue() == T

    def test_payload_fields_round_trip(self):
        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().setSwPointerTargetProps(element, "SW-POINTER-TARGET-PROPS", _build_full_props())

        result = _parse(element)

        assert result.getTargetCategory().getValue() == "DATA"
        assert result.getSwDataDefProps() is not None
        assert result.getFunctionPointerSignatureRef().getDest() == "BSW-MODULE-ENTRY"

    def test_payload_element_order(self):
        """XSD group order is TARGET-CATEGORY(5) -> SW-DATA-DEF-PROPS(30) -> FUNCTION-POINTER-SIGNATURE-REF(40)."""
        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().setSwPointerTargetProps(element, "SW-POINTER-TARGET-PROPS", _build_full_props())

        written = element.find("SW-POINTER-TARGET-PROPS")
        assert written is not None
        assert [child.tag for child in written] == ["TARGET-CATEGORY", "SW-DATA-DEF-PROPS", "FUNCTION-POINTER-SIGNATURE-REF"]
