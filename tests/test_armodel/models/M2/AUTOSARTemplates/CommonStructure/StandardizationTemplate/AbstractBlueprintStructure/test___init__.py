"""
This module contains comprehensive tests for the AtpBlueprint.py file
in the AUTOSAR CommonStructure module.
"""

import inspect
import re
from typing import List, get_type_hints

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import (
    AtpBlueprint,
    AtpBlueprintable,
    AtpBlueprintMapping,
    BlueprintPolicy,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import PackageableElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import (
    Identifiable,
    MultilanguageReferrable,
    Referrable,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    RefType,
    String,
)


class ConcreteAtpBlueprint(AtpBlueprint):
    def __init__(self, parent, short_name):
        super().__init__(parent, short_name)


class TestAtpBlueprint:
    """
    Test class for AtpBlueprint functionality.
    """

    def test_abstract_initialization(self):
        """
        Test that AtpBlueprint cannot be instantiated directly (abstract class).
        """
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        try:
            _obj = AtpBlueprint(ar_root, "TestAtpBlueprint")
            assert False, "AtpBlueprint should not be instantiable"
        except TypeError as e:
            assert "abstract class" in str(e).lower()

    def test_atp_blueprint_concrete_implementation(self):
        """
        Test that a concrete implementation of AtpBlueprint works correctly.
        This test covers the super().__init__(parent, short_name) call in AtpBlueprint.
        """
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        obj = ConcreteAtpBlueprint(ar_root, "ConcreteAtpBlueprint")
        assert obj is not None
        assert obj.getShortName() == "ConcreteAtpBlueprint"
        assert obj.getParent() == ar_root

    def test_atp_blueprint_inherits_from_identifiable(self):
        """
        Test that AtpBlueprint properly inherits from Identifiable.
        """
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable

        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        obj = ConcreteAtpBlueprint(ar_root, "TestBlueprint")
        assert isinstance(obj, Identifiable)
        assert isinstance(obj, AtpBlueprint)

    def test_atp_blueprint_short_name_property(self):
        """
        Test that shortName property works correctly.
        """
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        obj = ConcreteAtpBlueprint(ar_root, "TestBlueprint")
        assert obj.shortName == "TestBlueprint"

        obj.shortName = "NewBlueprintName"
        assert obj.shortName == "NewBlueprintName"
        assert obj.getShortName() == "NewBlueprintName"

    def test_atp_blueprint_admin_data(self):
        """
        Test that adminData can be set and retrieved.
        """
        from armodel.models.M2.MSR.AsamHdo.AdminData import AdminData

        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        obj = ConcreteAtpBlueprint(ar_root, "TestBlueprint")

        # Initially should be None
        assert obj.getAdminData() is None

        # Set admin data
        admin_data = AdminData()
        obj.setAdminData(admin_data)
        assert obj.getAdminData() is admin_data

        # Remove admin data
        obj.removeAdminData()
        assert obj.getAdminData() is None

    def test_initial_blueprint_policys(self):
        """
        Test that blueprintPolicys is an empty list initially.
        """
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        obj = ConcreteAtpBlueprint(ar_root, "TestBlueprint")
        assert obj.blueprintPolicys == []
        assert obj.getBlueprintPolicys() == []

    def test_add_get_blueprint_policys(self):
        """
        Test addBlueprintPolicy/getBlueprintPolicys (incl. None no-op).
        """
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")

        obj = ConcreteAtpBlueprint(ar_root, "TestBlueprint")

        value = ARObject.__new__(ARObject)
        assert obj.addBlueprintPolicy(value) is obj
        assert obj.getBlueprintPolicys() == [value]

        obj.addBlueprintPolicy(None)
        assert obj.getBlueprintPolicys() == [value]

    def test_atp_blueprint_heritage_closure(self):
        """
        Rule 0001.2 / 0001.11: AtpBlueprint is abstract; its most-derived direct base
        is Identifiable (spec Base closure = ARObject, Identifiable,
        MultilanguageReferrable, Referrable). AtpBlueprintable is NOT in the closure.
        """
        assert AtpBlueprint.__bases__[0] is Identifiable
        for base in (Identifiable, MultilanguageReferrable, Referrable, ARObject):
            assert base in AtpBlueprint.__mro__, "%s missing from MRO" % base
        assert AtpBlueprintable not in AtpBlueprint.__mro__

    def test_class_docstring_verbatim(self):
        """
        Rule 0001.4 / 0012.2.4: class docstring == spec Table D.11 Note verbatim
        (CP TPS BSWModuleDescriptionTemplate, p.305 -- the aligned AtpBlueprint table;
        the FO StandardizationTemplate C.12 / FO GenericStructureTemplate E.10 captions
        are extraction-shifted, their bodies carry the row-identical table one caption
        early).
        """
        note = "This meta-class represents the ability to act as a Blueprint. As this " "class is an abstract one, particular blueprint meta-classes inherit from " "this one."
        assert AtpBlueprint.__doc__ == note

    def test_blueprint_policy_docstrings_verbatim(self):
        """
        Rule 0001.4 / 0012.2.5: add/get docstrings start with the spec attribute Note
        verbatim ("This role indicates whether the blueprintable element will be
        modifiable or not modifiable."), not a "Gets/Sets the X" paraphrase.
        """
        note = "This role indicates whether the blueprintable element will be modifiable or not modifiable."
        assert AtpBlueprint.addBlueprintPolicy.__doc__ is not None
        assert AtpBlueprint.addBlueprintPolicy.__doc__.startswith(note)
        assert AtpBlueprint.getBlueprintPolicys.__doc__ is not None
        assert AtpBlueprint.getBlueprintPolicys.__doc__.startswith(note)


class TestAtpBlueprintSpecContract:
    """
    Spec-contract pins for AtpBlueprint (R23-11 AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate
    Table D.11, p.305; row-identical bodies under the extraction-shifted FO captions
    C.12/E.10). Field-to-spec cross-check both directions: exactly ONE attribute
    blueprintPolicy (BlueprintPolicy, *, aggr).
    """

    def test_exact_own_field_set(self):
        """
        Rule 0001.3 / 0001.11: the __init__ declares EXACTLY the one Table D.11 attribute
        (blueprintPolicy, * aggr -> blueprintPolicys) plus the Rule 0019 legacy
        shortNamePattern member, and nothing else.
        """
        fields = re.findall(r"self\.(\w+)\s*:", inspect.getsource(AtpBlueprint.__init__))
        assert fields == ["blueprintPolicys", "shortNamePattern"]

    def test_field_pep526_annotated_typed_list(self):
        """
        Rule 0003 / 0004: the aggregation is a PEP 526 annotated dedicated typed list
        field List[BlueprintPolicy] (spec type BlueprintPolicy, * aggr), no # type: comment.
        """
        src = inspect.getsource(AtpBlueprint.__init__)
        assert re.search(r"self\.blueprintPolicys\s*:\s*List\[BlueprintPolicy\]\s*=\s*\[\]", src)
        assert "# type:" not in src

    def test_getter_returns_spec_type(self):
        """
        Rule 0001.3: the getter returns the spec type List[BlueprintPolicy]
        (blueprintPolicy: BlueprintPolicy, * aggr), not a placeholder List[ARObject].
        """
        assert get_type_hints(AtpBlueprint.getBlueprintPolicys)["return"] == List[BlueprintPolicy]

    def test_dedicated_field_not_registry_filter(self):
        """
        Rule 0004: getBlueprintPolicys returns the dedicated typed list field itself,
        never an isinstance filter over a registry.
        """
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        obj = ConcreteAtpBlueprint(ar_root, "TestBlueprint")
        assert obj.getBlueprintPolicys() is obj.blueprintPolicys

    def test_accessor_order_matches_displayed_row(self):
        """
        Rule 0001.11: the class declares the aggregation accessors in the family form
        add -> get for the single displayed blueprintPolicy row.
        """
        accessors = re.findall(r"def (add\w+|get\w+|set\w+|create\w+)", inspect.getsource(AtpBlueprint))
        assert accessors == ["addBlueprintPolicy", "getBlueprintPolicys", "getShortNamePattern", "setShortNamePattern"]

    def test_member_docstrings_exact(self):
        """
        Rule 0001.4 / 0012.2.5: add/get docstrings are the R26-11 Table B.13 attribute Note
        verbatim including the Tags tail (the setter appends the None-no-op sentence; the
        getter is the bare Note).
        """
        note = "This role indicates whether the blueprintable element will be modifiable or not modifiable. Tags: atp.Splitkey=blueprintPolicy, blueprint Policy.attributeName"
        assert AtpBlueprint.addBlueprintPolicy.__doc__ == note + " A None value is a no-op and does not append to blueprintPolicys."
        assert AtpBlueprint.getBlueprintPolicys.__doc__ == note
        assert "# " + note in inspect.getsource(AtpBlueprint.__init__)


class TestAtpBlueprintLegacyShortNamePattern:
    """
    Rule 0019 legacy member: shortNamePattern (R4.1.3 AUTOSAR_TPS_StandardizationTemplate
    Table 4.1, p.32 -- String, 0..1, attr, Tags: atp.Status=obsolete). Absent from the
    R23-11 Table D.11 and dropped in R4.2.1 (R4.2.1 Table 4.2 / R4.3.1 Table 4.2 list
    only blueprintPolicy), but the R23-11 XSD group ATP-BLUEPRINT (AUTOSAR_00052.xsd
    L6652) still declares SHORT-NAME-PATTERN (L6672, atp.Status="removed"), so a
    schema-valid document may carry it and it must survive parse -> write.
    """

    NOTE = (
        "This attribute represents the pattern which shall be used to build the shortName of the derived elements. "
        "As of now it is modeled as a String. In general it should follow the pattern: "
        'pattern = (placeholder | namePart)* placeholder = "{" namePart "}" namePart = identifier | "_" '
        "This is subject to be refined in subsequent versions. "
        "Note that this is marked as obsolete. Use the xml attribute namePattern instead as it applies to Identifier and CIdentifier (shortName, symbol etc.) "
        "Tags: atp.Status=obsolete"
    )

    def test_default_none(self):
        """
        Rule 0001.5 / 0003: shortNamePattern (String, 0..1, attr) is Optional[String]
        and defaults to None.
        """
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        obj = ConcreteAtpBlueprint(ar_root, "TestBlueprint")
        assert obj.getShortNamePattern() is None

    def test_field_is_optional_string_pep526(self):
        """
        Rule 0003: the member is a PEP 526 annotated Optional[String] (no # type: comment).
        """
        src = inspect.getsource(AtpBlueprint.__init__)
        assert re.search(r"self\.shortNamePattern\s*:\s*Optional\[String\]\s*=\s*None", src)
        assert "# type:" not in src

    def test_set_get_round_trip_and_none_noop(self):
        """
        Rule 0004: setShortNamePattern stores the value, returns self (chaining), and a
        None value is a no-op that keeps the previous value.
        """
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        obj = ConcreteAtpBlueprint(ar_root, "TestBlueprint")

        value = String()
        value.setValue("{shortName}_v1")
        assert obj.setShortNamePattern(value) is obj
        assert obj.getShortNamePattern() is value

        obj.setShortNamePattern(None)
        assert obj.getShortNamePattern() is value

    def test_member_docstrings_verbatim(self):
        """
        Rule 0012.2.5 / 0019: getter/setter docstrings copy the R4.1.3 Table 4.1 Note
        verbatim including the Tags: tail; the setter appends the None-no-op sentence.
        """
        assert AtpBlueprint.getShortNamePattern.__doc__ == self.NOTE
        assert AtpBlueprint.setShortNamePattern.__doc__ == self.NOTE + " A None value is a no-op and is not set."

    def test_inline_comment_verbatim(self):
        """
        Rule 0012.2.5.2: the __init__ member comment carries the same verbatim Note + tail.
        """
        src = inspect.getsource(AtpBlueprint.__init__)
        assert self.NOTE in src


class ConcreteBlueprintPolicy(BlueprintPolicy):
    def __init__(self):
        super().__init__()


class TestBlueprintPolicy:
    """
    Test class for BlueprintPolicy (R23-11 AUTOSAR_FO_TPS_StandardizationTemplate
    Table C.18, p.164). Abstract, Base = ARObject only, one attribute attributeName.
    """

    def test_abstract_initialization(self):
        """
        Rule 0001.2: BlueprintPolicy cannot be instantiated directly (abstract class).
        """
        try:
            _obj = BlueprintPolicy()
            assert False, "BlueprintPolicy should not be instantiable"
        except TypeError as e:
            assert "abstract" in str(e).lower()

    def test_concrete_subclass_instantiation(self):
        """
        Rule 0001.2 / 0011: a concrete subclass instantiates and inherits attributeName
        (default None).
        """
        obj = ConcreteBlueprintPolicy()
        assert obj is not None
        assert obj.getAttributeName() is None

    def test_get_set_attribute_name_round_trip(self):
        """
        Rule 0001.6 / 0004: setAttributeName stores the value; getAttributeName returns it;
        None is a no-op and returns self for chaining.
        """
        obj = ConcreteBlueprintPolicy()
        value = String()
        value.setValue("TIMING-EVENT-PROTOTYPE")
        assert obj.setAttributeName(value) is obj
        assert obj.getAttributeName() is value
        obj.setAttributeName(None)
        assert obj.getAttributeName() is value

    def test_class_docstring_verbatim(self):
        """
        Rule 0001.4 / 0012.2.4: class docstring == spec Table C.18 Note verbatim.
        """
        note = "This meta-class represents the ability to indicate whether blueprintable elements will be modifiable or not modifiable."
        assert BlueprintPolicy.__doc__ == note

    def test_attribute_name_docstrings_verbatim(self):
        """
        Rule 0001.4 / 0012.2.5: get/set docstrings copy the R26-11 Table 5.1 Note verbatim
        including the `Stereotypes: atpIdentityContributor` tail; the setter appends the
        None-no-op sentence.
        """
        note = "This identifies the related attribute of a BlueprintPolicy. For navigation over the model a subset of xpath expressions is used. Stereotypes: atpIdentityContributor"
        assert " ".join(BlueprintPolicy.getAttributeName.__doc__.split()) == note
        assert " ".join(BlueprintPolicy.setAttributeName.__doc__.split()) == note + " A None value is a no-op and is not set."
        assert "# " + note in inspect.getsource(BlueprintPolicy.__init__)


class ConcreteAtpBlueprintable(AtpBlueprintable):
    def __init__(self, parent, short_name):
        super().__init__(parent, short_name)


class TestAtpBlueprintable:
    """
    Test class for AtpBlueprintable heritage fix (R23-11 AUTOSAR_FO_TPS_
    StandardizationTemplate Table C.14, p.162). Abstract; Base closure =
    ARObject, Identifiable, MultilanguageReferrable, Referrable. Re-parented
    from PackageableElement to Identifiable (no PackageableElement/
    CollectableElement in the chain).
    """

    def test_abstract_initialization(self):
        """
        Rule 0001.2: AtpBlueprintable cannot be instantiated directly (abstract class).
        """
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        try:
            _obj = AtpBlueprintable(ar_root, "TestAtpBlueprintable")
            assert False, "AtpBlueprintable should not be instantiable"
        except TypeError as e:
            assert "abstract" in str(e).lower()

    def test_direct_base_is_identifiable(self):
        """
        Rule 0001.2 / heritage fix: most-derived direct base is Identifiable,
        not PackageableElement.
        """
        assert AtpBlueprintable.__bases__[0] is Identifiable

    def test_mro_has_spec_closure(self):
        """
        Rule 0001.2: MRO == ARObject / Identifiable / MultilanguageReferrable /
        Referrable (spec Base closure).
        """
        for base in (Identifiable, MultilanguageReferrable, Referrable, ARObject):
            assert base in AtpBlueprintable.__mro__, "%s missing from MRO" % base

    def test_not_packageable_element(self):
        """
        Rule 0001.2 / heritage fix: PackageableElement (and CollectableElement)
        are NOT in the MRO -- AtpBlueprintable is a direct Identifiable, not a
        PackageableElement.
        """
        assert PackageableElement not in AtpBlueprintable.__mro__

    def test_concrete_subclass_instantiation(self):
        """
        Rule 0001.2 / 0011: a concrete subclass instantiates and reaches
        parent/short_name via the Identifiable chain.
        """
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        obj = ConcreteAtpBlueprintable(ar_root, "ConcreteAtpBlueprintable")
        assert obj is not None
        assert obj.getShortName() == "ConcreteAtpBlueprintable"
        assert obj.getParent() == ar_root

    def test_class_docstring_verbatim(self):
        """
        Rule 0001.4 / 0012.2.4: class docstring == spec Table C.14 Note verbatim.
        """
        note = "This meta-class represents the ability to be derived from a Blueprint. " "As this class is an abstract one, particular blueprintable meta-classes " "inherit from this one."
        assert AtpBlueprintable.__doc__ == note


class ConcreteAtpBlueprintMapping(AtpBlueprintMapping):
    def __init__(self):
        super().__init__()


class TestAtpBlueprintMapping:
    """
    Test class for AtpBlueprintMapping (R26-11 AUTOSAR_FO_TPS_StandardizationTemplate
    Table B.14, p.101). Abstract; Base = ARObject (XSD AR-OBJECT group chain). Declares
    two abstract derived association ends (Stereotypes: atpAbstract) -- atpBlueprint
    (AtpBlueprint, 0..1, ref) and atpBlueprintedElement (Identifiable, 0..1, ref) -- which
    the XSD serializes only on the concrete BlueprintMapping subclass as BLUEPRINT-REF /
    DERIVED-OBJECT-REF, so the abstract class carries no own XML element.
    """

    def test_abstract_initialization(self):
        """
        Rule 0001.2: AtpBlueprintMapping cannot be instantiated directly (abstract class).
        """
        try:
            _obj = AtpBlueprintMapping()
            assert False, "AtpBlueprintMapping should not be instantiable"
        except TypeError as e:
            assert "abstract" in str(e).lower()

    def test_direct_base_is_arobject(self):
        """
        Rule 0001.2: most-derived direct base is ARObject (spec Base closure = ARObject,
        per XSD AR-OBJECT group chain; Identifiable is NOT in the closure).
        """
        assert AtpBlueprintMapping.__bases__[0] is ARObject

    def test_mro_has_arobject_only_base(self):
        """
        Rule 0001.2: MRO includes ARObject; Identifiable and PackageableElement are NOT
        in the MRO (AtpBlueprintMapping is an ARObject-based abstract shell, not an
        Identifiable).
        """
        assert ARObject in AtpBlueprintMapping.__mro__
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable

        assert Identifiable not in AtpBlueprintMapping.__mro__
        assert PackageableElement not in AtpBlueprintMapping.__mro__

    def test_concrete_subclass_instantiation(self):
        """
        Rule 0001.2 / 0011: a concrete subclass instantiates.
        """
        obj = ConcreteAtpBlueprintMapping()
        assert obj is not None

    def test_class_docstring_verbatim(self):
        """
        Rule 0001.4 / 0012.2.4: class docstring == spec Table C.13 Note verbatim
        (XSD ATP-BLUEPRINT-MAPPING l.6890 documentation).
        """
        note = (
            "This meta-class represents the ability to express a particular mapping "
            "between a blueprint and an element derived from this blueprint. "
            "Particular mappings are defined by specializations of this meta-class."
        )
        assert AtpBlueprintMapping.__doc__ == note

    def test_atp_blueprint_ref_default_none(self):
        """
        Rule 0001.1 / 0001.5: atpBlueprint (AtpBlueprint, 0..1, ref) -> atpBlueprintRef,
        default None (Kind ref -> Ref suffix, mult 0..1 -> Optional).
        """
        obj = ConcreteAtpBlueprintMapping()
        assert obj.getAtpBlueprintRef() is None

    def test_atp_blueprint_ref_round_trip(self):
        """
        Rule 0001.6 / 0004: set/get round-trip; None is a no-op; returns self (chaining).
        """
        obj = ConcreteAtpBlueprintMapping()
        ref = RefType()
        ref.setValue("/Blueprints/Bp")
        assert obj.setAtpBlueprintRef(ref) is obj
        assert obj.getAtpBlueprintRef() is ref
        obj.setAtpBlueprintRef(None)
        assert obj.getAtpBlueprintRef() is ref

    def test_atp_blueprinted_element_ref_default_none(self):
        """
        Rule 0001.1 / 0001.5: atpBlueprintedElement (Identifiable, 0..1, ref) ->
        atpBlueprintedElementRef, default None.
        """
        obj = ConcreteAtpBlueprintMapping()
        assert obj.getAtpBlueprintedElementRef() is None

    def test_atp_blueprinted_element_ref_round_trip(self):
        """
        Rule 0001.6 / 0004: set/get round-trip; None is a no-op; returns self (chaining).
        """
        obj = ConcreteAtpBlueprintMapping()
        ref = RefType()
        ref.setValue("/Elems/E")
        assert obj.setAtpBlueprintedElementRef(ref) is obj
        assert obj.getAtpBlueprintedElementRef() is ref
        obj.setAtpBlueprintedElementRef(None)
        assert obj.getAtpBlueprintedElementRef() is ref

    def test_member_docstrings_verbatim(self):
        """
        Rule 0001.4 / 0012.2.5: get/set docstrings equal the R26-11 Table B.14 Note
        verbatim including Stereotypes/Tags tails; setters append the None no-op sentence.
        """
        n1 = "This represents the blueprint. Stereotypes: atpAbstract; atpUriDef Tags: xml.sequenceOffset=50"
        n2 = "This represents the bluprinted elements which shall be mapped to the blueprint. Stereotypes: atpAbstract Tags: xml.sequenceOffset=60"
        assert AtpBlueprintMapping.getAtpBlueprintRef.__doc__ == n1
        assert AtpBlueprintMapping.setAtpBlueprintRef.__doc__ == n1 + " A None value is a no-op and is not set."
        assert AtpBlueprintMapping.getAtpBlueprintedElementRef.__doc__ == n2
        assert AtpBlueprintMapping.setAtpBlueprintedElementRef.__doc__ == n2 + " A None value is a no-op and is not set."
        import inspect

        init_src = inspect.getsource(AtpBlueprintMapping.__init__)
        assert f"# {n1}" in init_src
        assert f"# {n2}" in init_src
