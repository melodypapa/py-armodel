"""Writer tests for ComFindServiceGrant (XSD-only legacy class; R23-11 XSD COM-FIND-SERVICE-GRANT, atp.Status="removed")."""

import xml.etree.ElementTree as ET

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment import ComFindServiceGrant
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


class TestWriteComFindServiceGrant:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_in_xsd_order(self):
        parent = ET.Element("PARENT")
        grant = ComFindServiceGrant(AUTOSAR.getInstance(), "Grant1")
        grant.setDesignRef(_ref("COM-FIND-SERVICE-GRANT-DESIGN", "/AUTOSAR/Platform/Design/GrantDesign"))
        grant.setServiceInstanceRef(_ref("ADAPTIVE-PLATFORM-SERVICE-INSTANCE", "/AUTOSAR/Platform/Services/Instance"))
        ARXMLWriterR4_0_3().setComFindServiceGrant(parent, "COM-FIND-SERVICE-GRANT", grant)
        element = parent.find("COM-FIND-SERVICE-GRANT")
        tags = [child.tag for child in element]
        assert [t for t in tags if t in ("DESIGN-REF", "SERVICE-INSTANCE-REF")] == ["DESIGN-REF", "SERVICE-INSTANCE-REF"]
        assert element.find("DESIGN-REF").attrib["DEST"] == "COM-FIND-SERVICE-GRANT-DESIGN"

    def test_write_unset_fields_omit_tags(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().setComFindServiceGrant(parent, "COM-FIND-SERVICE-GRANT", ComFindServiceGrant(AUTOSAR.getInstance(), "Grant1"))
        tags = [child.tag for child in parent.find("COM-FIND-SERVICE-GRANT")]
        assert "DESIGN-REF" not in tags and "SERVICE-INSTANCE-REF" not in tags

    def test_write_then_read_preserves_field_values(self):
        parent = ET.Element("PARENT", {"xmlns": NS})
        grant = ComFindServiceGrant(AUTOSAR.getInstance(), "Grant1")
        grant.setDesignRef(_ref("COM-FIND-SERVICE-GRANT-DESIGN", "/AUTOSAR/Platform/Design/GrantDesign"))
        grant.setServiceInstanceRef(_ref("ADAPTIVE-PLATFORM-SERVICE-INSTANCE", "/AUTOSAR/Platform/Services/Instance"))
        ARXMLWriterR4_0_3().setComFindServiceGrant(parent, "COM-FIND-SERVICE-GRANT", grant)
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        result = ARXMLParser().readComFindServiceGrant(reparsed.find("{%s}COM-FIND-SERVICE-GRANT" % NS), ComFindServiceGrant(AUTOSAR.getInstance(), "Grant1"))
        assert result.getDesignRef().getValue() == "/AUTOSAR/Platform/Design/GrantDesign"
        assert result.getServiceInstanceRef().getValue() == "/AUTOSAR/Platform/Services/Instance"
