"""
Writer tests for HwPinGroup.hwPinGroupContent (AUTOSAR_CP_TPS_ECUResourceTemplate Table 2.5).

The writer emits unprefixed child elements; structure checks inspect the in-memory tree
with unprefixed names. The round-trip serializes + reparses so the default AUTOSAR
namespace applies (the parser's find() is namespace-aware), then re-reads the model.

Round-trip counterpart: tests/test_armodel/parser/test_hw_pin_group_parser.py
"""

import logging
import os
import tempfile
import xml.etree.ElementTree as ET

from armodel.models import AUTOSAR, HwPinGroup
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwElement, HwPinGroupContent
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, Identifier, String
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.base.arxml_writer import ARXMLWriter
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11

QNS = "http://autosar.org/schema/r4.0"


def _make_writer() -> ARXMLWriter:
    writer = ARXMLWriterR23_11.__new__(ARXMLWriterR23_11)
    writer.logger = logging.getLogger("test.writer")
    return writer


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


class TestWriteHwPinGroupContent:
    def test_write_content_with_pin(self):
        writer = _make_writer()
        group = HwPinGroup(AUTOSAR.getInstance(), "Group1")
        content = HwPinGroupContent()
        pin = content.createHwPin("P1")
        pin.addFunctionName("CLK")
        group.setHwPinGroupContent(content)

        root = ET.Element("AR-PACKAGE")
        writer.writeHwPinGroup(root, group)

        hw_pin_group_el = root.find("HW-PIN-GROUP")
        assert hw_pin_group_el is not None
        content_el = hw_pin_group_el.find("HW-PIN-GROUP-CONTENT")
        assert content_el is not None
        pin_el = content_el.find("HW-PIN")
        assert pin_el is not None
        assert pin_el.find("SHORT-NAME").text == "P1"
        assert pin_el.find("FUNCTION-NAMES/FUNCTION-NAME").text == "CLK"

    def test_write_no_content(self):
        writer = _make_writer()
        group = HwPinGroup(AUTOSAR.getInstance(), "Group1")
        root = ET.Element("AR-PACKAGE")
        writer.writeHwPinGroup(root, group)
        hw_pin_group_el = root.find("HW-PIN-GROUP")
        assert hw_pin_group_el.find("HW-PIN-GROUP-CONTENT") is None

    def test_write_and_reparse_round_trip(self):
        writer = _make_writer()
        group = HwPinGroup(AUTOSAR.getInstance(), "Group1")
        content = HwPinGroupContent()
        pin = content.createHwPin("P1")
        pin.addFunctionName("CLK")
        group.setHwPinGroupContent(content)

        root = ET.Element("AR-PACKAGE")
        root.set("xmlns", QNS)
        writer.writeHwPinGroup(root, group)

        # serialize + reparse so the default namespace applies (parser find() is ns-aware)
        reparsed_root = ET.fromstring(ET.tostring(root))
        hw_pin_group_el = reparsed_root.find("{%s}HW-PIN-GROUP" % QNS)
        assert hw_pin_group_el is not None

        parser = ARXMLParser(options={"warning": True})
        reparsed = HwPinGroup(AUTOSAR.getInstance(), "Group1")
        parser.readHwPinGroup(hw_pin_group_el, reparsed)

        reparsed_content = reparsed.getHwPinGroupContent()
        assert reparsed_content is not None
        assert reparsed_content.getHwPin() is not None
        assert reparsed_content.getHwPin().getShortName() == "P1"
        assert "CLK" in reparsed_content.getHwPin().getFunctionNames()

    def test_write_content_emits_ar_object_s_t(self):
        group = HwPinGroup(AUTOSAR.getInstance(), "Group1")
        content = HwPinGroupContent()
        content.setChecksum(String().setValue("chk"))
        content.setTimestamp(DateTime().setValue("2023-11-01"))
        content.createHwPin("P1")
        group.setHwPinGroupContent(content)

        root = ET.Element("AR-PACKAGE")
        _make_writer().writeHwPinGroup(root, group)

        content_el = root.find("HW-PIN-GROUP/HW-PIN-GROUP-CONTENT")
        assert content_el is not None
        assert content_el.get("S") == "chk"
        assert content_el.get("T") == "2023-11-01"


class TestWriteHwPinGroupVariationPoint:
    """XSD group HW-PIN-GROUP (AUTOSAR_00052.xsd L66145) orders HW-PIN-GROUP-CONTENT
    before VARIATION-POINT (sequenceOffset=10000). The writer must hold the variation
    point back until after the content element; emitting it in the Identifiable level
    produces schema-invalid XML."""

    def test_variation_point_is_emitted_last(self):
        group = HwPinGroup(AUTOSAR.getInstance(), "Group1")
        group.setVariationPoint(_make_variation_point("vp_group"))
        content = HwPinGroupContent()
        content.createHwPin("P1")
        group.setHwPinGroupContent(content)

        root = ET.Element("ROOT")
        ARXMLWriterR4_0_3().writeHwPinGroup(root, group)

        child_tags = [child.tag for child in root.find("HW-PIN-GROUP")]
        assert child_tags == ["SHORT-NAME", "HW-PIN-GROUP-CONTENT", "VARIATION-POINT"]

    def test_no_variation_point_element_when_unset(self):
        group = HwPinGroup(AUTOSAR.getInstance(), "Group1")

        root = ET.Element("ROOT")
        ARXMLWriterR4_0_3().writeHwPinGroup(root, group)

        assert root.find("HW-PIN-GROUP/VARIATION-POINT") is None

    def test_document_with_variation_point_saves_and_round_trips(self):
        element = HwElement(AUTOSAR.getInstance(), "HE1")
        pin_group = element.createHwPinGroup("G1")
        pin_group.setVariationPoint(_make_variation_point("vp_group"))
        content = HwPinGroupContent()
        pin = content.createHwPin("P1")
        pin.addFunctionName("CLK")
        pin_group.setHwPinGroupContent(content)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, _build_document(element))

            document = AUTOSAR.getInstance()
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            reloaded_element = next(reloaded for reloaded in document.getARPackages()[0].referrableElements if isinstance(reloaded, HwElement))
            reloaded_group = reloaded_element.getHwPinGroups()[0]
            assert reloaded_group.getShortName() == "G1"
            assert reloaded_group.getVariationPoint() is not None
            assert reloaded_group.getVariationPoint().getShortLabel().getValue() == "vp_group"
            assert reloaded_group.getHwPinGroupContent().getHwPin().getShortName() == "P1"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
