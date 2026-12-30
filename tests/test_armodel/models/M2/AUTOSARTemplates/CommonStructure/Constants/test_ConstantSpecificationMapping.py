from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import ConstantSpecificationMapping
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType


class TestConstantSpecificationMapping:
    def test_inheritance(self):
        """Test that ConstantSpecificationMapping inherits from ARObject"""
        mapping = ConstantSpecificationMapping()
        assert isinstance(mapping, ARObject)

    def test_initialization(self):
        """Test ConstantSpecificationMapping initialization defaults"""
        mapping = ConstantSpecificationMapping()
        assert mapping is not None
        assert mapping.getApplConstantRef() is None
        assert mapping.getImplConstantRef() is None

    def test_get_set_appl_constant_ref(self):
        """Test getApplConstantRef/setApplConstantRef round-trip, chaining and None no-op."""
        mapping = ConstantSpecificationMapping()
        ref = RefType().setValue("/ConstantSpecification/ApplConst")

        assert mapping.setApplConstantRef(ref) is mapping
        assert mapping.getApplConstantRef() is ref

        mapping.setApplConstantRef(None)
        assert mapping.getApplConstantRef() is ref

    def test_get_set_impl_constant_ref(self):
        """Test getImplConstantRef/setImplConstantRef round-trip, chaining and None no-op."""
        mapping = ConstantSpecificationMapping()
        ref = RefType().setValue("/ConstantSpecification/ImplConst")

        assert mapping.setImplConstantRef(ref) is mapping
        assert mapping.getImplConstantRef() is ref

        mapping.setImplConstantRef(None)
        assert mapping.getImplConstantRef() is ref

    def test_no_legacy_members(self):
        """Spec Table 5.118 has no sourceRef/targetRef attributes: the fabricated members must be absent."""
        mapping = ConstantSpecificationMapping()
        assert not hasattr(mapping, "sourceRef")
        assert not hasattr(mapping, "getSourceRef")
        assert not hasattr(mapping, "setSourceRef")
        assert not hasattr(mapping, "targetRef")
        assert not hasattr(mapping, "getTargetRef")
        assert not hasattr(mapping, "setTargetRef")

    def test_docstrings_verbatim_r26_11(self):
        """R26-11 Table 5.119 Notes + Tags tails copied verbatim into class and accessor docstrings."""
        class_note = (
            "This meta-class is used to create an association of two ConstantSpecifications. "
            "One Constant Specification is supposed to be defined in the application domain while the other "
            "should be defined in the implementation domain. Hence the ConstantSpecificationMapping needs to be "
            "used where a ConstantSpecification defined in one domain needs to be associated to a "
            "ConstantSpecification in the other domain. This information is crucial for the RTE generator."
        )
        assert ConstantSpecificationMapping.__doc__.strip() == class_note

        notes = [
            (
                ConstantSpecificationMapping.getApplConstantRef,
                ConstantSpecificationMapping.setApplConstantRef,
                "A ConstantSpecification defined in the application domain. Tags: atp.Splitkey=applConstant",
            ),
            (
                ConstantSpecificationMapping.getImplConstantRef,
                ConstantSpecificationMapping.setImplConstantRef,
                "A ConstantSpecification defined in the implementation domain. Tags: atp.Splitkey=implConstant",
            ),
        ]
        for getter, setter, note in notes:
            assert getter.__doc__.strip().splitlines()[0] == note
            assert setter.__doc__.strip().splitlines()[0] == note
