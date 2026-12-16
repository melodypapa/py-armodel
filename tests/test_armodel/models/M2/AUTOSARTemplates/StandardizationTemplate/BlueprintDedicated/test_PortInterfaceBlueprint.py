"""
This module contains tests for the PortInterfaceBlueprintMapping class in the
AUTOSAR StandardizationTemplate.BlueprintDedicated package.
"""

import inspect

from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import (
    AtpBlueprintMapping,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.StandardizationTemplate.BlueprintDedicated.PortInterfaceBlueprint import (
    PortInterfaceBlueprintMapping,
)

CLASS_NOTE = "This meta-class represents the ability to map two PortInterfaces of which one acts as the blueprint for the other. Tags: atp.Status=obsolete"
DERIVED_NOTE = "This represents the derived interface. Tags: xml.sequenceOffset=30"
PORT_IF_NOTE = "This represents the interface blueprint. Note that this interface needs to live in a package of category BLUEPRINT. Stereotypes: atpUriDef Tags: xml.sequenceOffset=20"


class TestPortInterfaceBlueprintMapping:
    """
    Test class for PortInterfaceBlueprintMapping functionality.
    """

    def test_spec_verbatim_notes_and_member_order(self):
        # Rule 0002/0016.3: R4.1.3 Table C.45 exists -> Spec verified R4.1.3, not XSD-only.
        assert PortInterfaceBlueprintMapping.__bases__ == (AtpBlueprintMapping,)
        assert PortInterfaceBlueprintMapping.__doc__.strip() == CLASS_NOTE
        assert PortInterfaceBlueprintMapping.getDerivedPortInterfaceRef.__doc__.strip() == DERIVED_NOTE
        assert PortInterfaceBlueprintMapping.getPortInterfaceBlueprintRef.__doc__.strip() == PORT_IF_NOTE

        for mutator, note, attr in (
            (PortInterfaceBlueprintMapping.setDerivedPortInterfaceRef, DERIVED_NOTE, "derivedPortInterfaceRef"),
            (PortInterfaceBlueprintMapping.setPortInterfaceBlueprintRef, PORT_IF_NOTE, "portInterfaceBlueprintRef"),
        ):
            doc = mutator.__doc__
            assert note in doc
            assert "A None value is a no-op and does not overwrite an existing %s." % attr in doc
            assert "Args:" not in doc and "Returns:" not in doc

        # Rule 0001.11: class member order = displayed PDF row order (derived first).
        src = inspect.getsource(PortInterfaceBlueprintMapping)
        assert src.index("self.derivedPortInterfaceRef:") < src.index("self.portInterfaceBlueprintRef:")

    def test_initialization(self):
        obj = PortInterfaceBlueprintMapping()
        assert isinstance(obj, PortInterfaceBlueprintMapping)
        assert obj.getPortInterfaceBlueprintRef() is None
        assert obj.getDerivedPortInterfaceRef() is None

    def test_get_set_port_interface_blueprint_ref(self):
        obj = PortInterfaceBlueprintMapping()
        ref = RefType()
        ref.setDest("PORT-INTERFACE")
        ref.setValue("/Pkg/BlueprintIf")
        obj.setPortInterfaceBlueprintRef(ref)
        assert obj.getPortInterfaceBlueprintRef() is ref
        assert obj.getPortInterfaceBlueprintRef().getDest() == "PORT-INTERFACE"
        assert obj.getPortInterfaceBlueprintRef().getValue() == "/Pkg/BlueprintIf"

    def test_get_set_derived_port_interface_ref(self):
        obj = PortInterfaceBlueprintMapping()
        ref = RefType()
        ref.setDest("PORT-INTERFACE")
        ref.setValue("/Pkg/DerivedIf")
        obj.setDerivedPortInterfaceRef(ref)
        assert obj.getDerivedPortInterfaceRef() is ref
        assert obj.getDerivedPortInterfaceRef().getValue() == "/Pkg/DerivedIf"

    def test_set_ref_none_is_noop(self):
        obj = PortInterfaceBlueprintMapping()
        obj.setPortInterfaceBlueprintRef(None)
        obj.setDerivedPortInterfaceRef(None)
        assert obj.getPortInterfaceBlueprintRef() is None
        assert obj.getDerivedPortInterfaceRef() is None

    def test_set_ref_chaining(self):
        obj = PortInterfaceBlueprintMapping()
        ref = RefType()
        returned = obj.setPortInterfaceBlueprintRef(ref)
        assert returned is obj
        returned = obj.setDerivedPortInterfaceRef(ref)
        assert returned is obj

    def test_is_atp_blueprint_mapping(self):
        obj = PortInterfaceBlueprintMapping()
        assert isinstance(obj, AtpBlueprintMapping)
