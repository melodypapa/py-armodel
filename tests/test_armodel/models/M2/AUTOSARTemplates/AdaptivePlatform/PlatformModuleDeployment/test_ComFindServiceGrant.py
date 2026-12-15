"""Model tests for ComFindServiceGrant (XSD-only legacy; last live release R22-11,
removed in R23-11 XSD COM-FIND-SERVICE-GRANT, atp.Status="removed"). The class
has two ref members (design, serviceInstance) and an ARElement base.
"""

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.IdentityAccessManagement import ComFindServiceGrant
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

NOTE = "This meta-class represents the ability to grant the finding a service."
DESIGN_NOTE = "This reference identifies the ComFindServiceGrantDesign that the enclosing ComFindServiceGrant was created from."
SERVICE_INSTANCE_NOTE = "This reference identifies the AdaptivePlatformServiceInstances for which the grant applies."


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


class TestComFindServiceGrant:
    def test_initialization(self):
        from armodel import AUTOSAR

        root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        grant = ComFindServiceGrant(root, "Grant")
        assert isinstance(grant, ARElement)
        assert grant.getDesign() is None
        assert grant.getServiceInstance() is None

    def test_verbatim_class_docstring(self):
        assert ComFindServiceGrant.__doc__.strip() == NOTE

    def test_get_set_members(self):
        from armodel import AUTOSAR

        root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        grant = ComFindServiceGrant(root, "Grant")
        design = _ref("COM-FIND-SERVICE-GRANT-DESIGN", "/AUTOSAR/Grants/Design")
        service = _ref("ADAPTIVE-PLATFORM-SERVICE-INSTANCE", "/AUTOSAR/Services/Svc/Instance")
        assert grant.setDesign(design) is grant
        assert grant.setServiceInstance(service) is grant
        assert grant.getDesign() is design
        assert grant.getServiceInstance() is service
        grant.setDesign(None)
        grant.setServiceInstance(None)
        assert grant.getDesign() is design
        assert grant.getServiceInstance() is service
