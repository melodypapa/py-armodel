from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.SwcBswMapping import SwcBswMapping, SwcBswRunnableMapping, SwcBswSynchronizedModeGroupPrototype, SwcBswSynchronizedTrigger
from armodel.models.M2.AUTOSARTemplates.GenericStructure.AbstractStructure import AtpClassifier, AtpFeature, AtpStructureElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import PTriggerInAtomicSwcTypeInstanceRef


class TestSwcBswRunnableMapping:
    def test_initialization(self):
        """Test SwcBswRunnableMapping initialization"""
        mapping = SwcBswRunnableMapping()

        assert mapping is not None
        assert mapping.bswEntityRef is None
        assert mapping.swcRunnableRef is None

    def test_get_bsw_entity_ref(self):
        """Test getBswEntityRef method"""
        mapping = SwcBswRunnableMapping()
        assert mapping.getBswEntityRef() is None

    def test_set_bsw_entity_ref(self):
        """Test setBswEntityRef method"""
        mapping = SwcBswRunnableMapping()
        test_value = RefType().setValue("BswEntityRef")
        result = mapping.setBswEntityRef(test_value)
        assert result is mapping
        assert mapping.getBswEntityRef() == test_value

    def test_get_swc_runnable_ref(self):
        """Test getSwcRunnableRef method"""
        mapping = SwcBswRunnableMapping()
        assert mapping.getSwcRunnableRef() is None

    def test_set_swc_runnable_ref(self):
        """Test setSwcRunnableRef method"""
        mapping = SwcBswRunnableMapping()
        test_value = RefType().setValue("SwcRunnableRef")
        result = mapping.setSwcRunnableRef(test_value)
        assert result is mapping
        assert mapping.getSwcRunnableRef() == test_value

    def test_all_properties(self):
        """Test setting all properties"""
        mapping = SwcBswRunnableMapping()

        bsw_ref = RefType().setValue("BswEntityRef")
        swc_ref = RefType().setValue("SwcRunnableRef")

        mapping.setBswEntityRef(bsw_ref)
        mapping.setSwcRunnableRef(swc_ref)

        assert mapping.getBswEntityRef() == bsw_ref
        assert mapping.getSwcRunnableRef() == swc_ref

    def test_none_is_noop(self):
        """Setting None must not overwrite existing refs."""
        mapping = SwcBswRunnableMapping()
        bsw_ref = RefType().setValue("BswEntityRef")
        swc_ref = RefType().setValue("SwcRunnableRef")
        mapping.setBswEntityRef(bsw_ref)
        mapping.setSwcRunnableRef(swc_ref)

        assert mapping.setBswEntityRef(None) is mapping
        assert mapping.getBswEntityRef() == bsw_ref
        assert mapping.setSwcRunnableRef(None) is mapping
        assert mapping.getSwcRunnableRef() == swc_ref

    def test_type_annotations(self):
        """Pin the spec 0..1 optional annotations on the accessors."""
        import typing

        bsw_hints = typing.get_type_hints(SwcBswRunnableMapping.getBswEntityRef)
        assert bsw_hints.get("return") == typing.Optional[RefType]
        bsw_setter = typing.get_type_hints(SwcBswRunnableMapping.setBswEntityRef)
        assert bsw_setter.get("value") == typing.Optional[RefType]
        assert bsw_setter.get("return") is SwcBswRunnableMapping

        swc_hints = typing.get_type_hints(SwcBswRunnableMapping.getSwcRunnableRef)
        assert swc_hints.get("return") == typing.Optional[RefType]
        swc_setter = typing.get_type_hints(SwcBswRunnableMapping.setSwcRunnableRef)
        assert swc_setter.get("value") == typing.Optional[RefType]
        assert swc_setter.get("return") is SwcBswRunnableMapping


CLASS_NOTE = (
    "Maps an SwcInternalBehavior to an BswInternalBehavior. This is required to coordinate the API generation "
    "and the scheduling for AUTOSAR Service Components, ECU Abstraction Components and Complex Driver Components "
    "by the RTE and the BSW scheduling mechanisms. Tags: atp.recommendedPackage=SwcBswMappings"
)
RUNNABLE_MAPPING_NOTE = (
    "A mapping between a pair of SWC and BSW runnables. Stereotypes: atpSplitable; atpVariation "
    "Tags: atp.Splitkey=runnableMapping, runnable Mapping.variationPoint.shortLabel vh.latestBindingTime=preCompileTime"
)
MODE_GROUP_NOTE = (
    "A pair of SWC and BSW mode group prototypes to be synchronized by the scheduler. Stereotypes: atpSplitable; atpVariation "
    "Tags: atp.Splitkey=synchronizedModeGroup, synchronized ModeGroup.variationPoint.shortLabel vh.latestBindingTime=preCompileTime"
)
TRIGGER_NOTE = (
    "A pair of SWC and BSW Triggers to be synchronized by the scheduler. Stereotypes: atpSplitable; atpVariation "
    "Tags: atp.Splitkey=synchronizedTrigger, synchronized Trigger.variationPoint.shortLabel vh.latestBindingTime=preCompileTime"
)


class TestSwcBswMapping:
    def test_spec_shape_and_notes(self):
        assert SwcBswMapping.__bases__ == (AtpStructureElement, ARElement)
        assert SwcBswMapping.__doc__.strip() == CLASS_NOTE
        assert SwcBswMapping.getBswBehaviorRef.__doc__.strip() == "The mapped BswInternalBehavior"
        assert SwcBswMapping.getRunnableMappings.__doc__.strip() == RUNNABLE_MAPPING_NOTE
        assert SwcBswMapping.getSwcBehaviorRef.__doc__.strip() == "The mapped SwcInternalBehavior."
        assert SwcBswMapping.getSynchronizedModeGroups.__doc__.strip() == MODE_GROUP_NOTE
        assert SwcBswMapping.getSynchronizedTriggers.__doc__.strip() == TRIGGER_NOTE

    def test_mutator_docstrings_carry_note_and_none_noop(self):
        for mutator, note in (
            (SwcBswMapping.setBswBehaviorRef, "The mapped BswInternalBehavior"),
            (SwcBswMapping.addRunnableMapping, RUNNABLE_MAPPING_NOTE),
            (SwcBswMapping.setSwcBehaviorRef, "The mapped SwcInternalBehavior."),
            (SwcBswMapping.setSynchronizedModeGroups, MODE_GROUP_NOTE),
            (SwcBswMapping.addSynchronizedModeGroup, MODE_GROUP_NOTE),
            (SwcBswMapping.setSynchronizedTriggers, TRIGGER_NOTE),
            (SwcBswMapping.addSynchronizedTrigger, TRIGGER_NOTE),
        ):
            doc = mutator.__doc__
            assert note in doc
            assert "no-op" in doc
            assert "Args:" not in doc
            assert "Returns:" not in doc

    def test_heritage_schema_parent_leads(self):
        mro = SwcBswMapping.__mro__
        assert mro[1] is AtpStructureElement
        assert mro[2] is AtpClassifier
        assert mro[3] is AtpFeature
        assert mro[4] is ARElement
        assert issubclass(SwcBswMapping, AtpStructureElement)
        assert issubclass(SwcBswMapping, ARElement)

    def test_none_guards_are_noops(self):
        parent = AUTOSAR.getInstance()
        mapping = SwcBswMapping(parent.createARPackage("AUTOSAR"), "TestSwcBswMapping")
        bsw_ref = RefType().setValue("/Bsw")
        mapping.setBswBehaviorRef(bsw_ref)
        mapping.setBswBehaviorRef(None)
        assert mapping.getBswBehaviorRef() is bsw_ref
        assert mapping.addRunnableMapping(None) is mapping
        assert mapping.addSynchronizedModeGroup(None) is mapping
        assert mapping.addSynchronizedTrigger(None) is mapping

    def test_initialization(self):
        """Test SwcBswMapping initialization"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        swc_bsw_mapping = SwcBswMapping(ar_root, "TestSwcBswMapping")

        assert swc_bsw_mapping is not None
        assert swc_bsw_mapping.getShortName() == "TestSwcBswMapping"
        assert swc_bsw_mapping.bswBehaviorRef is None
        assert swc_bsw_mapping.runnableMappings == []
        assert swc_bsw_mapping.swcBehaviorRef is None
        assert swc_bsw_mapping.synchronizedModeGroups == []
        assert swc_bsw_mapping.synchronizedTriggers == []

    def test_get_bsw_behavior_ref(self):
        """Test getBswBehaviorRef method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        swc_bsw_mapping = SwcBswMapping(ar_root, "TestSwcBswMapping")
        assert swc_bsw_mapping.getBswBehaviorRef() is None

    def test_set_bsw_behavior_ref(self):
        """Test setBswBehaviorRef method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        swc_bsw_mapping = SwcBswMapping(ar_root, "TestSwcBswMapping")
        test_value = RefType().setValue("BswBehaviorRef")
        result = swc_bsw_mapping.setBswBehaviorRef(test_value)
        assert result is swc_bsw_mapping
        assert swc_bsw_mapping.getBswBehaviorRef() == test_value

    def test_get_runnable_mappings(self):
        """Test getRunnableMappings method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        swc_bsw_mapping = SwcBswMapping(ar_root, "TestSwcBswMapping")
        assert swc_bsw_mapping.getRunnableMappings() == []

    def test_add_runnable_mapping(self):
        """Test addRunnableMapping method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        swc_bsw_mapping = SwcBswMapping(ar_root, "TestSwcBswMapping")
        mapping = SwcBswRunnableMapping()
        result = swc_bsw_mapping.addRunnableMapping(mapping)
        assert result is swc_bsw_mapping
        assert len(swc_bsw_mapping.getRunnableMappings()) == 1
        assert swc_bsw_mapping.getRunnableMappings()[0] == mapping

    def test_get_swc_behavior_ref(self):
        """Test getSwcBehaviorRef method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        swc_bsw_mapping = SwcBswMapping(ar_root, "TestSwcBswMapping")
        assert swc_bsw_mapping.getSwcBehaviorRef() is None

    def test_set_swc_behavior_ref(self):
        """Test setSwcBehaviorRef method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        swc_bsw_mapping = SwcBswMapping(ar_root, "TestSwcBswMapping")
        test_value = RefType().setValue("SwcBehaviorRef")
        result = swc_bsw_mapping.setSwcBehaviorRef(test_value)
        assert result is swc_bsw_mapping
        assert swc_bsw_mapping.getSwcBehaviorRef() == test_value

    def test_get_synchronized_mode_groups(self):
        """Test getSynchronizedModeGroups method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        swc_bsw_mapping = SwcBswMapping(ar_root, "TestSwcBswMapping")
        groups = swc_bsw_mapping.getSynchronizedModeGroups()
        assert groups == []

    def test_set_synchronized_mode_groups(self):
        """Test setSynchronizedModeGroups method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        swc_bsw_mapping = SwcBswMapping(ar_root, "TestSwcBswMapping")
        test_groups = ["Group1", "Group2"]
        result = swc_bsw_mapping.setSynchronizedModeGroups(test_groups)
        assert result is swc_bsw_mapping
        assert swc_bsw_mapping.getSynchronizedModeGroups() == test_groups

    def test_get_synchronized_triggers(self):
        """Test getSynchronizedTriggers method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        swc_bsw_mapping = SwcBswMapping(ar_root, "TestSwcBswMapping")
        triggers = swc_bsw_mapping.getSynchronizedTriggers()
        assert triggers == []

    def test_set_synchronized_triggers(self):
        """Test setSynchronizedTriggers method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        swc_bsw_mapping = SwcBswMapping(ar_root, "TestSwcBswMapping")
        test_triggers = ["Trigger1", "Trigger2"]
        result = swc_bsw_mapping.setSynchronizedTriggers(test_triggers)
        assert result is swc_bsw_mapping
        assert swc_bsw_mapping.getSynchronizedTriggers() == test_triggers

    def test_add_synchronized_mode_group(self):
        """Test addSynchronizedModeGroup method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        swc_bsw_mapping = SwcBswMapping(ar_root, "TestSwcBswMapping")
        mode_group = SwcBswSynchronizedModeGroupPrototype()
        result = swc_bsw_mapping.addSynchronizedModeGroup(mode_group)
        assert result is swc_bsw_mapping
        assert len(swc_bsw_mapping.getSynchronizedModeGroups()) == 1
        assert swc_bsw_mapping.getSynchronizedModeGroups()[0] == mode_group

    def test_add_synchronized_trigger(self):
        """Test addSynchronizedTrigger method"""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        swc_bsw_mapping = SwcBswMapping(ar_root, "TestSwcBswMapping")
        trigger = SwcBswSynchronizedTrigger()
        result = swc_bsw_mapping.addSynchronizedTrigger(trigger)
        assert result is swc_bsw_mapping
        assert len(swc_bsw_mapping.getSynchronizedTriggers()) == 1
        assert swc_bsw_mapping.getSynchronizedTriggers()[0] == trigger


class TestSwcBswSynchronizedModeGroupPrototype:
    def test_initialization(self):
        """Test SwcBswSynchronizedModeGroupPrototype initialization"""
        prototype = SwcBswSynchronizedModeGroupPrototype()

        assert prototype is not None
        assert prototype.bswModeGroupRef is None
        assert prototype.swcModeGroupIRef is None

    def test_get_bsw_mode_group_ref(self):
        """Test getBswModeGroupRef method"""
        prototype = SwcBswSynchronizedModeGroupPrototype()
        assert prototype.getBswModeGroupRef() is None

    def test_set_bsw_mode_group_ref(self):
        """Test setBswModeGroupRef method"""
        prototype = SwcBswSynchronizedModeGroupPrototype()
        test_value = RefType().setValue("BswModeGroupRef")
        result = prototype.setBswModeGroupRef(test_value)
        assert result is prototype
        assert prototype.getBswModeGroupRef() == test_value

    def test_set_bsw_mode_group_ref_none_is_noop(self):
        """Test setBswModeGroupRef with None is a no-op"""
        prototype = SwcBswSynchronizedModeGroupPrototype()
        initial_value = RefType().setValue("BswModeGroupRef")
        prototype.setBswModeGroupRef(initial_value)
        prototype.setBswModeGroupRef(None)
        assert prototype.getBswModeGroupRef() == initial_value

    def test_get_swc_mode_group_iref(self):
        """Test getSwcModeGroupIRef method"""
        prototype = SwcBswSynchronizedModeGroupPrototype()
        assert prototype.getSwcModeGroupIRef() is None

    def test_set_swc_mode_group_iref(self):
        """Test setSwcModeGroupIRef method"""
        prototype = SwcBswSynchronizedModeGroupPrototype()
        test_value = RefType().setValue("SwcModeGroupRef")
        result = prototype.setSwcModeGroupIRef(test_value)
        assert result is prototype
        assert prototype.getSwcModeGroupIRef() == test_value

    def test_set_swc_mode_group_iref_none_is_noop(self):
        """Test setSwcModeGroupIRef with None is a no-op"""
        prototype = SwcBswSynchronizedModeGroupPrototype()
        initial_value = RefType().setValue("SwcModeGroupRef")
        prototype.setSwcModeGroupIRef(initial_value)
        prototype.setSwcModeGroupIRef(None)
        assert prototype.getSwcModeGroupIRef() == initial_value

    def test_all_properties(self):
        """Test setting all properties"""
        prototype = SwcBswSynchronizedModeGroupPrototype()

        bsw_ref = RefType().setValue("BswModeGroupRef")
        swc_ref = RefType().setValue("SwcModeGroupRef")

        prototype.setBswModeGroupRef(bsw_ref)
        prototype.setSwcModeGroupIRef(swc_ref)

        assert prototype.getBswModeGroupRef() == bsw_ref
        assert prototype.getSwcModeGroupIRef() == swc_ref

    def test_method_chaining(self):
        """Test method chaining for setters"""
        prototype = SwcBswSynchronizedModeGroupPrototype()

        bsw_ref = RefType().setValue("BswModeGroupRef")
        swc_ref = RefType().setValue("SwcModeGroupRef")

        result = prototype.setBswModeGroupRef(bsw_ref).setSwcModeGroupIRef(swc_ref)
        assert result is prototype
        assert prototype.getBswModeGroupRef() == bsw_ref
        assert prototype.getSwcModeGroupIRef() == swc_ref

    def test_type_annotations(self):
        """Pin the spec 0..1 optional annotations on the accessors."""
        import typing

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import PTriggerInAtomicSwcTypeInstanceRef

        bsw_hints = typing.get_type_hints(SwcBswSynchronizedTrigger.getBswTriggerRef)
        assert bsw_hints.get("return") == typing.Optional[RefType]
        iref_hints = typing.get_type_hints(SwcBswSynchronizedTrigger.getSwcTriggerIRef)
        assert iref_hints.get("return") == typing.Optional[PTriggerInAtomicSwcTypeInstanceRef]


class TestSwcBswSynchronizedModeGroupPrototypeAnnotations:
    def test_type_annotations(self):
        """Pin the spec 0..1 optional annotations on the accessors."""
        import typing

        bsw_hints = typing.get_type_hints(SwcBswSynchronizedModeGroupPrototype.getBswModeGroupRef)
        assert bsw_hints.get("return") == typing.Optional[RefType]
        bsw_setter = typing.get_type_hints(SwcBswSynchronizedModeGroupPrototype.setBswModeGroupRef)
        assert bsw_setter.get("value") == typing.Optional[RefType]
        assert bsw_setter.get("return") is SwcBswSynchronizedModeGroupPrototype

    def test_none_is_noop(self):
        prototype = SwcBswSynchronizedModeGroupPrototype()
        ref = RefType().setValue("/BSW/ModeGroup")
        prototype.setBswModeGroupRef(ref)
        assert prototype.setBswModeGroupRef(None) is prototype
        assert prototype.getBswModeGroupRef() == ref


class TestSwcBswSynchronizedTrigger:
    def test_initialization(self):
        """Test SwcBswSynchronizedTrigger initialization"""
        trigger = SwcBswSynchronizedTrigger()

        assert trigger is not None
        assert trigger.bswTriggerRef is None
        assert trigger.swcTriggerIRef is None

    def test_get_bsw_trigger_ref(self):
        """Test getBswTriggerRef method"""
        trigger = SwcBswSynchronizedTrigger()
        assert trigger.getBswTriggerRef() is None

    def test_set_bsw_trigger_ref(self):
        """Test setBswTriggerRef method"""
        trigger = SwcBswSynchronizedTrigger()
        test_value = RefType().setValue("BswTriggerRef")
        result = trigger.setBswTriggerRef(test_value)
        assert result is trigger
        assert trigger.getBswTriggerRef() == test_value

    def test_set_bsw_trigger_ref_none_is_noop(self):
        """Test setBswTriggerRef with None is a no-op"""
        trigger = SwcBswSynchronizedTrigger()
        initial_value = RefType().setValue("BswTriggerRef")
        trigger.setBswTriggerRef(initial_value)
        trigger.setBswTriggerRef(None)
        assert trigger.getBswTriggerRef() == initial_value

    def test_get_swc_trigger_iref(self):
        """Test getSwcTriggerIRef method"""
        trigger = SwcBswSynchronizedTrigger()
        assert trigger.getSwcTriggerIRef() is None

    def test_set_swc_trigger_iref(self):
        """Test setSwcTriggerIRef method"""
        trigger = SwcBswSynchronizedTrigger()
        test_value = PTriggerInAtomicSwcTypeInstanceRef()
        result = trigger.setSwcTriggerIRef(test_value)
        assert result is trigger
        assert trigger.getSwcTriggerIRef() == test_value

    def test_set_swc_trigger_iref_none_is_noop(self):
        """Test setSwcTriggerIRef with None is a no-op"""
        trigger = SwcBswSynchronizedTrigger()
        initial_value = PTriggerInAtomicSwcTypeInstanceRef()
        trigger.setSwcTriggerIRef(initial_value)
        trigger.setSwcTriggerIRef(None)
        assert trigger.getSwcTriggerIRef() == initial_value

    def test_all_properties(self):
        """Test setting all properties"""
        trigger = SwcBswSynchronizedTrigger()

        bsw_ref = RefType().setValue("BswTriggerRef")
        swc_ref = PTriggerInAtomicSwcTypeInstanceRef()

        trigger.setBswTriggerRef(bsw_ref)
        trigger.setSwcTriggerIRef(swc_ref)

        assert trigger.getBswTriggerRef() == bsw_ref
        assert trigger.getSwcTriggerIRef() == swc_ref

    def test_method_chaining(self):
        """Test method chaining for setters"""
        trigger = SwcBswSynchronizedTrigger()

        bsw_ref = RefType().setValue("BswTriggerRef")
        swc_ref = PTriggerInAtomicSwcTypeInstanceRef()

        result = trigger.setBswTriggerRef(bsw_ref).setSwcTriggerIRef(swc_ref)
        assert result is trigger
        assert trigger.getBswTriggerRef() == bsw_ref
        assert trigger.getSwcTriggerIRef() == swc_ref
