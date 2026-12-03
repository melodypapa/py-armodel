"""
This module contains tests for the BswMgrNeeds class
in the AUTOSAR CommonStructure ServiceNeeds module.
"""

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import (
    BswMgrNeeds,
    ServiceNeeds,
)

SPEC_NOTE = 'Specifies the abstract needs on the configuration of the Basic Software Manager for one "user".'


class TestBswMgrNeeds:
    def test_initialization(self):
        """Test that the concrete BswMgrNeeds is a ServiceNeeds wired with parent and short name"""
        ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        needs = BswMgrNeeds(ar_root, "TestBswMgrNeeds")

        assert isinstance(needs, ServiceNeeds)
        assert needs.getShortName() == "TestBswMgrNeeds"

    def test_class_docstring_is_spec_note(self):
        """Test that the class docstring carries the spec Note verbatim (Table 13.8)"""
        assert BswMgrNeeds.__doc__.strip() == SPEC_NOTE

    def test_init_has_no_docstring(self):
        """Test that __init__ carries no docstring"""
        assert BswMgrNeeds.__init__.__doc__ is None

    def test_createBswMgrNeeds_on_swc_service_dependency(self):
        """SwcServiceDependency.createBswMgrNeeds appends a BswMgrNeeds and returns the existing one on a duplicate name"""
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=AUTOSAR.getInstance().createARPackage("AUTOSAR"), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        needs = dependency.createBswMgrNeeds("bmn")
        assert isinstance(needs, BswMgrNeeds)
        assert needs.getShortName() == "bmn"
        assert dependency.getServiceNeeds() is needs
        assert dependency.createBswMgrNeeds("bmn") is needs
        assert len(dependency.getBswMgrNeeds()) == 1
