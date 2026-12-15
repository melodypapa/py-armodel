from abc import ABC

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import AtpBlueprintable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.BuildActionManifest import (
    BuildAction,
    BuildActionEntity,
    BuildActionEnvironment,
    BuildActionInvocator,
    BuildActionIoElement,
    BuildEngineeringObject,
    GenericModelReference,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.EngineeringObject import AutosarEngineeringObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Identifier, NameToken, Ref, RefType, RegularExpression, UriString, VerbatimString
from armodel.models.M2.MSR.AsamHdo.SpecialData import Sdg


class TestBuildActionEntity:
    def test_is_abstract_and_has_spec_shape(self):
        with pytest.raises(TypeError, match="BuildActionEntity is an abstract class"):
            BuildActionEntity(AUTOSAR.getInstance(), "Entity")

        assert BuildActionEntity.__bases__ == (Identifiable, ABC)
        assert BuildActionEntity.__doc__.strip() == (
            "This meta-class represents the ability to describe a build action entity which might be specialized " "to environments as well as to individual build actions."
        )

    def test_initialization_and_accessors(self):
        class ConcreteBuildActionEntity(BuildActionEntity):
            pass

        entity = ConcreteBuildActionEntity(AUTOSAR.getInstance(), "Entity")
        assert entity.getDeliveryArtifacts() == []
        assert entity.getInvocation() is None
        artifact = AutosarEngineeringObject()
        assert entity.addDeliveryArtifact(None) is entity
        assert entity.getDeliveryArtifacts() == []
        assert entity.addDeliveryArtifact(artifact) is entity
        assert entity.setInvocation(None) is entity
        assert entity.getDeliveryArtifacts() == [artifact]

        invocator = BuildActionInvocator()
        assert entity.setInvocation(invocator) is entity
        assert entity.getInvocation() is invocator

    def test_base_reader_writer_helpers_exist(self):
        from armodel.parser.arxml_parser import ARXMLParser
        from armodel.writer.arxml_writer import ARXMLWriter

        assert hasattr(ARXMLParser, "readBuildActionEntity")
        assert hasattr(ARXMLWriter, "writeBuildActionEntity")


class TestBuildActionInvocator:
    def test_docstring_matches_spec_note(self):
        assert BuildActionInvocator.__doc__.strip() == ("This meta-class represents the ability to specify the invocation of a task in a build action.")

    def test_initialization_and_accessors(self):
        invocator = BuildActionInvocator()
        assert invocator.getCommand() is None
        assert invocator.getSdgs() == []

        assert invocator.setCommand(None) is invocator
        assert invocator.getCommand() is None
        command = VerbatimString()
        command.setValue("make all")
        assert invocator.setCommand(command) is invocator
        assert invocator.getCommand() is command

        sdg = Sdg()
        assert invocator.addSdg(None) is invocator
        assert invocator.getSdgs() == []
        assert invocator.addSdg(sdg) is invocator
        assert invocator.getSdgs() == [sdg]


class TestBuildEngineeringObject:
    def test_initialization_and_accessors(self):
        obj = BuildEngineeringObject()
        assert obj.getFileType() is None
        assert obj.getFileTypePattern() is None
        assert obj.getIntendedFilename() is None
        assert obj.getParentCategory() is None
        assert obj.getParentShortLabel() is None
        assert obj.getShortLabelPattern() is None

        file_type = NameToken()
        file_type.setValue("C")
        pattern = RegularExpression()
        pattern.setValue(".*")
        filename = UriString()
        filename.setValue("output.c")
        parent_category = NameToken()
        parent_category.setValue("SOURCE")
        parent_short_label = NameToken()
        parent_short_label.setValue("root")
        short_pattern = RegularExpression()
        short_pattern.setValue("output_.*")

        assert obj.setFileType(file_type) is obj
        assert obj.setFileTypePattern(pattern) is obj
        assert obj.setIntendedFilename(filename) is obj
        assert obj.setParentCategory(parent_category) is obj
        assert obj.setParentShortLabel(parent_short_label) is obj
        assert obj.setShortLabelPattern(short_pattern) is obj
        assert obj.getFileType() is file_type
        assert obj.getFileTypePattern() is pattern
        assert obj.getIntendedFilename() is filename
        assert obj.getParentCategory() is parent_category
        assert obj.getParentShortLabel() is parent_short_label
        assert obj.getShortLabelPattern() is short_pattern


IO_ELEMENT_CLASS_NOTE = "This meta-class represents the ability to specify the input/output entities of a BuildAction."
CATEGORY_NOTE = "This element assigns a category to the parent element. It is intended to specialize the usage and/or the content of the object. Such a specialization may also impose particular semantic constraints on the entire substructure. See also Identifiable."
ECUC_DEFINITION_NOTE = "This association denotes an ECUC parameter definition. The such referenced parameters are subject of the build action input/output. Note that the reference to the definition denotes the right for a build action to read and/or write values for the given definition and all contained definitions."
ENGINEERING_OBJECT_NOTE = "This represents an artifact applicable to the build action."
MODEL_OBJECT_REFERENCE_NOTE = "This is a reference to a generic model element. Note that it is not modeled as an association because it should also be able to refer also to non AUTOSAR models. Tags: atp.Status=obsolete xml.sequenceOffset=20"
ROLE_NOTE = "This allows to denote a particular role of the collection. Note that the applicable semantics shall be mutually agreed between the two parties."
SDG_NOTE = "This special data group allows to denote specific data. The structure is subject of mutual agreement."


class TestBuildActionIoElement:
    def test_docstring_matches_spec_note(self):
        assert BuildActionIoElement.__doc__.strip() == IO_ELEMENT_CLASS_NOTE

    def test_direct_base_is_ar_object(self):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject

        assert BuildActionIoElement.__bases__ == (ARObject,)

    def test_initialization_and_accessors(self):
        obj = BuildActionIoElement()
        assert obj.getCategory() is None
        assert obj.getSdgs() == []
        assert obj.getEcucDefinitionRef() is None
        assert obj.getEngineeringObject() is None
        assert obj.getModelObjectReference() is None
        assert obj.getRole() is None

        category = NameToken()
        category.setValue("ARTIFACT")
        sdg = Sdg()
        ecuc_definition = RefType()
        ecuc_definition.setValue("/Ecuc/Definition")
        engineering_object = BuildEngineeringObject()
        model_reference = GenericModelReference()
        role = Identifier()
        role.setValue("input")

        assert obj.setCategory(category) is obj
        assert obj.addSdg(sdg) is obj
        assert obj.setEcucDefinitionRef(ecuc_definition) is obj
        assert obj.setEngineeringObject(engineering_object) is obj
        assert obj.setModelObjectReference(model_reference) is obj
        assert obj.setRole(role) is obj
        assert obj.getCategory() is category
        assert obj.getSdgs() == [sdg]
        assert obj.getEcucDefinitionRef() is ecuc_definition
        assert obj.getEngineeringObject() is engineering_object
        assert obj.getModelObjectReference() is model_reference
        assert obj.getRole() is role

    def test_setters_none_is_no_op(self):
        obj = BuildActionIoElement()

        assert obj.setCategory(None) is obj
        assert obj.getCategory() is None
        assert obj.setEcucDefinitionRef(None) is obj
        assert obj.getEcucDefinitionRef() is None
        assert obj.setEngineeringObject(None) is obj
        assert obj.getEngineeringObject() is None
        assert obj.setModelObjectReference(None) is obj
        assert obj.getModelObjectReference() is None
        assert obj.setRole(None) is obj
        assert obj.getRole() is None
        assert obj.addSdg(None) is obj
        assert obj.getSdgs() == []

    def test_accessor_docstrings_match_spec_note(self):
        assert BuildActionIoElement.getCategory.__doc__.strip() == CATEGORY_NOTE
        assert BuildActionIoElement.setCategory.__doc__.strip() == (CATEGORY_NOTE + " A None value is a no-op and does not overwrite an existing category.")
        assert BuildActionIoElement.getEcucDefinitionRef.__doc__.strip() == ECUC_DEFINITION_NOTE
        assert BuildActionIoElement.setEcucDefinitionRef.__doc__.strip() == (ECUC_DEFINITION_NOTE + " A None value is a no-op and does not overwrite an existing ecucDefinitionRef.")
        assert BuildActionIoElement.getEngineeringObject.__doc__.strip() == ENGINEERING_OBJECT_NOTE
        assert BuildActionIoElement.setEngineeringObject.__doc__.strip() == (ENGINEERING_OBJECT_NOTE + " A None value is a no-op and does not overwrite an existing engineeringObject.")
        assert BuildActionIoElement.getModelObjectReference.__doc__.strip() == MODEL_OBJECT_REFERENCE_NOTE
        assert BuildActionIoElement.setModelObjectReference.__doc__.strip() == (MODEL_OBJECT_REFERENCE_NOTE + " A None value is a no-op and does not overwrite an existing modelObjectReference.")
        assert BuildActionIoElement.getRole.__doc__.strip() == ROLE_NOTE
        assert BuildActionIoElement.setRole.__doc__.strip() == (ROLE_NOTE + " A None value is a no-op and does not overwrite an existing role.")
        assert BuildActionIoElement.getSdgs.__doc__.strip() == SDG_NOTE
        assert BuildActionIoElement.addSdg.__doc__.strip() == (SDG_NOTE + " A None value is a no-op and does not append anything.")
        assert BuildActionIoElement.__init__.__doc__ is None


class TestBuildActionEnvironment:
    def test_docstring_matches_spec_note(self):
        assert BuildActionEnvironment.__doc__.strip() == ("This meta-class represents the ability to specify a build action environment.")

    def test_heritage_schema_parent_leads(self):
        """R23-11 BUILD-ACTION-ENVIRONMENT complexType sequences ATP-BLUEPRINTABLE before the own group (XSD-BASE)."""
        assert BuildActionEnvironment.__bases__ == (AtpBlueprintable,)
        assert BuildActionEnvironment.__mro__[1] is AtpBlueprintable
        assert BuildActionEnvironment.__mro__[2] is Identifiable
        assert issubclass(BuildActionEnvironment, AtpBlueprintable)
        assert issubclass(BuildActionEnvironment, Identifiable)
        assert issubclass(BuildActionEnvironment, ARObject)

    def test_inherited_levels_initialized_once(self):
        parent = AUTOSAR.getInstance().createARPackage("AUTOSAR_Heritage")
        environment = BuildActionEnvironment(parent, "Environment")
        assert environment.getShortName() == "Environment"
        assert environment.parent is parent
        assert environment.getSdgs() == []

    def test_initialization(self):
        environment = BuildActionEnvironment(AUTOSAR.getInstance(), "Environment")
        assert environment.getShortName() == "Environment"
        assert environment.getSdgs() == []

    def test_add_get_sdgs(self):
        environment = BuildActionEnvironment(AUTOSAR.getInstance(), "Environment")
        first = Sdg()
        second = Sdg()

        assert environment.addSdg(first) is environment
        assert environment.addSdg(second) is environment
        assert environment.getSdgs() == [first, second]

    def test_add_sdg_none_is_no_op(self):
        environment = BuildActionEnvironment(AUTOSAR.getInstance(), "Environment")

        assert environment.addSdg(None) is environment
        assert environment.getSdgs() == []

    def test_accessor_docstrings_match_spec_note(self):
        note = "This represents a general data structure intended to denote parameters for the BuildActionEnvironment."

        assert BuildActionEnvironment.getSdgs.__doc__.strip() == note
        assert BuildActionEnvironment.addSdg.__doc__.strip() == (note + " A None value is a no-op and does not append anything.")
        assert BuildActionEnvironment.__init__.__doc__ is None


CLASS_NOTE = "This meta-class represents the ability to specify a build action."
CREATED_DATA_NOTE = "This represents the artifacts which are created by the processor."
FOLLOW_UP_ACTION_NOTE = "This association specifies a set of follow up actions."
INPUT_DATA_NOTE = "This represents the artifacts which are read by the processor."
MODIFIED_DATA_NOTE = "This denotes the data which are modified by the action."
PREDECESSOR_ACTION_NOTE = "This association specifies a set of predecessors. These actions shall be finished before but necessarily immediately after the given action.. These actions need to be performed in the specified order."
REQUIRED_ENVIRONMENT_NOTE = "This represents the environment which is required to use the specified Processor."
NONE_NO_OP = " A None value is a no-op and does not append anything."
NONE_NO_OP_OVERWRITE = " A None value is a no-op and does not overwrite an existing requiredEnvironmentRef."


class TestBuildAction:
    def test_docstring_matches_spec_note(self):
        assert BuildAction.__doc__.strip() == CLASS_NOTE

    def test_direct_base_is_build_action_entity(self):
        assert BuildAction.__bases__ == (BuildActionEntity,)

    def test_initialization(self):
        action = BuildAction(AUTOSAR.getInstance(), "Action")

        assert action.getShortName() == "Action"
        assert action.getCreatedData() == []
        assert action.getFollowUpActionRefs() == []
        assert action.getInputData() == []
        assert action.getModifiedData() == []
        assert action.getPredecessorActionRefs() == []
        assert action.getRequiredEnvironmentRef() is None

    def test_add_get_lists(self):
        action = BuildAction(AUTOSAR.getInstance(), "Action")
        first = BuildActionIoElement()
        second = BuildActionIoElement()
        follow_up = RefType()
        follow_up.setValue("/FollowUp")
        predecessor = RefType()
        predecessor.setValue("/Predecessor")

        assert action.addCreatedData(first) is action
        assert action.addCreatedData(second) is action
        assert action.getCreatedData() == [first, second]

        assert action.addInputData(first) is action
        assert action.getInputData() == [first]

        assert action.addModifiedData(second) is action
        assert action.getModifiedData() == [second]

        assert action.addFollowUpActionRef(follow_up) is action
        assert action.getFollowUpActionRefs() == [follow_up]

        assert action.addPredecessorActionRef(predecessor) is action
        assert action.getPredecessorActionRefs() == [predecessor]

    def test_add_none_is_no_op(self):
        action = BuildAction(AUTOSAR.getInstance(), "Action")

        assert action.addCreatedData(None) is action
        assert action.getCreatedData() == []
        assert action.addInputData(None) is action
        assert action.getInputData() == []
        assert action.addModifiedData(None) is action
        assert action.getModifiedData() == []
        assert action.addFollowUpActionRef(None) is action
        assert action.getFollowUpActionRefs() == []
        assert action.addPredecessorActionRef(None) is action
        assert action.getPredecessorActionRefs() == []

    def test_set_get_required_environment(self):
        action = BuildAction(AUTOSAR.getInstance(), "Action")

        assert action.setRequiredEnvironmentRef(None) is action
        assert action.getRequiredEnvironmentRef() is None

        environment = RefType()
        environment.setValue("/Environment")
        assert action.setRequiredEnvironmentRef(environment) is action
        assert action.getRequiredEnvironmentRef() is environment

    def test_accessor_docstrings_match_spec_note(self):
        assert BuildAction.getCreatedData.__doc__.strip() == CREATED_DATA_NOTE
        assert BuildAction.addCreatedData.__doc__.strip() == CREATED_DATA_NOTE + NONE_NO_OP
        assert BuildAction.getFollowUpActionRefs.__doc__.strip() == FOLLOW_UP_ACTION_NOTE
        assert BuildAction.addFollowUpActionRef.__doc__.strip() == FOLLOW_UP_ACTION_NOTE + NONE_NO_OP
        assert BuildAction.getInputData.__doc__.strip() == INPUT_DATA_NOTE
        assert BuildAction.addInputData.__doc__.strip() == INPUT_DATA_NOTE + NONE_NO_OP
        assert BuildAction.getModifiedData.__doc__.strip() == MODIFIED_DATA_NOTE
        assert BuildAction.addModifiedData.__doc__.strip() == MODIFIED_DATA_NOTE + NONE_NO_OP
        assert BuildAction.getPredecessorActionRefs.__doc__.strip() == PREDECESSOR_ACTION_NOTE
        assert BuildAction.addPredecessorActionRef.__doc__.strip() == PREDECESSOR_ACTION_NOTE + NONE_NO_OP
        assert BuildAction.getRequiredEnvironmentRef.__doc__.strip() == REQUIRED_ENVIRONMENT_NOTE
        assert BuildAction.setRequiredEnvironmentRef.__doc__.strip() == REQUIRED_ENVIRONMENT_NOTE + NONE_NO_OP_OVERWRITE
        assert BuildAction.__init__.__doc__ is None


class TestBuildActionManifest:
    def test_initialization_and_accessors(self):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.BuildActionManifest import BuildActionManifest

        manifest = BuildActionManifest(AUTOSAR.getInstance(), "Manifest")
        assert manifest.getShortName() == "Manifest"
        assert manifest.getBuildActions() == []
        assert manifest.getBuildActionEnvironments() == []
        assert manifest.getDynamicActionRefs() == []
        assert manifest.getStartActionRefs() == []
        assert manifest.getTearDownActionRefs() == []

    def test_heritage_schema_parent_leads(self):
        """R23-11 BUILD-ACTION-MANIFEST complexType sequences ATP-BLUEPRINTABLE before the own group (XSD-BASE)."""
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.BuildActionManifest import BuildActionManifest

        assert BuildActionManifest.__bases__ == (AtpBlueprintable, ARElement)
        assert BuildActionManifest.__mro__[1] is AtpBlueprintable
        assert BuildActionManifest.__mro__[2] is ARElement
        assert issubclass(BuildActionManifest, AtpBlueprintable)
        assert issubclass(BuildActionManifest, ARElement)
        assert issubclass(BuildActionManifest, Identifiable)
        assert issubclass(BuildActionManifest, ARObject)

    def test_inherited_levels_initialized_once(self):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.BuildActionManifest import BuildActionManifest

        parent = AUTOSAR.getInstance().createARPackage("AUTOSAR_Heritage")
        manifest = BuildActionManifest(parent, "Manifest")
        assert manifest.getShortName() == "Manifest"
        assert manifest.parent is parent
        assert manifest.getBuildActions() == []

    def test_add_get_members_and_none_guards(self):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.BuildActionManifest import BuildActionManifest

        manifest = BuildActionManifest(AUTOSAR.getInstance(), "Manifest")
        ref = RefType()
        ref.setValue("/Action")

        action = manifest.createBuildAction("Action")
        environment = manifest.createBuildActionEnvironment("Environment")
        assert manifest.createBuildAction("Action") is action
        assert manifest.createBuildActionEnvironment("Environment") is environment
        assert manifest.addDynamicActionRef(ref) is manifest
        assert manifest.addStartActionRef(ref) is manifest
        assert manifest.addTearDownActionRef(ref) is manifest
        assert len(manifest.getBuildActions()) == 1
        assert len(manifest.getBuildActionEnvironments()) == 1
        assert manifest.getDynamicActionRefs() == [ref]
        assert manifest.getStartActionRefs() == [ref]
        assert manifest.getTearDownActionRefs() == [ref]
        assert manifest.addDynamicActionRef(None) is manifest
        assert manifest.addStartActionRef(None) is manifest
        assert manifest.addTearDownActionRef(None) is manifest

    def test_spec_docstrings(self):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.BuildActionManifest import BuildActionManifest

        assert (
            BuildActionManifest.__doc__.strip()
            == "This meta-class represents the ability to specify a manifest for processing artifacts. An example use case is the processing of ECUC parameter values."
        )


GENERIC_MODEL_REFERENCE_CLASS_NOTE = (
    "This meta-class represents the ability to express a late binding reference to a model element. The model element can be from every model. Even if it is modeled according to the "
    "association representation, it is not limited to refer to AUTOSAR model elements."
)
GENERIC_MODEL_REFERENCE_BASE_NOTE = "This establishes the reference base. Tags: xml.attribute=true"
GENERIC_MODEL_REFERENCE_DEST_NOTE = "This attribute represents the class of the referenced model element. It is a String, since the model element can be in any model. Therefore we cannot have any assumption here. Tags: xml.attribute=true"
GENERIC_MODEL_REFERENCE_REF_NOTE = "This is the full qualified name of the model element Tags: xml.roleElement=true xml.roleWrapperElement=false xml.typeElement=false xml.typeWrapperElement=false"


class TestGenericModelReference:
    def test_docstring_matches_spec_note(self):
        assert GenericModelReference.__doc__.strip() == GENERIC_MODEL_REFERENCE_CLASS_NOTE

    def test_direct_base_is_ar_object(self):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject

        assert GenericModelReference.__bases__ == (ARObject,)

    def test_initialization_and_accessors(self):
        obj = GenericModelReference()
        assert obj.getBase() is None
        assert obj.getDest() is None
        assert obj.getRef() is None

        base = NameToken()
        base.setValue("model")
        dest = NameToken()
        dest.setValue("WorkflowElement")
        ref = Ref()
        ref.setValue("/Workflow/Element")

        assert obj.setBase(base) is obj
        assert obj.setDest(dest) is obj
        assert obj.setRef(ref) is obj
        assert obj.getBase() is base
        assert obj.getDest() is dest
        assert obj.getRef() is ref

    def test_setters_none_is_no_op(self):
        obj = GenericModelReference()

        assert obj.setBase(None) is obj
        assert obj.getBase() is None
        assert obj.setDest(None) is obj
        assert obj.getDest() is None
        assert obj.setRef(None) is obj
        assert obj.getRef() is None

    def test_accessor_docstrings_match_spec_note(self):
        assert GenericModelReference.getBase.__doc__.strip() == GENERIC_MODEL_REFERENCE_BASE_NOTE
        assert GenericModelReference.setBase.__doc__.strip() == (GENERIC_MODEL_REFERENCE_BASE_NOTE + " A None value is a no-op and does not overwrite an existing base.")
        assert GenericModelReference.getDest.__doc__.strip() == GENERIC_MODEL_REFERENCE_DEST_NOTE
        assert GenericModelReference.setDest.__doc__.strip() == (GENERIC_MODEL_REFERENCE_DEST_NOTE + " A None value is a no-op and does not overwrite an existing dest.")
        assert GenericModelReference.getRef.__doc__.strip() == GENERIC_MODEL_REFERENCE_REF_NOTE
        assert GenericModelReference.setRef.__doc__.strip() == (GENERIC_MODEL_REFERENCE_REF_NOTE + " A None value is a no-op and does not overwrite an existing ref.")
        assert GenericModelReference.__init__.__doc__ is None
