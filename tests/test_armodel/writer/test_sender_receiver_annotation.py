"""Reader/writer tests for SenderReceiverAnnotation base fields, element ownership, activation and version split."""

import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.MultidimensionalTime import MultidimensionalTime
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, CseCodeType, Integer, RefType, String
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import DataLimitKindEnum, ProcessingKindEnum, ReceiverAnnotation, SenderAnnotation
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LEnum, LLongName, LParagraph
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName, MultiLanguageParagraph
from armodel.parser.arxml_parser import ARXMLParser

R2X_RELEASES = ["2.0", "2.1.18", "2.1.20"]
R3X_RELEASES = [key for key in ARXMLWriterFactory._WRITERS if key.startswith("3.")]
R4X_RELEASES = [key for key in ARXMLWriterFactory._WRITERS if key not in R2X_RELEASES and not key.startswith("3.")]
R3_PLUS_RELEASES = R3X_RELEASES + R4X_RELEASES
ALL_RELEASES = R2X_RELEASES + R3_PLUS_RELEASES


def _new_annotation(cls=SenderAnnotation, include_text=True, include_members=True):
    annotation = cls()
    annotation.setChecksum(String().setValue("annotation-checksum"))
    annotation.setTimestamp(String().setValue("2027-01-01T00:00:00Z"))

    label = MultilanguageLongName()
    l4 = LLongName()
    l4.setL(LEnum.EN)
    l4.setValue("SR label")
    label.addL4(l4)
    annotation.setLabel(label)

    annotation.setAnnotationOrigin(String().setValue("manual"))

    if include_text:
        block = DocumentationBlock()
        paragraph = MultiLanguageParagraph()
        l1 = LParagraph()
        l1.setL(LEnum.EN)
        l1.setValue("SR note")
        paragraph.addL1(l1)
        block.addP(paragraph)
        annotation.setAnnotationText(block)

    if include_members:
        annotation.setComputed(Boolean().setValue(True))
        ref = RefType().setValue("/Swc/DataElement")
        ref.setDest("VARIABLE-DATA-PROTOTYPE")
        annotation.setDataElementRef(ref)
        annotation.setLimitKind(DataLimitKindEnum().setValue(DataLimitKindEnum.MAX))
        annotation.setProcessingKind(ProcessingKindEnum().setValue(ProcessingKindEnum.FILTERED))

    if isinstance(annotation, ReceiverAnnotation):
        signal_age = MultidimensionalTime()
        signal_age.setCseCode(CseCodeType().setValue("3"))
        signal_age.setCseCodeFactor(Integer().setValue("4"))
        annotation.setSignalAge(signal_age)
    return annotation


def _assert_base_fields(annotation, include_text=True):
    assert annotation.getChecksum().getValue() == "annotation-checksum"
    assert annotation.getTimestamp().getValue() == "2027-01-01T00:00:00Z"
    assert annotation.getLabel().getL4s()[0].getValue() == "SR label"
    assert annotation.getAnnotationOrigin().getValue() == "manual"
    if include_text:
        assert annotation.getAnnotationText().getPs()[0].getL1s()[0].getValue() == "SR note"


def _assert_version_members(child, release):
    assert child.find("COMPUTED").text == "true"
    if release in R2X_RELEASES:
        assert child.find("DATA-ELEMENT-REF") is None
        assert child.find("LIMIT-KIND") is None
        assert child.find("PROCESSING-KIND") is None
    else:
        assert child.find("DATA-ELEMENT-REF").text == "/Swc/DataElement"
        assert child.find("DATA-ELEMENT-REF").attrib["DEST"] == "VARIABLE-DATA-PROTOTYPE"
        assert child.find("LIMIT-KIND").text == "MAX"
        assert child.find("PROCESSING-KIND").text == "FILTERED"


@pytest.mark.parametrize("release", ALL_RELEASES)
def test_write_sender_receiver_annotation_is_content_level(release):
    annotation = _new_annotation(include_text=False)
    element = ET.Element("SENDER-ANNOTATION")
    ARXMLWriterFactory.create(release).writeSenderReceiverAnnotation(element, annotation)

    assert element.attrib["S"] == "annotation-checksum"
    assert element.attrib["T"] == "2027-01-01T00:00:00Z"
    assert element.find("LABEL/L-4").text == "SR label"
    assert element.find("ANNOTATION-ORIGIN").text == "manual"
    assert element.find("SENDER-ANNOTATION") is None
    assert element.find("RECEIVER-ANNOTATION") is None
    assert element.find("SIGNAL-AGE") is None
    _assert_version_members(element, release)


@pytest.mark.parametrize("release", R2X_RELEASES)
def test_write_sender_annotation_r2x_emits_only_computed(release):
    annotation = _new_annotation(include_text=False)
    wrapper = ET.Element("SENDER-RECEIVER-ANNOTATIONS")
    ARXMLWriterFactory.create(release).writeSenderAnnotation(wrapper, annotation)

    assert [c.tag for c in wrapper] == ["SENDER-ANNOTATION"]
    child = wrapper.find("SENDER-ANNOTATION")
    assert child.attrib["S"] == "annotation-checksum"
    assert child.attrib["T"] == "2027-01-01T00:00:00Z"
    assert child.find("LABEL/L-4").text == "SR label"
    assert child.find("ANNOTATION-ORIGIN").text == "manual"
    assert child.find("COMPUTED").text == "true"
    assert child.find("DATA-ELEMENT-REF") is None
    assert child.find("LIMIT-KIND") is None
    assert child.find("PROCESSING-KIND") is None
    assert child.find("SIGNAL-AGE") is None
    assert child.find("RECEIVER-ANNOTATION") is None


@pytest.mark.parametrize("release", R3_PLUS_RELEASES)
def test_write_sender_annotation_r3_plus_emits_all_members(release):
    annotation = _new_annotation(include_text=False)
    wrapper = ET.Element("SENDER-RECEIVER-ANNOTATIONS")
    ARXMLWriterFactory.create(release).writeSenderAnnotation(wrapper, annotation)

    assert [c.tag for c in wrapper] == ["SENDER-ANNOTATION"]
    child = wrapper.find("SENDER-ANNOTATION")
    assert child.attrib["S"] == "annotation-checksum"
    assert child.attrib["T"] == "2027-01-01T00:00:00Z"
    assert [c.tag for c in child] == ["LABEL", "ANNOTATION-ORIGIN", "COMPUTED", "DATA-ELEMENT-REF", "LIMIT-KIND", "PROCESSING-KIND"]
    assert child.find("LABEL/L-4").text == "SR label"
    assert child.find("ANNOTATION-ORIGIN").text == "manual"
    _assert_version_members(child, release)


@pytest.mark.parametrize("release", ALL_RELEASES)
def test_write_receiver_annotation_owns_element_and_signal_age(release):
    annotation = _new_annotation(ReceiverAnnotation, include_text=False)
    wrapper = ET.Element("SENDER-RECEIVER-ANNOTATIONS")
    ARXMLWriterFactory.create(release).writeReceiverAnnotation(wrapper, annotation)

    assert [c.tag for c in wrapper] == ["RECEIVER-ANNOTATION"]
    child = wrapper.find("RECEIVER-ANNOTATION")
    assert child.attrib["S"] == "annotation-checksum"
    assert child.attrib["T"] == "2027-01-01T00:00:00Z"
    assert child.find("LABEL/L-4").text == "SR label"
    assert child.find("ANNOTATION-ORIGIN").text == "manual"
    _assert_version_members(child, release)
    assert child.find("SIGNAL-AGE/CSE-CODE").text == "3"
    assert child.find("SIGNAL-AGE/CSE-CODE-FACTOR").text == "4"
    assert child.find("SENDER-ANNOTATION") is None


@pytest.mark.parametrize("release", R4X_RELEASES)
def test_sender_receiver_annotation_round_trip(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    pkg = document.createARPackage("AUTOSAR")
    port = pkg.createApplicationSwComponentType("App").createPPortPrototype("Provided")
    port.addSenderReceiverAnnotation(_new_annotation(SenderAnnotation))
    port.addSenderReceiverAnnotation(_new_annotation(ReceiverAnnotation))

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)

        document_2 = AUTOSAR.getInstance()
        document_2.clear()
        document_2.setARRelease(release)
        ARXMLParser().load(file_path, document_2)

        annotations = document_2.getARPackages()[0].getAtomicSwComponentTypes()[0].getPPortPrototypes()[0].getSenderReceiverAnnotations()
        assert len(annotations) == 2
        sender = next(ann for ann in annotations if isinstance(ann, SenderAnnotation))
        receiver = next(ann for ann in annotations if isinstance(ann, ReceiverAnnotation))
        for ann in (sender, receiver):
            _assert_base_fields(ann)
            assert ann.getComputed().getValue() is True
            assert ann.getDataElementRef().getValue() == "/Swc/DataElement"
            assert ann.getDataElementRef().getDest() == "VARIABLE-DATA-PROTOTYPE"
            assert ann.getLimitKind().getValue() == DataLimitKindEnum.MAX
            assert ann.getProcessingKind().getValue() == ProcessingKindEnum.FILTERED
        assert receiver.getSignalAge().getCseCode().getValue() == "3"
        assert receiver.getSignalAge().getCseCodeFactor().getValue() == 4
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)


@pytest.mark.parametrize("release", R3X_RELEASES + R2X_RELEASES)
def test_legacy_annotation_write_read_base_fields(release):
    annotation = _new_annotation(ReceiverAnnotation, include_text=False)
    wrapper = ET.Element("SENDER-RECEIVER-ANNOTATIONS")
    ARXMLWriterFactory.create(release).writeReceiverAnnotation(wrapper, annotation)
    port_element = ET.fromstring('<P-PORT-PROTOTYPE xmlns="http://autosar.org/schema/r4.0">' + ET.tostring(wrapper, encoding="unicode") + "</P-PORT-PROTOTYPE>")

    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    port = document.createARPackage("AUTOSAR").createApplicationSwComponentType("App").createPPortPrototype("Provided")
    ARXMLParser().readPortPrototype(port_element, port)

    parsed = port.getSenderReceiverAnnotations()[0]
    assert isinstance(parsed, ReceiverAnnotation)
    _assert_base_fields(parsed, include_text=False)
    assert parsed.getComputed().getValue() is True
    assert parsed.getSignalAge().getCseCode().getValue() == "3"
    if release in R2X_RELEASES:
        assert parsed.getDataElementRef() is None
        assert parsed.getLimitKind() is None
        assert parsed.getProcessingKind() is None
    else:
        assert parsed.getDataElementRef().getValue() == "/Swc/DataElement"
        assert parsed.getLimitKind().getValue() == DataLimitKindEnum.MAX
        assert parsed.getProcessingKind().getValue() == ProcessingKindEnum.FILTERED


def test_read_sender_receiver_annotation_base_fields_once_for_subclasses():
    element = ET.fromstring(
        '<P-PORT-PROTOTYPE xmlns="http://autosar.org/schema/r4.0">'
        "<SENDER-RECEIVER-ANNOTATIONS>"
        '<SENDER-ANNOTATION S="annotation-checksum" T="2027-01-01T00:00:00Z">'
        '<LABEL><L-4 L="EN">SR label</L-4></LABEL>'
        "<ANNOTATION-ORIGIN>manual</ANNOTATION-ORIGIN>"
        '<ANNOTATION-TEXT><P><L-1 L="EN">SR note</L-1></P></ANNOTATION-TEXT>'
        "<COMPUTED>true</COMPUTED>"
        '<DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/Swc/DataElement</DATA-ELEMENT-REF>'
        "<LIMIT-KIND>MAX</LIMIT-KIND>"
        "<PROCESSING-KIND>FILTERED</PROCESSING-KIND>"
        "</SENDER-ANNOTATION>"
        '<RECEIVER-ANNOTATION S="annotation-checksum" T="2027-01-01T00:00:00Z">'
        '<LABEL><L-4 L="EN">SR label</L-4></LABEL>'
        "<ANNOTATION-ORIGIN>manual</ANNOTATION-ORIGIN>"
        '<ANNOTATION-TEXT><P><L-1 L="EN">SR note</L-1></P></ANNOTATION-TEXT>'
        "<COMPUTED>false</COMPUTED>"
        '<DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/Swc/DataElement</DATA-ELEMENT-REF>'
        "<LIMIT-KIND>MIN</LIMIT-KIND>"
        "<PROCESSING-KIND>RAW</PROCESSING-KIND>"
        "<SIGNAL-AGE><CSE-CODE>3</CSE-CODE><CSE-CODE-FACTOR>4</CSE-CODE-FACTOR></SIGNAL-AGE>"
        "</RECEIVER-ANNOTATION>"
        "</SENDER-RECEIVER-ANNOTATIONS>"
        "</P-PORT-PROTOTYPE>"
    )

    class CountingParser(ARXMLParser):
        base_calls = 0

        def readSenderReceiverAnnotation(self, element, annotation):
            CountingParser.base_calls += 1
            super().readSenderReceiverAnnotation(element, annotation)

    parser = CountingParser()
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R26-11")
    swc = document.createARPackage("AUTOSAR").createApplicationSwComponentType("App")
    port = swc.createPPortPrototype("Provided")
    parser.readPortPrototype(element, port)

    assert CountingParser.base_calls == 2
    annotations = port.getSenderReceiverAnnotations()
    assert len(annotations) == 2
    sender = next(ann for ann in annotations if isinstance(ann, SenderAnnotation))
    receiver = next(ann for ann in annotations if isinstance(ann, ReceiverAnnotation))
    for ann in (sender, receiver):
        _assert_base_fields(ann)
        assert ann.getDataElementRef().getValue() == "/Swc/DataElement"
    assert sender.getComputed().getValue() is True
    assert sender.getLimitKind().getValue() == DataLimitKindEnum.MAX
    assert sender.getProcessingKind().getValue() == ProcessingKindEnum.FILTERED
    assert receiver.getComputed().getValue() is False
    assert receiver.getLimitKind().getValue() == DataLimitKindEnum.MIN
    assert receiver.getProcessingKind().getValue() == ProcessingKindEnum.RAW
    assert receiver.getSignalAge().getCseCode().getValue() == "3"
    assert receiver.getSignalAge().getCseCodeFactor().getValue() == 4


def _expected_release_doc(releases):
    return "\nWriter for AUTOSAR versions:\n  - " + ", ".join(releases) + "\n"


@pytest.mark.parametrize("method", ["writeSenderReceiverAnnotation", "writeSenderAnnotation", "writeReceiverAnnotation"])
def test_sender_receiver_annotation_release_docstrings(method):
    import inspect

    def norm(doc):
        return inspect.cleandoc(doc or "")

    base_doc = getattr(ARXMLWriterFactory.create("2.0"), method).__doc__
    assert norm(base_doc) == norm(_expected_release_doc(["R" + r for r in R2X_RELEASES]))
    r3_doc = getattr(ARXMLWriterFactory.create("3.0.1"), method).__doc__
    assert norm(r3_doc) == norm(_expected_release_doc(["R" + r for r in R3X_RELEASES]))
    r4_doc = getattr(ARXMLWriterFactory.create("4.0.3"), method).__doc__
    assert norm(r4_doc) == norm(_expected_release_doc(["R" + r if r.startswith("4.") else r for r in R4X_RELEASES]))
