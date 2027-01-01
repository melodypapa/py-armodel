"""Reader/writer tests for DelegatedPortAnnotation base fields and XSD activation."""

import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import String
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import DelegatedPortAnnotation, SignalFanEnum
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LEnum, LLongName, LParagraph
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName, MultiLanguageParagraph
from armodel.parser.arxml_parser import ARXMLParser


def _new_annotation(include_text=True):
    annotation = DelegatedPortAnnotation()
    annotation.setChecksum(String().setValue("annotation-checksum"))
    annotation.setTimestamp(String().setValue("2027-01-01T00:00:00Z"))

    label = MultilanguageLongName()
    l4 = LLongName()
    l4.setL(LEnum.EN)
    l4.setValue("Delegated port label")
    label.addL4(l4)
    annotation.setLabel(label)

    annotation.setAnnotationOrigin(String().setValue("manual"))

    if include_text:
        block = DocumentationBlock()
        paragraph = MultiLanguageParagraph()
        l1 = LParagraph()
        l1.setL(LEnum.EN)
        l1.setValue("Delegated port note")
        paragraph.addL1(l1)
        block.addP(paragraph)
        annotation.setAnnotationText(block)

    annotation.setSignalFan(SignalFanEnum().setValue(SignalFanEnum.NFOLD))
    return annotation


ACTIVE_RELEASES = ["3.0.1", "3.2.3", "4.0.3", "R23-11", "R26-11"]
ROUND_TRIP_RELEASES = ["4.0.3", "R23-11", "R26-11"]
INACTIVE_RELEASES = ["2.0", "2.1.18", "2.1.20"]


@pytest.mark.parametrize("release", ACTIVE_RELEASES)
def test_write_delegated_port_annotation_base_fields_and_order(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    include_text = not release.startswith(("2.", "3."))
    annotation = _new_annotation(include_text=include_text)

    element = ET.Element("PORT-PROTOTYPE")
    ARXMLWriterFactory.create(release).writeDelegatedPortAnnotation(element, annotation)

    child = element.find("DELEGATED-PORT-ANNOTATION")
    assert child is not None
    assert child.attrib["S"] == "annotation-checksum"
    assert child.attrib["T"] == "2027-01-01T00:00:00Z"
    expected = ["LABEL", "ANNOTATION-ORIGIN"] + (["ANNOTATION-TEXT"] if include_text else []) + ["SIGNAL-FAN"]
    assert [c.tag for c in child] == expected
    assert child.find("LABEL/L-4").text == "Delegated port label"
    assert child.find("ANNOTATION-ORIGIN").text == "manual"
    if include_text:
        assert child.find("ANNOTATION-TEXT/P/L-1").text == "Delegated port note"
    assert child.find("SIGNAL-FAN").text == "NFOLD"


@pytest.mark.parametrize("release", ROUND_TRIP_RELEASES)
def test_delegated_port_annotation_round_trip(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    pkg = document.createARPackage("AUTOSAR")
    port = pkg.createApplicationSwComponentType("App").createPPortPrototype("Provided")
    port.setDelegatedPortAnnotation(_new_annotation())

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)

        document_2 = AUTOSAR.getInstance()
        document_2.clear()
        document_2.setARRelease(release)
        ARXMLParser().load(file_path, document_2)

        annotation_2 = document_2.getARPackages()[0].getAtomicSwComponentTypes()[0].getPPortPrototypes()[0].getDelegatedPortAnnotation()
        assert annotation_2.getChecksum().getValue() == "annotation-checksum"
        assert annotation_2.getTimestamp().getValue() == "2027-01-01T00:00:00Z"
        assert annotation_2.getLabel().getL4s()[0].getValue() == "Delegated port label"
        assert annotation_2.getAnnotationOrigin().getValue() == "manual"
        assert annotation_2.getAnnotationText().getPs()[0].getL1s()[0].getValue() == "Delegated port note"
        assert annotation_2.getSignalFan().getValue() == SignalFanEnum.NFOLD
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)


def test_read_delegated_port_annotation_base_fields():
    element = ET.fromstring(
        '<P-PORT-PROTOTYPE xmlns="http://autosar.org/schema/r4.0">'
        '<DELEGATED-PORT-ANNOTATION S="annotation-checksum" T="2027-01-01T00:00:00Z">'
        '<LABEL><L-4 L="EN">Delegated port label</L-4></LABEL>'
        "<ANNOTATION-ORIGIN>manual</ANNOTATION-ORIGIN>"
        '<ANNOTATION-TEXT><P><L-1 L="EN">Delegated port note</L-1></P></ANNOTATION-TEXT>'
        "<SIGNAL-FAN>NFOLD</SIGNAL-FAN>"
        "</DELEGATED-PORT-ANNOTATION>"
        "</P-PORT-PROTOTYPE>"
    )
    parser = ARXMLParser()
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R26-11")
    swc = document.createARPackage("AUTOSAR").createApplicationSwComponentType("App")
    port = swc.createPPortPrototype("Provided")
    parser.readPortPrototype(element, port)

    annotation = port.getDelegatedPortAnnotation()
    assert annotation is not None
    assert annotation.getChecksum().getValue() == "annotation-checksum"
    assert annotation.getTimestamp().getValue() == "2027-01-01T00:00:00Z"
    assert annotation.getLabel().getL4s()[0].getValue() == "Delegated port label"
    assert annotation.getAnnotationOrigin().getValue() == "manual"
    assert annotation.getAnnotationText().getPs()[0].getL1s()[0].getValue() == "Delegated port note"
    assert annotation.getSignalFan().getValue() == SignalFanEnum.NFOLD


@pytest.mark.parametrize("release", INACTIVE_RELEASES)
def test_delegated_port_annotation_writer_stub_in_r2_releases(release):
    writer = ARXMLWriterFactory.create(release)
    with pytest.raises(NotImplementedError, match="Unsupported DelegatedPortAnnotation"):
        writer.writeDelegatedPortAnnotation(ET.Element("PORT-PROTOTYPE"), _new_annotation())
