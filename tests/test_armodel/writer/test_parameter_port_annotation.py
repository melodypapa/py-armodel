"""Reader/writer tests for ParameterPortAnnotation inherited base fields and parameter ref."""

import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType, String
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import ParameterPortAnnotation
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LEnum, LLongName, LParagraph
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName, MultiLanguageParagraph
from armodel.parser.arxml_parser import ARXMLParser


def _literal(value):
    literal = String()
    literal.setValue(value)
    return literal


def _new_annotation():
    annotation = ParameterPortAnnotation()
    annotation.setChecksum(String().setValue("annotation-checksum"))
    annotation.setTimestamp(String().setValue("2027-01-01T00:00:00Z"))

    label = MultilanguageLongName()
    l4 = LLongName()
    l4.setL(LEnum.EN)
    l4.setValue("Calibration label")
    label.addL4(l4)
    annotation.setLabel(label)

    annotation.setAnnotationOrigin(_literal("manual"))

    block = DocumentationBlock()
    paragraph = MultiLanguageParagraph()
    l1 = LParagraph()
    l1.setL(LEnum.EN)
    l1.setValue("Calibration note")
    paragraph.addL1(l1)
    block.addP(paragraph)
    annotation.setAnnotationText(block)

    ref = RefType().setValue("/Swc/Param")
    ref.setDest("PARAMETER-DATA-PROTOTYPE")
    annotation.setParameterRef(ref)
    return annotation


@pytest.mark.parametrize("release", ["R23-11", "R26-11"])
def test_write_parameter_port_annotation_base_fields_and_order(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    annotation = _new_annotation()

    element = ET.Element("PARAMETER-PORT-ANNOTATIONS")
    ARXMLWriterFactory.create_for_document(document).writeParameterPortAnnotation(element, annotation)

    child = element.find("PARAMETER-PORT-ANNOTATION")
    assert child is not None
    assert child.attrib["S"] == "annotation-checksum"
    assert child.attrib["T"] == "2027-01-01T00:00:00Z"
    assert [c.tag for c in child] == ["LABEL", "ANNOTATION-ORIGIN", "ANNOTATION-TEXT", "PARAMETER-REF"]
    assert child.find("LABEL/L-4").text == "Calibration label"
    assert child.find("ANNOTATION-ORIGIN").text == "manual"
    assert child.find("ANNOTATION-TEXT/P/L-1").text == "Calibration note"
    assert child.find("PARAMETER-REF").text == "/Swc/Param"
    assert child.find("PARAMETER-REF").attrib["DEST"] == "PARAMETER-DATA-PROTOTYPE"


@pytest.mark.parametrize("release", ["R23-11", "R26-11"])
def test_parameter_port_annotation_round_trip(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    pkg = document.createARPackage("AUTOSAR")
    port = pkg.createApplicationSwComponentType("App").createPPortPrototype("Provided")
    port.addParameterPortAnnotation(_new_annotation())

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)

        document_2 = AUTOSAR.getInstance()
        document_2.clear()
        document_2.setARRelease(release)
        ARXMLParser().load(file_path, document_2)

        annotation_2 = document_2.getARPackages()[0].getAtomicSwComponentTypes()[0].getPPortPrototypes()[0].getParameterPortAnnotations()[0]
        assert annotation_2.getChecksum().getValue() == "annotation-checksum"
        assert annotation_2.getTimestamp().getValue() == "2027-01-01T00:00:00Z"
        assert annotation_2.getLabel().getL4s()[0].getValue() == "Calibration label"
        assert annotation_2.getAnnotationOrigin().getValue() == "manual"
        assert annotation_2.getAnnotationText().getPs()[0].getL1s()[0].getValue() == "Calibration note"
        assert annotation_2.getParameterRef().getValue() == "/Swc/Param"
        assert annotation_2.getParameterRef().getDest() == "PARAMETER-DATA-PROTOTYPE"
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)
