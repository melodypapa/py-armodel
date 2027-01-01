"""Reader/writer tests for NvDataPortAnnotation base fields, activation and version split."""

import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType, String
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import NvDataPortAnnotation
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LEnum, LLongName, LParagraph
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName, MultiLanguageParagraph
from armodel.parser.arxml_parser import ARXMLParser


def _new_annotation(include_text=True):
    annotation = NvDataPortAnnotation()
    annotation.setChecksum(String().setValue("annotation-checksum"))
    annotation.setTimestamp(String().setValue("2027-01-01T00:00:00Z"))

    label = MultilanguageLongName()
    l4 = LLongName()
    l4.setL(LEnum.EN)
    l4.setValue("Nv data label")
    label.addL4(l4)
    annotation.setLabel(label)

    annotation.setAnnotationOrigin(String().setValue("manual"))

    if include_text:
        block = DocumentationBlock()
        paragraph = MultiLanguageParagraph()
        l1 = LParagraph()
        l1.setL(LEnum.EN)
        l1.setValue("Nv data note")
        paragraph.addL1(l1)
        block.addP(paragraph)
        annotation.setAnnotationText(block)

    ref = RefType().setValue("/Swc/Nv")
    ref.setDest("VARIABLE-DATA-PROTOTYPE")
    annotation.setVariableRef(ref)
    return annotation


LEGACY_ACTIVE_RELEASES = ["3.2.2", "3.2.3"]
R4X_ACTIVE_RELEASES = ["4.0.3", "R23-11", "R26-11"]
INACTIVE_RELEASES = ["2.0", "2.1.18", "2.1.20", "3.0.1", "3.0.2", "3.0.3"]


@pytest.mark.parametrize("release", LEGACY_ACTIVE_RELEASES)
def test_write_nv_data_port_annotation_legacy_release_without_variable_ref(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    annotation = _new_annotation(include_text=False)

    element = ET.Element("NV-DATA-PORT-ANNOTATIONS")
    ARXMLWriterFactory.create(release).writeNvDataPortAnnotation(element, annotation)

    child = element.find("NV-DATA-PORT-ANNOTATION")
    assert child is not None
    assert child.attrib["S"] == "annotation-checksum"
    assert child.attrib["T"] == "2027-01-01T00:00:00Z"
    assert [c.tag for c in child] == ["LABEL", "ANNOTATION-ORIGIN"]
    assert child.find("LABEL/L-4").text == "Nv data label"
    assert child.find("ANNOTATION-ORIGIN").text == "manual"
    assert child.find("VARIABLE-REF") is None


@pytest.mark.parametrize("release", R4X_ACTIVE_RELEASES)
def test_write_nv_data_port_annotation_base_fields_and_order(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    annotation = _new_annotation()

    element = ET.Element("NV-DATA-PORT-ANNOTATIONS")
    ARXMLWriterFactory.create(release).writeNvDataPortAnnotation(element, annotation)

    child = element.find("NV-DATA-PORT-ANNOTATION")
    assert child is not None
    assert child.attrib["S"] == "annotation-checksum"
    assert child.attrib["T"] == "2027-01-01T00:00:00Z"
    assert [c.tag for c in child] == ["LABEL", "ANNOTATION-ORIGIN", "ANNOTATION-TEXT", "VARIABLE-REF"]
    assert child.find("LABEL/L-4").text == "Nv data label"
    assert child.find("ANNOTATION-ORIGIN").text == "manual"
    assert child.find("ANNOTATION-TEXT/P/L-1").text == "Nv data note"
    assert child.find("VARIABLE-REF").text == "/Swc/Nv"
    assert child.find("VARIABLE-REF").attrib["DEST"] == "VARIABLE-DATA-PROTOTYPE"


@pytest.mark.parametrize("release", R4X_ACTIVE_RELEASES)
def test_nv_data_port_annotation_round_trip(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    pkg = document.createARPackage("AUTOSAR")
    port = pkg.createApplicationSwComponentType("App").createPPortPrototype("Provided")
    port.addNvDataPortAnnotation(_new_annotation())

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)

        document_2 = AUTOSAR.getInstance()
        document_2.clear()
        document_2.setARRelease(release)
        ARXMLParser().load(file_path, document_2)

        annotation_2 = document_2.getARPackages()[0].getAtomicSwComponentTypes()[0].getPPortPrototypes()[0].getNvDataPortAnnotations()[0]
        assert annotation_2.getChecksum().getValue() == "annotation-checksum"
        assert annotation_2.getTimestamp().getValue() == "2027-01-01T00:00:00Z"
        assert annotation_2.getLabel().getL4s()[0].getValue() == "Nv data label"
        assert annotation_2.getAnnotationOrigin().getValue() == "manual"
        assert annotation_2.getAnnotationText().getPs()[0].getL1s()[0].getValue() == "Nv data note"
        assert annotation_2.getVariableRef().getValue() == "/Swc/Nv"
        assert annotation_2.getVariableRef().getDest() == "VARIABLE-DATA-PROTOTYPE"
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)


def test_read_nv_data_port_annotation_base_fields():
    element = ET.fromstring(
        '<P-PORT-PROTOTYPE xmlns="http://autosar.org/schema/r4.0">'
        "<NV-DATA-PORT-ANNOTATIONS>"
        '<NV-DATA-PORT-ANNOTATION S="annotation-checksum" T="2027-01-01T00:00:00Z">'
        '<LABEL><L-4 L="EN">Nv data label</L-4></LABEL>'
        "<ANNOTATION-ORIGIN>manual</ANNOTATION-ORIGIN>"
        '<ANNOTATION-TEXT><P><L-1 L="EN">Nv data note</L-1></P></ANNOTATION-TEXT>'
        '<VARIABLE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Swc/Nv</VARIABLE-REF>'
        "</NV-DATA-PORT-ANNOTATION>"
        "</NV-DATA-PORT-ANNOTATIONS>"
        "</P-PORT-PROTOTYPE>"
    )
    parser = ARXMLParser()
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R26-11")
    swc = document.createARPackage("AUTOSAR").createApplicationSwComponentType("App")
    port = swc.createPPortPrototype("Provided")
    parser.readPortPrototype(element, port)

    annotations = port.getNvDataPortAnnotations()
    assert len(annotations) == 1
    annotation = annotations[0]
    assert annotation.getChecksum().getValue() == "annotation-checksum"
    assert annotation.getTimestamp().getValue() == "2027-01-01T00:00:00Z"
    assert annotation.getLabel().getL4s()[0].getValue() == "Nv data label"
    assert annotation.getAnnotationOrigin().getValue() == "manual"
    assert annotation.getAnnotationText().getPs()[0].getL1s()[0].getValue() == "Nv data note"
    assert annotation.getVariableRef().getValue() == "/Swc/Nv"
    assert annotation.getVariableRef().getDest() == "VARIABLE-DATA-PROTOTYPE"


@pytest.mark.parametrize("release", INACTIVE_RELEASES)
def test_nv_data_port_annotation_writer_stub_in_inactive_releases(release):
    writer = ARXMLWriterFactory.create(release)
    with pytest.raises(NotImplementedError, match="Unsupported NvDataPortAnnotation"):
        writer.writeNvDataPortAnnotation(ET.Element("NV-DATA-PORT-ANNOTATIONS"), _new_annotation())
