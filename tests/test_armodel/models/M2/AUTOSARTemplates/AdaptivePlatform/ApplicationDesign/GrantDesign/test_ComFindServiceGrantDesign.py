import inspect
import typing
from typing import Optional

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.GrantDesign.ComGrant import ComFindServiceGrantDesign
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.General import RPortPrototypeInExecutableInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement

CLASS_NOTE = "This meta-class represents the ability to define a Grant for finding a service. Tags: atp.Status=candidate atp.recommendedPackage=GrantDesigns"
MEMBER_NOTE = "This instanceRef identifies the RPortPrototype on which the service shall be found. Tags: atp.Status=candidate InstanceRef implemented by: RPortPrototypeInExecutableInstanceRef"


class TestComFindServiceGrantDesign:
    def test_defaults_and_base(self):
        d = AUTOSAR.getInstance()
        d.clear()
        root = d.createARPackage("AUTOSAR")
        design = ComFindServiceGrantDesign(root, "Design")
        assert isinstance(design, ARElement)
        assert design.getShortName() == "Design"
        assert design.getRequiredServicePortIRef() is None

    def test_class_docstring_is_spec_note_verbatim(self):
        assert ComFindServiceGrantDesign.__doc__.strip() == CLASS_NOTE

    def test_init_has_no_docstring(self):
        assert ComFindServiceGrantDesign.__init__.__doc__ is None

    def test_docstrings_are_spec_note_verbatim(self):
        assert inspect.cleandoc(ComFindServiceGrantDesign.getRequiredServicePortIRef.__doc__) == MEMBER_NOTE
        assert inspect.cleandoc(ComFindServiceGrantDesign.setRequiredServicePortIRef.__doc__) == MEMBER_NOTE + "\nA None value is a no-op and does not overwrite an existing requiredServicePortIRef."

    def test_get_set_round_trip_and_none_noop(self):
        d = AUTOSAR.getInstance()
        d.clear()
        root = d.createARPackage("AUTOSAR")
        design = ComFindServiceGrantDesign(root, "Design")
        port = RPortPrototypeInExecutableInstanceRef()

        assert design.setRequiredServicePortIRef(port) is design
        assert design.getRequiredServicePortIRef() is port

        design.setRequiredServicePortIRef(None)
        assert design.getRequiredServicePortIRef() is port

    def test_get_type_hints_pins(self):
        hints = typing.get_type_hints(ComFindServiceGrantDesign.setRequiredServicePortIRef)
        assert hints["return"] is ComFindServiceGrantDesign
        assert hints["value"] == Optional[RPortPrototypeInExecutableInstanceRef]
