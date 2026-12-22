"""Parser tests for ComFindServiceGrant (XSD-only legacy class; R23-11 XSD COM-FIND-SERVICE-GRANT, atp.Status="removed")."""

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment import ComFindServiceGrant
from tests.test_armodel.parser._helpers import _autosar_root, _snip


class TestReadComFindServiceGrant:
    def test_read_all_fields(self, parser):
        inner = (
            '<DESIGN-REF DEST="COM-FIND-SERVICE-GRANT-DESIGN">/AUTOSAR/Platform/Design/GrantDesign</DESIGN-REF>'
            '<SERVICE-INSTANCE-REF DEST="ADAPTIVE-PLATFORM-SERVICE-INSTANCE">/AUTOSAR/Platform/Services/Instance</SERVICE-INSTANCE-REF>'
        )
        parent = _autosar_root()
        grant = parser.readComFindServiceGrant(_snip(inner, root_tag="COM-FIND-SERVICE-GRANT"), ComFindServiceGrant(parent, "Grant"))
        assert type(grant).__name__ == "ComFindServiceGrant"
        assert grant.getParent() is parent
        assert grant.getDesignRef().getDest() == "COM-FIND-SERVICE-GRANT-DESIGN"
        assert grant.getDesignRef().getValue() == "/AUTOSAR/Platform/Design/GrantDesign"
        assert grant.getServiceInstanceRef().getDest() == "ADAPTIVE-PLATFORM-SERVICE-INSTANCE"
        assert grant.getServiceInstanceRef().getValue() == "/AUTOSAR/Platform/Services/Instance"

    def test_empty_element_leaves_fields_unset(self, parser):
        grant = parser.readComFindServiceGrant(_snip("", root_tag="COM-FIND-SERVICE-GRANT"), ComFindServiceGrant(_autosar_root(), "Grant"))
        assert grant.getDesignRef() is None
        assert grant.getServiceInstanceRef() is None
