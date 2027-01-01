"""Reader/writer tests for IoHwAbstractionServerAnnotation base fields and release split."""

import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.MultidimensionalTime import MultidimensionalTime
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import CseCodeType, Float, Integer, RefType, String
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import FilterDebouncingEnum, IoHwAbstractionServerAnnotation, PulseTestEnum
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LEnum, LLongName, LParagraph
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName, MultiLanguageParagraph
from armodel.parser.arxml_parser import ARXMLParser

R2X_RELEASES = ["2.0", "2.1.18", "2.1.20"]
R3X_RELEASES = [key for key in ARXMLWriterFactory._WRITERS if key.startswith("3.")]
R4X_RELEASES = [key for key in ARXMLWriterFactory._WRITERS if key not in R2X_RELEASES and not key.startswith("3.")]
R4_0_3_ONLY = ["4.0.3"]
R4_1_1_PLUS = [key for key in R4X_RELEASES if key != "4.0.3"]

ALL_TAGS = ["AGE", "ARGUMENT-REF", "BSW-RESOLUTION", "DATA-ELEMENT-REF", "FAILURE-MONITORING-REF", "FILTERING-DEBOUNCING", "PULSE-TEST", "TRIGGER-REF"]
R2X_TAGS = ["AGE", "BSW-RESOLUTION", "FILTERING-DEBOUNCING", "PULSE-TEST"]
R3X_TAGS = ["AGE", "BSW-RESOLUTION", "FAILURE-MONITORING-REF", "FILTERING-DEBOUNCING", "PULSE-TEST"]
R4_0_3_TAGS = [tag for tag in ALL_TAGS if tag != "TRIGGER-REF"]


def _new_annotation(include_text=True):
    annotation = IoHwAbstractionServerAnnotation()
    annotation.setChecksum(String().setValue("io-checksum"))
    annotation.setTimestamp(String().setValue("2027-01-01T00:00:00Z"))

    label = MultilanguageLongName()
    l4 = LLongName()
    l4.setL(LEnum.EN)
    l4.setValue("IO label")
    label.addL4(l4)
    annotation.setLabel(label)
    annotation.setAnnotationOrigin(String().setValue("manual"))

    if include_text:
        block = DocumentationBlock()
        paragraph = MultiLanguageParagraph()
        l1 = LParagraph()
        l1.setL(LEnum.EN)
        l1.setValue("IO note")
        paragraph.addL1(l1)
        block.addP(paragraph)
        annotation.setAnnotationText(block)

    age = MultidimensionalTime()
    age.setCseCode(CseCodeType().setValue("3"))
    age.setCseCodeFactor(Integer().setValue("4"))
    annotation.setAge(age)
    argument_ref = RefType().setValue("/AUTOSAR/Arg")
    argument_ref.setDest("ARGUMENT-DATA-PROTOTYPE")
    annotation.setArgumentRef(argument_ref)
    annotation.setBswResolution(Float().setValue("1.5"))
    data_element_ref = RefType().setValue("/AUTOSAR/DataElement")
    data_element_ref.setDest("VARIABLE-DATA-PROTOTYPE")
    annotation.setDataElementRef(data_element_ref)
    failure_ref = RefType().setValue("/AUTOSAR/Port2")
    failure_ref.setDest("PORT-PROTOTYPE")
    annotation.setFailureMonitoringRef(failure_ref)
    annotation.setFilteringDebouncing(FilterDebouncingEnum().setValue(FilterDebouncingEnum.DEBOUNCE_DATA))
    annotation.setPulseTest(PulseTestEnum().setValue(PulseTestEnum.ENABLE))
    trigger_ref = RefType().setValue("/AUTOSAR/Trigger")
    trigger_ref.setDest("TRIGGER")
    annotation.setTriggerRef(trigger_ref)
    return annotation


def _assert_base_fields(annotation, include_text=True):
    assert annotation.getChecksum().getValue() == "io-checksum"
    assert annotation.getTimestamp().getValue() == "2027-01-01T00:00:00Z"
    assert annotation.getLabel().getL4s()[0].getValue() == "IO label"
    assert annotation.getAnnotationOrigin().getValue() == "manual"
    if include_text:
        assert annotation.getAnnotationText().getPs()[0].getL1s()[0].getValue() == "IO note"


def _assert_common_members(annotation):
    assert annotation.getAge().getCseCode().getValue() == "3"
    assert annotation.getAge().getCseCodeFactor().getValue() == 4
    assert annotation.getBswResolution().getValue() == 1.5
    assert annotation.getFilteringDebouncing().getValue() == FilterDebouncingEnum.DEBOUNCE_DATA
    assert annotation.getPulseTest().getValue() == PulseTestEnum.ENABLE


def _write_and_read(release, expected_tags, include_text=True):
    annotation = _new_annotation(include_text=include_text)
    wrapper = ET.Element("IO-HW-ABSTRACTION-SERVER-ANNOTATIONS")
    ARXMLWriterFactory.create(release).writeIoHwAbstractionServerAnnotation(wrapper, annotation)
    child = wrapper.find("IO-HW-ABSTRACTION-SERVER-ANNOTATION")
    assert child is not None
    assert child.attrib["S"] == "io-checksum"
    assert child.attrib["T"] == "2027-01-01T00:00:00Z"
    assert child.find("LABEL/L-4").text == "IO label"
    assert child.find("ANNOTATION-ORIGIN").text == "manual"
    assert [c.tag for c in child] == ["LABEL", "ANNOTATION-ORIGIN"] + (["ANNOTATION-TEXT"] if include_text else []) + expected_tags

    port_element = ET.fromstring('<P-PORT-PROTOTYPE xmlns="http://autosar.org/schema/r4.0">' + ET.tostring(wrapper, encoding="unicode") + "</P-PORT-PROTOTYPE>")
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    port = document.createARPackage("AUTOSAR").createApplicationSwComponentType("App").createPPortPrototype("Provided")
    ARXMLParser().readPortPrototype(port_element, port)

    parsed = port.getIoHwAbstractionServerAnnotations()[0]
    _assert_base_fields(parsed, include_text=include_text)
    _assert_common_members(parsed)
    return parsed


@pytest.mark.parametrize("release", R2X_RELEASES)
def test_io_hw_abstraction_server_annotation_r2x_emits_only_active_tags(release):
    parsed = _write_and_read(release, R2X_TAGS, include_text=False)
    assert parsed.getArgumentRef() is None
    assert parsed.getDataElementRef() is None
    assert parsed.getFailureMonitoringRef() is None
    assert parsed.getTriggerRef() is None


@pytest.mark.parametrize("release", R3X_RELEASES)
def test_io_hw_abstraction_server_annotation_r3x_emits_only_active_tags(release):
    parsed = _write_and_read(release, R3X_TAGS, include_text=False)
    assert parsed.getArgumentRef() is None
    assert parsed.getDataElementRef() is None
    assert parsed.getFailureMonitoringRef().getValue() == "/AUTOSAR/Port2"
    assert parsed.getTriggerRef() is None


@pytest.mark.parametrize("release", R4_0_3_ONLY)
def test_io_hw_abstraction_server_annotation_r4_0_3_emits_only_active_tags(release):
    parsed = _write_and_read(release, R4_0_3_TAGS, include_text=False)
    assert parsed.getArgumentRef().getValue() == "/AUTOSAR/Arg"
    assert parsed.getDataElementRef().getValue() == "/AUTOSAR/DataElement"
    assert parsed.getFailureMonitoringRef().getValue() == "/AUTOSAR/Port2"
    assert parsed.getTriggerRef() is None


@pytest.mark.parametrize("release", R4_1_1_PLUS)
def test_io_hw_abstraction_server_annotation_r4_1_1_plus_emits_all_tags(release):
    parsed = _write_and_read(release, ALL_TAGS, include_text=False)
    assert parsed.getArgumentRef().getValue() == "/AUTOSAR/Arg"
    assert parsed.getDataElementRef().getValue() == "/AUTOSAR/DataElement"
    assert parsed.getDataElementRef().getDest() == "VARIABLE-DATA-PROTOTYPE"
    assert parsed.getFailureMonitoringRef().getValue() == "/AUTOSAR/Port2"
    assert parsed.getFailureMonitoringRef().getDest() == "PORT-PROTOTYPE"
    assert parsed.getTriggerRef().getValue() == "/AUTOSAR/Trigger"
    assert parsed.getTriggerRef().getDest() == "TRIGGER"


@pytest.mark.parametrize("release", R4_1_1_PLUS)
def test_io_hw_abstraction_server_annotation_round_trip(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    pkg = document.createARPackage("AUTOSAR")
    port = pkg.createApplicationSwComponentType("App").createPPortPrototype("Provided")
    port.addIoHwAbstractionServerAnnotation(_new_annotation())

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)

        document_2 = AUTOSAR.getInstance()
        document_2.clear()
        document_2.setARRelease(release)
        ARXMLParser().load(file_path, document_2)

        annotations = document_2.getARPackages()[0].getAtomicSwComponentTypes()[0].getPPortPrototypes()[0].getIoHwAbstractionServerAnnotations()
        assert len(annotations) == 1
        parsed = annotations[0]
        _assert_base_fields(parsed)
        _assert_common_members(parsed)
        assert parsed.getArgumentRef().getValue() == "/AUTOSAR/Arg"
        assert parsed.getArgumentRef().getDest() == "ARGUMENT-DATA-PROTOTYPE"
        assert parsed.getDataElementRef().getValue() == "/AUTOSAR/DataElement"
        assert parsed.getFailureMonitoringRef().getValue() == "/AUTOSAR/Port2"
        assert parsed.getTriggerRef().getValue() == "/AUTOSAR/Trigger"
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)


@pytest.mark.parametrize("release", R4_1_1_PLUS[:1])
def test_io_hw_abstraction_server_annotation_empty_wrapper_absent(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    document.createARPackage("AUTOSAR").createApplicationSwComponentType("App").createPPortPrototype("Provided")

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)
        with open(file_path, "r", encoding="utf-8") as f:
            xml = f.read()
        assert "IO-HW-ABSTRACTION-SERVER-ANNOTATIONS" not in xml

        document_2 = AUTOSAR.getInstance()
        document_2.clear()
        document_2.setARRelease(release)
        ARXMLParser().load(file_path, document_2)
        port_2 = document_2.getARPackages()[0].getAtomicSwComponentTypes()[0].getPPortPrototypes()[0]
        assert port_2.getIoHwAbstractionServerAnnotations() == []
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)


def _expected_release_doc(releases):
    return "\nWriter for AUTOSAR versions:\n  - " + ", ".join(releases) + "\n"


def test_write_io_hw_abstraction_server_annotation_release_docstrings():
    import inspect

    def norm(doc):
        return inspect.cleandoc(doc or "")

    all_releases = ["R" + r if r[0].isdigit() else r for r in ARXMLWriterFactory._WRITERS]
    base_writer = next(cls for cls in type(ARXMLWriterFactory.create("2.0")).__mro__ if cls.__name__ == "ARXMLWriter")
    assert norm(base_writer.writeIoHwAbstractionServerAnnotation.__doc__) == norm(_expected_release_doc(all_releases))
    assert norm(ARXMLWriterFactory.create("2.0").writeIoHwAbstractionServerAnnotation.__doc__) == norm(_expected_release_doc(["R" + r for r in R2X_RELEASES]))
    assert norm(ARXMLWriterFactory.create("3.0.1").writeIoHwAbstractionServerAnnotation.__doc__) == norm(_expected_release_doc(["R" + r for r in R3X_RELEASES]))
    assert norm(ARXMLWriterFactory.create("4.0.3").writeIoHwAbstractionServerAnnotation.__doc__) == norm(_expected_release_doc(["R4.0.3"]))
    assert norm(ARXMLWriterFactory.create("4.1.1").writeIoHwAbstractionServerAnnotation.__doc__) == norm(_expected_release_doc(["R" + r if r[0].isdigit() else r for r in R4_1_1_PLUS]))
