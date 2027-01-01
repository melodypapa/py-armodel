"""Tests for writePortPrototype base-helper dispatch and XSD order."""

import xml.etree.ElementTree as ET

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, CategoryString, Identifier, String
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import ClientServerAnnotation, ReceiverAnnotation, SenderAnnotation, SenderReceiverAnnotation


def test_write_port_prototype_helper_emits_identifiable_annotations_and_variation_point():
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R26-11")
    pkg = document.createARPackage("AUTOSAR")
    port = pkg.createApplicationSwComponentType("App").createPRPortPrototype("Both")
    port.setChecksum(String().setValue("chk"))
    port.setUuid(String().setValue("33333333-3333-3333-3333-333333333333"))
    port.setCategory(CategoryString().setValue("VARIANT"))
    port.addClientServerAnnotation(ClientServerAnnotation())
    vp = VariationPoint()
    vp.setShortLabel(Identifier().setValue("VP"))
    port.setVariationPoint(vp)

    element = ET.Element("PR-PORT-PROTOTYPE")
    ARXMLWriterFactory.create_for_document(document).writePortPrototype(element, port)

    assert element.attrib["S"] == "chk"
    assert element.attrib["UUID"] == "33333333-3333-3333-3333-333333333333"
    assert [child.tag for child in element] == ["SHORT-NAME", "CATEGORY", "CLIENT-SERVER-ANNOTATIONS", "VARIATION-POINT"]


def test_write_port_prototype_dispatches_sender_and_receiver_annotations():
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R26-11")
    port = document.createARPackage("AUTOSAR").createApplicationSwComponentType("App").createPPortPrototype("Provided")
    sender = SenderAnnotation()
    sender.setComputed(Boolean().setValue(True))
    receiver = ReceiverAnnotation()
    port.addSenderReceiverAnnotation(sender)
    port.addSenderReceiverAnnotation(receiver)

    element = ET.Element("P-PORT-PROTOTYPE")
    ARXMLWriterFactory.create_for_document(document).writePortPrototype(element, port)

    wrapper = element.find("SENDER-RECEIVER-ANNOTATIONS")
    assert wrapper is not None
    assert [child.tag for child in wrapper] == ["SENDER-ANNOTATION", "RECEIVER-ANNOTATION"]
    assert wrapper.find("SENDER-ANNOTATION/COMPUTED").text == "true"
    assert wrapper.find("RECEIVER-ANNOTATION/SIGNAL-AGE") is None


def test_write_port_prototype_rejects_unknown_sender_receiver_annotation():
    class UnknownSenderReceiverAnnotation(SenderReceiverAnnotation):
        pass

    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R26-11")
    port = document.createARPackage("AUTOSAR").createApplicationSwComponentType("App").createPPortPrototype("Provided")
    port.addSenderReceiverAnnotation(UnknownSenderReceiverAnnotation())

    element = ET.Element("P-PORT-PROTOTYPE")
    with pytest.raises(NotImplementedError, match="Unsupported SenderReceiverAnnotation <UnknownSenderReceiverAnnotation>"):
        ARXMLWriterFactory.create_for_document(document).writePortPrototype(element, port)
