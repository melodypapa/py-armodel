"""Writer tests for HwPin (AUTOSAR_CP_TPS_ECUResourceTemplate Table 2.7).

The release schema's HW-PIN group declares VARIATION-POINT at sequenceOffset=10000,
i.e. after FUNCTION-NAMES / PACKAGING-PIN-NAME / PIN-NUMBER. The writer therefore has
to hold the variation point back and emit it last; emitting it inside the Identifiable
level makes the following HW-PIN elements invalid against the schema.

Round-trip counterpart: tests/test_armodel/parser/test_hw_pin_parser.py
"""

import os
import tempfile
import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwElement, HwPin, HwPinGroupContent
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Identifier, Integer
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11


def _make_variation_point(short_label: str) -> VariationPoint:
    variation_point = VariationPoint()
    variation_point.setShortLabel(Identifier().setValue(short_label))
    return variation_point


def _build_document(element: HwElement):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R23-11")
    ar_root = document.createARPackage("AUTOSAR")
    ar_root.addReferrableElement(element)
    return document


class TestWriteHwPinVariationPoint:
    def test_variation_point_is_emitted_last(self):
        hw_pin = HwPin(AUTOSAR.getInstance(), "P1")
        hw_pin.addFunctionName("CLK")
        hw_pin.setPackagingPinName("A03")
        hw_pin.setPinNumber(Integer().setValue("42"))
        hw_pin.setVariationPoint(_make_variation_point("vp1"))

        root = ET.Element("ROOT")
        ARXMLWriterR4_0_3().writeHwPin(root, hw_pin)

        hw_pin_element = root.find("HW-PIN")
        child_tags = [child.tag for child in hw_pin_element]
        assert child_tags == [
            "SHORT-NAME",
            "PIN-NUMBER",
            "VARIATION-POINT",
        ]

    def test_r23_11_emits_function_names_and_packaging_pin_name(self):
        hw_pin = HwPin(AUTOSAR.getInstance(), "P1")
        hw_pin.addFunctionName("CLK")
        hw_pin.setPackagingPinName("A03")
        hw_pin.setPinNumber(Integer().setValue("42"))
        hw_pin.setVariationPoint(_make_variation_point("vp1"))

        root = ET.Element("ROOT")
        ARXMLWriterR23_11().writeHwPin(root, hw_pin)

        hw_pin_element = root.find("HW-PIN")
        child_tags = [child.tag for child in hw_pin_element]
        assert child_tags == [
            "SHORT-NAME",
            "FUNCTION-NAMES",
            "PACKAGING-PIN-NAME",
            "PIN-NUMBER",
            "VARIATION-POINT",
        ]

    def test_no_variation_point_element_when_unset(self):
        hw_pin = HwPin(AUTOSAR.getInstance(), "P1")
        hw_pin.addFunctionName("CLK")

        root = ET.Element("ROOT")
        ARXMLWriterR4_0_3().writeHwPin(root, hw_pin)

        assert root.find("HW-PIN/VARIATION-POINT") is None

    def test_document_with_variation_point_saves_and_round_trips(self):
        element = HwElement(AUTOSAR.getInstance(), "HE1")
        pin_group = element.createHwPinGroup("G1")
        content = HwPinGroupContent()
        hw_pin = content.createHwPin("P1")
        hw_pin.addFunctionName("CLK")
        hw_pin.setVariationPoint(_make_variation_point("vp1"))
        pin_group.setHwPinGroupContent(content)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR23_11().save(file_path, _build_document(element))

            document = AUTOSAR.getInstance()
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            reloaded_element = next(reloadable for reloadable in document.getARPackages()[0].referrableElements if isinstance(reloadable, HwElement))
            reloaded_pin = reloaded_element.getHwPinGroups()[0].getHwPinGroupContent().getHwPin()
            assert reloaded_pin.getShortName() == "P1"
            assert "CLK" in reloaded_pin.getFunctionNames()
            assert reloaded_pin.getVariationPoint() is not None
            assert reloaded_pin.getVariationPoint().getShortLabel().getValue() == "vp1"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
