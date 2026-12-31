"""
Writer coverage for the PackageableElement entry point (Table 4.2).

PackageableElement contributes no attributes of its own: Table 4.2 has no
Attribute rows. Its XSD group PACKAGEABLE-ELEMENT (AUTOSAR_00055.xsd) carries
exactly one member, VARIATION-POINT (atpVariation artifact), modeled as the
VariationPointCapable mixin — so the writer entry point emits the inherited
Identifiable level plus the VARIATION-POINT of that group, and the ARElement
writer routes through it instead of duplicating the chain.

Round-trip counterpart: tests/test_armodel/parser/test_ar_package_packageable_element.py
"""

import logging
import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement, PackageableElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import CategoryString, Identifier, String
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint

NS = "http://autosar.org/schema/r4.0"

UUID_VALUE = "DCE:6f1c0e0e-aaaa-bbbb-cccc-ddddeeeeffff"


@pytest.fixture(autouse=True)
def reset_autosar():
    """Reset AUTOSAR singleton before each test."""
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


def _make_writer():
    from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

    writer = ARXMLWriterR4_0_3.__new__(ARXMLWriterR4_0_3)
    writer.logger = logging.getLogger("test.writer")
    return writer


class ConcretePackageableElement(PackageableElement):
    pass


def _build_packageable_element() -> ConcretePackageableElement:
    AUTOSAR.getInstance().setARRelease("R23-11")
    document = AUTOSAR.getInstance()
    document.clear()
    ar_root = document.createARPackage("AUTOSAR")
    obj = ConcretePackageableElement(ar_root, "PackageableChild")
    obj.setUuid(String().setValue(UUID_VALUE))
    obj.setCategory(CategoryString().setValue("STANDARD"))
    obj.setVariationPoint(VariationPoint().setShortLabel(Identifier().setValue("vpChild")))
    return obj


class TestWritePackageableElement:
    """
    Test that the PackageableElement writer emits the inherited Identifiable level
    plus the VARIATION-POINT of the PACKAGEABLE-ELEMENT XSD group.
    """

    def test_write_packageable_element_emits_identifiable_and_variation_point(self):
        """
        writePackageableElement writes SHORT-NAME, UUID, CATEGORY and the group's
        VARIATION-POINT element.
        """
        obj = _build_packageable_element()
        element = ET.Element("PACKAGEABLE-CHILD")

        _make_writer().writePackageableElement(element, obj)

        assert element.find("SHORT-NAME").text == "PackageableChild"
        assert element.get("UUID") == UUID_VALUE
        assert element.find("CATEGORY").text == "STANDARD"
        assert element.find("VARIATION-POINT/SHORT-LABEL").text == "vpChild"

    def test_write_are_element_emits_variation_point(self):
        """
        The ARElement writer keeps emitting the same level (Identifiable members
        plus VARIATION-POINT) for a concrete subclass.
        """
        obj = _build_packageable_element()

        class ConcreteARElement(ARElement):
            pass

        concrete = ConcreteARElement(obj.getParent(), "ARElementChild")
        concrete.setUuid(String().setValue(UUID_VALUE))
        concrete.setVariationPoint(VariationPoint().setShortLabel(Identifier().setValue("vpARElement")))
        element = ET.Element("AR-ELEMENT-CHILD")

        _make_writer().writeARElement(element, concrete)

        assert element.find("SHORT-NAME").text == "ARElementChild"
        assert element.find("VARIATION-POINT/SHORT-LABEL").text == "vpARElement"

    def test_round_trip_via_are_element_path(self):
        """
        Write a concrete ARElement subclass carrying a VARIATION-POINT, reparse it,
        and assert the variation point survives the round trip.
        """
        from armodel.parser.arxml_parser import ARXMLParser

        obj = _build_packageable_element()

        class ConcreteARElement(ARElement):
            pass

        concrete = ConcreteARElement(obj.getParent(), "ARElementChild")
        concrete.setVariationPoint(VariationPoint().setShortLabel(Identifier().setValue("vpRoundTrip")))
        element = ET.Element("AR-ELEMENT-CHILD")
        _make_writer().writeARElement(element, concrete)

        element.set("xmlns", NS)
        AUTOSAR.getInstance().new()
        AUTOSAR.getInstance().setARRelease("R23-11")
        ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        parsed = ConcreteARElement(ar_root, "ARElementChild")
        ARXMLParser().readARElement(ET.fromstring(ET.tostring(element)), parsed)

        assert parsed.getShortName() == "ARElementChild"
        assert parsed.getVariationPoint() is not None
        assert parsed.getVariationPoint().getShortLabel().getValue() == "vpRoundTrip"
