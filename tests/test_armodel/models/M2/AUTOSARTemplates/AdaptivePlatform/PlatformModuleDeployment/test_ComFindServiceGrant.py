"""Model tests for ComFindServiceGrant (XSD-only legacy class; R23-11 XSD COM-FIND-SERVICE-GRANT, atp.Status="removed"; last live release R22-11 AUTOSAR_00051.xsd L18973)."""

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment import ComFindServiceGrant
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


class TestComFindServiceGrant:
    def test_initialization(self):
        grant = ComFindServiceGrant(AUTOSAR.getInstance(), "Grant1")
        assert grant.getShortName() == "Grant1"
        assert grant.getDesignRef() is None
        assert grant.getServiceInstanceRef() is None

    def test_get_set_members(self):
        grant = ComFindServiceGrant(AUTOSAR.getInstance(), "Grant1")
        design = _ref("COM-FIND-SERVICE-GRANT-DESIGN", "/AUTOSAR/Platform/Design/GrantDesign")
        service_instance = _ref("ADAPTIVE-PLATFORM-SERVICE-INSTANCE", "/AUTOSAR/Platform/Services/Instance")
        assert grant.setDesignRef(design) is grant
        assert grant.getDesignRef() is design
        assert grant.setServiceInstanceRef(service_instance) is grant
        assert grant.getServiceInstanceRef() is service_instance
        grant.setDesignRef(None)
        grant.setServiceInstanceRef(None)
        assert grant.getDesignRef() is design
        assert grant.getServiceInstanceRef() is service_instance
