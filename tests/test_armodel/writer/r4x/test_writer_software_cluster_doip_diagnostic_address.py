"""Writer tests for SoftwareClusterDoipDiagnosticAddress (XSD-only legacy; R22-11
last live release, removed in R23-11). DIAGNOSTIC-ADDRESS is the own element.
"""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.SoftwareDistribution import SoftwareClusterDoipDiagnosticAddress
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def _positive(value):
    positive = PositiveInteger()
    positive.setValue(value)
    return positive


class TestWriteSoftwareClusterDoipDiagnosticAddress:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_field_value(self):
        address = SoftwareClusterDoipDiagnosticAddress()
        address.setDiagnosticAddress(_positive("1234"))
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeSoftwareClusterDoipDiagnosticAddress(parent, address)
        element = parent.find("SOFTWARE-CLUSTER-DOIP-DIAGNOSTIC-ADDRESS")
        assert element is not None
        assert element.find("DIAGNOSTIC-ADDRESS").text == "1234"

    def test_unset_field_omits_element(self):
        address = SoftwareClusterDoipDiagnosticAddress()
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeSoftwareClusterDoipDiagnosticAddress(parent, address)
        element = parent.find("SOFTWARE-CLUSTER-DOIP-DIAGNOSTIC-ADDRESS")
        assert element is not None
        assert element.find("DIAGNOSTIC-ADDRESS") is None
