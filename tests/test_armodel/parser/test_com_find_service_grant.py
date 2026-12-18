"""Parser tests for ComFindServiceGrant (XSD-only legacy class; R23-11 XSD COM-FIND-SERVICE-GRANT, atp.Status="removed")."""

from tests.test_armodel.parser._helpers import _snip


class TestReadComFindServiceGrant:
    def test_read_all_fields(self, parser):
        inner = (
            '<DESIGN-REF DEST="COM-FIND-SERVICE-GRANT-DESIGN">/AUTOSAR/Platform/Design/GrantDesign</DESIGN-REF>'
            '<SERVICE-INSTANCE-REF DEST="ADAPTIVE-PLATFORM-SERVICE-INSTANCE">/AUTOSAR/Platform/Services/Instance</SERVICE-INSTANCE-REF>'
        )
        grant = parser.readComFindServiceGrant(_snip(inner, root_tag="COM-FIND-SERVICE-GRANT"))
        assert type(grant).__name__ == "ComFindServiceGrant"
        assert grant.getDesignRef().getDest() == "COM-FIND-SERVICE-GRANT-DESIGN"
        assert grant.getDesignRef().getValue() == "/AUTOSAR/Platform/Design/GrantDesign"
        assert grant.getServiceInstanceRef().getDest() == "ADAPTIVE-PLATFORM-SERVICE-INSTANCE"
        assert grant.getServiceInstanceRef().getValue() == "/AUTOSAR/Platform/Services/Instance"

    def test_empty_element_leaves_fields_unset(self, parser):
        grant = parser.readComFindServiceGrant(_snip("", root_tag="COM-FIND-SERVICE-GRANT"))
        assert grant.getDesignRef() is None
        assert grant.getServiceInstanceRef() is None
