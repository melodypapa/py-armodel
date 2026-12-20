"""Writer tests for ComFindServiceGrantDesign (XSD-only legacy; R22-11 last
live release, removed in R23-11). REQUIRED-SERVICE-PORT-IREF round-trip.
"""

import xml.etree.ElementTree as ET

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.General import RPortPrototypeInExecutableInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


def _ref(value):
    r = RefType()
    r.setValue(value)
    return r


def _make():
    d = AUTOSAR.getInstance()
    d.clear()
    d.setARRelease("R23-11")
    root = d.createARPackage("AUTOSAR")
    design = root.createComFindServiceGrantDesign("Design")
    port = RPortPrototypeInExecutableInstanceRef()
    port.setTargetRPortPrototype(_ref("/A/Port"))
    design.setRequiredServicePort(port)
    return root, design


class TestWriteComFindServiceGrantDesign:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_round_trip(self):
        root, design = _make()
        parent = ET.Element("AR-PACKAGE", {"xmlns": NS})
        ARXMLWriterR4_0_3().writeARPackageElements(parent, root)
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        d = AUTOSAR.getInstance()
        d.clear()
        d.setARRelease("R23-11")
        loaded = d.createARPackage("AUTOSAR")
        ARXMLParser().readARPackageElements(reparsed, loaded)
        restored = loaded.getReferrableElement("Design", type(design))
        assert restored is not None
        assert restored.getRequiredServicePort().getTargetRPortPrototype().getValue() == "/A/Port"
