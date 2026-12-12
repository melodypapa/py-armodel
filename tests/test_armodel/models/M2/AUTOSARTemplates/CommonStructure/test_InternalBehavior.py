import inspect

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswInternalBehavior
from armodel.models.M2.AUTOSARTemplates.CommonStructure.InternalBehavior import (
    AbstractEvent,
    ApiPrincipleEnum,
    ExclusiveArea,
    ExclusiveAreaNestingOrder,
    ExecutableEntity,
    InternalBehavior,
    ReentrancyLevelEnum,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType, TimeValue


class TestReentrancyLevelEnum:
    def test_literals(self):
        """Test ReentrancyLevelEnum literal values per AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate Table 5.5"""
        assert ReentrancyLevelEnum.MULTICORE_REENTRANT == "MULTICORE-REENTRANT"
        assert ReentrancyLevelEnum.NON_REENTRANT == "NON-REENTRANT"
        assert ReentrancyLevelEnum.SINGLE_CORE_REENTRANT == "SINGLE-CORE-REENTRANT"

    def test_enum_values(self):
        """Test the valid enum value set in spec literal order (Table 5.5)"""
        enum = ReentrancyLevelEnum()
        assert enum.getEnumValues() == (
            ReentrancyLevelEnum.MULTICORE_REENTRANT,
            ReentrancyLevelEnum.NON_REENTRANT,
            ReentrancyLevelEnum.SINGLE_CORE_REENTRANT,
        )

    def test_instantiation_set_value(self):
        """Test enum instantiability and setValue/getValue round-trip per Rule 0011"""
        enum = ReentrancyLevelEnum()
        result = enum.setValue(ReentrancyLevelEnum.SINGLE_CORE_REENTRANT)
        assert result is enum  # Method chaining
        assert enum.getValue() == ReentrancyLevelEnum.SINGLE_CORE_REENTRANT

    def test_set_value_none_noop(self):
        """Test setValue(None) is a no-op"""
        enum = ReentrancyLevelEnum()
        assert enum.setValue(None) is enum
        assert enum.getValue() == ""  # ARLiteral's empty representation for an unset literal
        enum.setValue(ReentrancyLevelEnum.MULTICORE_REENTRANT)
        enum.setValue(None)
        assert enum.getValue() == ReentrancyLevelEnum.MULTICORE_REENTRANT

    def test_validate_enum_value(self):
        """Test validateEnumValue accepts spec literals and rejects others"""
        enum = ReentrancyLevelEnum()
        assert enum.validateEnumValue("MULTICORE-REENTRANT") is True
        assert enum.validateEnumValue("NON-REENTRANT") is True
        assert enum.validateEnumValue("SINGLE-CORE-REENTRANT") is True
        assert enum.validateEnumValue("bogus") is False

    def test_spec_note(self):
        """Test the Table 5.5 class note."""
        assert ReentrancyLevelEnum.__doc__.strip() == "Specifies if and in which kinds of environments an entity is reentrant."


class TestApiPrincipleEnum:
    def test_literals(self):
        """Test ApiPrincipleEnum literal values per AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate Table 5.18"""
        assert ApiPrincipleEnum.COMMON == "COMMON"
        assert ApiPrincipleEnum.PER_EXECUTABLE == "PER-EXECUTABLE"

    def test_enum_values(self):
        """Test the valid enum value set in spec literal order (Table 5.18)"""
        enum = ApiPrincipleEnum()
        assert enum.getEnumValues() == (
            ApiPrincipleEnum.COMMON,
            ApiPrincipleEnum.PER_EXECUTABLE,
        )

    def test_instantiation_set_value(self):
        """Test enum instantiability and setValue/getValue round-trip per Rule 0011"""
        enum = ApiPrincipleEnum()
        result = enum.setValue(ApiPrincipleEnum.PER_EXECUTABLE)
        assert result is enum  # Method chaining
        assert enum.getValue() == ApiPrincipleEnum.PER_EXECUTABLE

    def test_set_value_none_noop(self):
        """Test setValue(None) is a no-op"""
        enum = ApiPrincipleEnum()
        assert enum.setValue(None) is enum
        assert enum.getValue() == ""  # ARLiteral's empty representation for an unset literal
        enum.setValue(ApiPrincipleEnum.COMMON)
        enum.setValue(None)
        assert enum.getValue() == ApiPrincipleEnum.COMMON

    def test_validate_enum_value(self):
        """Test validateEnumValue accepts spec literals and rejects others"""
        enum = ApiPrincipleEnum()
        assert enum.validateEnumValue("COMMON") is True
        assert enum.validateEnumValue("PER-EXECUTABLE") is True
        assert enum.validateEnumValue("bogus") is False

    def test_spec_note(self):
        """Test the Table 5.18 class note."""
        assert ApiPrincipleEnum.__doc__.strip() == "This enumeration represents the ability to control the granularity of API generation."


class TestExclusiveArea:
    def test_initialization(self):
        """Test ExclusiveArea initialization with Identifiable base and no own attributes."""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        exclusive_area = ExclusiveArea(ar_root, "TestExclusiveArea")

        assert exclusive_area is not None
        assert isinstance(exclusive_area, Identifiable)
        assert exclusive_area.getShortName() == "TestExclusiveArea"
        assert exclusive_area.getParent() is ar_root

    def test_no_own_attributes_beyond_identifiable(self):
        """ExclusiveArea has no spec attributes of its own (Table 5.16)."""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class IdentifiableProbe(Identifiable):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        probe = IdentifiableProbe(ar_root, "Probe")
        exclusive_area = ExclusiveArea(ar_root, "TestExclusiveArea")

        own = set(vars(exclusive_area)) - set(vars(probe))
        assert own == set()


class TestExecutableEntity:
    def test_spec_notes(self):
        """Table 5.3 class note and every per-attribute note verbatim from the R23-11 markdown"""
        class_note = "Abstraction of executable code."
        activation_reason_note = (
            "If the ExecutableEntity provides at least one activation Reason element the RTE resp. BSW Scheduler shall provide means "
            "to read the activation vector of this executable entity execution. If no activationReason element is provided the feature "
            "of being able to determine the activating RTEEvent is disabled for this ExecutableEntity."
        )
        can_enter_note = (
            "This means that the executable entity can enter/leave the referenced exclusive area through explicit API calls. "
            "Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=canEnter.exclusiveArea, canEnter.variation Point.shortLabel "
            "vh.latestBindingTime=preCompileTime"
        )
        nesting_order_note = "This represents the set of ExclusiveAreaNestingOrders recognized by this ExecutableEntity."
        start_interval_note = "Specifies the time in seconds by which two consecutive starts of an ExecutableEntity are guaranteed to be separated."
        reentrancy_note = (
            "The reentrancy level of this ExecutableEntity. See the documentation of the enumeration type ReentrancyLevel Enum for details. "
            "Please note that nonReentrant interfaces can have also reentrant or multicoreReentrant implementations, and reentrant interfaces "
            "can also have multicoreReentrant implementations."
        )
        runs_inside_note = (
            "The executable entity runs completely inside the referenced exclusive area. Stereotypes: atpSplitable; atpVariation "
            "Tags: atp.Splitkey=runsInside.exclusiveArea, runs Inside.variationPoint.shortLabel vh.latestBindingTime=preCompileTime"
        )
        sw_addr_note = (
            "Addressing method related to this code entity. Via an association to the same SwAddrMethod, it can be specified that several "
            "code entities (even of different modules or components) shall be located in the same memory without already specifying the "
            "memory section itself."
        )

        assert ExecutableEntity.__doc__.strip() == class_note
        assert ExecutableEntity.__init__.__doc__ is None
        init_source = inspect.getsource(ExecutableEntity.__init__)
        for note in (
            activation_reason_note,
            can_enter_note,
            nesting_order_note,
            start_interval_note,
            reentrancy_note,
            runs_inside_note,
            sw_addr_note,
        ):
            assert note in init_source, "inline comment must carry the spec Note verbatim"

        for method, note in (
            ("createActivationReason", activation_reason_note),
            ("getActivationReasons", activation_reason_note),
            ("addActivationReason", activation_reason_note),
            ("getCanEnterRefs", can_enter_note),
            ("addCanEnterRef", can_enter_note),
            ("getExclusiveAreaNestingOrderRefs", nesting_order_note),
            ("addExclusiveAreaNestingOrderRef", nesting_order_note),
            ("getMinimumStartInterval", start_interval_note),
            ("setMinimumStartInterval", start_interval_note),
            ("getReentrancyLevel", reentrancy_note),
            ("setReentrancyLevel", reentrancy_note),
            ("getRunsInsideRefs", runs_inside_note),
            ("addRunsInsideRef", runs_inside_note),
            ("getSwAddrMethodRef", sw_addr_note),
            ("setSwAddrMethodRef", sw_addr_note),
        ):
            doc = getattr(ExecutableEntity, method).__doc__.strip().splitlines()[0]
            assert doc == note, "%s docstring must start with the spec Note verbatim" % method

    def test_abstract_class_cannot_be_instantiated(self):
        """Test that ExecutableEntity abstract class cannot be instantiated directly"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        with pytest.raises(TypeError, match="ExecutableEntity is an abstract class."):
            ExecutableEntity(ar_root, "TestExecutableEntity")

    def test_concrete_subclass_initialization(self):
        """Test that a concrete subclass of ExecutableEntity can be instantiated"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        assert exec_entity is not None
        assert exec_entity.getShortName() == "TestExecutableEntity"
        assert exec_entity.activationReasons == []
        assert exec_entity.canEnterRefs == []
        assert exec_entity.exclusiveAreaNestingOrderRefs == []
        assert exec_entity.minimumStartInterval is None
        assert exec_entity.reentrancyLevel is None
        assert exec_entity.runsInsideRefs == []
        assert exec_entity.swAddrMethodRef is None

    def test_get_activation_reasons(self):
        """Test getActivationReasons method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        assert exec_entity.getActivationReasons() == []

    def test_add_activation_reason(self):
        """Test addActivationReason method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")

        # Create a mock activation reason for testing
        class MockActivationReason:
            pass

        reason = MockActivationReason()

        result = exec_entity.addActivationReason(reason)
        assert result is exec_entity  # Method chaining
        assert len(exec_entity.getActivationReasons()) == 1
        assert exec_entity.getActivationReasons()[0] == reason

    def test_add_activation_reason_none(self):
        """Test addActivationReason with None value is a no-op"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        result = exec_entity.addActivationReason(None)
        assert result is exec_entity  # Method chaining
        assert exec_entity.getActivationReasons() == []

    def test_create_activation_reason(self):
        """Test createActivationReason appends and returns the existing element on re-create."""
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.InternalBehavior import ExecutableEntityActivationReason

        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        reason = exec_entity.createActivationReason("reason1")
        assert isinstance(reason, ExecutableEntityActivationReason)
        assert reason.shortName == "reason1"
        assert len(exec_entity.getActivationReasons()) == 1
        assert exec_entity.createActivationReason("reason1") == reason
        assert len(exec_entity.getActivationReasons()) == 1

    def test_get_exclusive_area_nesting_order_refs(self):
        """Test getExclusiveAreaNestingOrderRefs method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        assert exec_entity.getExclusiveAreaNestingOrderRefs() == []

    def test_add_exclusive_area_nesting_order_ref(self):
        """Test addExclusiveAreaNestingOrderRef method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")

        ref1 = RefType().setValue("NestingOrder1")
        ref2 = RefType().setValue("NestingOrder2")

        result = exec_entity.addExclusiveAreaNestingOrderRef(ref1)
        assert result is exec_entity  # Method chaining
        exec_entity.addExclusiveAreaNestingOrderRef(ref2)

        refs = exec_entity.getExclusiveAreaNestingOrderRefs()
        assert len(refs) == 2
        assert refs[0] == ref1
        assert refs[1] == ref2

        # None is a no-op
        exec_entity.addExclusiveAreaNestingOrderRef(None)
        assert len(exec_entity.getExclusiveAreaNestingOrderRefs()) == 2

    def test_get_runs_inside_exclusive_area_refs(self):
        """Test getRunsInsideRefs method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        assert exec_entity.getRunsInsideRefs() == []

    def test_add_runs_inside_exclusive_area_ref(self):
        """Test addRunsInsideRef method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")

        ref1 = RefType().setValue("ExclusiveArea1")
        ref2 = RefType().setValue("ExclusiveArea2")

        result = exec_entity.addRunsInsideRef(ref1)
        assert result is exec_entity  # Method chaining
        exec_entity.addRunsInsideRef(ref2)

        refs = exec_entity.getRunsInsideRefs()
        assert len(refs) == 2
        assert refs[0] == ref1
        assert refs[1] == ref2

        # None is a no-op
        exec_entity.addRunsInsideRef(None)
        assert len(exec_entity.getRunsInsideRefs()) == 2

    def test_get_minimum_start_interval(self):
        """Test getMinimumStartInterval method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        assert exec_entity.getMinimumStartInterval() is None

    def test_set_minimum_start_interval(self):
        """Test setMinimumStartInterval method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        test_value = TimeValue().setValue(0.001)  # 1ms
        result = exec_entity.setMinimumStartInterval(test_value)
        assert result is exec_entity  # Method chaining
        assert exec_entity.getMinimumStartInterval() == test_value

    def test_set_minimum_start_interval_none(self):
        """Test setMinimumStartInterval with None value"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        result = exec_entity.setMinimumStartInterval(None)
        assert result is exec_entity  # Method chaining
        assert exec_entity.getMinimumStartInterval() is None

    def test_get_reentrancy_level(self):
        """Test getReentrancyLevel method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        assert exec_entity.getReentrancyLevel() is None

    def test_set_reentrancy_level(self):
        """Test setReentrancyLevel method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        test_value = ReentrancyLevelEnum.MULTICORE_REENTRANT
        result = exec_entity.setReentrancyLevel(test_value)
        assert result is exec_entity  # Method chaining
        assert exec_entity.getReentrancyLevel() == test_value

    def test_set_reentrancy_level_none(self):
        """Test setReentrancyLevel with None value is a no-op"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        test_value = ReentrancyLevelEnum.NON_REENTRANT
        exec_entity.setReentrancyLevel(test_value)
        result = exec_entity.setReentrancyLevel(None)
        assert result is exec_entity  # Method chaining
        assert exec_entity.getReentrancyLevel() == test_value

    def test_get_sw_addr_method_ref(self):
        """Test getSwAddrMethodRef method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        assert exec_entity.getSwAddrMethodRef() is None

    def test_set_sw_addr_method_ref(self):
        """Test setSwAddrMethodRef method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        test_value = RefType().setValue("AddrMethodRef")
        result = exec_entity.setSwAddrMethodRef(test_value)
        assert result is exec_entity  # Method chaining
        assert exec_entity.getSwAddrMethodRef() == test_value

    def test_set_sw_addr_method_ref_none(self):
        """Test setSwAddrMethodRef with None value is a no-op"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        test_value = RefType().setValue("AddrMethodRef")
        exec_entity.setSwAddrMethodRef(test_value)
        result = exec_entity.setSwAddrMethodRef(None)
        assert result is exec_entity  # Method chaining
        assert exec_entity.getSwAddrMethodRef() == test_value

    def test_minimum_start_interval_ms_property(self):
        """Test minimumStartIntervalMs property"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")

        # Test with no minimum start interval
        assert exec_entity.minimumStartIntervalMs is None

        # Test with minimum start interval set
        interval = TimeValue().setValue(0.002)  # 0.002 seconds = 2ms
        exec_entity.setMinimumStartInterval(interval)
        assert exec_entity.minimumStartIntervalMs == 2

    def test_add_can_enter_exclusive_area_ref(self):
        """Test addCanEnterRef method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")

        ref1 = RefType().setValue("ExclusiveArea1")
        ref2 = RefType().setValue("ExclusiveArea2")

        result = exec_entity.addCanEnterRef(ref1)
        assert result is exec_entity  # Method chaining
        exec_entity.addCanEnterRef(ref2)

        refs = exec_entity.getCanEnterRefs()
        assert len(refs) == 2
        assert refs[0] == ref1
        assert refs[1] == ref2

        # None is a no-op
        exec_entity.addCanEnterRef(None)
        assert len(exec_entity.getCanEnterRefs()) == 2

    def test_get_can_enter_exclusive_area_refs(self):
        """Test getCanEnterRefs method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteExecutableEntity(ExecutableEntity):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        exec_entity = ConcreteExecutableEntity(ar_root, "TestExecutableEntity")
        refs = exec_entity.getCanEnterRefs()
        assert refs == []


class TestInternalBehavior:
    def test_abstract_class_cannot_be_instantiated(self):
        """Test that InternalBehavior abstract class cannot be instantiated directly"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        with pytest.raises(TypeError, match="InternalBehavior is an abstract class."):
            InternalBehavior(ar_root, "TestInternalBehavior")

    def test_concrete_subclass_initialization(self):
        """Test that a concrete subclass of InternalBehavior can be instantiated"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteInternalBehavior(InternalBehavior):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        internal_behavior = ConcreteInternalBehavior(ar_root, "TestInternalBehavior")
        assert internal_behavior is not None
        assert internal_behavior.getShortName() == "TestInternalBehavior"
        assert internal_behavior.constantMemories == []
        assert internal_behavior.constantValueMappingRefs == []
        assert internal_behavior.dataTypeMappingRefs == []
        assert internal_behavior.exclusiveAreas == []
        assert internal_behavior.exclusiveAreaNestingOrders == []
        assert internal_behavior.staticMemories == []

    def test_create_constant_memory(self):
        """Test createConstantMemory method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteInternalBehavior(InternalBehavior):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        internal_behavior = ConcreteInternalBehavior(ar_root, "TestInternalBehavior")
        constant_memory = internal_behavior.createConstantMemory("TestConstant")

        assert constant_memory is not None
        assert constant_memory.getShortName() == "TestConstant"
        assert len(internal_behavior.constantMemories) == 1
        assert internal_behavior.constantMemories[0] == constant_memory

    def test_get_constant_memories(self):
        """Test getConstantMemories method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteInternalBehavior(InternalBehavior):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        internal_behavior = ConcreteInternalBehavior(ar_root, "TestInternalBehavior")
        constant_memory1 = internal_behavior.createConstantMemory("TestConstant1")
        constant_memory2 = internal_behavior.createConstantMemory("TestConstant2")

        memories = internal_behavior.getConstantMemories()
        assert len(memories) == 2
        # Note: getConstantMemories returns elements in insertion order, not sorted by default
        assert memories[0] == constant_memory1
        assert memories[1] == constant_memory2

    def test_add_constant_value_mapping_ref(self):
        """Test addConstantValueMappingRef appends refs, returns self, None is a no-op."""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteInternalBehavior(InternalBehavior):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        internal_behavior = ConcreteInternalBehavior(ar_root, "TestInternalBehavior")

        ref1 = RefType().setValue("ConstantMapping1")
        ref2 = RefType().setValue("ConstantMapping2")

        result = internal_behavior.addConstantValueMappingRef(ref1)
        assert result is internal_behavior  # Method chaining
        internal_behavior.addConstantValueMappingRef(ref2)

        refs = internal_behavior.getConstantValueMappingRefs()
        assert len(refs) == 2
        assert refs[0] == ref1
        assert refs[1] == ref2

        # None is a no-op
        internal_behavior.addConstantValueMappingRef(None)
        assert len(internal_behavior.getConstantValueMappingRefs()) == 2

    def test_get_constant_value_mapping_refs(self):
        """Test getConstantValueMappingRefs returns an empty list initially."""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteInternalBehavior(InternalBehavior):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        internal_behavior = ConcreteInternalBehavior(ar_root, "TestInternalBehavior")
        assert internal_behavior.getConstantValueMappingRefs() == []

    def test_add_data_type_mapping_ref(self):
        """Test addDataTypeMappingRef method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteInternalBehavior(InternalBehavior):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        internal_behavior = ConcreteInternalBehavior(ar_root, "TestInternalBehavior")

        ref1 = RefType().setValue("DataTypeRef1")
        ref2 = RefType().setValue("DataTypeRef2")

        internal_behavior.addDataTypeMappingRef(ref1)
        internal_behavior.addDataTypeMappingRef(ref2)

        refs = internal_behavior.getDataTypeMappingRefs()
        assert len(refs) == 2
        assert refs[0] == ref1
        assert refs[1] == ref2

    def test_get_data_type_mapping_refs(self):
        """Test getDataTypeMappingRefs method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteInternalBehavior(InternalBehavior):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        internal_behavior = ConcreteInternalBehavior(ar_root, "TestInternalBehavior")
        refs = internal_behavior.getDataTypeMappingRefs()
        assert refs == []

    def test_create_exclusive_area(self):
        """Test createExclusiveArea method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteInternalBehavior(InternalBehavior):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        internal_behavior = ConcreteInternalBehavior(ar_root, "TestInternalBehavior")
        exclusive_area = internal_behavior.createExclusiveArea("TestArea")

        assert exclusive_area is not None
        assert exclusive_area.getShortName() == "TestArea"
        assert len(internal_behavior.exclusiveAreas) == 1
        assert internal_behavior.exclusiveAreas[0] == exclusive_area

    def test_get_exclusive_areas(self):
        """Test getExclusiveAreas method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteInternalBehavior(InternalBehavior):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        internal_behavior = ConcreteInternalBehavior(ar_root, "TestInternalBehavior")
        _area1 = internal_behavior.createExclusiveArea("Area1")
        _area2 = internal_behavior.createExclusiveArea("Area2")

        areas = internal_behavior.getExclusiveAreas()
        assert len(areas) == 2
        # getExclusiveAreas uses filter to return only ExclusiveArea instances
        area_names = [area.getShortName() for area in areas]
        assert "Area1" in area_names
        assert "Area2" in area_names

    def test_get_static_memories(self):
        """Test getStaticMemories method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteInternalBehavior(InternalBehavior):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        internal_behavior = ConcreteInternalBehavior(ar_root, "TestInternalBehavior")
        memories = internal_behavior.getStaticMemories()
        assert memories == []

    def test_create_static_memory(self):
        """Test createStaticMemory method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        class ConcreteInternalBehavior(InternalBehavior):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        internal_behavior = ConcreteInternalBehavior(ar_root, "TestInternalBehavior")
        static_memory = internal_behavior.createStaticMemory("TestStatic")

        assert static_memory is not None
        assert static_memory.getShortName() == "TestStatic"
        assert len(internal_behavior.staticMemories) == 1
        assert internal_behavior.staticMemories[0] == static_memory


class TestAbstractEvent:
    def test_abstract_class_cannot_be_instantiated(self):
        """Test that AbstractEvent abstract class cannot be instantiated directly"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        with pytest.raises(TypeError, match="AbstractEvent is an abstract class"):
            AbstractEvent(ar_root, "TestAbstractEvent")

    def test_concrete_subclass_initialization(self):
        """Test that a concrete subclass of AbstractEvent can be instantiated"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        # Use BswEvent as a concrete subclass
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswEvent

        class ConcreteBswEvent(BswEvent):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        abstract_event = ConcreteBswEvent(ar_root, "TestAbstractEvent")

        assert abstract_event is not None
        assert abstract_event.getShortName() == "TestAbstractEvent"
        assert abstract_event.activationReasonRepresentationRef is None

    def test_get_activation_reason_representation_ref(self):
        """Test getActivationReasonRepresentationRef method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswEvent

        class ConcreteBswEvent(BswEvent):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        abstract_event = ConcreteBswEvent(ar_root, "TestAbstractEvent")
        assert abstract_event.getActivationReasonRepresentationRef() is None

    def test_set_activation_reason_representation_ref(self):
        """Test setActivationReasonRepresentationRef method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswEvent

        class ConcreteBswEvent(BswEvent):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        abstract_event = ConcreteBswEvent(ar_root, "TestAbstractEvent")
        test_value = RefType().setValue("ActivationReasonRef")
        result = abstract_event.setActivationReasonRepresentationRef(test_value)
        assert result is abstract_event  # Method chaining
        assert abstract_event.getActivationReasonRepresentationRef() == test_value

    def test_set_activation_reason_representation_ref_none(self):
        """Test setActivationReasonRepresentationRef with None value"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswEvent

        class ConcreteBswEvent(BswEvent):
            def __init__(self, parent, short_name):
                super().__init__(parent, short_name)

        abstract_event = ConcreteBswEvent(ar_root, "TestAbstractEvent")
        result = abstract_event.setActivationReasonRepresentationRef(None)
        assert result is abstract_event  # Method chaining
        assert abstract_event.getActivationReasonRepresentationRef() is None


class TestExclusiveAreaNestingOrder:
    def test_initialization(self):
        """Test ExclusiveAreaNestingOrder initialization with parent and short name."""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        nesting_order = ExclusiveAreaNestingOrder(ar_root, "TestNestingOrder")

        assert nesting_order is not None
        assert nesting_order.getShortName() == "TestNestingOrder"
        assert nesting_order.getParent() is ar_root
        assert nesting_order.exclusiveAreaRefs == []

    def test_get_exclusive_area_refs(self):
        """Test getExclusiveAreaRefs returns an empty list initially."""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        nesting_order = ExclusiveAreaNestingOrder(ar_root, "TestNestingOrder")

        assert nesting_order.getExclusiveAreaRefs() == []

    def test_add_exclusive_area_ref(self):
        """Test addExclusiveAreaRef adds refs preserving order and returns self."""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        nesting_order = ExclusiveAreaNestingOrder(ar_root, "TestNestingOrder")

        ref1 = RefType().setValue("ExclusiveArea1")
        ref2 = RefType().setValue("ExclusiveArea2")

        result = nesting_order.addExclusiveAreaRef(ref1)
        assert result is nesting_order  # Method chaining
        nesting_order.addExclusiveAreaRef(ref2)

        refs = nesting_order.getExclusiveAreaRefs()
        assert len(refs) == 2
        assert refs[0] == ref1
        assert refs[1] == ref2

    def test_add_exclusive_area_ref_none(self):
        """Test addExclusiveAreaRef with None value is a no-op."""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        nesting_order = ExclusiveAreaNestingOrder(ar_root, "TestNestingOrder")

        ref1 = RefType().setValue("ExclusiveArea1")
        nesting_order.addExclusiveAreaRef(ref1)

        result = nesting_order.addExclusiveAreaRef(None)
        assert result is nesting_order  # Method chaining
        assert len(nesting_order.getExclusiveAreaRefs()) == 1


class TestInternalBehaviorExclusiveAreaNestingOrders:
    def test_create_exclusive_area_nesting_order(self):
        """Test createExclusiveAreaNestingOrder creates and registers the nesting order."""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        behavior = BswInternalBehavior(ar_root, "behavior")

        nesting_order = behavior.createExclusiveAreaNestingOrder("Order1")

        assert nesting_order is not None
        assert nesting_order.getShortName() == "Order1"
        assert nesting_order.getParent() is behavior
        assert nesting_order in behavior.getExclusiveAreaNestingOrders()

    def test_get_exclusive_area_nesting_orders_empty(self):
        """Test getExclusiveAreaNestingOrders returns an empty list initially."""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        behavior = BswInternalBehavior(ar_root, "behavior")

        assert behavior.getExclusiveAreaNestingOrders() == []

    def test_get_exclusive_area_nesting_orders_filters(self):
        """Test getExclusiveAreaNestingOrders returns only nesting orders."""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        behavior = BswInternalBehavior(ar_root, "behavior")

        behavior.createExclusiveArea("ea1")
        behavior.createExclusiveAreaNestingOrder("o1")
        behavior.createExclusiveAreaNestingOrder("o2")

        orders = behavior.getExclusiveAreaNestingOrders()
        assert len(orders) == 2
        assert all(o.getShortName() in ("o1", "o2") for o in orders)
