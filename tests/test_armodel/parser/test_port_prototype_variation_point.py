"""Reader/writer round-trip tests for PortPrototype inherited state and VariationPoint."""

import os
import tempfile

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import CategoryString, Identifier, String
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import ClientServerAnnotation, TriggerPortAnnotation
from armodel.parser.arxml_parser import ARXMLParser


@pytest.mark.parametrize("release", ["R23-11", "R26-11"])
def test_port_prototype_identifiable_and_variation_point_round_trip(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    pkg = document.createARPackage("AUTOSAR")
    swc = pkg.createApplicationSwComponentType("App")
    port = swc.createPPortPrototype("Provided")

    checksum = String().setValue("port-checksum")
    port.setChecksum(checksum)
    port.setUuid(String().setValue("11111111-1111-1111-1111-111111111111"))
    port.setCategory(CategoryString().setValue("VARIANT"))

    cs = ClientServerAnnotation()
    port.addClientServerAnnotation(cs)
    trigger = TriggerPortAnnotation()
    port.addTriggerPortAnnotation(trigger)

    vp = VariationPoint()
    vp.setShortLabel(Identifier().setValue("PortVP"))
    port.setVariationPoint(vp)

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)

        document_2 = AUTOSAR.getInstance()
        document_2.clear()
        document_2.setARRelease(release)
        ARXMLParser().load(file_path, document_2)

        port_2 = document_2.getARPackages()[0].getAtomicSwComponentTypes()[0].getPPortPrototypes()[0]
        assert port_2.getShortName() == "Provided"
        assert port_2.getChecksum().getValue() == "port-checksum"
        assert port_2.getUuid().getValue() == "11111111-1111-1111-1111-111111111111"
        assert port_2.getCategory().getValue() == "VARIANT"
        assert len(port_2.getClientServerAnnotations()) == 1
        assert len(port_2.getTriggerPortAnnotations()) == 1
        variation_point_2 = port_2.getVariationPoint()
        assert isinstance(variation_point_2, VariationPoint)
        assert variation_point_2.getShortLabel().getValue() == "PortVP"
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)


def test_read_port_prototype_helper_reads_identifiable_and_variation_point():
    import xml.etree.ElementTree as ET

    from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import PRPortPrototype

    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R26-11")
    pkg = document.createARPackage("AUTOSAR")
    port = PRPortPrototype(pkg, "Both")

    element = ET.fromstring(
        '<PR-PORT-PROTOTYPE xmlns="http://autosar.org/schema/r4.0" S="chk" T="2027-01-01T00:00:00Z" UUID="22222222-2222-2222-2222-222222222222">'
        "<SHORT-NAME>Both</SHORT-NAME>"
        "<CATEGORY>VARIANT</CATEGORY>"
        "<CLIENT-SERVER-ANNOTATIONS><CLIENT-SERVER-ANNOTATION/></CLIENT-SERVER-ANNOTATIONS>"
        "<VARIATION-POINT><SHORT-LABEL>VP</SHORT-LABEL></VARIATION-POINT>"
        "</PR-PORT-PROTOTYPE>"
    )
    ARXMLParser().readPortPrototype(element, port)

    assert port.getShortName() == "Both"
    assert port.getChecksum().getValue() == "chk"
    assert port.getTimestamp().getValue() == "2027-01-01T00:00:00Z"
    assert port.getUuid().getValue() == "22222222-2222-2222-2222-222222222222"
    assert port.getCategory().getValue() == "VARIANT"
    assert len(port.getClientServerAnnotations()) == 1
    assert isinstance(port.getVariationPoint(), VariationPoint)
    assert port.getVariationPoint().getShortLabel().getValue() == "VP"
