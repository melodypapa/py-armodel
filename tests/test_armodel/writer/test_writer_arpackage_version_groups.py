"""Version-specific ARPackage writer shape (Rule 0030.5 / 0042)."""

import xml.etree.cElementTree as ET

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ReferenceBase
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ARLiteral
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.parser.arxml_parser import ARXMLParser

LEGACY_RELEASES = sorted(k for k in ARXMLWriterFactory._WRITERS if k.startswith(("2.", "3.")))
MODERN_RELEASES = sorted(k for k in ARXMLWriterFactory._WRITERS if not k.startswith(("2.", "3.")))


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


def _literal(text):
    lit = ARLiteral()
    lit.setValue(text)
    return lit


def _populated_package():
    pkg = AUTOSAR.getInstance().createARPackage("Root")
    pkg.createARPackage("Sub")
    base = ReferenceBase()
    base.setShortLabel(_literal("base1"))
    pkg.addReferenceBase(base)
    vp = VariationPoint()
    vp.setShortLabel(_literal("vp1"))
    pkg.setVariationPoint(vp)
    return pkg


def _write_ar_package(release):
    pkg = _populated_package()
    writer = ARXMLWriterFactory.create(release)
    parent = ET.Element("AUTOSAR")
    writer.writeARPackage(parent, pkg)
    return parent.find("AR-PACKAGE")


@pytest.mark.parametrize("release", LEGACY_RELEASES)
def test_legacy_ar_package_emits_only_legacy_group_members(release):
    """R2.0-R3.2.3 AR-PACKAGE XSD group = ELEMENTS, SUB-PACKAGES."""
    ar_package = _write_ar_package(release)
    tags = [child.tag for child in ar_package]
    assert "SUB-PACKAGES" in tags
    assert "AR-PACKAGES" not in tags
    assert "REFERENCE-BASES" not in tags
    assert "VARIATION-POINT" not in tags
    assert ar_package.find("SUB-PACKAGES/AR-PACKAGE/SHORT-NAME").text == "Sub"


@pytest.mark.parametrize("release", MODERN_RELEASES)
def test_modern_ar_package_emits_only_modern_group_members(release):
    """R4.0.3-R26-11 AR-PACKAGE XSD group = REFERENCE-BASES, ELEMENTS, AR-PACKAGES, VARIATION-POINT."""
    ar_package = _write_ar_package(release)
    tags = [child.tag for child in ar_package]
    assert tags.index("REFERENCE-BASES") < tags.index("AR-PACKAGES") < tags.index("VARIATION-POINT")
    assert "SUB-PACKAGES" not in tags
    assert ar_package.find("AR-PACKAGES/AR-PACKAGE/SHORT-NAME").text == "Sub"


@pytest.mark.parametrize("release", LEGACY_RELEASES + MODERN_RELEASES)
def test_write_ar_packages_helper_is_release_static(release):
    """writeARPackages emits SUB-PACKAGES in legacy and AR-PACKAGES in modern without a runtime namespace flag."""
    pkg = AUTOSAR.getInstance().createARPackage("Root")
    pkg.createARPackage("Sub")
    writer = ARXMLWriterFactory.create(release)
    parent = ET.Element("AR-PACKAGE")
    writer.writeARPackages(parent, pkg.getARPackages())
    want = "SUB-PACKAGES" if release.startswith(("2.", "3.")) else "AR-PACKAGES"
    assert parent.find("%s/AR-PACKAGE/SHORT-NAME" % want).text == "Sub"


@pytest.mark.parametrize("release,root_wrapper,nested_wrapper", [("3.2.3", "TOP-LEVEL-PACKAGES", "SUB-PACKAGES"), ("R26-11", "AR-PACKAGES", "AR-PACKAGES")])
def test_ar_package_nested_wrapper_round_trip(tmp_path, release, root_wrapper, nested_wrapper):
    """Legacy SUB-PACKAGES and modern AR-PACKAGES survive a save/load round trip."""
    document = AUTOSAR.getInstance()
    document.setARRelease(release)
    root = document.createARPackage("Root")
    root.createARPackage("Sub")

    path = str(tmp_path / "nested.arxml")
    ARXMLWriterFactory.create(release).save(path, document)

    root_element = ET.parse(path).getroot()
    ns = {"a": root_element.tag.split("}")[0].strip("{")}
    tag_path = "a:%s/a:AR-PACKAGE/a:%s/a:AR-PACKAGE/a:SHORT-NAME" % (root_wrapper, nested_wrapper)
    assert root_element.find(tag_path, ns).text == "Sub"

    document.clear()
    parser = ARXMLParser(options={"warning": True})
    parser.load(path, document)
    assert document.getARPackages()[0].getARPackages()[0].getShortName() == "Sub"
