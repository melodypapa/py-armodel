"""Tests for the legacy 2.x/3.x writer hierarchy."""

import ast
from pathlib import Path

import pytest

from armodel.writer.legacy.arxml_writer_r2_0 import ARXMLWriterR2_0
from armodel.writer.legacy.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3
from armodel.writer.legacy.base_arxml_writer_legacy import BaseARXMLWriterLegacy
from armodel.writer.r4x.base_arxml_writer_r4x import BaseARXMLWriterR4x


def test_mro_order():
    from armodel.writer.legacy.arxml_writer_r3_2_2 import ARXMLWriterR3_2_2

    names = [cls.__name__ for cls in ARXMLWriterR2_0.__mro__[:4]]
    assert names == ["ARXMLWriterR2_0", "BaseARXMLWriterLegacy", "ARXMLWriter", "AbstractARXMLWriter"]
    assert ARXMLWriterR3_2_3.__bases__ == (ARXMLWriterR3_2_2,)
    mro_names = [cls.__name__ for cls in ARXMLWriterR3_2_3.__mro__]
    assert "BaseARXMLWriterLegacy" in mro_names
    assert "ARXMLWriter" in mro_names
    assert "AbstractARXMLWriter" in mro_names


def test_r4x_base_is_a_sibling_not_a_child():
    assert BaseARXMLWriterLegacy not in BaseARXMLWriterR4x.__mro__


def test_base_class_is_abstract():
    with pytest.raises(TypeError, match="BaseARXMLWriterLegacy is an abstract class."):
        BaseARXMLWriterLegacy()


def test_r3_2_3_writer_saves_a_small_document(tmp_path):
    from armodel.models import AUTOSAR

    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("3.2.3")
    target = tmp_path / "small.arxml"
    ARXMLWriterR3_2_3(options={"validate": False}).save(str(target), document)
    assert target.exists()


def test_legacy_write_identifiable_emits_short_and_long_name():
    import xml.etree.ElementTree as ET

    from armodel.models import AUTOSAR
    from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LLongName
    from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName

    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("3.2.3")
    package = document.createARPackage("LegacyPkg")
    long_name = MultilanguageLongName()
    l4 = LLongName()
    l4.l = "en"
    l4.value = "Legacy Package"
    long_name.addL4(l4)
    package.setLongName(long_name)
    element = ET.Element("PARENT")

    ARXMLWriterR3_2_3(options={"validate": False}).writeIdentifiable(element, package)

    assert element.find("SHORT-NAME").text == "LegacyPkg"
    assert element.find("LONG-NAME") is not None


def test_legacy_write_sdg_caption_emits_short_and_long_name():
    import xml.etree.ElementTree as ET

    from armodel.models import AUTOSAR
    from armodel.models.M2.MSR.AsamHdo.SpecialData import Sdg
    from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LLongName
    from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName

    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("3.2.3")
    sdg = Sdg()
    caption = sdg.createSdgCaption("Cap")
    long_name = MultilanguageLongName()
    l4 = LLongName()
    l4.l = "en"
    l4.value = "Caption"
    long_name.addL4(l4)
    caption.setLongName(long_name)
    parent = ET.Element("PARENT")

    ARXMLWriterR3_2_3(options={"validate": False}).writeSdgCaption(parent, sdg)

    caption_element = parent.find("SDG-CAPTION")
    assert caption_element.find("SHORT-NAME").text == "Cap"
    assert caption_element.find("LONG-NAME") is not None


def test_legacy_writer_rejects_multilanguage_referrable():
    import xml.etree.ElementTree as ET

    from armodel.models import AUTOSAR

    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("3.2.3")
    package = document.createARPackage("LegacyPkg")
    writer = ARXMLWriterR3_2_3(options={"validate": False})

    with pytest.raises(NotImplementedError, match="Unsupported MultilanguageReferrable in release <3.2.3>"):
        writer.writeMultilanguageReferrable(ET.Element("PARENT"), package)


def test_r2_0_write_mode_declaration_group_prototype_omits_sw_calibration_access():
    import xml.etree.ElementTree as ET

    from armodel.models import AUTOSAR
    from armodel.models.M2.AUTOSARTemplates.CommonStructure.ModeDeclaration import ModeDeclarationGroupPrototype
    from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import TRefType
    from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwCalibrationAccessEnum

    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("3.2.3")
    package = document.createARPackage("LegacyPkg")
    prototype = ModeDeclarationGroupPrototype(package, "Mode")
    prototype.setTypeTRef(TRefType().setValue("/Mode"))
    prototype.setSwCalibrationAccess(SwCalibrationAccessEnum().setValue(SwCalibrationAccessEnum.READ_ONLY))

    parent = ET.Element("PARENT")
    ARXMLWriterR2_0(options={"validate": False}).writeModeDeclarationGroupPrototype(parent, prototype)
    assert parent.find("MODE-DECLARATION-GROUP-PROTOTYPE/SHORT-NAME").text == "Mode"
    assert parent.find("MODE-DECLARATION-GROUP-PROTOTYPE/TYPE-TREF").text == "/Mode"
    assert parent.find("MODE-DECLARATION-GROUP-PROTOTYPE/SW-CALIBRATION-ACCESS") is None


def test_no_method_is_defined_in_both_writer_classes():
    repo_root = Path(__file__).resolve().parents[4]

    def method_names(path):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name in ("ARXMLWriter", "BaseARXMLWriterLegacy"))
        return {n.name for n in cls.body if isinstance(n, ast.FunctionDef)} - {"__init__"}

    writer = repo_root / "src/armodel/writer/base/arxml_writer.py"
    base = repo_root / "src/armodel/writer/legacy/base_arxml_writer_legacy.py"
    intentional_deviations = {"writeClientServerToSignalGroupMapping", "writeApplicationErrorMapping", "writeIdentifiable", "writeSdgCaption", "writeHwElement", "writeARPackage", "writeARPackages"}
    assert not (method_names(writer) & (method_names(base) - intentional_deviations))
