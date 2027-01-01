"""Reader/writer tests for ModePortAnnotation inherited base fields and modeGroup ref."""

import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType, String
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import ModePortAnnotation
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LEnum, LLongName, LParagraph
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName, MultiLanguageParagraph
from armodel.parser.arxml_parser import ARXMLParser


def _literal(value):
    literal = String()
    literal.setValue(value)
    return literal


def _new_annotation():
    annotation = ModePortAnnotation()
    annotation.setChecksum(String().setValue("annotation-checksum"))
    annotation.setTimestamp(String().setValue("2027-01-01T00:00:00Z"))

    label = MultilanguageLongName()
    l4 = LLongName()
    l4.setL(LEnum.EN)
    l4.setValue("Mode label")
    label.addL4(l4)
    annotation.setLabel(label)

    annotation.setAnnotationOrigin(_literal("manual"))

    block = DocumentationBlock()
    paragraph = MultiLanguageParagraph()
    l1 = LParagraph()
    l1.setL(LEnum.EN)
    l1.setValue("Mode note")
    paragraph.addL1(l1)
    block.addP(paragraph)
    annotation.setAnnotationText(block)

    ref = RefType().setValue("/Swc/ModeGroup")
    ref.setDest("MODE-DECLARATION-GROUP-PROTOTYPE")
    annotation.setModeGroupRef(ref)
    return annotation


@pytest.mark.parametrize("release", ["R23-11", "R26-11"])
def test_write_mode_port_annotation_base_fields_and_order(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    annotation = _new_annotation()

    element = ET.Element("MODE-PORT-ANNOTATIONS")
    ARXMLWriterFactory.create_for_document(document).writeModePortAnnotation(element, annotation)

    child = element.find("MODE-PORT-ANNOTATION")
    assert child is not None
    assert child.attrib["S"] == "annotation-checksum"
    assert child.attrib["T"] == "2027-01-01T00:00:00Z"
    assert [c.tag for c in child] == ["LABEL", "ANNOTATION-ORIGIN", "ANNOTATION-TEXT", "MODE-GROUP-REF"]
    assert child.find("LABEL/L-4").text == "Mode label"
    assert child.find("ANNOTATION-ORIGIN").text == "manual"
    assert child.find("ANNOTATION-TEXT/P/L-1").text == "Mode note"
    assert child.find("MODE-GROUP-REF").text == "/Swc/ModeGroup"
    assert child.find("MODE-GROUP-REF").attrib["DEST"] == "MODE-DECLARATION-GROUP-PROTOTYPE"


@pytest.mark.parametrize("release", ["R23-11", "R26-11"])
def test_mode_port_annotation_round_trip(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    pkg = document.createARPackage("AUTOSAR")
    port = pkg.createApplicationSwComponentType("App").createPPortPrototype("Provided")
    port.addModePortAnnotation(_new_annotation())

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)

        document_2 = AUTOSAR.getInstance()
        document_2.clear()
        document_2.setARRelease(release)
        ARXMLParser().load(file_path, document_2)

        annotation_2 = document_2.getARPackages()[0].getAtomicSwComponentTypes()[0].getPPortPrototypes()[0].getModePortAnnotations()[0]
        assert annotation_2.getChecksum().getValue() == "annotation-checksum"
        assert annotation_2.getTimestamp().getValue() == "2027-01-01T00:00:00Z"
        assert annotation_2.getLabel().getL4s()[0].getValue() == "Mode label"
        assert annotation_2.getAnnotationOrigin().getValue() == "manual"
        assert annotation_2.getAnnotationText().getPs()[0].getL1s()[0].getValue() == "Mode note"
        assert annotation_2.getModeGroupRef().getValue() == "/Swc/ModeGroup"
        assert annotation_2.getModeGroupRef().getDest() == "MODE-DECLARATION-GROUP-PROTOTYPE"
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)
