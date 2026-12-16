"""Model tests for ComFindServiceGrantDesign (XSD-only legacy; last live release
R22-11, removed in R23-11). ARElement base with one IRef member.
"""

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.GrantDesign import ComFindServiceGrantDesign
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.General import RPortPrototypeInExecutableInstanceRef

NOTE = "This meta-class represents the ability to define a Grant for finding a service."


class TestComFindServiceGrantDesign:
    def test_initialization(self):
        d = AUTOSAR.getInstance()
        d.clear()
        root = d.createARPackage("AUTOSAR")
        design = ComFindServiceGrantDesign(root, "Design")
        assert design.getRequiredServicePort() is None

    def test_verbatim_class_docstring(self):
        assert ComFindServiceGrantDesign.__doc__.strip() == NOTE

    def test_get_set_required_service_port(self):
        d = AUTOSAR.getInstance()
        d.clear()
        root = d.createARPackage("AUTOSAR")
        design = ComFindServiceGrantDesign(root, "Design")
        port = RPortPrototypeInExecutableInstanceRef()
        assert design.setRequiredServicePort(port) is design
        assert design.getRequiredServicePort() is port
        design.setRequiredServicePort(None)
        assert design.getRequiredServicePort() is port
