"""Writer tests for SwServiceArg (AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate, Table 4.6)."""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARPackage
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ArgumentDirectionEnum, Numerical
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps, SwImplPolicyEnum, ValueList
from armodel.models.M2.MSR.DataDictionary.ServiceProcessTask import SwServiceArg
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _build_full_arg(with_variation_point: bool = True) -> SwServiceArg:
    arg = SwServiceArg(ARPackage(AUTOSAR.getInstance(), "pkg"), "arg")
    arg.setDirection(ArgumentDirectionEnum().setValue(ArgumentDirectionEnum.IN))
    array_size = ValueList()
    array_size.setV(Numerical().setValue("4"))
    arg.setSwArraysize(array_size)
    props = SwDataDefProps()
    props.setSwImplPolicy(SwImplPolicyEnum().setValue(SwImplPolicyEnum.STANDARD))
    arg.setSwDataDefProps(props)
    if with_variation_point:
        arg.setVariationPoint(VariationPoint())
    return arg


def _parse(element: ET.Element) -> SwServiceArg:
    written = element.find("SW-SERVICE-ARG")
    assert written is not None
    written.attrib["xmlns"] = NS
    arg = SwServiceArg(ARPackage(AUTOSAR.getInstance(), "pkg"), "arg")
    ARXMLParser().readSwServiceArgContent(ET.fromstring(ET.tostring(written, encoding="unicode")), arg)
    return arg


class TestSwServiceArgWriter:
    def test_write_payload_element_order(self):
        """XSD group SW-SERVICE-ARG (00052 L116248) sequences DIRECTION(10) -> SW-ARRAYSIZE(20) ->
        SW-DATA-DEF-PROPS(30) -> VARIATION-POINT(10000); VARIATION-POINT must be last (Rule 0001.11/0013.1)."""
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setSwServiceArg(element, "SW-SERVICE-ARG", _build_full_arg())

        written = element.find("SW-SERVICE-ARG")
        assert written is not None
        assert [child.tag for child in written] == [
            "SHORT-NAME",
            "DIRECTION",
            "SW-ARRAYSIZE",
            "SW-DATA-DEF-PROPS",
            "VARIATION-POINT",
        ]

    def test_no_variation_point_emits_none(self):
        element = ET.Element("PARENT")
        arg = _build_full_arg(with_variation_point=False)

        ARXMLWriterR4_0_3().setSwServiceArg(element, "SW-SERVICE-ARG", arg)

        written = element.find("SW-SERVICE-ARG")
        assert written is not None
        assert [child.tag for child in written] == ["SHORT-NAME", "DIRECTION", "SW-ARRAYSIZE", "SW-DATA-DEF-PROPS"]

    def test_empty_arg_emits_short_name_only(self):
        element = ET.Element("PARENT")

        ARXMLWriterR4_0_3().setSwServiceArg(element, "SW-SERVICE-ARG", SwServiceArg(ARPackage(AUTOSAR.getInstance(), "pkg"), "arg"))

        written = element.find("SW-SERVICE-ARG")
        assert written is not None
        assert [child.tag for child in written] == ["SHORT-NAME"]

    def test_write_read_roundtrip_asserts_field_values(self):
        element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().setSwServiceArg(element, "SW-SERVICE-ARG", _build_full_arg())

        result = _parse(element)

        assert result.getShortName() == "arg"
        assert result.getDirection().getValue() == "IN"
        assert result.getSwArraysize().getV().getValue() == 4.0
        assert result.getSwDataDefProps().getSwImplPolicy().getValue() == "STANDARD"
        assert result.getVariationPoint() is not None

    def test_incoming_variation_point_is_read(self):
        element = ET.fromstring(
            f"""<SW-SERVICE-ARG xmlns="{NS}">
<SHORT-NAME>arg</SHORT-NAME>
<DIRECTION>IN</DIRECTION>
<VARIATION-POINT/></SW-SERVICE-ARG>"""
        )

        arg = SwServiceArg(ARPackage(AUTOSAR.getInstance(), "pkg"), "arg")
        ARXMLParser().readSwServiceArgContent(element, arg)

        assert arg.getDirection().getValue() == "IN"
        assert arg.getVariationPoint() is not None
