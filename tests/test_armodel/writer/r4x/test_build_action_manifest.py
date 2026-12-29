"""
Writer tests for BuildActionInvocator (AUTOSAR_FO_TPS_GenericStructureTemplate Table 10.6),
the BuildActionEntity own attributes + Identifiable leveling (Table 10.5),
and BuildActionEnvironment (Table 10.4).
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.BuildActionManifest import (
    BuildAction,
    BuildActionEntity,
    BuildActionEnvironment,
    BuildActionInvocator,
    BuildActionIoElement,
    BuildActionManifest,
    BuildEngineeringObject,
    GenericModelReference,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.EngineeringObject import AutosarEngineeringObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    Identifier,
    NameToken,
    Ref,
    RefType,
    RegularExpression,
    RevisionLabelString,
    String,
    UriString,
    VerbatimString,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.models.M2.MSR.AsamHdo.SpecialData import Sd, Sdg, SdgContents
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


class ConcreteBuildActionEntity(BuildActionEntity):
    pass


def _namespaced_wrap(element: ET.Element) -> ET.Element:
    inner = ET.tostring(element, encoding="unicode")
    return ET.fromstring(f"<AUTOSAR xmlns='{NS}'>{inner}</AUTOSAR>")[0]


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


class TestWriteBuildActionInvocator:
    def test_write_command_and_sdgs(self):
        writer = ARXMLWriterR4_0_3()
        invocator = BuildActionInvocator()
        command = VerbatimString()
        command.setValue("make all")
        invocator.setCommand(command)
        invocator.addSdg(Sdg())

        element = ET.Element("INVOCATION")
        writer.writeBuildActionInvocator(element, invocator)

        assert element.find("COMMAND").text == "make all"
        assert element.find("SDGS/SDG") is not None

    def test_write_empty_invocator_omits_optional_children(self):
        writer = ARXMLWriterR4_0_3()
        invocator = BuildActionInvocator()

        element = ET.Element("INVOCATION")
        writer.writeBuildActionInvocator(element, invocator)

        assert element.find("COMMAND") is None
        assert element.find("SDGS") is None


class TestWriteBuildActionEntityInvocation:
    def test_write_invocation_dispatch(self):
        writer = ARXMLWriterR4_0_3()
        entity = ConcreteBuildActionEntity(AUTOSAR.getInstance(), "Entity")
        invocator = BuildActionInvocator()
        command = VerbatimString()
        command.setValue("make all")
        invocator.setCommand(command)
        entity.setInvocation(invocator)

        element = ET.Element("BUILD-ACTION-ENTITY")
        writer.writeBuildActionEntity(element, entity)

        assert element.find("INVOCATION/COMMAND").text == "make all"

    def test_write_no_invocation_omits_element(self):
        writer = ARXMLWriterR4_0_3()
        entity = ConcreteBuildActionEntity(AUTOSAR.getInstance(), "Entity")

        element = ET.Element("BUILD-ACTION-ENTITY")
        writer.writeBuildActionEntity(element, entity)

        assert element.find("INVOCATION") is None


def _artifact(short_label: str, category: str = None, revision_label: str = None, domain: str = None) -> AutosarEngineeringObject:
    artifact = AutosarEngineeringObject()
    label = NameToken()
    label.setValue(short_label)
    artifact.setShortLabel(label)
    if category is not None:
        category_value = NameToken()
        category_value.setValue(category)
        artifact.setCategory(category_value)
    if revision_label is not None:
        revision = RevisionLabelString()
        revision.setValue(revision_label)
        artifact.addRevisionLabel(revision)
    if domain is not None:
        domain_value = NameToken()
        domain_value.setValue(domain)
        artifact.setDomain(domain_value)
    return artifact


class TestWriteBuildActionEntityDeliveryArtifacts:
    def test_write_delivery_artifacts(self):
        writer = ARXMLWriterR4_0_3()
        entity = ConcreteBuildActionEntity(AUTOSAR.getInstance(), "Entity")
        entity.addDeliveryArtifact(_artifact("generated", category="SWSRC", revision_label="1.0.0", domain="SW"))
        entity.addDeliveryArtifact(_artifact("documentation"))

        element = ET.Element("BUILD-ACTION-ENTITY")
        writer.writeBuildActionEntity(element, entity)

        artifacts = element.findall("DELIVERY-ARTIFACTS/AUTOSAR-ENGINEERING-OBJECT")
        assert len(artifacts) == 2
        assert artifacts[0].find("SHORT-LABEL").text == "generated"
        assert artifacts[0].find("CATEGORY").text == "SWSRC"
        assert artifacts[0].find("REVISION-LABELS/REVISION-LABEL").text == "1.0.0"
        assert artifacts[0].find("DOMAIN").text == "SW"
        assert artifacts[1].find("SHORT-LABEL").text == "documentation"

    def test_write_empty_delivery_artifacts_omits_wrapper(self):
        writer = ARXMLWriterR4_0_3()
        entity = ConcreteBuildActionEntity(AUTOSAR.getInstance(), "Entity")

        element = ET.Element("BUILD-ACTION-ENTITY")
        writer.writeBuildActionEntity(element, entity)

        assert element.find("DELIVERY-ARTIFACTS") is None


class TestWriteBuildActionEntityIdentifiableMembers:
    def test_write_identifiable_members(self):
        writer = ARXMLWriterR4_0_3()
        entity = ConcreteBuildActionEntity(AUTOSAR.getInstance(), "Entity")
        category = NameToken()
        category.setValue("BUILD")
        entity.setCategory(category)
        uuid = String()
        uuid.setValue("3f2504e0-4f89-11d3-9a0c-0305e82c3301")
        entity.setUuid(uuid)

        element = ET.Element("BUILD-ACTION-ENTITY")
        writer.writeBuildActionEntity(element, entity)

        assert element.find("SHORT-NAME").text == "Entity"
        assert element.find("CATEGORY").text == "BUILD"
        assert element.attrib["UUID"] == "3f2504e0-4f89-11d3-9a0c-0305e82c3301"


class TestBuildActionEntityRoundTrip:
    def test_round_trip_preserves_values(self):
        writer = ARXMLWriterR4_0_3()
        parser = ARXMLParser(options={"warning": True})
        entity = ConcreteBuildActionEntity(AUTOSAR.getInstance(), "Entity")
        category = NameToken()
        category.setValue("BUILD")
        entity.setCategory(category)
        entity.addDeliveryArtifact(_artifact("generated", category="SWSRC", revision_label="1.0.0", domain="SW"))
        invocator = BuildActionInvocator()
        command = VerbatimString()
        command.setValue("make all")
        invocator.setCommand(command)
        entity.setInvocation(invocator)

        element = ET.Element("BUILD-ACTION-ENTITY")
        writer.writeBuildActionEntity(element, entity)

        reloaded_element = _namespaced_wrap(element)
        AUTOSAR.getInstance().new()
        reloaded = ConcreteBuildActionEntity(AUTOSAR.getInstance(), "Entity")
        parser.readBuildActionEntity(reloaded_element, reloaded)

        assert str(reloaded.getCategory()) == "BUILD"
        artifacts = reloaded.getDeliveryArtifacts()
        assert len(artifacts) == 1
        assert str(artifacts[0].getShortLabel()) == "generated"
        assert str(artifacts[0].getCategory()) == "SWSRC"
        assert [str(label) for label in artifacts[0].getRevisionLabels()] == ["1.0.0"]
        assert str(artifacts[0].getDomain()) == "SW"
        assert str(reloaded.getInvocation().getCommand()) == "make all"

    def test_round_trip_empty_entity_omits_wrappers(self):
        writer = ARXMLWriterR4_0_3()
        parser = ARXMLParser(options={"warning": True})
        entity = ConcreteBuildActionEntity(AUTOSAR.getInstance(), "Entity")

        element = ET.Element("BUILD-ACTION-ENTITY")
        writer.writeBuildActionEntity(element, entity)
        serialized = ET.tostring(element, encoding="unicode")

        assert "DELIVERY-ARTIFACTS" not in serialized
        assert "INVOCATION" not in serialized

        AUTOSAR.getInstance().new()
        reloaded = ConcreteBuildActionEntity(AUTOSAR.getInstance(), "Entity")
        parser.readBuildActionEntity(_namespaced_wrap(ET.fromstring(serialized)), reloaded)

        assert reloaded.getDeliveryArtifacts() == []
        assert reloaded.getInvocation() is None
        assert reloaded.getCategory() is None


class TestWriteBuildEngineeringObject:
    def test_write_all_attributes(self):
        writer = ARXMLWriterR4_0_3()
        obj = BuildEngineeringObject()
        file_type = NameToken()
        file_type.setValue("C")
        file_type_pattern = RegularExpression()
        file_type_pattern.setValue(".*")
        intended_filename = UriString()
        intended_filename.setValue("output.c")
        parent_category = NameToken()
        parent_category.setValue("SOURCE")
        parent_short_label = NameToken()
        parent_short_label.setValue("root")
        short_label_pattern = RegularExpression()
        short_label_pattern.setValue("output_.*")
        obj.setFileType(file_type)
        obj.setFileTypePattern(file_type_pattern)
        obj.setIntendedFilename(intended_filename)
        obj.setParentCategory(parent_category)
        obj.setParentShortLabel(parent_short_label)
        obj.setShortLabelPattern(short_label_pattern)

        element = ET.Element("ENGINEERING-OBJECT")
        writer.writeBuildEngineeringObject(element, obj)

        assert element.find("FILE-TYPE").text == "C"
        assert element.find("FILE-TYPE-PATTERN").text == ".*"
        assert element.find("INTENDED-FILENAME").text == "output.c"
        assert element.find("PARENT-CATEGORY").text == "SOURCE"
        assert element.find("PARENT-SHORT-LABEL").text == "root"
        assert element.find("SHORT-LABEL-PATTERN").text == "output_.*"

    def test_write_empty_object(self):
        writer = ARXMLWriterR4_0_3()
        element = ET.Element("ENGINEERING-OBJECT")
        writer.writeBuildEngineeringObject(element, BuildEngineeringObject())

        assert list(element) == []


class TestWriteBuildActionIoElement:
    def test_write_active_attributes_without_skipped_foreign_reference(self):
        writer = ARXMLWriterR4_0_3()
        obj = BuildActionIoElement()
        category = NameToken()
        category.setValue("ARTIFACT")
        role = Identifier()
        role.setValue("input")
        ref = RefType()
        ref.setValue("/Ecuc/Definition")
        engineering_object = BuildEngineeringObject()
        file_type = NameToken()
        file_type.setValue("C")
        engineering_object.setFileType(file_type)
        model_reference = GenericModelReference()
        base = NameToken()
        base.setValue("model")
        model_reference.setBase(base)
        model_reference.setRef(Ref().setValue("/Workflow/Element"))
        obj.setCategory(category).setRole(role).setEcucDefinitionRef(ref).setEngineeringObject(engineering_object)
        obj.setModelObjectReference(model_reference)
        obj.addSdg(Sdg())

        parent = ET.Element("PARENT")
        writer.writeBuildActionIoElement(parent, obj)
        element = parent.find("BUILD-ACTION-IO-ELEMENT")
        assert element is not None

        children = [child.tag for child in element]
        assert children == ["CATEGORY", "SDGS", "ECUC-DEFINITION-REF", "ENGINEERING-OBJECT", "MODEL-OBJECT-REFERENCE", "ROLE"]
        assert element.find("CATEGORY").text == "ARTIFACT"
        assert element.find("SDGS/SDG") is not None
        assert element.find("ECUC-DEFINITION-REF").text == "/Ecuc/Definition"
        assert element.find("ENGINEERING-OBJECT/FILE-TYPE").text == "C"
        assert element.find("MODEL-OBJECT-REFERENCE").attrib["BASE"] == "model"
        assert element.find("MODEL-OBJECT-REFERENCE/REF").text == "/Workflow/Element"
        assert element.find("ROLE").text == "input"
        assert element.find("FOREIGN-MODEL-REFERENCE") is None

    def test_write_empty_element(self):
        writer = ARXMLWriterR4_0_3()
        parent_2 = ET.Element("PARENT")
        writer.writeBuildActionIoElement(parent_2, BuildActionIoElement())
        element = parent_2.find("BUILD-ACTION-IO-ELEMENT")
        assert element is not None

        assert list(element) == []


class TestBuildActionIoElementRoundTrip:
    def test_round_trip_preserves_values_and_types(self):
        writer = ARXMLWriterR4_0_3()
        parser = ARXMLParser(options={"warning": True})
        obj = BuildActionIoElement()
        category = NameToken()
        category.setValue("ARTIFACT")
        role = Identifier()
        role.setValue("input")
        ref = RefType()
        ref.setValue("/Ecuc/Definition")
        ref.setDest("ECUC-PARAMETER-DEF")
        engineering_object = BuildEngineeringObject()
        intended_filename = UriString()
        intended_filename.setValue("output.c")
        engineering_object.setIntendedFilename(intended_filename)
        model_reference = GenericModelReference()
        model_reference.setBase(NameToken().setValue("model"))
        model_reference.setDest(NameToken().setValue("WorkflowElement"))
        model_reference.setRef(Ref().setValue("/Workflow/Element"))
        obj.setCategory(category).setRole(role).setEcucDefinitionRef(ref).setEngineeringObject(engineering_object)
        obj.setModelObjectReference(model_reference)
        obj.setChecksum(String().setValue("checksum"))
        obj.addSdg(_sdg("FIRST", "ROLE", "PROCESSOR"))

        parent_3 = ET.Element("PARENT")
        writer.writeBuildActionIoElement(parent_3, obj)
        element = parent_3.find("BUILD-ACTION-IO-ELEMENT")
        assert element is not None

        reloaded_element = _namespaced_wrap(element)
        AUTOSAR.getInstance().new()
        reloaded = parser.readBuildActionIoElement(reloaded_element, BuildActionIoElement())

        assert isinstance(reloaded.getCategory(), NameToken)
        assert str(reloaded.getCategory()) == "ARTIFACT"
        assert str(reloaded.getChecksum()) == "checksum"
        assert reloaded.getEcucDefinitionRef().getValue() == "/Ecuc/Definition"
        assert reloaded.getEcucDefinitionRef().getDest() == "ECUC-PARAMETER-DEF"
        assert isinstance(reloaded.getEngineeringObject(), BuildEngineeringObject)
        assert str(reloaded.getEngineeringObject().getIntendedFilename()) == "output.c"
        assert isinstance(reloaded.getModelObjectReference(), GenericModelReference)
        assert str(reloaded.getModelObjectReference().getBase()) == "model"
        assert str(reloaded.getModelObjectReference().getDest()) == "WorkflowElement"
        assert str(reloaded.getModelObjectReference().getRef()) == "/Workflow/Element"
        assert isinstance(reloaded.getRole(), Identifier)
        assert str(reloaded.getRole()) == "input"
        sdgs = reloaded.getSdgs()
        assert len(sdgs) == 1
        assert str(sdgs[0].getGID()) == "FIRST"
        assert str(sdgs[0].getSdgContentsType().getSds()[0].getValue()) == "PROCESSOR"

    def test_round_trip_empty_element_omits_wrappers(self):
        writer = ARXMLWriterR4_0_3()
        parser = ARXMLParser(options={"warning": True})
        parent_4 = ET.Element("PARENT")
        writer.writeBuildActionIoElement(parent_4, BuildActionIoElement())
        element = parent_4.find("BUILD-ACTION-IO-ELEMENT")
        assert element is not None
        serialized = ET.tostring(element, encoding="unicode")

        assert "SDGS" not in serialized
        assert "ENGINEERING-OBJECT" not in serialized
        assert "MODEL-OBJECT-REFERENCE" not in serialized

        AUTOSAR.getInstance().new()
        reloaded = parser.readBuildActionIoElement(_namespaced_wrap(ET.fromstring(serialized)), BuildActionIoElement())

        assert reloaded.getCategory() is None
        assert reloaded.getSdgs() == []
        assert reloaded.getEcucDefinitionRef() is None
        assert reloaded.getEngineeringObject() is None
        assert reloaded.getModelObjectReference() is None
        assert reloaded.getRole() is None


class TestWriteBuildActionManifest:
    def test_write_all_members_in_xsd_order(self):
        writer = ARXMLWriterR4_0_3()
        manifest = BuildActionManifest(AUTOSAR.getInstance(), "Manifest")
        start = RefType()
        start.setValue("/Start")
        tear_down = RefType()
        tear_down.setValue("/Tear")
        dynamic = RefType()
        dynamic.setValue("/Dynamic")
        manifest.addStartActionRef(start).addTearDownActionRef(tear_down)
        manifest.createBuildAction("Action")
        manifest.createBuildActionEnvironment("Environment")
        manifest.addDynamicActionRef(dynamic)
        parent = ET.Element("ELEMENTS")
        writer.writeBuildActionManifest(parent, manifest)
        element = parent.find("BUILD-ACTION-MANIFEST")
        assert element is not None
        assert [child.tag for child in element] == ["SHORT-NAME", "START-ACTION-REFS", "TEAR-DOWN-ACTION-REFS", "BUILD-ACTIONS", "BUILD-ACTION-ENVIRONMENTS", "DYNAMIC-ACTION-REFS"]
        assert element.find("START-ACTION-REFS/START-ACTION-REF").text == "/Start"
        assert element.find("BUILD-ACTIONS/BUILD-ACTION/SHORT-NAME").text == "Action"

    def test_write_empty_manifest_omits_wrappers(self):
        writer = ARXMLWriterR4_0_3()
        parent = ET.Element("ELEMENTS")
        writer.writeBuildActionManifest(parent, BuildActionManifest(AUTOSAR.getInstance(), "Manifest"))
        element = parent.find("BUILD-ACTION-MANIFEST")
        assert element is not None
        assert [child.tag for child in element] == ["SHORT-NAME"]


class TestBuildActionManifestRoundTrip:
    def test_schema_validated_save_reload_preserves_all_members(self):
        """The manifest must be a BUILD-ACTION-MANIFEST child of ELEMENTS, not bare elements under ELEMENTS."""
        import os
        import tempfile

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        manifest = pkg.createBuildActionManifest("Manifest")
        start = RefType().setValue("/Start")
        start.setDest("BUILD-ACTION")
        tear_down = RefType().setValue("/Tear")
        tear_down.setDest("BUILD-ACTION")
        dynamic = RefType().setValue("/Dynamic")
        dynamic.setDest("BUILD-ACTION")
        manifest.addStartActionRef(start).addTearDownActionRef(tear_down).addDynamicActionRef(dynamic)
        manifest.createBuildAction("Action")
        manifest.createBuildActionEnvironment("Environment")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            reloaded = document.getARPackages()[0].getReferrableElement("Manifest", BuildActionManifest)
            assert isinstance(reloaded, BuildActionManifest)
            assert reloaded.getShortName() == "Manifest"
            assert [ref.getValue() for ref in reloaded.getStartActionRefs()] == ["/Start"]
            assert [ref.getValue() for ref in reloaded.getTearDownActionRefs()] == ["/Tear"]
            assert [ref.getValue() for ref in reloaded.getDynamicActionRefs()] == ["/Dynamic"]
            assert [action.getShortName() for action in reloaded.getBuildActions()] == ["Action"]
            assert [env.getShortName() for env in reloaded.getBuildActionEnvironments()] == ["Environment"]
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


def _sdg(gid: str, sd_gid: str, sd_value: str) -> Sdg:
    sdg = Sdg()
    gid_value = NameToken()
    gid_value.setValue(gid)
    sdg.setGID(gid_value)
    sd = Sd()
    sd_gid_value = NameToken()
    sd_gid_value.setValue(sd_gid)
    sd.setGID(sd_gid_value)
    value = VerbatimString()
    value.setValue(sd_value)
    sd.setValue(value)
    contents = SdgContents()
    contents.addSd(sd)
    sdg.setSdgContentsType(contents)
    return sdg


class TestWriteBuildActionEnvironment:
    def test_write_sdgs_and_identifiable_members(self):
        writer = ARXMLWriterR4_0_3()
        environment = BuildActionEnvironment(AUTOSAR.getInstance(), "Environment")
        category = NameToken()
        category.setValue("BUILD")
        environment.setCategory(category)
        uuid = String()
        uuid.setValue("3f2504e0-4f89-11d3-9a0c-0305e82c3302")
        environment.setUuid(uuid)
        environment.addSdg(_sdg("FIRST", "ROLE", "PROCESSOR"))
        environment.addSdg(_sdg("SECOND", "ROLE", "LINKER"))

        parent_5 = ET.Element("PARENT")
        writer.writeBuildActionEnvironment(parent_5, environment)
        element = parent_5.find("BUILD-ACTION-ENVIRONMENT")
        assert element is not None

        assert element.find("SHORT-NAME").text == "Environment"
        assert element.find("CATEGORY").text == "BUILD"
        assert element.attrib["UUID"] == "3f2504e0-4f89-11d3-9a0c-0305e82c3302"
        sdgs = element.findall("SDGS/SDG")
        assert len(sdgs) == 2
        assert [sdg.attrib["GID"] for sdg in sdgs] == ["FIRST", "SECOND"]
        assert [sdg.find("SD").text for sdg in sdgs] == ["PROCESSOR", "LINKER"]

    def test_write_variation_point_after_sdgs(self):
        writer = ARXMLWriterR4_0_3()
        environment = BuildActionEnvironment(AUTOSAR.getInstance(), "Environment")
        environment.addSdg(_sdg("FIRST", "ROLE", "PROCESSOR"))
        variation_point = VariationPoint()
        variation_point.setShortLabel(Identifier().setValue("VP_ENV"))
        environment.setVariationPoint(variation_point)

        parent_6 = ET.Element("PARENT")
        writer.writeBuildActionEnvironment(parent_6, environment)
        element = parent_6.find("BUILD-ACTION-ENVIRONMENT")
        assert element is not None

        children = [child.tag for child in element]
        assert children.index("SDGS") < children.index("VARIATION-POINT")
        assert element.find("VARIATION-POINT/SHORT-LABEL").text == "VP_ENV"

    def test_write_empty_environment_omits_sdgs_wrapper(self):
        writer = ARXMLWriterR4_0_3()
        environment = BuildActionEnvironment(AUTOSAR.getInstance(), "Environment")

        parent_7 = ET.Element("PARENT")
        writer.writeBuildActionEnvironment(parent_7, environment)
        element = parent_7.find("BUILD-ACTION-ENVIRONMENT")
        assert element is not None

        assert element.find("SDGS") is None


class TestBuildActionEnvironmentRoundTrip:
    def test_round_trip_preserves_values(self):
        writer = ARXMLWriterR4_0_3()
        parser = ARXMLParser(options={"warning": True})
        environment = BuildActionEnvironment(AUTOSAR.getInstance(), "Environment")
        category = NameToken()
        category.setValue("BUILD")
        environment.setCategory(category)
        uuid = String()
        uuid.setValue("3f2504e0-4f89-11d3-9a0c-0305e82c3302")
        environment.setUuid(uuid)
        environment.addSdg(_sdg("FIRST", "ROLE", "PROCESSOR"))

        parent_8 = ET.Element("PARENT")
        writer.writeBuildActionEnvironment(parent_8, environment)
        element = parent_8.find("BUILD-ACTION-ENVIRONMENT")
        assert element is not None

        reloaded_element = _namespaced_wrap(element)
        AUTOSAR.getInstance().new()
        reloaded = BuildActionEnvironment(AUTOSAR.getInstance(), "Environment")
        parser.readBuildActionEnvironment(reloaded_element, reloaded)

        assert str(reloaded.getCategory()) == "BUILD"
        assert reloaded.getUuid().getValue() == "3f2504e0-4f89-11d3-9a0c-0305e82c3302"
        sdgs = reloaded.getSdgs()
        assert len(sdgs) == 1
        assert str(sdgs[0].getGID()) == "FIRST"
        assert str(sdgs[0].getSdgContentsType().getSds()[0].getValue()) == "PROCESSOR"

    def test_round_trip_preserves_variation_point(self):
        writer = ARXMLWriterR4_0_3()
        parser = ARXMLParser(options={"warning": True})
        environment = BuildActionEnvironment(AUTOSAR.getInstance(), "Environment")
        environment.addSdg(_sdg("FIRST", "ROLE", "PROCESSOR"))
        variation_point = VariationPoint()
        variation_point.setShortLabel(Identifier().setValue("VP_ENV"))
        environment.setVariationPoint(variation_point)

        parent_9 = ET.Element("PARENT")
        writer.writeBuildActionEnvironment(parent_9, environment)
        element = parent_9.find("BUILD-ACTION-ENVIRONMENT")
        assert element is not None

        AUTOSAR.getInstance().new()
        reloaded = BuildActionEnvironment(AUTOSAR.getInstance(), "Environment")
        parser.readBuildActionEnvironment(_namespaced_wrap(element), reloaded)

        assert reloaded.getVariationPoint().getShortLabel().getValue() == "VP_ENV"
        assert [str(sdg.getGID()) for sdg in reloaded.getSdgs()] == ["FIRST"]

    def test_round_trip_empty_environment_omits_wrapper(self):
        writer = ARXMLWriterR4_0_3()
        parser = ARXMLParser(options={"warning": True})
        environment = BuildActionEnvironment(AUTOSAR.getInstance(), "Environment")

        parent_10 = ET.Element("PARENT")
        writer.writeBuildActionEnvironment(parent_10, environment)
        element = parent_10.find("BUILD-ACTION-ENVIRONMENT")
        assert element is not None
        serialized = ET.tostring(element, encoding="unicode")

        assert "SDGS" not in serialized

        AUTOSAR.getInstance().new()
        reloaded = BuildActionEnvironment(AUTOSAR.getInstance(), "Environment")
        parser.readBuildActionEnvironment(_namespaced_wrap(ET.fromstring(serialized)), reloaded)

        assert reloaded.getSdgs() == []
        assert reloaded.getCategory() is None


def _io_element(role: str) -> BuildActionIoElement:
    element = BuildActionIoElement()
    role_value = Identifier()
    role_value.setValue(role)
    element.setRole(role_value)
    return element


def _ref(value: str) -> RefType:
    reference = RefType()
    reference.setValue(value)
    return reference


class TestWriteBuildAction:
    def test_write_all_members(self):
        writer = ARXMLWriterR4_0_3()
        action = BuildAction(AUTOSAR.getInstance(), "Action")
        action.addPredecessorActionRef(_ref("/first"))
        action.addPredecessorActionRef(_ref("/second"))
        action.addFollowUpActionRef(_ref("/next"))
        action.addCreatedData(_io_element("created_one"))
        action.addCreatedData(_io_element("created_two"))
        action.addInputData(_io_element("input_one"))
        action.addModifiedData(_io_element("modified_one"))
        action.setRequiredEnvironmentRef(_ref("/Environment"))

        parent_11 = ET.Element("PARENT")
        writer.writeBuildAction(parent_11, action)
        element = parent_11.find("BUILD-ACTION")
        assert element is not None

        predecessors = element.findall("PREDECESSOR-ACTION-REFS/PREDECESSOR-ACTION-REF")
        assert [ref.text for ref in predecessors] == ["/first", "/second"]
        follow_ups = element.findall("FOLLOW-UP-ACTION-REFS/FOLLOW-UP-ACTION-REF")
        assert [ref.text for ref in follow_ups] == ["/next"]
        created = element.findall("CREATED-DATAS/BUILD-ACTION-IO-ELEMENT")
        assert [item.find("ROLE").text for item in created] == ["created_one", "created_two"]
        inputs = element.findall("INPUT-DATAS/BUILD-ACTION-IO-ELEMENT")
        assert [item.find("ROLE").text for item in inputs] == ["input_one"]
        modified = element.findall("MODIFIED-DATAS/BUILD-ACTION-IO-ELEMENT")
        assert [item.find("ROLE").text for item in modified] == ["modified_one"]
        assert element.find("REQUIRED-ENVIRONMENT-REF").text == "/Environment"

    def test_write_empty_action_omits_wrappers(self):
        writer = ARXMLWriterR4_0_3()
        action = BuildAction(AUTOSAR.getInstance(), "Action")

        parent_12 = ET.Element("PARENT")
        writer.writeBuildAction(parent_12, action)
        element = parent_12.find("BUILD-ACTION")
        assert element is not None
        serialized = ET.tostring(element, encoding="unicode")

        assert "PREDECESSOR-ACTION-REFS" not in serialized
        assert "FOLLOW-UP-ACTION-REFS" not in serialized
        assert "CREATED-DATAS" not in serialized
        assert "INPUT-DATAS" not in serialized
        assert "MODIFIED-DATAS" not in serialized
        assert "REQUIRED-ENVIRONMENT-REF" not in serialized


class TestBuildActionRoundTrip:
    def test_round_trip_preserves_values(self):
        writer = ARXMLWriterR4_0_3()
        parser = ARXMLParser(options={"warning": True})
        action = BuildAction(AUTOSAR.getInstance(), "Action")
        action.addPredecessorActionRef(_ref("/first"))
        action.addPredecessorActionRef(_ref("/second"))
        action.addFollowUpActionRef(_ref("/next"))
        action.addCreatedData(_io_element("created_one"))
        action.addCreatedData(_io_element("created_two"))
        action.addInputData(_io_element("input_one"))
        action.addModifiedData(_io_element("modified_one"))
        action.setRequiredEnvironmentRef(_ref("/Environment"))

        parent_13 = ET.Element("PARENT")
        writer.writeBuildAction(parent_13, action)
        element = parent_13.find("BUILD-ACTION")
        assert element is not None

        reloaded_element = _namespaced_wrap(element)
        AUTOSAR.getInstance().new()
        reloaded = BuildAction(AUTOSAR.getInstance(), "Action")
        parser.readBuildAction(reloaded_element, reloaded)

        assert [ref.getValue() for ref in reloaded.getPredecessorActionRefs()] == ["/first", "/second"]
        assert [ref.getValue() for ref in reloaded.getFollowUpActionRefs()] == ["/next"]
        assert [str(data.getRole()) for data in reloaded.getCreatedData()] == ["created_one", "created_two"]
        assert [str(data.getRole()) for data in reloaded.getInputData()] == ["input_one"]
        assert [str(data.getRole()) for data in reloaded.getModifiedData()] == ["modified_one"]
        assert reloaded.getRequiredEnvironmentRef().getValue() == "/Environment"

    def test_round_trip_empty_action_omits_wrappers(self):
        writer = ARXMLWriterR4_0_3()
        parser = ARXMLParser(options={"warning": True})
        action = BuildAction(AUTOSAR.getInstance(), "Action")

        parent_14 = ET.Element("PARENT")
        writer.writeBuildAction(parent_14, action)
        element = parent_14.find("BUILD-ACTION")
        assert element is not None
        serialized = ET.tostring(element, encoding="unicode")

        assert "PREDECESSOR-ACTION-REFS" not in serialized
        assert "REQUIRED-ENVIRONMENT-REF" not in serialized

        reloaded_element = _namespaced_wrap(element)
        AUTOSAR.getInstance().new()
        reloaded = BuildAction(AUTOSAR.getInstance(), "Action")
        parser.readBuildAction(reloaded_element, reloaded)

        assert reloaded.getPredecessorActionRefs() == []
        assert reloaded.getFollowUpActionRefs() == []
        assert reloaded.getCreatedData() == []
        assert reloaded.getInputData() == []
        assert reloaded.getModifiedData() == []
        assert reloaded.getRequiredEnvironmentRef() is None


def _model_reference(base: str = None, dest: str = None, value: str = None) -> GenericModelReference:
    model_reference = GenericModelReference()
    if base is not None:
        base_value = NameToken()
        base_value.setValue(base)
        model_reference.setBase(base_value)
    if dest is not None:
        dest_value = NameToken()
        dest_value.setValue(dest)
        model_reference.setDest(dest_value)
    if value is not None:
        ref_value = Ref()
        ref_value.setValue(value)
        model_reference.setRef(ref_value)
    return model_reference


class TestWriteGenericModelReference:
    def test_write_base_dest_and_ref(self):
        writer = ARXMLWriterR4_0_3()
        element = ET.Element("MODEL-OBJECT-REFERENCE")
        writer.writeGenericModelReference(element, _model_reference("model", "WorkflowElement", "/Workflow/Element"))

        assert [child.tag for child in element] == ["REF"]
        assert element.attrib["BASE"] == "model"
        assert element.attrib["DEST"] == "WorkflowElement"
        assert element.find("REF").text == "/Workflow/Element"

    def test_write_empty_model_reference_omits_attributes_and_children(self):
        writer = ARXMLWriterR4_0_3()
        element = ET.Element("MODEL-OBJECT-REFERENCE")
        writer.writeGenericModelReference(element, GenericModelReference())

        assert list(element) == []
        assert element.attrib == {}


class TestGenericModelReferenceRoundTrip:
    def test_round_trip_preserves_values(self):
        writer = ARXMLWriterR4_0_3()
        parser = ARXMLParser(options={"warning": True})
        model_reference = _model_reference("model", "WorkflowElement", "/Workflow/Element")

        element = ET.Element("MODEL-OBJECT-REFERENCE")
        writer.writeGenericModelReference(element, model_reference)

        reloaded_element = _namespaced_wrap(element)
        AUTOSAR.getInstance().new()
        reloaded = parser.readGenericModelReference(reloaded_element, GenericModelReference())

        assert isinstance(reloaded.getBase(), NameToken)
        assert str(reloaded.getBase()) == "model"
        assert isinstance(reloaded.getDest(), NameToken)
        assert str(reloaded.getDest()) == "WorkflowElement"
        assert isinstance(reloaded.getRef(), Ref)
        assert str(reloaded.getRef()) == "/Workflow/Element"

    def test_round_trip_empty_model_reference_omits_attributes_and_children(self):
        writer = ARXMLWriterR4_0_3()
        parser = ARXMLParser(options={"warning": True})

        element = ET.Element("MODEL-OBJECT-REFERENCE")
        writer.writeGenericModelReference(element, GenericModelReference())
        serialized = ET.tostring(element, encoding="unicode")

        assert list(element) == []
        assert element.attrib == {}
        assert "BASE" not in serialized
        assert "DEST" not in serialized

        AUTOSAR.getInstance().new()
        reloaded = parser.readGenericModelReference(_namespaced_wrap(ET.fromstring(serialized)), GenericModelReference())

        assert reloaded.getBase() is None
        assert reloaded.getDest() is None
        assert reloaded.getRef() is None
