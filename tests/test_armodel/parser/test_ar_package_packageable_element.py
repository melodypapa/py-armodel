"""
Reader coverage for the PackageableElement entry point (Table 4.2).

PackageableElement contributes no attributes of its own: Table 4.2 has no
Attribute rows. Its XSD group PACKAGEABLE-ELEMENT (AUTOSAR_00055.xsd) carries
exactly one member, VARIATION-POINT (atpVariation artifact), modeled as the
VariationPointCapable mixin — so the reader entry point populates the inherited
Identifiable level plus the VARIATION-POINT of that group.

Round-trip counterpart: tests/test_armodel/writer/r4x/test_ar_package_packageable_element.py
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import PackageableElement
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"

UUID_VALUE = "DCE:6f1c0e0e-aaaa-bbbb-cccc-ddddeeeeffff"

PACKAGEABLE_XML = """<PACKAGEABLE-CHILD xmlns='%s' UUID='%s'>
    <SHORT-NAME>PackageableChild</SHORT-NAME>
    <CATEGORY>STANDARD</CATEGORY>
    <VARIATION-POINT><SHORT-LABEL>vpChild</SHORT-LABEL></VARIATION-POINT>
</PACKAGEABLE-CHILD>""" % (
    NS,
    UUID_VALUE,
)


@pytest.fixture(autouse=True)
def reset_autosar():
    """Reset AUTOSAR singleton before each test."""
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


class ConcretePackageableElement(PackageableElement):
    pass


def _read_packageable_element(parser) -> ConcretePackageableElement:
    AUTOSAR.getInstance().setARRelease("R23-11")
    ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
    obj = ConcretePackageableElement(ar_root, "PackageableChild")
    parser.readPackageableElement(ET.fromstring(PACKAGEABLE_XML), obj)
    return obj


class TestReadPackageableElement:
    """
    Test that the PackageableElement reader populates the inherited Identifiable
    members plus the VARIATION-POINT of the PACKAGEABLE-ELEMENT XSD group.
    """

    def test_read_packageable_element_populates_identifiable_members(self):
        """
        SHORT-NAME, UUID and CATEGORY reach the object through the Identifiable chain.
        """
        obj = _read_packageable_element(ARXMLParser())

        assert obj.getShortName() == "PackageableChild"
        assert obj.getUuid().getValue() == UUID_VALUE
        assert obj.getCategory().getValue() == "STANDARD"

    def test_read_packageable_element_populates_variation_point(self):
        """
        The group's VARIATION-POINT element is read into the VariationPointCapable mixin.
        """
        obj = _read_packageable_element(ARXMLParser())

        variation_point = obj.getVariationPoint()
        assert variation_point is not None
        assert variation_point.getShortLabel().getValue() == "vpChild"

    def test_read_packageable_element_without_variation_point(self):
        """
        A missing VARIATION-POINT leaves the mixin attribute unset (no fabrication).
        """
        xml = PACKAGEABLE_XML.replace("<VARIATION-POINT><SHORT-LABEL>vpChild</SHORT-LABEL></VARIATION-POINT>", "")
        AUTOSAR.getInstance().setARRelease("R23-11")
        ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        obj = ConcretePackageableElement(ar_root, "PackageableChild")

        ARXMLParser().readPackageableElement(ET.fromstring(xml), obj)

        assert obj.getVariationPoint() is None
