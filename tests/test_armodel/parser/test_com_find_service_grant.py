"""Parser tests for ComFindServiceGrant (XSD-only legacy; last live release R22-11,
removed in R23-11 XSD COM-FIND-SERVICE-GRANT, atp.Status="removed").
XSD group elements: DESIGN-REF, SERVICE-INSTANCE-REF.
"""

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment import ComFindServiceGrant
from tests.test_armodel.parser._helpers import _snip


class TestReadComFindServiceGrant:
    def test_reads_field_values(self, parser):
        inner = (
            '<DESIGN-REF DEST="COM-FIND-SERVICE-GRANT-DESIGN">/AUTOSAR/Grants/Design</DESIGN-REF>'
            '<SERVICE-INSTANCE-REF DEST="ADAPTIVE-PLATFORM-SERVICE-INSTANCE">/AUTOSAR/Services/Svc/Instance</SERVICE-INSTANCE-REF>'
        )
        pdu = ComFindServiceGrant(None, "Grant")
        parser.readComFindServiceGrant(_snip(inner, root_tag="COM-FIND-SERVICE-GRANT"), pdu)
        assert pdu.getDesign().getDest() == "COM-FIND-SERVICE-GRANT-DESIGN"
        assert pdu.getDesign().getValue() == "/AUTOSAR/Grants/Design"
        assert pdu.getServiceInstance().getDest() == "ADAPTIVE-PLATFORM-SERVICE-INSTANCE"
        assert pdu.getServiceInstance().getValue() == "/AUTOSAR/Services/Svc/Instance"

    def test_empty_leaves_fields_unset(self, parser):
        pdu = ComFindServiceGrant(None, "Grant")
        parser.readComFindServiceGrant(_snip("", root_tag="COM-FIND-SERVICE-GRANT"), pdu)
        assert pdu.getDesign() is None
        assert pdu.getServiceInstance() is None

    def test_arpackage_dispatch_reads_element(self, parser):
        from armodel import AUTOSAR

        d = AUTOSAR.getInstance()
        d.new()
        d.setARRelease("R23-11")
        package = d.createARPackage("Grants")
        element = _snip(
            "<ELEMENTS><COM-FIND-SERVICE-GRANT><SHORT-NAME>Grant</SHORT-NAME>"
            '<SERVICE-INSTANCE-REF DEST="ADAPTIVE-PLATFORM-SERVICE-INSTANCE">/AUTOSAR/Services/Svc/Instance</SERVICE-INSTANCE-REF>'
            "</COM-FIND-SERVICE-GRANT></ELEMENTS>",
            root_tag="AR-PACKAGE",
        )
        parser.readARPackageElements(element, package)
        grant = package.getReferrableElement("Grant", ComFindServiceGrant)
        assert grant is not None
        assert grant.getServiceInstance().getValue() == "/AUTOSAR/Services/Svc/Instance"
