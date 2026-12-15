"""Writer tests for ComFindServiceGrant (XSD-only legacy; R22-11 last live release,
removed in R23-11). DESIGN-REF, SERVICE-INSTANCE-REF in XSD order; validation ON.
"""

import xml.etree.ElementTree as ET

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment import ComFindServiceGrant
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.arxml_writer import ARXMLWriter

NS = "http://autosar.org/schema/r4.0"


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _make_grant():
    d = AUTOSAR.getInstance()
    d.new()
    d.setARRelease("R23-11")
    root = d.createARPackage("AUTOSAR")
    grant = root.createComFindServiceGrant("Grant")
    grant.setDesign(_ref("COM-FIND-SERVICE-GRANT-DESIGN", "/AUTOSAR/Grants/Design"))
    grant.setServiceInstance(_ref("ADAPTIVE-PLATFORM-SERVICE-INSTANCE", "/AUTOSAR/Services/Svc/Instance"))
    return root, grant


class TestWriteComFindServiceGrant:
    def test_validation_is_on(self):
        assert ARXMLWriter().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_field_values_in_xsd_order(self):
        root, grant = _make_grant()
        parent = ET.Element("AR-PACKAGE")
        ARXMLWriter().writeARPackageElements(parent, root)
        element = parent.find("ELEMENTS/COM-FIND-SERVICE-GRANT")
        assert [c.tag for c in element if c.tag in ("DESIGN-REF", "SERVICE-INSTANCE-REF")] == ["DESIGN-REF", "SERVICE-INSTANCE-REF"]
        assert element.find("DESIGN-REF").attrib["DEST"] == "COM-FIND-SERVICE-GRANT-DESIGN"
        assert element.find("SERVICE-INSTANCE-REF").attrib["DEST"] == "ADAPTIVE-PLATFORM-SERVICE-INSTANCE"

    def test_arpackage_dispatch_round_trip(self):
        root, grant = _make_grant()
        parent = ET.Element("AR-PACKAGE", {"xmlns": NS})
        ARXMLWriter().writeARPackageElements(parent, root)
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        d = AUTOSAR.getInstance()
        d.new()
        d.setARRelease("R23-11")
        loaded = d.createARPackage("AUTOSAR")
        ARXMLParser().readARPackageElements(reparsed, loaded)
        restored = loaded.getReferrableElement("Grant", ComFindServiceGrant)
        assert restored is not None
        assert restored.getDesign().getValue() == "/AUTOSAR/Grants/Design"
        assert restored.getServiceInstance().getValue() == "/AUTOSAR/Services/Svc/Instance"
