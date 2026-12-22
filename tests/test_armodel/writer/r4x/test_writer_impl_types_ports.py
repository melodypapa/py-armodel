"""Tests for writer implementation types, port interfaces, and mappings."""

import xml.etree.cElementTree as ET
from unittest.mock import MagicMock

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import (
    AUTOSAR,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Implementation import (
    Code,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ImplementationDataTypes import (
    ImplementationDataTypeElement,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ModeDeclaration import (
    ModeErrorBehavior,
    ModeErrorReactionPolicyEnum,
    ModeRequestTypeMap,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.SwcBswMapping import (
    SwcBswRunnableMapping,
    SwcBswSynchronizedModeGroupPrototype,
    SwcBswSynchronizedTrigger,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARPackage
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.EngineeringObject import (
    AutosarEngineeringObject,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    ARLiteral,
    Boolean,
    DateTime,
    Float,
    Identifier,
    Integer,
    NameToken,
    NameTokens,
    PositiveInteger,
    RefType,
    RevisionLabelString,
    String,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import (
    PModeGroupInAtomicSwcInstanceRef,
    PTriggerInAtomicSwcTypeInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.Datatypes import (
    DataTypeMap,
)
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwCalibrationAccessEnum
from armodel.models.M2.MSR.DataDictionary.RecordLayout import (
    AsamRecordLayoutSemantics,
    AxisIndexType,
    SwRecordLayout,
    SwRecordLayoutGroup,
    SwRecordLayoutGroupContent,
    SwRecordLayoutV,
)
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def writer():
    AUTOSAR.getInstance().new()
    return ARXMLWriterR4_0_3()


@pytest.fixture
def warning_writer():
    AUTOSAR.getInstance().new()
    return ARXMLWriterR4_0_3(options={"warning": True})


def _parent():
    return ET.Element("PARENT")


def _make_ref(value, dest="REF-TYPE"):
    ref = RefType()
    ref.setValue(value)
    ref.setDest(dest)
    return ref


def _make_literal(text):
    literal = ARLiteral()
    literal.setValue(text)
    return literal


def _make_bool(text):
    val = Boolean()
    val.setValue(text)
    return val


def _make_float(num, text):
    val = Float()
    val.setValue(num)
    val._text = text
    return val


class TestSwcBswMappingWriter:
    """Tests for SWC-BSW mapping writer methods."""

    def test_set_swc_bsw_runnable_mapping(self, writer):
        mapping = SwcBswRunnableMapping()
        mapping.setBswEntityRef(_make_ref("/Bsw/Entity", "BSW"))
        mapping.setSwcRunnableRef(_make_ref("/Swc/Run", "RUNNABLE"))

        parent = _parent()
        writer.writeSwcBswRunnableMapping(parent, mapping)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SWC-BSW-RUNNABLE-MAPPING"
        bsw_ref = child.find("BSW-ENTITY-REF")
        assert bsw_ref is not None
        assert bsw_ref.text == "/Bsw/Entity"
        swc_ref = child.find("SWC-RUNNABLE-REF")
        assert swc_ref is not None
        assert swc_ref.text == "/Swc/Run"

    def test_set_swc_bsw_runnable_mapping_no_refs(self, writer):
        mapping = SwcBswRunnableMapping()
        parent = _parent()
        writer.writeSwcBswRunnableMapping(parent, mapping)

        child = parent[0]
        assert child.tag == "SWC-BSW-RUNNABLE-MAPPING"
        assert child.find("BSW-ENTITY-REF") is None
        assert child.find("SWC-RUNNABLE-REF") is None

    def test_set_swc_bsw_runnable_mapping_variation_point(self, writer):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ARLiteral
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint

        mapping = SwcBswRunnableMapping()
        variation_point = VariationPoint()
        label = ARLiteral()
        label.setValue("lbl")
        variation_point.setShortLabel(label)
        mapping.setVariationPoint(variation_point)

        parent = _parent()
        writer.writeSwcBswRunnableMapping(parent, mapping)

        child = parent[0]
        vp_element = child.find("VARIATION-POINT")
        assert vp_element is not None
        assert vp_element.find("SHORT-LABEL").text == "lbl"

        from armodel.parser.arxml_parser import ARXMLParser

        xml_text = ET.tostring(child, encoding="unicode")
        reloaded = ET.fromstring("<ROOT xmlns='http://autosar.org/schema/r4.0'><RUNNABLE-MAPPINGS>%s</RUNNABLE-MAPPINGS></ROOT>" % xml_text)
        holder = AUTOSAR.getInstance().createARPackage("Pkg2").createSwcBswMapping("Map2")
        ARXMLParser().readSwcBswMappingSwcBswRunnableMappings(reloaded, holder)
        parsed = holder.getRunnableMappings()[0]
        assert parsed.getVariationPoint() is not None
        assert parsed.getVariationPoint().getShortLabel().getValue() == "lbl"

    def test_write_swc_bsw_runnable_mappings(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping = pkg.createSwcBswMapping("Map")
        runnable_map = SwcBswRunnableMapping()
        runnable_map.setBswEntityRef(_make_ref("/Bsw", "BSW"))
        mapping.addRunnableMapping(runnable_map)

        parent = _parent()
        writer.writeSwcBswRunnableMappings(parent, mapping)

        assert len(parent) == 1
        assert parent[0].tag == "RUNNABLE-MAPPINGS"
        assert len(parent[0]) == 1
        assert parent[0][0].tag == "SWC-BSW-RUNNABLE-MAPPING"

    def test_write_swc_bsw_runnable_mappings_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping = pkg.createSwcBswMapping("Map")

        parent = _parent()
        writer.writeSwcBswRunnableMappings(parent, mapping)
        assert len(parent) == 0

    def test_write_swc_bsw_runnable_mappings_unsupported(self, warning_writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping = pkg.createSwcBswMapping("Map")
        mapping.addRunnableMapping("not-a-mapping")

        parent = _parent()
        warning_writer.writeSwcBswRunnableMappings(parent, mapping)
        assert parent[0].tag == "RUNNABLE-MAPPINGS"
        assert len(parent[0]) == 0

    def test_write_swc_bsw_mapping(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping = pkg.createSwcBswMapping("SwcBswMap")
        mapping.setBswBehaviorRef(_make_ref("/Bsw/Beh", "BSW"))
        mapping.setSwcBehaviorRef(_make_ref("/Swc/Beh", "SWC"))
        runnable_map = SwcBswRunnableMapping()
        mapping.addRunnableMapping(runnable_map)

        parent = _parent()
        writer.writeSwcBswMapping(parent, mapping)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SWC-BSW-MAPPING"
        assert child.find("SHORT-NAME").text == "SwcBswMap"
        assert child.find("BSW-BEHAVIOR-REF").text == "/Bsw/Beh"
        assert child.find("SWC-BEHAVIOR-REF").text == "/Swc/Beh"
        assert child.find("RUNNABLE-MAPPINGS") is not None

    def test_write_swc_bsw_synchronized_mode_groups(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping = pkg.createSwcBswMapping("Map")
        mode_group = SwcBswSynchronizedModeGroupPrototype()
        mode_group.setBswModeGroupRef(_make_ref("/Bsw/ModeGroup", "BSW"))
        mode_iref = PModeGroupInAtomicSwcInstanceRef()
        mode_iref.setContextPPortRef(_make_ref("/Swc/PPort", "P"))
        mode_iref.setTargetModeGroupRef(_make_ref("/Swc/ModeGroup", "SWC"))
        mode_group.setSwcModeGroupIRef(mode_iref)
        mapping.addSynchronizedModeGroup(mode_group)

        parent = _parent()
        writer.writeSwcBswSynchronizedModeGroups(parent, mapping)

        assert len(parent) == 1
        groups = parent[0]
        assert groups.tag == "SYNCHRONIZED-MODE-GROUPS"
        prototype = groups[0]
        assert prototype.tag == "SWC-BSW-SYNCHRONIZED-MODE-GROUP-PROTOTYPE"
        assert prototype.find("BSW-MODE-GROUP-REF").text == "/Bsw/ModeGroup"
        iref = prototype.find("SWC-MODE-GROUP-IREF")
        assert iref is not None
        assert iref.find("CONTEXT-P-PORT-REF").text == "/Swc/PPort"
        assert iref.find("TARGET-MODE-GROUP-REF").text == "/Swc/ModeGroup"

    def test_write_swc_bsw_synchronized_triggers(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping = pkg.createSwcBswMapping("Map")
        trigger = SwcBswSynchronizedTrigger()
        trigger.setBswTriggerRef(_make_ref("/Bsw/Trigger", "BSW"))
        trigger_iref = PTriggerInAtomicSwcTypeInstanceRef()
        trigger_iref.setContextPPortRef(_make_ref("/Swc/PPort", "P"))
        trigger_iref.setTargetTriggerRef(_make_ref("/Swc/Trigger", "SWC"))
        trigger.setSwcTriggerIRef(trigger_iref)
        mapping.addSynchronizedTrigger(trigger)

        parent = _parent()
        writer.writeSwcBswSynchronizedTriggers(parent, mapping)

        assert len(parent) == 1
        triggers = parent[0]
        assert triggers.tag == "SYNCHRONIZED-TRIGGERS"
        sync_trigger = triggers[0]
        assert sync_trigger.tag == "SWC-BSW-SYNCHRONIZED-TRIGGER"
        assert sync_trigger.find("BSW-TRIGGER-REF").text == "/Bsw/Trigger"
        iref = sync_trigger.find("SWC-TRIGGER-IREF")
        assert iref is not None
        assert iref.find("CONTEXT-P-PORT-REF").text == "/Swc/PPort"
        assert iref.find("TARGET-TRIGGER-REF").text == "/Swc/Trigger"

    def test_write_swc_bsw_mapping_with_synchronizations(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping = pkg.createSwcBswMapping("SwcBswMap")
        mapping.addSynchronizedModeGroup(SwcBswSynchronizedModeGroupPrototype())
        mapping.addSynchronizedTrigger(SwcBswSynchronizedTrigger())

        parent = _parent()
        writer.writeSwcBswMapping(parent, mapping)

        child = parent[0]
        assert child.tag == "SWC-BSW-MAPPING"
        assert child.find("SYNCHRONIZED-MODE-GROUPS") is not None
        assert child.find("SYNCHRONIZED-TRIGGERS") is not None

    def test_write_swc_bsw_synchronized_groups_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping = pkg.createSwcBswMapping("Map")

        parent = _parent()
        writer.writeSwcBswSynchronizedModeGroups(parent, mapping)
        writer.writeSwcBswSynchronizedTriggers(parent, mapping)
        assert len(parent) == 0


class TestSwcBswMappingHeritageRoundTrip:
    """The re-parented SwcBswMapping must still round-trip its inherited and own levels."""

    def test_round_trip_populated(self):
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.CommonStructure.SwcBswMapping import SwcBswRunnableMapping
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import String
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        mapping = pkg.createSwcBswMapping("Map")
        mapping.setCategory("SWC_BSW_MAPPING")
        uuid = String()
        uuid.setValue("f73f677c-1389-4425-83f8-921d567b2ad4")
        mapping.setUuid(uuid)
        mapping.setBswBehaviorRef(_make_ref("/Bsw/Beh", "BSW-INTERNAL-BEHAVIOR"))
        mapping.setSwcBehaviorRef(_make_ref("/Swc/Beh", "SWC-INTERNAL-BEHAVIOR"))

        runnable = SwcBswRunnableMapping()
        runnable.setBswEntityRef(_make_ref("/Bsw/Ent", "BSW-SCHEDULABLE-ENTITY"))
        variation_point = VariationPoint()
        variation_point.setShortLabel(_make_literal("VP_MAP"))
        runnable.setVariationPoint(variation_point)
        mapping.addRunnableMapping(runnable)

        mode_group = SwcBswSynchronizedModeGroupPrototype()
        mode_group.setBswModeGroupRef(_make_ref("/Bsw/MG", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        mapping.addSynchronizedModeGroup(mode_group)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            reloaded = document.getARPackages()[0].getSwcBswMappings()[0]
            assert reloaded.getShortName() == "Map"
            assert reloaded.getCategory().getValue() == "SWC_BSW_MAPPING"
            assert reloaded.getUuid().getValue() == "f73f677c-1389-4425-83f8-921d567b2ad4"
            assert reloaded.getBswBehaviorRef().getValue() == "/Bsw/Beh"
            assert reloaded.getSwcBehaviorRef().getValue() == "/Swc/Beh"
            runnable_2 = reloaded.getRunnableMappings()[0]
            assert runnable_2.getBswEntityRef().getValue() == "/Bsw/Ent"
            assert runnable_2.getVariationPoint().getShortLabel().getValue() == "VP_MAP"
            assert reloaded.getSynchronizedModeGroups()[0].getBswModeGroupRef().getValue() == "/Bsw/MG"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestEngineeringObjectWriter:
    """Tests for engineering object and BSW implementation writers."""

    def test_write_engineering_object(self, writer):
        obj = AutosarEngineeringObject()
        obj.setShortLabel(_make_literal("label"))
        obj.setCategory(_make_literal("cat"))
        obj.setDomain(_make_literal("domain"))
        revision_label = RevisionLabelString()
        revision_label.setValue("1.0.0")
        obj.addRevisionLabel(revision_label)

        parent = _parent()
        writer.writeEngineeringObject(parent, obj)

        assert parent.find("SHORT-LABEL").text == "label"
        assert parent.find("CATEGORY").text == "cat"
        assert parent.find("DOMAIN").text == "domain"
        assert parent.find("REVISION-LABELS/REVISION-LABEL").text == "1.0.0"

    def test_write_engineering_object_no_fields(self, writer):
        obj = AutosarEngineeringObject()
        parent = _parent()
        writer.writeEngineeringObject(parent, obj)
        assert parent.find("SHORT-LABEL") is None
        assert parent.find("CATEGORY") is None
        assert parent.find("DOMAIN") is None
        assert parent.find("REVISION-LABELS") is None

    def test_write_autosar_engineering_object(self, writer):
        obj = AutosarEngineeringObject()
        obj.setShortLabel(_make_literal("lbl"))

        parent = _parent()
        writer.writeAutosarEngineeringObject(parent, obj)

        assert len(parent) == 1
        assert parent[0].tag == "AUTOSAR-ENGINEERING-OBJECT"
        assert parent[0].find("SHORT-LABEL").text == "lbl"

    def test_write_artifact_descriptor(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        code = Code(pkg, "Code")
        obj = AutosarEngineeringObject()
        obj.setShortLabel(_make_literal("lbl"))
        code.addArtifactDescriptor(obj)

        parent = _parent()
        writer.writeArtifactDescriptor(parent, code)

        assert len(parent) == 1
        assert parent[0].tag == "ARTIFACT-DESCRIPTORS"
        assert len(parent[0]) == 1
        assert parent[0][0].tag == "AUTOSAR-ENGINEERING-OBJECT"

    def test_write_artifact_descriptor_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        code = Code(pkg, "Code")

        parent = _parent()
        writer.writeArtifactDescriptor(parent, code)
        assert len(parent) == 0

    def test_write_artifact_descriptor_unsupported(self, warning_writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        code = Code(pkg, "Code")
        code.addArtifactDescriptor("not-an-object")

        parent = _parent()
        warning_writer.writeArtifactDescriptor(parent, code)
        assert parent[0].tag == "ARTIFACT-DESCRIPTORS"
        assert len(parent[0]) == 0

    def test_write_bsw_impl_vendor_specific_refs(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        impl = pkg.createBswImplementation("BswImpl")
        impl.addVendorSpecificModuleDefRef(_make_ref("/Vend/Mod", "BSW-MODULE-DEF"))

        parent = _parent()
        writer.writeBswImplementationVendorSpecificModuleDefRefs(parent, impl)

        assert len(parent) == 1
        assert parent[0].tag == "VENDOR-SPECIFIC-MODULE-DEF-REFS"
        ref = parent[0].find("VENDOR-SPECIFIC-MODULE-DEF-REF")
        assert ref is not None
        assert ref.text == "/Vend/Mod"

    def test_write_bsw_impl_vendor_specific_refs_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        impl = pkg.createBswImplementation("BswImpl")

        parent = _parent()
        writer.writeBswImplementationVendorSpecificModuleDefRefs(parent, impl)
        assert len(parent) == 0

    def test_write_bsw_implementation(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        impl = pkg.createBswImplementation("BswImpl")
        version = RevisionLabelString()
        version.setValue("4.0.0")
        impl.setArReleaseVersion(version)
        impl.setBehaviorRef(_make_ref("/Beh", "BSW"))
        impl.setVendorApiInfix(_make_literal("Api"))
        impl.addVendorSpecificModuleDefRef(_make_ref("/Vend/Mod", "BSW-MODULE-DEF"))
        impl.swVersion = None
        impl.vendorId = None

        parent = _parent()
        writer.writeBswImplementation(parent, impl)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "BSW-IMPLEMENTATION"
        assert child.find("SHORT-NAME").text == "BswImpl"
        assert child.find("AR-RELEASE-VERSION").text == "4.0.0"
        assert child.find("BEHAVIOR-REF").text == "/Beh"
        assert child.find("VENDOR-API-INFIX").text == "Api"
        assert child.find("VENDOR-SPECIFIC-MODULE-DEF-REFS") is not None


class TestImplementationDataTypeWriter:
    """Tests for implementation data type writer methods."""

    def test_write_abstract_impl_data_type_element(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        elem = ImplementationDataTypeElement(pkg, "Elem")

        parent = _parent()
        writer.writeAbstractImplementationDataTypeElement(parent, elem)
        assert parent.find("SHORT-NAME").text == "Elem"

    def test_write_impl_data_type_element_sub_elements(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        parent_elem = ImplementationDataTypeElement(pkg, "Parent")
        parent_elem.createImplementationDataTypeElement("Child")

        parent = _parent()
        writer.writeImplementationDataTypeElementSubElements(parent, parent_elem)

        assert len(parent) == 1
        assert parent[0].tag == "SUB-ELEMENTS"
        assert len(parent[0]) == 1
        assert parent[0][0].tag == "IMPLEMENTATION-DATA-TYPE-ELEMENT"

    def test_write_impl_data_type_element_sub_elements_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        parent_elem = ImplementationDataTypeElement(pkg, "Parent")

        parent = _parent()
        writer.writeImplementationDataTypeElementSubElements(parent, parent_elem)
        assert len(parent) == 0

    def test_write_impl_data_type_element_sub_elements_unsupported(self, warning_writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        parent_elem = ImplementationDataTypeElement(pkg, "Parent")
        parent_elem.subElements.append("not-an-element")

        parent = _parent()
        warning_writer.writeImplementationDataTypeElementSubElements(parent, parent_elem)
        assert parent[0].tag == "SUB-ELEMENTS"
        assert len(parent[0]) == 0

    def test_write_impl_data_type_element(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        elem = ImplementationDataTypeElement(pkg, "Elem")
        elem.setArraySize(_make_float(4, "4"))
        elem.setArraySizeHandling(_make_literal("ALL-INDICES-SAME-ARRAY-SIZE"))
        elem.setArraySizeSemantics(_make_literal("VARIABLE-SIZE"))
        elem.createImplementationDataTypeElement("Sub")

        parent = _parent()
        writer.writeImplementationDataTypeElement(parent, elem)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "IMPLEMENTATION-DATA-TYPE-ELEMENT"
        assert child.find("SHORT-NAME").text == "Elem"
        assert child.find("ARRAY-SIZE").text == "4"
        assert child.find("ARRAY-SIZE-HANDLING").text == "ALL-INDICES-SAME-ARRAY-SIZE"
        assert child.find("ARRAY-SIZE-SEMANTICS").text == "VARIABLE-SIZE"
        assert child.find("SUB-ELEMENTS") is not None

    def test_write_impl_data_type_sub_elements(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        data_type = pkg.createImplementationDataType("ImplType")
        data_type.createImplementationDataTypeElement("Sub")

        parent = _parent()
        writer.writeImplementationDataTypeSubElements(parent, data_type)

        assert len(parent) == 1
        assert parent[0].tag == "SUB-ELEMENTS"
        assert len(parent[0]) == 1
        assert parent[0][0].tag == "IMPLEMENTATION-DATA-TYPE-ELEMENT"

    def test_write_impl_data_type_sub_elements_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        data_type = pkg.createImplementationDataType("ImplType")

        parent = _parent()
        writer.writeImplementationDataTypeSubElements(parent, data_type)
        assert len(parent) == 0

    def test_write_impl_data_type_sub_elements_unsupported(self, warning_writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        data_type = pkg.createImplementationDataType("ImplType")
        data_type.subElements.append("not-an-element")

        parent = _parent()
        warning_writer.writeImplementationDataTypeSubElements(parent, data_type)
        assert parent[0].tag == "SUB-ELEMENTS"
        assert len(parent[0]) == 0

    def test_write_implementation_props(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        data_type = pkg.createImplementationDataType("ImplType")
        props = data_type.createSymbolProps("Sym")
        props.setSymbol(_make_literal("symbol"))

        parent = _parent()
        writer.writeImplementationProps(parent, props)

        assert parent.find("SHORT-NAME").text == "Sym"
        assert parent.find("SYMBOL").text == "symbol"

    def test_write_symbol_props(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        data_type = pkg.createImplementationDataType("ImplType")
        props = data_type.createSymbolProps("Sym")
        props.setSymbol(_make_literal("sym"))

        parent = _parent()
        writer.writeSymbolProps(parent, props)

        assert len(parent) == 1
        assert parent[0].tag == "SYMBOL-PROPS"
        assert parent[0].find("SHORT-NAME").text == "Sym"
        assert parent[0].find("SYMBOL").text == "sym"

    def test_write_symbol_props_none(self, writer):
        parent = _parent()
        writer.writeSymbolProps(parent, None)
        assert len(parent) == 0

    def test_write_impl_data_type_symbol_props(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        data_type = pkg.createImplementationDataType("ImplType")
        props = data_type.createSymbolProps("Sym")
        props.setSymbol(_make_literal("sym"))

        parent = _parent()
        writer.writeImplementationDataTypeSymbolProps(parent, data_type)

        assert len(parent) == 1
        assert parent[0].tag == "SYMBOL-PROPS"

    def test_write_impl_data_type_symbol_props_none(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        data_type = pkg.createImplementationDataType("ImplType")

        parent = _parent()
        writer.writeImplementationDataTypeSymbolProps(parent, data_type)
        assert len(parent) == 0

    def test_write_implementation_data_type(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        data_type = pkg.createImplementationDataType("ImplType")
        data_type.setDynamicArraySizeProfile(_make_literal("prof"))
        data_type.setIsStructWithOptionalElement(_make_bool(True))
        data_type.typeEmitter = _make_literal("Emitter")
        data_type.createImplementationDataTypeElement("Sub")
        props = data_type.createSymbolProps("Sym")
        props.setSymbol(_make_literal("sym"))

        parent = _parent()
        writer.writeImplementationDataType(parent, data_type)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "IMPLEMENTATION-DATA-TYPE"
        assert child.find("SHORT-NAME").text == "ImplType"
        assert child.find("DYNAMIC-ARRAY-SIZE-PROFILE").text == "prof"
        assert child.find("IS-STRUCT-WITH-OPTIONAL-ELEMENT").text == "true"
        assert child.find("TYPE-EMITTER").text == "Emitter"
        assert child.find("SYMBOL-PROPS") is not None
        assert child.find("SUB-ELEMENTS") is not None


class TestClientServerOperationWriter:
    """Tests for client/server operation writer methods."""

    def test_write_argument_data_prototype(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        op = cs_if.createOperation("Op")
        arg = op.createArgumentDataPrototype("Arg")
        arg.setDirection(_make_literal("IN"))
        arg.setServerArgumentImplPolicy(_make_literal("policy"))

        parent = _parent()
        writer.writeArgumentDataPrototype(parent, arg)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "ARGUMENT-DATA-PROTOTYPE"
        assert child.find("SHORT-NAME").text == "Arg"
        assert child.find("DIRECTION").text == "IN"
        assert child.find("SERVER-ARGUMENT-IMPL-POLICY").text == "policy"

    def test_write_cs_operation_arguments(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        op = cs_if.createOperation("Op")
        op.createArgumentDataPrototype("Arg")

        parent = _parent()
        writer.writeClientServerOperationArguments(parent, op)

        assert len(parent) == 1
        assert parent[0].tag == "ARGUMENTS"
        assert len(parent[0]) == 1
        assert parent[0][0].tag == "ARGUMENT-DATA-PROTOTYPE"

    def test_write_cs_operation_arguments_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        op = cs_if.createOperation("Op")

        parent = _parent()
        writer.writeClientServerOperationArguments(parent, op)
        assert len(parent) == 0

    def test_write_cs_operation_arguments_unsupported(self, warning_writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        op = cs_if.createOperation("Op")
        op.arguments.append("not-an-arg")

        parent = _parent()
        warning_writer.writeClientServerOperationArguments(parent, op)
        assert parent[0].tag == "ARGUMENTS"
        assert len(parent[0]) == 0

    def test_write_cs_operation_possible_error_refs(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        op = cs_if.createOperation("Op")
        op.addPossibleErrorRef(_make_ref("/Err", "APPLICATION-ERROR"))

        parent = _parent()
        writer.writeClientServerOperationPossibleErrorRefs(parent, op)

        assert len(parent) == 1
        assert parent[0].tag == "POSSIBLE-ERROR-REFS"
        ref = parent[0].find("POSSIBLE-ERROR-REF")
        assert ref is not None
        assert ref.text == "/Err"

    def test_write_cs_operation_possible_error_refs_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        op = cs_if.createOperation("Op")

        parent = _parent()
        writer.writeClientServerOperationPossibleErrorRefs(parent, op)
        assert len(parent) == 0

    def test_write_cs_operation_diag_arg_integrity(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        op = cs_if.createOperation("Op")
        arg_integrity = _make_bool("true")
        op.setDiagArgIntegrity(arg_integrity)

        parent = _parent()
        writer.writeClientServerOperation(parent, op)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "CLIENT-SERVER-OPERATION"
        assert child.find("DIAG-ARG-INTEGRITY").text == "true"

    def test_write_cs_operation_diag_arg_integrity_unset(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        op = cs_if.createOperation("Op")

        parent = _parent()
        writer.writeClientServerOperation(parent, op)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "CLIENT-SERVER-OPERATION"
        assert child.find("DIAG-ARG-INTEGRITY") is None

    def test_write_client_server_operation(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        op = cs_if.createOperation("Op")
        op.createArgumentDataPrototype("Arg")
        op.addPossibleErrorRef(_make_ref("/Err", "APPLICATION-ERROR"))

        parent = _parent()
        writer.writeClientServerOperation(parent, op)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "CLIENT-SERVER-OPERATION"
        assert child.find("SHORT-NAME").text == "Op"
        assert child.find("ARGUMENTS") is not None
        assert child.find("POSSIBLE-ERROR-REFS") is not None

    def test_write_cs_interface_operations(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        cs_if.createOperation("Op")

        parent = _parent()
        writer.writeClientServerInterfaceOperations(parent, cs_if)

        assert len(parent) == 1
        assert parent[0].tag == "OPERATIONS"
        assert len(parent[0]) == 1
        assert parent[0][0].tag == "CLIENT-SERVER-OPERATION"

    def test_write_cs_interface_operations_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")

        parent = _parent()
        writer.writeClientServerInterfaceOperations(parent, cs_if)
        assert len(parent) == 0

    def test_write_cs_interface_operations_unsupported(self, warning_writer):
        mock_if = MagicMock()
        mock_if.getOperations.return_value = ["not-an-op"]

        parent = _parent()
        warning_writer.writeClientServerInterfaceOperations(parent, mock_if)
        assert parent[0].tag == "OPERATIONS"
        assert len(parent[0]) == 0


class TestPortInterfaceWriter:
    """Tests for port interface writer methods."""

    def test_write_application_error(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        error = cs_if.createApplicationError("Err")
        error_code = Integer()
        error_code.setValue("42")
        error.setErrorCode(error_code)

        parent = _parent()
        writer.writeApplicationError(parent, error)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "APPLICATION-ERROR"
        assert child.find("SHORT-NAME").text == "Err"
        assert child.find("ERROR-CODE").text == "42"

    def test_write_application_error_no_code(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        error = cs_if.createApplicationError("Err")

        parent = _parent()
        writer.writeApplicationError(parent, error)
        assert parent[0].tag == "APPLICATION-ERROR"
        assert parent[0].find("ERROR-CODE") is None

    def test_write_possible_errors(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        cs_if.createApplicationError("Err")

        parent = _parent()
        writer.writePossibleErrors(parent, cs_if)

        assert len(parent) == 1
        assert parent[0].tag == "POSSIBLE-ERRORS"
        assert len(parent[0]) == 1
        assert parent[0][0].tag == "APPLICATION-ERROR"

    def test_write_possible_errors_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")

        parent = _parent()
        writer.writePossibleErrors(parent, cs_if)
        assert len(parent) == 0

    def test_write_possible_errors_unsupported(self, warning_writer):
        mock_if = MagicMock()
        mock_if.getPossibleErrors.return_value = ["not-an-error"]

        parent = _parent()
        warning_writer.writePossibleErrors(parent, mock_if)
        assert parent[0].tag == "POSSIBLE-ERRORS"
        assert len(parent[0]) == 0

    def test_write_port_interface(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        cs_if.setIsService(_make_bool("true"))
        cs_if.setServiceKind(_make_literal("SERVICE"))

        parent = _parent()
        writer.writePortInterface(parent, cs_if)

        assert parent.find("SHORT-NAME").text == "CsIf"
        assert parent.find("IS-SERVICE").text == "true"
        assert parent.find("SERVICE-KIND").text == "SERVICE"

    def test_write_data_interface(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        nv_if = pkg.createNvDataInterface("NvIf")

        parent = _parent()
        writer.writeDataInterface(parent, nv_if)
        assert parent.find("SHORT-NAME").text == "NvIf"

    def test_write_parameter_interface(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        param_if = pkg.createParameterInterface("ParamIf")
        parameter = param_if.createParameterDataPrototype("Parameter")

        parent = _parent()
        writer.writeParameterInterface(parent, param_if)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "PARAMETER-INTERFACE"
        assert child.find("SHORT-NAME").text == "ParamIf"
        assert child.find("PARAMETERS/PARAMETER-DATA-PROTOTYPE/SHORT-NAME").text == parameter.getShortName()

    def test_write_nv_data_interface_nv_datas(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        nv_if = pkg.createNvDataInterface("NvIf")
        nv_if.createNvData("NvBlock")

        parent = _parent()
        writer.writeNvDataInterfaceNvDatas(parent, nv_if)

        assert len(parent) == 1
        assert parent[0].tag == "NV-DATAS"
        assert len(parent[0]) == 1
        assert parent[0][0].tag == "VARIABLE-DATA-PROTOTYPE"

    def test_write_nv_data_interface_nv_datas_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        nv_if = pkg.createNvDataInterface("NvIf")

        parent = _parent()
        writer.writeNvDataInterfaceNvDatas(parent, nv_if)
        assert len(parent) == 0

    def test_write_nv_data_interface_nv_datas_unsupported(self, warning_writer):
        mock_if = MagicMock()
        mock_if.getNvDatas.return_value = ["not-a-nvdata"]

        parent = _parent()
        warning_writer.writeNvDataInterfaceNvDatas(parent, mock_if)
        assert parent[0].tag == "NV-DATAS"
        assert len(parent[0]) == 0

    def test_write_nv_data_interface(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        nv_if = pkg.createNvDataInterface("NvIf")
        nv_if.createNvData("NvBlock")

        parent = _parent()
        writer.writeNvDataInterface(parent, nv_if)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "NV-DATA-INTERFACE"
        assert child.find("SHORT-NAME").text == "NvIf"
        assert child.find("NV-DATAS") is not None
        assert child.find("NV-DATAS/VARIABLE-DATA-PROTOTYPE/SHORT-NAME").text == "NvBlock"

    def test_write_client_server_interface(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        cs_if = pkg.createClientServerInterface("CsIf")
        cs_if.createOperation("Op")
        cs_if.createApplicationError("Err")

        parent = _parent()
        writer.writeClientServerInterface(parent, cs_if)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "CLIENT-SERVER-INTERFACE"
        assert child.find("SHORT-NAME").text == "CsIf"
        assert child.find("OPERATIONS") is not None
        assert child.find("POSSIBLE-ERRORS") is not None


class TestSwComponentWriter:
    """Tests for SW component type writer methods."""

    def test_write_application_sw_component_type(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        swc = pkg.createApplicationSwComponentType("AppSwc")

        parent = _parent()
        writer.writeApplicationSwComponentType(parent, swc)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "APPLICATION-SW-COMPONENT-TYPE"
        assert child.find("SHORT-NAME").text == "AppSwc"

    def test_write_ecu_abstraction_sw_component_type(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        swc = pkg.createEcuAbstractionSwComponentType("EcuSwc")
        swc.addHardwareElementRef(_make_ref("/Hw/Ecu", "HW-DESCRIPTION-ENTITY"))

        parent = _parent()
        writer.writeEcuAbstractionSwComponentType(parent, swc)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "ECU-ABSTRACTION-SW-COMPONENT-TYPE"
        assert child.find("SHORT-NAME").text == "EcuSwc"
        assert child.find("HARDWARE-ELEMENT-REFS/HARDWARE-ELEMENT-REF").text == "/Hw/Ecu"

    def test_write_complex_device_driver_sw_component_type(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        swc = pkg.createComplexDeviceDriverSwComponentType("CddSwc")
        swc.addHardwareElementRef(_make_ref("/Hw/Cdd", "HW-DESCRIPTION-ENTITY"))

        parent = _parent()
        writer.writeComplexDeviceDriverSwComponentType(parent, swc)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "COMPLEX-DEVICE-DRIVER-SW-COMPONENT-TYPE"
        assert child.find("SHORT-NAME").text == "CddSwc"
        assert child.find("HARDWARE-ELEMENT-REFS/HARDWARE-ELEMENT-REF").text == "/Hw/Cdd"

    def test_write_sensor_actuator_sw_component_type(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        swc = pkg.createSensorActuatorSwComponentType("SensorSwc")
        swc.setSensorActuatorRef(_make_ref("/Hw/Sensor", "HW-DESCRIPTION-ENTITY"))

        parent = _parent()
        writer.writeSensorActuatorSwComponentType(parent, swc)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SENSOR-ACTUATOR-SW-COMPONENT-TYPE"
        assert child.find("SHORT-NAME").text == "SensorSwc"
        assert child.find("SENSOR-ACTUATOR-REF").text == "/Hw/Sensor"

    def test_write_sensor_actuator_sw_component_type_without_ref(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        swc = pkg.createSensorActuatorSwComponentType("SensorSwc")

        parent = _parent()
        writer.writeSensorActuatorSwComponentType(parent, swc)

        child = parent[0]
        assert child.find("SENSOR-ACTUATOR-REF") is None

    def test_write_service_proxy_sw_component_type(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        swc = pkg.createServiceProxySwComponentType("ProxySwc")

        parent = _parent()
        writer.writeServiceProxySwComponentType(parent, swc)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SERVICE-PROXY-SW-COMPONENT-TYPE"
        assert child.find("SHORT-NAME").text == "ProxySwc"

    def test_write_nv_block_sw_component_type(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        swc = pkg.createNvBlockSwComponentType("NvBlockSwc")
        swc.createBulkNvDataDescriptor("BulkDesc")
        block = swc.createNvBlockDescriptor("BlockDesc")
        block.setSupportDirtyFlag(_make_bool(True))

        parent = _parent()
        writer.writeNvBlockSwComponentType(parent, swc)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "NV-BLOCK-SW-COMPONENT-TYPE"
        assert child.find("SHORT-NAME").text == "NvBlockSwc"
        assert child.find("BULK-NV-DATA-DESCRIPTORS/BULK-NV-DATA-DESCRIPTOR/SHORT-NAME").text == "BulkDesc"
        assert child.find("NV-BLOCK-DESCRIPTORS/NV-BLOCK-DESCRIPTOR/SHORT-NAME").text == "BlockDesc"
        assert child.find("NV-BLOCK-DESCRIPTORS/NV-BLOCK-DESCRIPTOR/SUPPORT-DIRTY-FLAG").text == "true"

    def test_write_nv_block_sw_component_type_no_descriptors(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        swc = pkg.createNvBlockSwComponentType("NvBlockSwc")

        parent = _parent()
        writer.writeNvBlockSwComponentType(parent, swc)

        child = parent[0]
        assert child.find("BULK-NV-DATA-DESCRIPTORS") is None
        assert child.find("NV-BLOCK-DESCRIPTORS") is None

    def test_set_application_array_element(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        array_type = pkg.createApplicationArrayDataType("ArrType")
        elem = array_type.createApplicationArrayElement("Elem")
        elem.setArraySizeHandling(_make_literal("ALL-INDICES-SAME-ARRAY-SIZE"))
        elem.setArraySizeSemantics(_make_literal("VARIABLE-SIZE"))
        elem.setMaxNumberOfElements(_make_float(8, "8"))

        parent = _parent()
        writer.writeApplicationArrayElement(parent, elem)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "ELEMENT"
        assert child.find("SHORT-NAME").text == "Elem"
        assert child.find("ARRAY-SIZE-HANDLING").text == "ALL-INDICES-SAME-ARRAY-SIZE"
        assert child.find("ARRAY-SIZE-SEMANTICS").text == "VARIABLE-SIZE"
        assert child.find("MAX-NUMBER-OF-ELEMENTS").text == "8"

    def test_set_application_array_element_none(self, writer):
        parent = _parent()
        writer.writeApplicationArrayElement(parent, None)
        assert len(parent) == 0

    def test_write_application_array_data_type(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        array_type = pkg.createApplicationArrayDataType("ArrType")
        array_type.setDynamicArraySizeProfile(_make_literal("profile"))
        array_type.createApplicationArrayElement("Elem")

        parent = _parent()
        writer.writeApplicationArrayDataType(parent, array_type)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "APPLICATION-ARRAY-DATA-TYPE"
        assert child.find("SHORT-NAME").text == "ArrType"
        assert child.find("DYNAMIC-ARRAY-SIZE-PROFILE").text == "profile"
        assert child.find("ELEMENT") is not None


class TestSwRecordLayoutWriter:
    """Tests for SW record layout and address method writers."""

    def test_set_sw_record_layout_v(self, writer):
        layout_v = SwRecordLayoutV()
        layout_v.setShortLabel(Identifier().setValue("lbl"))
        layout_v.setCategory(AsamRecordLayoutSemantics().setValue("INDEX_INCR"))
        layout_v.setBaseTypeRef(_make_ref("/BT", "SW-BASE-TYPE"))
        layout_v.setSwGenericAxisParamTypeRef(_make_ref("/axis", "SW-GENERIC-AXIS-PARAM-TYPE"))
        layout_v.setChecksum(String().setValue("checksum"))
        layout_v.setTimestamp(DateTime().setValue("2026-12-13T00:00:00Z"))
        layout_v.setSwRecordLayoutVAxis(AxisIndexType().setValue("1"))
        layout_v.setSwRecordLayoutVFixValue(Integer().setValue("255"))
        layout_v.setSwRecordLayoutVProp(NameToken().setValue("prop"))
        layout_v.setSwRecordLayoutVIndex(NameTokens().setValue("idx"))

        parent = _parent()
        writer.setSwRecordLayoutV(parent, "SW-RECORD-LAYOUT-V", layout_v)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SW-RECORD-LAYOUT-V"
        assert child.attrib["S"] == "checksum"
        assert child.attrib["T"] == "2026-12-13T00:00:00Z"
        assert child.find("SHORT-LABEL").text == "lbl"
        assert child.find("CATEGORY").text == "INDEX_INCR"
        assert child.find("BASE-TYPE-REF").text == "/BT"
        assert child.find("SW-RECORD-LAYOUT-V-AXIS").text == "1"
        assert child.find("SW-RECORD-LAYOUT-V-FIX-VALUE").text == "255"
        assert child.find("SW-RECORD-LAYOUT-V-PROP").text == "prop"
        assert child.find("SW-RECORD-LAYOUT-V-INDEX").text == "idx"
        assert [item.tag for item in child] == [
            "SHORT-LABEL",
            "CATEGORY",
            "BASE-TYPE-REF",
            "SW-RECORD-LAYOUT-V-AXIS",
            "SW-RECORD-LAYOUT-V-PROP",
            "SW-RECORD-LAYOUT-V-INDEX",
            "SW-GENERIC-AXIS-PARAM-TYPE-REF",
            "SW-RECORD-LAYOUT-V-FIX-VALUE",
        ]

    def test_set_sw_record_layout_v_none(self, writer):
        parent = _parent()
        writer.setSwRecordLayoutV(parent, "SW-RECORD-LAYOUT-V", None)
        assert len(parent) == 0

    def test_set_child_element_optional_asam_record_layout_semantics(self, writer):
        parent = _parent()
        writer.setChildElementOptionalAsamRecordLayoutSemantics(parent, "CATEGORY", AsamRecordLayoutSemantics().setValue("INDEX_INCR"))

        assert parent.find("CATEGORY").text == "INDEX_INCR"

    def test_set_child_element_optional_asam_record_layout_semantics_none(self, writer):
        parent = _parent()
        writer.setChildElementOptionalAsamRecordLayoutSemantics(parent, "CATEGORY", None)

        assert len(parent) == 0

    def test_set_sw_record_layout_group(self, writer):
        group = SwRecordLayoutGroup()
        group.setShortLabel(_make_literal("lbl"))
        group.setCategory(_make_literal("cat"))
        group.setSwGenericAxisParamTypeRef(_make_ref("/axis", "SW-GENERIC-AXIS-PARAM-TYPE"))
        group.swRecordLayoutGroupAxis = _make_float(2, "2")
        group.swRecordLayoutGroupIndex = _make_literal("idx")
        group.swRecordLayoutGroupFrom = _make_literal("from")
        group.swRecordLayoutGroupTo = _make_literal("to")
        group.swRecordLayoutGroupStep = _make_float(3, "3")
        group.setSwRecordLayoutComponent(_make_literal("component"))
        group.swRecordLayoutGroupContentType = SwRecordLayoutGroupContent()

        parent = _parent()
        writer.setSwRecordLayoutGroup(parent, "SW-RECORD-LAYOUT-GROUP", group)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SW-RECORD-LAYOUT-GROUP"
        assert child.find("SHORT-LABEL").text == "lbl"
        assert child.find("CATEGORY").text == "cat"
        assert child.find("SW-GENERIC-AXIS-PARAM-TYPE-REF").text == "/axis"
        assert child.find("SW-RECORD-LAYOUT-GROUP-AXIS").text == "2"
        assert child.find("SW-RECORD-LAYOUT-GROUP-INDEX").text == "idx"
        assert child.find("SW-RECORD-LAYOUT-GROUP-FROM").text == "from"
        assert child.find("SW-RECORD-LAYOUT-GROUP-TO").text == "to"
        assert child.find("SW-RECORD-LAYOUT-GROUP-STEP").text == "3"
        assert child.find("SW-RECORD-LAYOUT-COMPONENT").text == "component"

    def test_set_sw_record_layout_group_none(self, writer):
        parent = _parent()
        writer.setSwRecordLayoutGroup(parent, "SW-RECORD-LAYOUT-GROUP", None)
        assert len(parent) == 0

    def test_write_sw_record_layout_group_content_type(self, writer):
        group = SwRecordLayoutGroup()
        content = SwRecordLayoutGroupContent()
        content.setSwRecordLayoutRef(_make_ref("/layouts/base", "SW-RECORD-LAYOUT"))
        sub_group = SwRecordLayoutGroup()
        sub_group.setShortLabel(_make_literal("sub"))
        sub_group.swRecordLayoutGroupContentType = SwRecordLayoutGroupContent()
        content.setSwRecordLayoutGroup(sub_group)
        layout_v = SwRecordLayoutV()
        layout_v.setShortLabel(_make_literal("v"))
        content.setSwRecordLayoutV(layout_v)
        group.swRecordLayoutGroupContentType = content

        parent = _parent()
        writer.writeSwRecordLayoutGroupSwRecordLayoutGroupContentType(parent, group)

        assert parent.find("SW-RECORD-LAYOUT-GROUP") is not None

    def test_write_sw_record_layout_group_value(self, writer):
        layout = SwRecordLayout(parent=ARPackage(AUTOSAR.getInstance(), "parent"), short_name="layout")
        group = SwRecordLayoutGroup().setShortLabel(_make_literal("group"))
        group.setSwRecordLayoutGroupContentType(SwRecordLayoutGroupContent())
        layout.setSwRecordLayoutGroup(group)
        parent = _parent()

        writer.writeSwRecordLayout(parent, layout)

        assert parent.find("SW-RECORD-LAYOUT/SW-RECORD-LAYOUT-GROUP/SHORT-LABEL").text == "group"

    def test_write_sw_record_layout(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        layout = pkg.createSwRecordLayout("Layout")
        group = SwRecordLayoutGroup()
        group.setShortLabel(_make_literal("grp"))
        group.swRecordLayoutGroupContentType = SwRecordLayoutGroupContent()
        layout.setSwRecordLayoutGroup(group)

        parent = _parent()
        writer.writeSwRecordLayout(parent, layout)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SW-RECORD-LAYOUT"
        assert child.find("SHORT-NAME").text == "Layout"
        assert child.find("SW-RECORD-LAYOUT-GROUP") is not None

    def test_write_sw_addr_method(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        method = pkg.createSwAddrMethod("Method")
        method.setMemoryAllocationKeywordPolicy(_make_literal("policy"))
        method.addOption(_make_literal("opt1"))
        method.addOption(_make_literal("opt2"))
        method.setSectionInitializationPolicy(_make_literal("init"))
        method.setSectionType(_make_literal("section"))

        parent = _parent()
        writer.writeSwAddrMethod(parent, method)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SW-ADDR-METHOD"
        assert child.find("SHORT-NAME").text == "Method"
        assert child.find("MEMORY-ALLOCATION-KEYWORD-POLICY").text == "policy"
        options = child.find("OPTIONS")
        assert options is not None
        assert len(options) == 2
        assert child.find("SECTION-INITIALIZATION-POLICY").text == "init"
        assert child.find("SECTION-TYPE").text == "section"

    def test_write_sw_addr_method_no_options(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        method = pkg.createSwAddrMethod("Method")

        parent = _parent()
        writer.writeSwAddrMethod(parent, method)

        child = parent[0]
        assert child.tag == "SW-ADDR-METHOD"
        assert child.find("OPTIONS") is None

    def test_write_trigger_interface(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        trigger_if = pkg.createTriggerInterface("TrigIf")

        parent = _parent()
        writer.writeTriggerInterface(parent, trigger_if)
        child = parent.find("TRIGGER-INTERFACE")
        assert child is not None
        assert child.find("TRIGGERS") is None

    def test_write_service_sw_component_type(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        swc = pkg.createServiceSwComponentType("SvcSwc")

        parent = _parent()
        writer.writeServiceSwComponentType(parent, swc)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SERVICE-SW-COMPONENT-TYPE"
        assert child.find("SHORT-NAME").text == "SvcSwc"


class TestDataTypeMappingWriter:
    """Tests for data type mapping set writer methods."""

    def test_write_data_type_maps(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping_set = pkg.createDataTypeMappingSet("MapSet")
        data_map = DataTypeMap()
        data_map.timestamp = None
        data_map.uuid = None
        data_map.setApplicationDataTypeRef(_make_ref("/App", "APPLICATION-DATA-TYPE"))
        data_map.setImplementationDataTypeRef(_make_ref("/Impl", "IMPLEMENTATION-DATA-TYPE"))
        mapping_set.addDataTypeMap(data_map)

        parent = _parent()
        writer.writeDataTypeMaps(parent, mapping_set)

        assert len(parent) == 1
        assert parent[0].tag == "DATA-TYPE-MAPS"
        assert len(parent[0]) == 1
        dt_map = parent[0][0]
        assert dt_map.tag == "DATA-TYPE-MAP"
        assert dt_map.find("APPLICATION-DATA-TYPE-REF").text == "/App"
        assert dt_map.find("IMPLEMENTATION-DATA-TYPE-REF").text == "/Impl"

    def test_write_data_type_maps_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping_set = pkg.createDataTypeMappingSet("MapSet")

        parent = _parent()
        writer.writeDataTypeMaps(parent, mapping_set)
        assert len(parent) == 0

    def test_write_mode_request_type_maps(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping_set = pkg.createDataTypeMappingSet("MapSet")
        mode_map = ModeRequestTypeMap()
        mode_map.setImplementationDataTypeRef(_make_ref("/Impl", "IMPLEMENTATION-DATA-TYPE"))
        mode_map.setModeGroupRef(_make_ref("/Mode", "MODE-DECLARATION-GROUP"))
        mapping_set.addModeRequestTypeMap(mode_map)

        parent = _parent()
        writer.writeModeRequestTypeMaps(parent, mapping_set)

        assert len(parent) == 1
        assert parent[0].tag == "MODE-REQUEST-TYPE-MAPS"
        assert len(parent[0]) == 1
        mr_map = parent[0][0]
        assert mr_map.tag == "MODE-REQUEST-TYPE-MAP"
        assert mr_map.find("IMPLEMENTATION-DATA-TYPE-REF").text == "/Impl"
        assert mr_map.find("MODE-GROUP-REF").text == "/Mode"

    def test_write_mode_request_type_maps_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping_set = pkg.createDataTypeMappingSet("MapSet")

        parent = _parent()
        writer.writeModeRequestTypeMaps(parent, mapping_set)
        assert len(parent) == 0

    def test_write_data_type_mapping_set(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping_set = pkg.createDataTypeMappingSet("MapSet")
        data_map = DataTypeMap()
        data_map.timestamp = None
        data_map.uuid = None
        data_map.setApplicationDataTypeRef(_make_ref("/App", "APPLICATION-DATA-TYPE"))
        mapping_set.addDataTypeMap(data_map)
        mode_map = ModeRequestTypeMap()
        mapping_set.addModeRequestTypeMap(mode_map)

        parent = _parent()
        writer.writeDataTypeMappingSet(parent, mapping_set)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "DATA-TYPE-MAPPING-SET"
        assert child.find("SHORT-NAME").text == "MapSet"
        assert child.find("DATA-TYPE-MAPS") is not None
        assert child.find("MODE-REQUEST-TYPE-MAPS") is not None

    def test_write_data_type_mapping_set_preserves_values_and_order(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping_set = pkg.createDataTypeMappingSet("MapSet")
        data_map = DataTypeMap()
        data_map.setApplicationDataTypeRef(_make_ref("/App", "APPLICATION-DATA-TYPE"))
        data_map.setImplementationDataTypeRef(_make_ref("/Impl", "IMPLEMENTATION-DATA-TYPE"))
        mapping_set.addDataTypeMap(data_map)
        mode_map = ModeRequestTypeMap()
        mode_map.setImplementationDataTypeRef(_make_ref("/ModeImpl", "IMPLEMENTATION-DATA-TYPE"))
        mode_map.setModeGroupRef(_make_ref("/Mode", "MODE-DECLARATION-GROUP"))
        mapping_set.addModeRequestTypeMap(mode_map)

        parent = _parent()
        writer.writeDataTypeMappingSet(parent, mapping_set)
        child = parent[0]

        assert child.find("DATA-TYPE-MAPS/DATA-TYPE-MAP/APPLICATION-DATA-TYPE-REF").text == "/App"
        assert child.find("DATA-TYPE-MAPS/DATA-TYPE-MAP/IMPLEMENTATION-DATA-TYPE-REF").text == "/Impl"
        assert child.find("MODE-REQUEST-TYPE-MAPS/MODE-REQUEST-TYPE-MAP/IMPLEMENTATION-DATA-TYPE-REF").text == "/ModeImpl"
        assert child.find("MODE-REQUEST-TYPE-MAPS/MODE-REQUEST-TYPE-MAP/MODE-GROUP-REF").text == "/Mode"
        assert [element.tag for element in child] == ["SHORT-NAME", "DATA-TYPE-MAPS", "MODE-REQUEST-TYPE-MAPS"]

    def test_write_data_type_mapping_set_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mapping_set = pkg.createDataTypeMappingSet("MapSet")
        parent = _parent()
        writer.writeDataTypeMappingSet(parent, mapping_set)
        assert [element.tag for element in parent[0]] == ["SHORT-NAME"]


class TestModeDeclarationWriter:
    """Tests for mode declaration and mode switch interface writers."""

    def test_set_mode_declaration(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        group = pkg.createModeDeclarationGroup("Group")
        decl = group.createModeDeclaration("Mode")
        decl.setValue(PositiveInteger().setValue("1"))

        parent = _parent()
        writer.writeModeDeclaration(parent, decl)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "MODE-DECLARATION"
        assert child.find("SHORT-NAME").text == "Mode"
        assert child.find("VALUE").text == "1"

    def test_set_mode_declaration_no_value(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        group = pkg.createModeDeclarationGroup("Group")
        decl = group.createModeDeclaration("Mode")

        parent = _parent()
        writer.writeModeDeclaration(parent, decl)
        assert parent[0].tag == "MODE-DECLARATION"
        assert parent[0].find("VALUE") is None

    def test_write_mode_declaration_group_mode_declaration(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        group = pkg.createModeDeclarationGroup("Group")
        group.createModeDeclaration("Mode1")
        group.createModeDeclaration("Mode2")

        parent = _parent()
        writer.writeModeDeclarationGroupModeDeclaration(parent, group)

        assert len(parent) == 1
        assert parent[0].tag == "MODE-DECLARATIONS"
        assert len(parent[0]) == 2
        assert parent[0][0].tag == "MODE-DECLARATION"

    def test_write_mode_declaration_group_mode_declaration_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        group = pkg.createModeDeclarationGroup("Group")

        parent = _parent()
        writer.writeModeDeclarationGroupModeDeclaration(parent, group)
        assert len(parent) == 0

    def test_write_mode_declaration_group(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        group = pkg.createModeDeclarationGroup("Group")
        group.setInitialModeRef(_make_ref("/Init", "MODE-DECLARATION"))
        group.createModeDeclaration("Mode")
        group.setOnTransitionValue(PositiveInteger().setValue("5"))

        parent = _parent()
        writer.writeModeDeclarationGroup(parent, group)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "MODE-DECLARATION-GROUP"
        assert child.find("SHORT-NAME").text == "Group"
        assert child.find("INITIAL-MODE-REF").text == "/Init"
        assert child.find("MODE-DECLARATIONS") is not None
        assert child.find("ON-TRANSITION-VALUE").text == "5"

    def test_write_mode_declaration_group_error_behaviors(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        group = pkg.createModeDeclarationGroup("Group")
        manager_behavior = ModeErrorBehavior()
        manager_behavior.setDefaultModeRef(_make_ref("/Group/ErrorMode", "MODE-DECLARATION"))
        manager_behavior.setErrorReactionPolicy(ModeErrorReactionPolicyEnum().setValue(ModeErrorReactionPolicyEnum.DEFAULT_MODE))
        group.setModeManagerErrorBehavior(manager_behavior)
        user_behavior = ModeErrorBehavior()
        user_behavior.setErrorReactionPolicy(ModeErrorReactionPolicyEnum().setValue(ModeErrorReactionPolicyEnum.LAST_MODE))
        group.setModeUserErrorBehavior(user_behavior)

        parent = _parent()
        writer.writeModeDeclarationGroup(parent, group)

        child = parent[0]
        manager_el = child.find("MODE-MANAGER-ERROR-BEHAVIOR")
        assert manager_el is not None
        assert manager_el.find("DEFAULT-MODE-REF").text == "/Group/ErrorMode"
        assert manager_el.find("ERROR-REACTION-POLICY").text == "DEFAULT-MODE"
        user_el = child.find("MODE-USER-ERROR-BEHAVIOR")
        assert user_el is not None
        assert user_el.find("DEFAULT-MODE-REF") is None
        assert user_el.find("ERROR-REACTION-POLICY").text == "LAST-MODE"

    def test_write_mode_declaration_group_error_behaviors_none(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        group = pkg.createModeDeclarationGroup("Group")

        parent = _parent()
        writer.writeModeDeclarationGroup(parent, group)

        child = parent[0]
        assert child.find("MODE-MANAGER-ERROR-BEHAVIOR") is None
        assert child.find("MODE-USER-ERROR-BEHAVIOR") is None

    def test_write_mode_declaration_group_mode_transitions(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        group = pkg.createModeDeclarationGroup("Group")
        group.createModeDeclaration("Mode1")
        group.createModeDeclaration("Mode2")
        transition = group.createModeTransition("Transition1")
        transition.setEnteredModeRef(_make_ref("/Group/Mode2", "MODE-DECLARATION"))
        transition.setExitedModeRef(_make_ref("/Group/Mode1", "MODE-DECLARATION"))

        parent = _parent()
        writer.writeModeDeclarationGroup(parent, group)

        child = parent[0]
        transitions_el = child.find("MODE-TRANSITIONS")
        assert transitions_el is not None
        assert len(transitions_el) == 1
        assert transitions_el[0].tag == "MODE-TRANSITION"
        assert transitions_el[0].find("SHORT-NAME").text == "Transition1"
        assert transitions_el[0].find("ENTERED-MODE-REF").text == "/Group/Mode2"
        assert transitions_el[0].find("EXITED-MODE-REF").text == "/Group/Mode1"

    def test_write_mode_declaration_group_mode_transitions_none(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        group = pkg.createModeDeclarationGroup("Group")

        parent = _parent()
        writer.writeModeDeclarationGroup(parent, group)

        child = parent[0]
        assert child.find("MODE-TRANSITIONS") is None

    def test_write_mode_switch_interface_mode_group(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mode_if = pkg.createModeSwitchInterface("ModeIf")
        mode_group = mode_if.createModeGroup("ModeGroup")
        mode_group.setTypeTRef(_make_ref("/ModeGrp", "MODE-DECLARATION-GROUP"))
        mode_group.setSwCalibrationAccess(SwCalibrationAccessEnum().setValue(SwCalibrationAccessEnum.READ_ONLY))

        parent = _parent()
        writer.writeModeSwitchInterfaceModeGroup(parent, mode_if)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "MODE-GROUP"
        assert child.find("SHORT-NAME").text == "ModeGroup"
        assert child.find("TYPE-TREF").text == "/ModeGrp"
        assert child.find("SW-CALIBRATION-ACCESS").text == "READ-ONLY"

    def test_write_mode_switch_interface_mode_group_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mode_if = pkg.createModeSwitchInterface("ModeIf")

        parent = _parent()
        writer.writeModeSwitchInterfaceModeGroup(parent, mode_if)
        assert len(parent) == 0

    def test_write_mode_switch_interface(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        mode_if = pkg.createModeSwitchInterface("ModeIf")
        mode_group = mode_if.createModeGroup("ModeGroup")
        mode_group.setTypeTRef(None)

        parent = _parent()
        writer.writeModeSwitchInterface(parent, mode_if)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "MODE-SWITCH-INTERFACE"
        assert child.find("SHORT-NAME").text == "ModeIf"
        assert child.find("MODE-GROUP") is not None


class TestTimingWriter:
    """Tests for timing and execution order constraint writers."""

    def test_set_eoc_executable_entity_ref_successor_refs(self, writer):
        refs = [
            _make_ref("/Succ1", "RUNNABLE-ENTITY"),
            _make_ref("/Succ2", "RUNNABLE-ENTITY"),
        ]

        parent = _parent()
        writer.setEOCExecutableEntityRefSuccessorRefs(parent, refs)

        assert len(parent) == 1
        assert parent[0].tag == "SUCCESSOR-REFS"
        assert len(parent[0]) == 2
        assert parent[0][0].tag == "SUCCESSOR-REF"
        assert parent[0][0].text == "/Succ1"

    def test_set_eoc_executable_entity_ref_successor_refs_empty(self, writer):
        parent = _parent()
        writer.setEOCExecutableEntityRefSuccessorRefs(parent, [])
        assert len(parent) == 0

    def test_write_eoc_executable_entity_ref(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        timing = pkg.createSwcTiming("Timing")
        constraint = timing.createExecutionOrderConstraint("Eoc")
        entity_ref = constraint.createEOCExecutableEntityRef("Entity")
        entity_ref.addSuccessorRef(_make_ref("/Succ", "RUNNABLE-ENTITY"))

        parent = _parent()
        writer.writeEOCExecutableEntityRef(parent, entity_ref)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "EOC-EXECUTABLE-ENTITY-REF"
        assert child.find("SHORT-NAME").text == "Entity"
        assert child.find("SUCCESSOR-REFS") is not None

    def test_write_execution_order_constraint_ordered_element(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        timing = pkg.createSwcTiming("Timing")
        constraint = timing.createExecutionOrderConstraint("Eoc")
        constraint.createEOCExecutableEntityRef("Entity")

        parent = _parent()
        writer.writeExecutionOrderConstraintOrderedElement(parent, constraint)

        assert len(parent) == 1
        assert parent[0].tag == "ORDERED-ELEMENTS"
        assert len(parent[0]) == 1
        assert parent[0][0].tag == "EOC-EXECUTABLE-ENTITY-REF"

    def test_write_eoc_ordered_element_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        timing = pkg.createSwcTiming("Timing")
        constraint = timing.createExecutionOrderConstraint("Eoc")

        parent = _parent()
        writer.writeExecutionOrderConstraintOrderedElement(parent, constraint)
        assert len(parent) == 0

    def test_write_eoc_ordered_element_unsupported(self, warning_writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        timing = pkg.createSwcTiming("Timing")
        constraint = timing.createExecutionOrderConstraint("Eoc")
        constraint.orderedElements.append("not-an-entity")

        parent = _parent()
        warning_writer.writeExecutionOrderConstraintOrderedElement(parent, constraint)
        assert parent[0].tag == "ORDERED-ELEMENTS"
        assert len(parent[0]) == 0

    def test_write_execution_order_constraint(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        timing = pkg.createSwcTiming("Timing")
        constraint = timing.createExecutionOrderConstraint("Eoc")
        constraint.createEOCExecutableEntityRef("Entity")

        parent = _parent()
        writer.writeExecutionOrderConstraint(parent, constraint)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "EXECUTION-ORDER-CONSTRAINT"
        assert child.find("SHORT-NAME").text == "Eoc"
        assert child.find("ORDERED-ELEMENTS") is not None

    def test_write_timing_extension(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        timing = pkg.createSwcTiming("Timing")
        timing.createExecutionOrderConstraint("Eoc")

        parent = _parent()
        writer.writeTimingExtension(parent, timing)

        assert len(parent) == 1
        assert parent[0].tag == "TIMING-REQUIREMENTS"
        assert len(parent[0]) == 1
        assert parent[0][0].tag == "EXECUTION-ORDER-CONSTRAINT"

    def test_write_timing_extension_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        timing = pkg.createSwcTiming("Timing")

        parent = _parent()
        writer.writeTimingExtension(parent, timing)
        assert len(parent) == 0

    def test_write_timing_extension_unsupported_constraint(self, warning_writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        timing = pkg.createSwcTiming("Timing")
        timing.timingRequirements.append("not-a-constraint")

        parent = _parent()
        warning_writer.writeTimingExtension(parent, timing)
        assert parent[0].tag == "TIMING-REQUIREMENTS"
        assert len(parent[0]) == 0

    def test_write_swc_timing(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Pkg")
        timing = pkg.createSwcTiming("SwcTiming")
        timing.createExecutionOrderConstraint("Eoc")

        parent = _parent()
        writer.writeSwcTiming(parent, timing)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SWC-TIMING"
        assert child.find("SHORT-NAME").text == "SwcTiming"
        assert child.find("TIMING-REQUIREMENTS") is not None


class TestSensorActuatorSwComponentTypeRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of a SensorActuatorSwComponentType with a sensor actuator ref (Table 10.1)."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import SensorActuatorSwComponentType
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        swc = pkg.createSensorActuatorSwComponentType("SensorSwc")
        swc.setSensorActuatorRef(_make_ref("/HwTypes/Sensor", "HW-DESCRIPTION-ENTITY"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            swc_2 = package.getSensorActuatorSwComponentType()[0]
            assert isinstance(swc_2, SensorActuatorSwComponentType)
            assert swc_2.getShortName() == "SensorSwc"
            ref = swc_2.getSensorActuatorRef()
            assert ref is not None
            assert ref.getValue() == "/HwTypes/Sensor"
            assert ref.getDest() == "HW-DESCRIPTION-ENTITY"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a SensorActuatorSwComponentType without a sensor actuator ref round-trips without the element."""
        import os
        import tempfile

        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        pkg.createSensorActuatorSwComponentType("SensorSwc")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            swc_element = next(e for e in saved.iter() if e.tag.endswith("SENSOR-ACTUATOR-SW-COMPONENT-TYPE"))
            assert all(not c.tag.endswith("SENSOR-ACTUATOR-REF") for c in swc_element)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            swc_2 = package.getSensorActuatorSwComponentType()[0]
            assert swc_2.getSensorActuatorRef() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestEcuAbstractionSwComponentTypeRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of an EcuAbstractionSwComponentType with hardware element refs (Table 10.2)."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import EcuAbstractionSwComponentType
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        swc = pkg.createEcuAbstractionSwComponentType("EcuSwc")
        swc.addHardwareElementRef(_make_ref("/Hw/Ecu/Led", "HW-DESCRIPTION-ENTITY"))
        swc.addHardwareElementRef(_make_ref("/Hw/Ecu/Sensor", "HW-DESCRIPTION-ENTITY"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            swc_2 = next(s for s in package.getSwComponentTypes() if isinstance(s, EcuAbstractionSwComponentType))
            assert isinstance(swc_2, EcuAbstractionSwComponentType)
            assert swc_2.getShortName() == "EcuSwc"
            refs = swc_2.getHardwareElementRefs()
            assert len(refs) == 2
            assert refs[0].getValue() == "/Hw/Ecu/Led"
            assert refs[0].getDest() == "HW-DESCRIPTION-ENTITY"
            assert refs[1].getValue() == "/Hw/Ecu/Sensor"
            assert refs[1].getDest() == "HW-DESCRIPTION-ENTITY"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that an EcuAbstractionSwComponentType without hardware element refs round-trips without the wrapper element."""
        import os
        import tempfile

        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        pkg.createEcuAbstractionSwComponentType("EcuSwc")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            swc_element = next(e for e in saved.iter() if e.tag.endswith("ECU-ABSTRACTION-SW-COMPONENT-TYPE"))
            assert all(not c.tag.endswith("HARDWARE-ELEMENT-REFS") for c in swc_element)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            swc_2 = package.getSwComponentTypes()[0]
            assert swc_2.getHardwareElementRefs() == []
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestComplexDeviceDriverSwComponentTypeRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of a ComplexDeviceDriverSwComponentType with hardware element refs (Table 10.3)."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import ComplexDeviceDriverSwComponentType
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        swc = pkg.createComplexDeviceDriverSwComponentType("CddSwc")
        swc.addHardwareElementRef(_make_ref("/Hw/Cdd/Led", "HW-DESCRIPTION-ENTITY"))
        swc.addHardwareElementRef(_make_ref("/Hw/Cdd/Sensor", "HW-DESCRIPTION-ENTITY"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            swc_2 = next(s for s in package.getSwComponentTypes() if isinstance(s, ComplexDeviceDriverSwComponentType))
            assert isinstance(swc_2, ComplexDeviceDriverSwComponentType)
            assert swc_2.getShortName() == "CddSwc"
            refs = swc_2.getHardwareElementRefs()
            assert len(refs) == 2
            assert refs[0].getValue() == "/Hw/Cdd/Led"
            assert refs[0].getDest() == "HW-DESCRIPTION-ENTITY"
            assert refs[1].getValue() == "/Hw/Cdd/Sensor"
            assert refs[1].getDest() == "HW-DESCRIPTION-ENTITY"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a ComplexDeviceDriverSwComponentType without hardware element refs round-trips without the wrapper element."""
        import os
        import tempfile

        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        pkg.createComplexDeviceDriverSwComponentType("CddSwc")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            swc_element = next(e for e in saved.iter() if e.tag.endswith("COMPLEX-DEVICE-DRIVER-SW-COMPONENT-TYPE"))
            assert all(not c.tag.endswith("HARDWARE-ELEMENT-REFS") for c in swc_element)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            swc_2 = package.getSwComponentTypes()[0]
            assert swc_2.getHardwareElementRefs() == []
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestServiceSwComponentTypeRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of a ServiceSwComponentType with an inherited port (Table 11.2 — no own attributes)."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import ServiceSwComponentType
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        swc = pkg.createServiceSwComponentType("SvcSwc")
        swc.createRPortPrototype("ModeRequest")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            swc_2 = next(s for s in package.getSwComponentTypes() if isinstance(s, ServiceSwComponentType))
            assert isinstance(swc_2, ServiceSwComponentType)
            assert swc_2.getShortName() == "SvcSwc"
            assert [p.shortName for p in swc_2.getPorts()] == ["ModeRequest"]
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a bare ServiceSwComponentType round-trips without the PORTS wrapper."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import ServiceSwComponentType
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        pkg.createServiceSwComponentType("SvcSwc")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            swc_element = next(e for e in saved.iter() if e.tag.endswith("SERVICE-SW-COMPONENT-TYPE"))
            assert all(not c.tag.endswith("PORTS") for c in swc_element)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            swc_2 = package.getSwComponentTypes()[0]
            assert isinstance(swc_2, ServiceSwComponentType)
            assert swc_2.getPorts() == []
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestNvBlockSwComponentTypeRoundTrip:
    def test_round_trip_populated(self):
        """Test set -> save -> reload of a NvBlockSwComponentType with bulk and nv block descriptors (Table 11.4)."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import NvBlockSwComponentType
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        swc = pkg.createNvBlockSwComponentType("NvSwc")
        bulk1 = swc.createBulkNvDataDescriptor("Bulk1")
        bulk1.createBulkNvBlock("BulkBlock1")
        swc.createBulkNvDataDescriptor("Bulk2")
        swc.createNvBlockDescriptor("Nv1")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            swc_2 = next(s for s in package.getSwComponentTypes() if isinstance(s, NvBlockSwComponentType))
            assert isinstance(swc_2, NvBlockSwComponentType)
            assert swc_2.getShortName() == "NvSwc"
            bulk_descriptors = swc_2.getBulkNvDataDescriptors()
            assert [d.shortName for d in bulk_descriptors] == ["Bulk1", "Bulk2"]
            assert bulk_descriptors[0].getBulkNvBlock() is not None
            assert bulk_descriptors[0].getBulkNvBlock().shortName == "BulkBlock1"
            assert [d.shortName for d in swc_2.getNvBlockDescriptors()] == ["Nv1"]
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_empty(self):
        """Test that a bare NvBlockSwComponentType round-trips without the descriptor wrapper elements."""
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import NvBlockSwComponentType
        from armodel.parser.arxml_parser import ARXMLParser

        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        pkg = document.createARPackage("Pkg")
        pkg.createNvBlockSwComponentType("NvSwc")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)
            with open(file_path, "r", encoding="utf-8") as f:
                saved = ET.parse(f).getroot()
            swc_element = next(e for e in saved.iter() if e.tag.endswith("NV-BLOCK-SW-COMPONENT-TYPE"))
            assert all(not c.tag.endswith("BULK-NV-DATA-DESCRIPTORS") for c in swc_element)
            assert all(not c.tag.endswith("NV-BLOCK-DESCRIPTORS") for c in swc_element)
            document.clear()
            document.setARRelease("R23-11")
            ARXMLParser().load(file_path, document)
            package = document.getARPackages()[0]
            swc_2 = package.getSwComponentTypes()[0]
            assert isinstance(swc_2, NvBlockSwComponentType)
            assert swc_2.getBulkNvDataDescriptors() == []
            assert swc_2.getNvBlockDescriptors() == []
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
