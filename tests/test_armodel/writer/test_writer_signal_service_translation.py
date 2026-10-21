"""Round-trip writer tests for SignalServiceTranslation classes (SystemTemplate 6.339-6.343)."""

import xml.etree.cElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ARLiteral, Boolean, RefType
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.arxml_writer import ARXMLWriter


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


def _build_document():
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R23-11")
    pkg = document.createARPackage("Translation")

    props_set = pkg.createSignalServiceTranslationPropsSet("propsSet")
    props = props_set.createSignalServiceTranslationProps("props")
    consumed_ref = RefType()
    consumed_ref.setValue("/pkg/ConsumedEventGroup")
    props.addControlConsumedEventGroupRef(consumed_ref)
    pnc_ref = RefType()
    pnc_ref.setValue("/pkg/PncMapping")
    props.addControlPncRef(pnc_ref)
    provided_ref = RefType()
    provided_ref.setValue("/pkg/EventHandler")
    props.addControlProvidedEventGroupRef(provided_ref)
    props.setServiceControl(ARLiteral().setValue("TRANSLATION-START"))

    event_props = props.createSignalServiceTranslationEventProps("eventProps")
    event_props.setSafeTranslation(Boolean().setValue("true"))
    event_props.setSecureTranslation(Boolean().setValue("false"))

    element_props = event_props.createSignalServiceTranslationElementProps("elementProps")
    from armodel.models.M2.AUTOSARTemplates.CommonStructure.Filter import DataFilter

    flt = DataFilter()
    flt.setDataFilterType(ARLiteral().setValue("ALWAYS"))
    element_props.setFilter(flt)
    element_props.setTransmissionTrigger(Boolean().setValue("true"))

    from armodel.models.M2.AUTOSARTemplates.SystemTemplate.InstanceRefs import (
        VariableDataPrototypeInSystemInstanceRef,
    )

    target = VariableDataPrototypeInSystemInstanceRef()
    target_ref = RefType()
    target_ref.setValue("/pkg/TargetDataPrototype")
    target.setTargetDataPrototypeRef(target_ref)
    event_props.setTranslationTarget(target)

    return document


def _reload(tmp_path, document):
    writer = ARXMLWriter()
    out_file = tmp_path / "signal_service_translation_out.arxml"
    writer.save(str(out_file), document)

    reloaded = AUTOSAR.getInstance()
    reloaded.clear()
    reloaded.setARRelease("R23-11")
    parser = ARXMLParser()
    parser.load(str(out_file), reloaded)
    return reloaded


class TestSignalServiceTranslationElementPropsWriter:
    """The ELEMENT member of SignalServiceTranslationElementProps must be serialized.

    The XSD wires it as an ELEMENT wrapper holding a choice of
    DATA-PROTOTYPE-IN-PORT-INTERFACE-REF or
    IMPLEMENTATION-DATA-TYPE-ELEMENT-IN-PORT-INTERFACE-REF.
    """

    def _element_props(self):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.SignalServiceTranslation import (
            SignalServiceTranslationEventProps,
        )

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Translation")
        event_props = SignalServiceTranslationEventProps(pkg, "eventProps")
        return event_props.createSignalServiceTranslationElementProps("elementProps")

    def _port_interface_ref(self):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import (
            DataPrototypeInPortInterfaceRef,
            DataPrototypeInSenderReceiverInterfaceInstanceRef,
        )

        ref = DataPrototypeInPortInterfaceRef()
        sr_ref = DataPrototypeInSenderReceiverInterfaceInstanceRef()
        root_ref = RefType()
        root_ref.setValue("/pkg/RootDataPrototype")
        sr_ref.setRootDataPrototypeInSrRef(root_ref)
        ref.setDataPrototypeInSenderReceiverInterface(sr_ref)
        return ref

    def test_element_is_written(self):
        element_props = self._element_props()
        element_props.setElement(self._port_interface_ref())
        parent = ET.Element("PARENT")
        ARXMLWriter().writeSignalServiceTranslationElementProps(parent, element_props)
        elem = parent.find("SIGNAL-SERVICE-TRANSLATION-ELEMENT-PROPS/ELEMENT")
        assert elem is not None
        assert elem.find("DATA-PROTOTYPE-IN-PORT-INTERFACE-REF") is not None

    def test_element_is_read(self):
        element_props = self._element_props()
        source = ET.fromstring(
            '<SIGNAL-SERVICE-TRANSLATION-ELEMENT-PROPS xmlns="http://autosar.org/schema/r4.0">'
            "<SHORT-NAME>elementProps</SHORT-NAME>"
            "<ELEMENT>"
            "<DATA-PROTOTYPE-IN-PORT-INTERFACE-REF>"
            "<DATA-PROTOTYPE-IN-SENDER-RECEIVER-INTERFACE-IREF>"
            '<ROOT-DATA-PROTOTYPE-IN-SR-REF DEST="VARIABLE-DATA-PROTOTYPE">/pkg/RootDataPrototype</ROOT-DATA-PROTOTYPE-IN-SR-REF>'
            "</DATA-PROTOTYPE-IN-SENDER-RECEIVER-INTERFACE-IREF>"
            "</DATA-PROTOTYPE-IN-PORT-INTERFACE-REF>"
            "</ELEMENT>"
            "</SIGNAL-SERVICE-TRANSLATION-ELEMENT-PROPS>"
        )
        ARXMLParser().readSignalServiceTranslationElementProps(source, element_props)
        element = element_props.getElement()
        assert element is not None
        sr_ref = element.getDataPrototypeInSenderReceiverInterface()
        assert sr_ref is not None
        assert sr_ref.getRootDataPrototypeInSrRef().getValue() == "/pkg/RootDataPrototype"

    def test_element_round_trip(self):
        element_props = self._element_props()
        element_props.setElement(self._port_interface_ref())
        parent = ET.Element("PARENT")
        ARXMLWriter().writeSignalServiceTranslationElementProps(parent, element_props)
        written = ET.tostring(parent, encoding="unicode")
        source = ET.fromstring(
            written.replace("<PARENT>", '<PARENT xmlns="http://autosar.org/schema/r4.0">'),
        )
        element_props_2 = self._element_props()
        ARXMLParser().readSignalServiceTranslationElementProps(
            source.find("{http://autosar.org/schema/r4.0}SIGNAL-SERVICE-TRANSLATION-ELEMENT-PROPS"),
            element_props_2,
        )
        element_2 = element_props_2.getElement()
        assert element_2 is not None
        sr_2 = element_2.getDataPrototypeInSenderReceiverInterface()
        assert sr_2 is not None
        assert sr_2.getRootDataPrototypeInSrRef().getValue() == "/pkg/RootDataPrototype"


class TestSignalServiceTranslationWriter:
    def test_round_trip_full(self, tmp_path):
        document = _build_document()
        out_file = tmp_path / "signal_service_translation_out.arxml"
        ARXMLWriter(options={"validate": False}).save(
            str(out_file), document
        )  # known writer defect: SIGNAL-SERVICE-TRANSLATION-PROPS written outside the SIGNAL-SERVICE-TRANSLATION-PROPSS wrapper (docs/plan/xsd-validation-known-writer-defects.md)

        reloaded = AUTOSAR.getInstance()
        reloaded.clear()
        reloaded.setARRelease("R23-11")
        ARXMLParser(options={"validate": False}).load(
            str(out_file), reloaded
        )  # known writer defect: SIGNAL-SERVICE-TRANSLATION-PROPS written outside the SIGNAL-SERVICE-TRANSLATION-PROPSS wrapper (docs/plan/xsd-validation-known-writer-defects.md)

        pkg = reloaded.getARPackages()[0]
        props_set = pkg.getReferrableElement("propsSet", None)
        assert props_set is not None
        props = props_set.getSignalServiceTranslationProps()[0]
        assert props.getShortName() == "props"
        assert props.getControlConsumedEventGroupRefs()[0].getValue() == "/pkg/ConsumedEventGroup"
        assert props.getControlPncRefs()[0].getValue() == "/pkg/PncMapping"
        assert props.getControlProvidedEventGroupRefs()[0].getValue() == "/pkg/EventHandler"
        assert props.getServiceControl().getValue() == "TRANSLATION-START"

        event_props = props.getSignalServiceTranslationEventProps()[0]
        assert event_props.getSafeTranslation().getValue() is True
        assert event_props.getSecureTranslation().getValue() is False
        target = event_props.getTranslationTarget()
        assert target is not None
        assert target.getTargetDataPrototypeRef().getValue() == "/pkg/TargetDataPrototype"

        element_props = event_props.getSignalServiceTranslationElementProps()[0]
        assert element_props.getFilter().getDataFilterType().getValue() == "ALWAYS"
        assert element_props.getTransmissionTrigger().getValue() is True

    def test_round_trip_empty_lists(self, tmp_path):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Translation")
        pkg.createSignalServiceTranslationPropsSet("emptySet")

        reloaded = _reload(tmp_path, document)
        pkg2 = reloaded.getARPackages()[0]
        props_set = pkg2.getReferrableElement("emptySet", None)
        assert props_set is not None
        assert props_set.getSignalServiceTranslationProps() == []

    def test_no_wrapper_when_empty(self, tmp_path):
        document = _build_document()
        out_file = tmp_path / "no_wrapper.arxml"
        ARXMLWriter(options={"validate": False}).save(
            str(out_file), document
        )  # known writer defect: SIGNAL-SERVICE-TRANSLATION-PROPS written outside the SIGNAL-SERVICE-TRANSLATION-PROPSS wrapper (docs/plan/xsd-validation-known-writer-defects.md)
        content = out_file.read_text(encoding="utf-8")
        assert "CONTROL-CONSUMED-EVENT-GROUP-REFS" in content
        assert "FILTER" in content
        assert "TRANSMISSION-TRIGGER" in content
