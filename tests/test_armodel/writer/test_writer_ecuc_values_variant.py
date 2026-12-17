"""Tests for writer ECUC values and variant handling methods."""

import os
import tempfile
import xml.etree.cElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import (
    BooleanValue,
    ConfigReferenceValue,
    Container,
    EcucAddInfoParamValue,
    EcucContainerValue,
    EcucInstanceReferenceValue,
    EcucNumericalParamValue,
    EcucReferenceValue,
    EcucTextualParamValue,
    EcucValueCollection,
    EnumerationValue,
    FloatValue,
    FunctionNameValue,
    InstanceReferenceValue,
    IntegerValue,
    LinkerSymbolValue,
    ModuleConfiguration,
    ParameterValue,
    ReferenceValue,
    StringValue,
)
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import ConfigurationVariant
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.AnyInstanceRef import (  # noqa E501
    AnyInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (  # noqa E501
    ARLiteral,
    Boolean,
    DateTime,
    Float,
    Numerical,
    RefType,
    RevisionLabelString,
    String,
    UnlimitedInteger,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import (  # noqa E501
    SwSystemconstValue,
)
from armodel.models.M2.MSR.DataDictionary.CalibrationParameter import (
    SwCalprmAxisSet,
)
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import (
    SwDataDefProps,
)
from armodel.models.M2.MSR.Documentation.Annotation import Annotation
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.arxml_writer import ARXMLWriter

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def writer():
    AUTOSAR.getInstance().new()
    return ARXMLWriter()


def _parent():
    return ET.Element("PARENT")


def _ref(value, dest=None):
    ref = RefType()
    ref.setValue(value)
    if dest is not None:
        ref.setDest(dest)
    return ref


def _literal(value):
    lit = ARLiteral()
    lit.setValue(value)
    return lit


def _numerical(value):
    n = Numerical()
    n.setValue(str(value))
    return n


def _make_collection():
    pkg = AUTOSAR.getInstance().createARPackage("Pkg")
    return pkg.createEcucValueCollection("Col")


def _make_module_config():
    pkg = AUTOSAR.getInstance().createARPackage("Pkg")
    return pkg.createEcucModuleConfigurationValues("mcv")


def _make_container():
    mcv = _make_module_config()
    return mcv.createContainer("cv")


def _make_value_set():
    pkg = AUTOSAR.getInstance().createARPackage("Pkg")
    return pkg.createSwSystemconstantValueSet("vss")


def _make_variant():
    pkg = AUTOSAR.getInstance().createARPackage("Pkg")
    return pkg.createPredefinedVariant("pv")


def _make_systemconst():
    pkg = AUTOSAR.getInstance().createARPackage("Pkg")
    return pkg.createSwSystemConst("sc")


class TestWriterEcucValueCollectionEcucValues:
    def test_with_refs(self, writer):
        collection = _make_collection()
        collection.addEcucValueRef(_ref("/v1", "ECUC-MODULE-CONFIGURATION-VALUES"))
        collection.addEcucValueRef(_ref("/v2", "ECUC-MODULE-CONFIGURATION-VALUES"))
        parent = _parent()
        writer.writeEcucValueCollectionEcucValues(parent, collection)
        assert parent[0].tag == "ECUC-VALUES"
        conds = parent[0].findall("ECUC-MODULE-CONFIGURATION-VALUES-REF-CONDITIONAL")
        assert len(conds) == 2
        ref_el = conds[0].find("ECUC-MODULE-CONFIGURATION-VALUES-REF")
        assert ref_el is not None

    def test_empty(self, writer):
        collection = _make_collection()
        parent = _parent()
        writer.writeEcucValueCollectionEcucValues(parent, collection)
        assert len(parent) == 0


class TestWriterEcucValueCollection:
    def test_full(self, writer):
        collection = _make_collection()
        collection.setEcuExtractRef(_ref("/ee", "ECU-EXTRACT"))
        collection.addEcucValueRef(_ref("/v", "ECUC-MODULE-CONFIGURATION-VALUES"))
        parent = _parent()
        writer.writeEcucValueCollection(parent, collection)
        assert parent[0].tag == "ECUC-VALUE-COLLECTION"
        assert parent[0].find("SHORT-NAME").text == "Col"
        assert parent[0].find("ECU-EXTRACT-REF") is not None
        assert parent[0].find("ECUC-VALUES") is not None

    def test_minimal(self, writer):
        collection = _make_collection()
        parent = _parent()
        writer.writeEcucValueCollection(parent, collection)
        assert parent[0].tag == "ECUC-VALUE-COLLECTION"
        assert parent[0].find("ECU-EXTRACT-REF") is None
        assert parent[0].find("ECUC-VALUES") is None

    def test_round_trip(self):
        """
        Write an ARPackage holding an EcucValueCollection, reparse it, and assert
        the field values survive (Table 2.45; ARPackage.element aggregation).
        """
        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        pkg = document.createARPackage("Pkg")
        collection = pkg.createEcucValueCollection("Col")
        collection.setEcuExtractRef(_ref("/System/Extract", "SYSTEM"))
        collection.addEcucValueRef(_ref("/mcv/Rte", "ECUC-MODULE-CONFIGURATION-VALUES"))
        collection.addEcucValueRef(_ref("/mcv/Os", "ECUC-MODULE-CONFIGURATION-VALUES"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriter().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            pkg_2 = document_2.getARPackages()[0]
            collection_2 = pkg_2.getReferrableElement("Col", EcucValueCollection)
            assert collection_2 is not None
            assert collection_2.getShortName() == "Col"
            assert collection_2.getEcuExtractRef() is not None
            assert collection_2.getEcuExtractRef().getValue() == "/System/Extract"
            refs_2 = collection_2.getEcucValueRefs()
            assert len(refs_2) == 2
            assert refs_2[0].getValue() == "/mcv/Rte"
            assert refs_2[1].getValue() == "/mcv/Os"
        finally:
            os.remove(file_path)
            document.clear()


class TestWriterEcucContainerValueSubContainers:
    def test_with_sub_containers(self, writer):
        container = _make_container()
        container.createSubContainer("sub1")
        container.createSubContainer("sub2")
        parent = _parent()
        writer.writeEcucContainerValueSubContainers(parent, container)
        assert parent[0].tag == "SUB-CONTAINERS"
        subs = parent[0].findall("ECUC-CONTAINER-VALUE")
        assert len(subs) == 2

    def test_empty(self, writer):
        container = _make_container()
        parent = _parent()
        writer.writeEcucContainerValueSubContainers(parent, container)
        assert len(parent) == 0


class TestWriterEcucParameterValue:
    def test_with_textual_param_value(self, writer):
        param = EcucTextualParamValue()
        param.setDefinitionRef(_ref("/d", "ECUC-PARAMETER-DEF"))
        parent = _parent()
        writer.writeEcucParameterValue(parent, param)
        assert parent.find("DEFINITION-REF") is not None

    def test_with_numerical_param_value(self, writer):
        param = EcucNumericalParamValue()
        param.setDefinitionRef(_ref("/d", "ECUC-PARAMETER-DEF"))
        parent = _parent()
        writer.writeEcucParameterValue(parent, param)
        assert parent.find("DEFINITION-REF") is not None

    def test_with_annotations(self, writer):
        param = EcucTextualParamValue()
        param.addAnnotation(Annotation())
        parent = _parent()
        writer.writeEcucParameterValue(parent, param)
        assert parent.find("ANNOTATIONS/ANNOTATION") is not None

    def test_with_index(self, writer):
        param = EcucNumericalParamValue()
        param.setIndex(_numerical(4))
        parent = _parent()
        writer.writeEcucParameterValue(parent, param)
        assert parent.find("INDEX") is not None
        assert parent.find("INDEX").text == "4"

    def test_with_is_auto_value(self, writer):
        param = EcucNumericalParamValue()
        param.setIsAutoValue(Boolean().setValue(True))
        parent = _parent()
        writer.writeEcucParameterValue(parent, param)
        is_auto_value = parent.find("IS-AUTO-VALUE")
        assert is_auto_value is not None
        assert is_auto_value.text == "true"

    def test_emission_order_and_values(self, writer):
        from armodel.models.M2.MSR.Documentation.Annotation import Annotation

        param = EcucTextualParamValue()
        param.setDefinitionRef(_ref("/d", "ECUC-PARAMETER-DEF"))
        param.setIndex(_numerical(1))
        param.addAnnotation(Annotation())
        param.setIsAutoValue(Boolean().setValue(False))
        parent = _parent()
        writer.writeEcucParameterValue(parent, param)
        assert [c.tag for c in parent] == ["INDEX", "DEFINITION-REF", "ANNOTATIONS", "IS-AUTO-VALUE"]
        definition_ref = parent.find("DEFINITION-REF")
        assert definition_ref.text == "/d"
        index = parent.find("INDEX")
        assert index.text == "1"
        annotations = parent.find("ANNOTATIONS")
        assert annotations.findall("ANNOTATION") is not None
        is_auto_value = parent.find("IS-AUTO-VALUE")
        assert is_auto_value.text == "false"

    def test_minimal(self, writer):
        param = EcucTextualParamValue()
        parent = _parent()
        writer.writeEcucParameterValue(parent, param)
        assert parent.find("DEFINITION-REF") is None
        assert parent.find("ANNOTATIONS") is None
        assert parent.find("INDEX") is None
        assert parent.find("IS-AUTO-VALUE") is None


class TestWriterSetEcucTextualParamValue:
    def test_writes_verbatim_string_value(self, writer):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import VerbatimString

        param = EcucTextualParamValue()
        param.setDefinitionRef(_ref("/d", "ECUC-STRING-PARAM-DEF"))
        param.setValue(VerbatimString().setValue("NVM_BLOCK_NATIVE"))
        parent = _parent()
        writer.writeEcucTextualParamValue(parent, param)
        child = parent.find("ECUC-TEXTUAL-PARAM-VALUE")
        assert child is not None
        assert child.find("DEFINITION-REF").text == "/d"
        assert child.find("VALUE").text == "NVM_BLOCK_NATIVE"

    def test_minimal_writes_no_value(self, writer):
        param = EcucTextualParamValue()
        parent = _parent()
        writer.writeEcucTextualParamValue(parent, param)
        child = parent.find("ECUC-TEXTUAL-PARAM-VALUE")
        assert child is not None
        assert child.find("VALUE") is None


class TestWriterSetEcucNumericalParamValue:
    def test_writes_numerical_value(self, writer):
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Numerical

        param = EcucNumericalParamValue()
        param.setDefinitionRef(_ref("/d", "ECUC-FLOAT-PARAM-DEF"))
        param.setValue(Numerical().setValue("74.8"))
        parent = _parent()
        writer.writeEcucNumericalParamValue(parent, param)
        child = parent.find("ECUC-NUMERICAL-PARAM-VALUE")
        assert child is not None
        assert child.find("DEFINITION-REF").text == "/d"
        assert child.find("VALUE").text == "74.8"

    def test_minimal_writes_no_value(self, writer):
        param = EcucNumericalParamValue()
        parent = _parent()
        writer.writeEcucNumericalParamValue(parent, param)
        child = parent.find("ECUC-NUMERICAL-PARAM-VALUE")
        assert child is not None
        assert child.find("VALUE") is None


class TestWriterSetEcucAddInfoParamValue:
    def test_writes_documentation_block_value(self, writer):
        from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
        from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LLongName
        from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultiLanguageParagraph

        block = DocumentationBlock()
        para = MultiLanguageParagraph()
        l1 = LLongName()
        l1.l = "en"
        l1.value = "Description of the Dtc 0815."
        para.addL1(l1)
        block.addP(para)
        param = EcucAddInfoParamValue()
        param.setDefinitionRef(_ref("/d", "ECUC-ADD-INFO-PARAM-DEF"))
        param.setValue(block)
        parent = _parent()
        writer.writeEcucAddInfoParamValue(parent, param)
        child = parent.find("ECUC-ADD-INFO-PARAM-VALUE")
        assert child is not None
        assert child.find("DEFINITION-REF").text == "/d"
        p = child.find("VALUE/P")
        assert p is not None
        l_1 = p.find("L-1")
        assert l_1 is not None
        assert l_1.attrib["L"] == "en"
        assert l_1.text == "Description of the Dtc 0815."

    def test_minimal_writes_no_value(self, writer):
        param = EcucAddInfoParamValue()
        parent = _parent()
        writer.writeEcucAddInfoParamValue(parent, param)
        child = parent.find("ECUC-ADD-INFO-PARAM-VALUE")
        assert child is not None
        assert child.find("VALUE") is None


class TestWriterEcucContainerValueParameterValues:
    def test_dispatches_textual_and_numerical(self, writer):
        container = _make_container()
        textual = EcucTextualParamValue()
        textual.setValue(_literal("txt"))
        textual.setDefinitionRef(_ref("/d1", "ECUC-PARAMETER-DEF"))
        container.addParameterValue(textual)
        numerical = EcucNumericalParamValue()
        numerical.setValue(_numerical(42))
        numerical.setDefinitionRef(_ref("/d2", "ECUC-PARAMETER-DEF"))
        container.addParameterValue(numerical)
        parent = _parent()
        writer.writeEcucContainerValueParameterValues(parent, container)
        assert parent[0].tag == "PARAMETER-VALUES"
        tags = {c.tag for c in parent[0]}
        assert "ECUC-TEXTUAL-PARAM-VALUE" in tags
        assert "ECUC-NUMERICAL-PARAM-VALUE" in tags

    def test_dispatches_add_info_param_value(self, writer):
        from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock

        container = _make_container()
        add_info = EcucAddInfoParamValue()
        add_info.setValue(DocumentationBlock())
        add_info.setDefinitionRef(_ref("/d3", "ECUC-PARAMETER-DEF"))
        container.addParameterValue(add_info)
        parent = _parent()
        writer.writeEcucContainerValueParameterValues(parent, container)
        assert parent[0].tag == "PARAMETER-VALUES"
        tags = {c.tag for c in parent[0]}
        assert "ECUC-ADD-INFO-PARAM-VALUE" in tags

    def test_empty(self, writer):
        container = _make_container()
        parent = _parent()
        writer.writeEcucContainerValueParameterValues(parent, container)
        assert len(parent) == 0


class TestWriterEcucAbstractReferenceValue:
    def test_with_reference_value(self, writer):
        ref_val = EcucReferenceValue()
        ref_val.setDefinitionRef(_ref("/d", "ECUC-REFERENCE-DEF"))
        parent = _parent()
        writer.writeEcucAbstractReferenceValue(parent, ref_val)
        assert parent.find("DEFINITION-REF") is not None

    def test_with_instance_reference_value(self, writer):
        ref_val = EcucInstanceReferenceValue()
        ref_val.setDefinitionRef(_ref("/d", "ECUC-REFERENCE-DEF"))
        parent = _parent()
        writer.writeEcucAbstractReferenceValue(parent, ref_val)
        assert parent.find("DEFINITION-REF") is not None

    def test_with_annotations(self, writer):
        ref_val = EcucReferenceValue()
        ref_val.addAnnotation(Annotation())
        parent = _parent()
        writer.writeEcucAbstractReferenceValue(parent, ref_val)
        assert parent.find("ANNOTATIONS/ANNOTATION") is not None

    def test_minimal(self, writer):
        ref_val = EcucReferenceValue()
        parent = _parent()
        writer.writeEcucAbstractReferenceValue(parent, ref_val)
        assert parent.find("DEFINITION-REF") is None
        assert parent.find("ANNOTATIONS") is None

    def test_writes_all_table_2_53_fields_in_spec_order(self, writer):
        ref_val = EcucReferenceValue()
        ref_val.setDefinitionRef(_ref("/d", "ECUC-REFERENCE-DEF"))
        ref_val.setIndex(_numerical(3))
        ref_val.addAnnotation(Annotation())
        ref_val.setIsAutoValue(Boolean().setValue(True))
        parent = _parent()
        writer.writeEcucAbstractReferenceValue(parent, ref_val)
        assert [child.tag for child in parent] == ["INDEX", "DEFINITION-REF", "ANNOTATIONS", "IS-AUTO-VALUE"]
        assert parent.find("DEFINITION-REF").text == "/d"
        assert parent.find("INDEX").text == "3"
        assert parent.find("ANNOTATIONS/ANNOTATION") is not None
        assert parent.find("IS-AUTO-VALUE").text == "true"

    def test_omits_all_unset_optional_fields(self, writer):
        ref_val = EcucReferenceValue()
        parent = _parent()
        writer.writeEcucAbstractReferenceValue(parent, ref_val)
        assert len(parent) == 0


class TestWriterEcucReferenceValue:
    def test_writes_all_table_2_54_fields_in_spec_order(self, writer):
        ref_val = EcucReferenceValue()
        ref_val.setDefinitionRef(_ref("/d", "ECUC-REFERENCE-DEF"))
        ref_val.setIndex(_numerical(3))
        ref_val.addAnnotation(Annotation())
        ref_val.setIsAutoValue(Boolean().setValue(True))
        ref_val.setValueRef(_ref("/v", "ECUC-CONTAINER-VALUE"))
        parent = _parent()
        writer.writeEcucReferenceValue(parent, ref_val)
        el = parent[0]
        assert el.tag == "ECUC-REFERENCE-VALUE"
        assert [child.tag for child in el] == [
            "INDEX",
            "DEFINITION-REF",
            "ANNOTATIONS",
            "IS-AUTO-VALUE",
            "VALUE-REF",
        ]
        assert el.find("DEFINITION-REF").text == "/d"
        assert el.find("INDEX").text == "3"
        assert el.find("ANNOTATIONS/ANNOTATION") is not None
        assert el.find("IS-AUTO-VALUE").text == "true"
        value_ref = el.find("VALUE-REF")
        assert value_ref.text == "/v"
        assert value_ref.attrib["DEST"] == "ECUC-CONTAINER-VALUE"

    def test_omits_all_unset_optional_fields(self, writer):
        ref_val = EcucReferenceValue()
        parent = _parent()
        writer.writeEcucReferenceValue(parent, ref_val)
        assert parent.find("ECUC-REFERENCE-VALUE") is None

    def test_none_emit_nothing(self, writer):
        parent = _parent()
        writer.writeEcucReferenceValue(parent, None)
        assert len(parent) == 0


class TestWriterEcucContainerValueReferenceValues:
    def test_dispatches_reference_and_instance_reference(self, writer):
        container = _make_container()
        ref_val = EcucReferenceValue()
        ref_val.setValueRef(_ref("/v", "ECUC-CONTAINER-VALUE"))
        ref_val.setDefinitionRef(_ref("/d1", "ECUC-REFERENCE-DEF"))
        ref_val.setIndex(_numerical(3))
        container.addReferenceValue(ref_val)
        iref_val = EcucInstanceReferenceValue()
        iref_val.setDefinitionRef(_ref("/d2", "ECUC-REFERENCE-DEF"))
        iref = AnyInstanceRef()
        iref.setBaseRef(_ref("/b", "ECUC-CONTAINER-VALUE"))
        iref.setTargetRef(_ref("/t", "ECUC-CONTAINER-VALUE"))
        iref_val.setValueIRef(iref)
        container.addReferenceValue(iref_val)
        parent = _parent()
        writer.writeEcucContainerValueReferenceValues(parent, container)
        assert parent[0].tag == "REFERENCE-VALUES"
        tags = {c.tag for c in parent[0]}
        assert "ECUC-REFERENCE-VALUE" in tags
        assert "ECUC-INSTANCE-REFERENCE-VALUE" in tags
        ref_el = parent[0].find("ECUC-REFERENCE-VALUE")
        assert ref_el.find("INDEX") is not None
        assert ref_el.find("INDEX").text == "3"
        iref_el = parent[0].find("ECUC-INSTANCE-REFERENCE-VALUE")
        assert iref_el.find("VALUE-IREF") is not None
        assert iref_el.find("VALUE-IREF/BASE-REF") is None
        assert iref_el.find("VALUE-IREF/TARGET-REF") is not None

    def test_empty(self, writer):
        container = _make_container()
        parent = _parent()
        writer.writeEcucContainerValueReferenceValues(parent, container)
        assert len(parent) == 0

    def test_write_read_roundtrip(self, writer):
        AUTOSAR.getInstance().setARRelease("R23-11")
        from armodel.parser.arxml_parser import ARXMLParser

        container = _make_container()
        iref_val = EcucInstanceReferenceValue()
        iref_val.setDefinitionRef(_ref("/d2", "ECUC-REFERENCE-DEF"))
        iref = AnyInstanceRef()
        iref.setBaseRef(_ref("/b", "ECUC-CONTAINER-VALUE"))
        iref.setTargetRef(_ref("/t", "ECUC-CONTAINER-VALUE"))
        iref_val.setValueIRef(iref)
        container.addReferenceValue(iref_val)

        parent = _parent()
        writer.writeEcucContainerValueReferenceValues(parent, container)

        written = parent.find("REFERENCE-VALUES/ECUC-INSTANCE-REFERENCE-VALUE")
        wrapped = ET.fromstring("<WRAP xmlns='http://autosar.org/schema/r4.0'>%s</WRAP>" % ET.tostring(written, encoding="unicode"))
        parser = ARXMLParser()
        read_val = EcucInstanceReferenceValue()
        parser.readEcucInstanceReferenceValue(wrapped[0], read_val)
        assert read_val.getValueIRef() is not None
        assert read_val.getValueIRef().getBaseRef() is None
        assert read_val.getValueIRef().getTargetRef().getValue() == "/t"
        assert read_val.getDefinitionRef().getValue() == "/d2"


class TestWriterEcucContainValue:
    def test_full(self, writer):
        container = _make_container()
        container.setDefinitionRef(_ref("/d", "ECUC-PARAM-CONF-CONTAINER-DEF"))
        container.setIndex(_numerical(7))
        textual = EcucTextualParamValue()
        textual.setValue(_literal("txt"))
        container.addParameterValue(textual)
        ref_val = EcucReferenceValue()
        ref_val.setValueRef(_ref("/v", "ECUC-CONTAINER-VALUE"))
        container.addReferenceValue(ref_val)
        container.createSubContainer("sub")
        parent = _parent()
        writer.writeEcucContainValue(parent, container)
        assert parent[0].tag == "ECUC-CONTAINER-VALUE"
        assert parent[0].find("SHORT-NAME").text == "cv"
        assert parent[0].find("DEFINITION-REF") is not None
        assert parent[0].find("INDEX") is not None
        assert parent[0].find("INDEX").text == "7"
        assert parent[0].find("PARAMETER-VALUES") is not None
        assert parent[0].find("REFERENCE-VALUES") is not None
        assert parent[0].find("SUB-CONTAINERS") is not None

    def test_minimal(self, writer):
        container = _make_container()
        parent = _parent()
        writer.writeEcucContainValue(parent, container)
        assert parent[0].tag == "ECUC-CONTAINER-VALUE"
        assert parent[0].find("DEFINITION-REF") is None
        assert parent[0].find("INDEX") is None
        assert parent[0].find("PARAMETER-VALUES") is None
        assert parent[0].find("REFERENCE-VALUES") is None
        assert parent[0].find("SUB-CONTAINERS") is None


class TestWriterEcucContainerValueRoundTrip:
    """Write EcucContainerValue then re-parse the output and assert all four
    Table 2.48 attributes survive the round-trip (Rule 0006)."""

    def test_write_then_read_preserves_all_fields(self, writer):
        AUTOSAR.getInstance().setARRelease("R23-11")
        container = _make_container()
        container.setDefinitionRef(_ref("/cdef", "ECUC-PARAM-CONF-CONTAINER-DEF"))
        textual = EcucTextualParamValue()
        textual.setValue(_literal("txt"))
        container.addParameterValue(textual)
        ref_val = EcucReferenceValue()
        ref_val.setValueRef(_ref("/v", "ECUC-CONTAINER-VALUE"))
        container.addReferenceValue(ref_val)
        container.createSubContainer("sub")

        parent = _parent()
        writer.writeEcucContainValue(parent, container)
        written = parent[0]
        assert written.tag == "ECUC-CONTAINER-VALUE"

        raw = ET.tostring(written, encoding="unicode")
        wrapped = ET.fromstring('<WRAP xmlns="%s">%s</WRAP>' % (NS, raw))
        reparsed = EcucContainerValue(AUTOSAR.getInstance().createARPackage("R"), "cv")
        ARXMLParser().readEcucContainerValue(wrapped[0], reparsed)

        assert reparsed.getDefinitionRef() is not None
        assert reparsed.getDefinitionRef().getValue() == "/cdef"
        params = reparsed.getParameterValues()
        assert len(params) == 1
        assert isinstance(params[0], EcucTextualParamValue)
        assert params[0].getValue().getValue() == "txt"
        refs = reparsed.getReferenceValues()
        assert len(refs) == 1
        assert refs[0].getValueRef().getValue() == "/v"
        subs = reparsed.getSubContainers()
        assert len(subs) == 1
        assert subs[0].getShortName() == "sub"


class TestWriterEcucModuleConfigurationValuesContainers:
    def test_with_containers(self, writer):
        mcv = _make_module_config()
        mcv.createContainer("c1")
        mcv.createContainer("c2")
        parent = _parent()
        writer.writeEcucModuleConfigurationValuesContainers(parent, mcv)
        assert parent[0].tag == "CONTAINERS"
        containers = parent[0].findall("ECUC-CONTAINER-VALUE")
        assert len(containers) == 2

    def test_empty(self, writer):
        mcv = _make_module_config()
        parent = _parent()
        writer.writeEcucModuleConfigurationValuesContainers(parent, mcv)
        assert len(parent) == 0


class TestWriterEcucModuleConfigurationValues:
    def test_full(self, writer):
        mcv = _make_module_config()
        mcv.setDefinitionRef(_ref("/d", "ECUC-MODULE-DEF"))
        mcv.setImplementationConfigVariant(_literal("VARIANT-PRE-COMPILE"))
        mcv.setModuleDescriptionRef(_ref("/md", "BSW-IMPLEMENTATION"))
        mcv.createContainer("c1")
        parent = _parent()
        writer.writeEcucModuleConfigurationValues(parent, mcv)
        assert parent[0].tag == "ECUC-MODULE-CONFIGURATION-VALUES"
        assert parent[0].find("SHORT-NAME").text == "mcv"
        definition_ref = parent[0].find("DEFINITION-REF")
        assert definition_ref is not None
        assert definition_ref.text == "/d"
        impl = parent[0].find("IMPLEMENTATION-CONFIG-VARIANT")
        assert impl is not None
        assert impl.text == "VARIANT-PRE-COMPILE"
        module_description_ref = parent[0].find("MODULE-DESCRIPTION-REF")
        assert module_description_ref is not None
        assert module_description_ref.text == "/md"
        assert parent[0].find("CONTAINERS") is not None

    def test_minimal(self, writer):
        mcv = _make_module_config()
        parent = _parent()
        writer.writeEcucModuleConfigurationValues(parent, mcv)
        assert parent[0].tag == "ECUC-MODULE-CONFIGURATION-VALUES"
        assert parent[0].find("DEFINITION-REF") is None
        assert parent[0].find("IMPLEMENTATION-CONFIG-VARIANT") is None
        assert parent[0].find("MODULE-DESCRIPTION-REF") is None
        assert parent[0].find("ECUC-DEF-EDITION") is None
        assert parent[0].find("POST-BUILD-VARIANT-USED") is None
        assert parent[0].find("CONTAINERS") is None

    def test_full_writes_ecuc_def_edition_and_post_build_variant_used(self, writer):
        mcv = _make_module_config()
        mcv.setEcucDefEdition(RevisionLabelString().setValue("1.0.0"))
        mcv.setPostBuildVariantUsed(Boolean().setValue(True))
        parent = _parent()
        writer.writeEcucModuleConfigurationValues(parent, mcv)
        assert parent[0].tag == "ECUC-MODULE-CONFIGURATION-VALUES"
        edition = parent[0].find("ECUC-DEF-EDITION")
        assert edition is not None
        assert edition.text == "1.0.0"
        post_build = parent[0].find("POST-BUILD-VARIANT-USED")
        assert post_build is not None
        assert post_build.text == "true"


class TestWriterSwSystemconst:
    def test_without_data_def_props(self, writer):
        const = _make_systemconst()
        parent = _parent()
        writer.writeSwSystemconst(parent, const)
        assert parent[0].tag == "SW-SYSTEMCONST"
        assert parent[0].find("SHORT-NAME").text == "sc"
        assert parent[0].find("SW-DATA-DEF-PROPS") is None

    def test_with_data_def_props(self, writer):
        const = _make_systemconst()
        props = SwDataDefProps()
        props.setSwCalprmAxisSet(SwCalprmAxisSet())
        const.setSwDataDefProps(props)
        parent = _parent()
        writer.writeSwSystemconst(parent, const)
        assert parent[0].tag == "SW-SYSTEMCONST"
        assert parent[0].find("SW-DATA-DEF-PROPS") is not None


class TestWriterSwSystemconstValue:
    def test_full(self, writer):
        value = SwSystemconstValue()
        value.setSwSystemconstRef(_ref("/sc", "SW-SYSTEMCONST"))
        value.setValue(Numerical().setValue("42"))
        value.addAnnotation(Annotation())
        parent = _parent()
        writer.writeSwSystemconstValue(parent, value)
        assert parent[0].tag == "SW-SYSTEMCONST-VALUE"
        assert parent[0].find("SW-SYSTEMCONST-REF") is not None
        assert parent[0].find("VALUE") is not None
        assert parent[0].find("VALUE").text == "42"
        assert parent[0].find("ANNOTATIONS/ANNOTATION") is not None

    def test_minimal(self, writer):
        value = SwSystemconstValue()
        parent = _parent()
        writer.writeSwSystemconstValue(parent, value)
        assert parent[0].tag == "SW-SYSTEMCONST-VALUE"
        assert parent[0].find("SW-SYSTEMCONST-REF") is None
        assert parent[0].find("VALUE") is None
        assert parent[0].find("ANNOTATIONS") is None


class TestWriterSwSystemconstantValueSetSwSystemconstantValues:
    def test_with_values(self, writer):
        value_set = _make_value_set()
        v1 = SwSystemconstValue()
        v1.setSwSystemconstRef(_ref("/s1", "SW-SYSTEMCONST"))
        v1.setValue(_numerical(1))
        value_set.addSwSystemconstantValue(v1)
        v2 = SwSystemconstValue()
        v2.setSwSystemconstRef(_ref("/s2", "SW-SYSTEMCONST"))
        v2.setValue(_numerical(2))
        value_set.addSwSystemconstantValue(v2)
        parent = _parent()
        writer.writeSwSystemconstantValueSetSwSystemconstantValues(parent, value_set)
        assert parent[0].tag == "SW-SYSTEMCONSTANT-VALUES"
        values = parent[0].findall("SW-SYSTEMCONST-VALUE")
        assert len(values) == 2

    def test_empty(self, writer):
        value_set = _make_value_set()
        parent = _parent()
        writer.writeSwSystemconstantValueSetSwSystemconstantValues(parent, value_set)
        assert len(parent) == 0


class TestWriterSwSystemconstantValueSet:
    def test_full(self, writer):
        value_set = _make_value_set()
        v1 = SwSystemconstValue()
        v1.setSwSystemconstRef(_ref("/s1", "SW-SYSTEMCONST"))
        v1.setValue(_numerical(1))
        value_set.addSwSystemconstantValue(v1)
        parent = _parent()
        writer.writeSwSystemconstantValueSet(parent, value_set)
        assert parent[0].tag == "SW-SYSTEMCONSTANT-VALUE-SET"
        assert parent[0].find("SHORT-NAME").text == "vss"
        assert parent[0].find("SW-SYSTEMCONSTANT-VALUES") is not None

    def test_minimal(self, writer):
        value_set = _make_value_set()
        parent = _parent()
        writer.writeSwSystemconstantValueSet(parent, value_set)
        assert parent[0].tag == "SW-SYSTEMCONSTANT-VALUE-SET"
        assert parent[0].find("SW-SYSTEMCONSTANT-VALUES") is None


class TestWriterPredefinedVariantIncludedVariantRefs:
    def test_with_refs(self, writer):
        variant = _make_variant()
        variant.addIncludedVariantRef(_ref("/v1", "PREDEFINED-VARIANT"))
        variant.addIncludedVariantRef(_ref("/v2", "PREDEFINED-VARIANT"))
        parent = _parent()
        writer.writePredefinedVariantIncludedVariantRefs(parent, variant)
        assert parent[0].tag == "INCLUDED-VARIANT-REFS"
        refs = parent[0].findall("INCLUDED-VARIANT-REF")
        assert len(refs) == 2

    def test_empty(self, writer):
        variant = _make_variant()
        parent = _parent()
        writer.writePredefinedVariantIncludedVariantRefs(parent, variant)
        assert len(parent) == 0


class TestWriterPredefinedVariantPostBuildVariantCriterionValueSetRefs:
    def test_with_refs(self, writer):
        variant = _make_variant()
        variant.addPostBuildVariantCriterionValueSetRef(_ref("/pb1", "POST-BUILD-VARIANT-CRITERION-VALUE-SET"))
        variant.addPostBuildVariantCriterionValueSetRef(_ref("/pb2", "POST-BUILD-VARIANT-CRITERION-VALUE-SET"))
        parent = _parent()
        writer.writePredefinedVariantPostBuildVariantCriterionValueSetRefs(parent, variant)
        assert parent[0].tag == ("POST-BUILD-VARIANT-CRITERION-VALUE-SET-REFS")
        refs = parent[0].findall("POST-BUILD-VARIANT-CRITERION-VALUE-SET-REF")
        assert len(refs) == 2

    def test_empty(self, writer):
        variant = _make_variant()
        parent = _parent()
        writer.writePredefinedVariantPostBuildVariantCriterionValueSetRefs(parent, variant)
        assert len(parent) == 0


class TestWriterPredefinedVariantSwSystemconstantValueSetRefs:
    def test_with_refs(self, writer):
        variant = _make_variant()
        variant.addSwSystemconstantValueSetRef(_ref("/sv1", "SW-SYSTEMCONSTANT-VALUE-SET"))
        variant.addSwSystemconstantValueSetRef(_ref("/sv2", "SW-SYSTEMCONSTANT-VALUE-SET"))
        parent = _parent()
        writer.writePredefinedVariantSwSystemconstantValueSetRefs(parent, variant)
        assert parent[0].tag == "SW-SYSTEMCONSTANT-VALUE-SET-REFS"
        refs = parent[0].findall("SW-SYSTEMCONSTANT-VALUE-SET-REF")
        assert len(refs) == 2

    def test_empty(self, writer):
        variant = _make_variant()
        parent = _parent()
        writer.writePredefinedVariantSwSystemconstantValueSetRefs(parent, variant)
        assert len(parent) == 0


class TestWriterPredefinedVariant:
    def test_full(self, writer):
        variant = _make_variant()
        variant.addIncludedVariantRef(_ref("/iv", "PREDEFINED-VARIANT"))
        variant.addPostBuildVariantCriterionValueSetRef(_ref("/pb", "POST-BUILD-VARIANT-CRITERION-VALUE-SET"))
        variant.addSwSystemconstantValueSetRef(_ref("/sv", "SW-SYSTEMCONSTANT-VALUE-SET"))
        parent = _parent()
        writer.writePredefinedVariant(parent, variant)
        assert parent[0].tag == "PREDEFINED-VARIANT"
        assert parent[0].find("SHORT-NAME").text == "pv"
        assert parent[0].find("INCLUDED-VARIANT-REFS") is not None
        assert parent[0].find("POST-BUILD-VARIANT-CRITERION-VALUE-SET-REFS") is not None
        assert parent[0].find("SW-SYSTEMCONSTANT-VALUE-SET-REFS") is not None

    def test_minimal(self, writer):
        variant = _make_variant()
        parent = _parent()
        writer.writePredefinedVariant(parent, variant)
        assert parent[0].tag == "PREDEFINED-VARIANT"
        assert parent[0].find("SHORT-NAME").text == "pv"
        assert parent[0].find("INCLUDED-VARIANT-REFS") is None
        assert parent[0].find("POST-BUILD-VARIANT-CRITERION-VALUE-SET-REFS") is None
        assert parent[0].find("SW-SYSTEMCONSTANT-VALUE-SET-REFS") is None


class _R3ParameterValueStub(ParameterValue):
    """Minimal concrete subclass of the abstract R3.2.3 ParameterValue."""

    pass


class _R3ConfigReferenceValueStub(ConfigReferenceValue):
    """Minimal concrete subclass of the abstract R3.2.3 ConfigReferenceValue."""

    pass


class TestParameterValueWrite:
    """Tests for writeParameterValue helper (R3.2.3 abstract ParameterValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.32, p.97 (R3.2 Rev 3)
    """

    def test_write_definition_ref_without_dest(self, writer):
        # Os_ECUC.arxml R3.2.3 legacy: DEFINITION-REF carries NO DEST attribute
        param_value = _R3ParameterValueStub()
        param_value.setDefinitionRef(_ref("/TS_T19D1M6I1R0_AS403/Os/Param"))
        parent = _parent()
        writer.writeParameterValue(parent, param_value)
        child = parent.find("DEFINITION-REF")
        assert child is not None
        assert "DEST" not in child.attrib
        assert child.text == "/TS_T19D1M6I1R0_AS403/Os/Param"

    def test_write_definition_ref_with_dest(self, writer):
        param_value = _R3ParameterValueStub()
        param_value.setDefinitionRef(_ref("/Defs/Flag", "BOOLEAN-PARAM-DEF"))
        parent = _parent()
        writer.writeParameterValue(parent, param_value)
        child = parent.find("DEFINITION-REF")
        assert child is not None
        assert child.attrib["DEST"] == "BOOLEAN-PARAM-DEF"
        assert child.text == "/Defs/Flag"

    def test_write_none_definition_ref_omits_element(self, writer):
        param_value = _R3ParameterValueStub()
        parent = _parent()
        writer.writeParameterValue(parent, param_value)
        assert parent.find("DEFINITION-REF") is None
        assert len(parent) == 0


class TestIntegerValueWrite:
    """Tests for writeIntegerValue handler (R3.2.3 IntegerValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.34, p.98 (R3.2 Rev 3)
    """

    def test_set_integer_value_without_dest(self, writer):
        integer_value = IntegerValue()
        integer_value.setDefinitionRef(_ref("/TS_T19D1M6I1R0_AS403/Os/ArMajorVersion"))
        integer_value.setValue(UnlimitedInteger().setValue(5))
        parent = _parent()
        writer.writeIntegerValue(parent, integer_value)
        child = parent[0]
        assert child.tag == "INTEGER-VALUE"
        def_ref = child.find("DEFINITION-REF")
        assert def_ref is not None
        assert "DEST" not in def_ref.attrib
        assert def_ref.text == "/TS_T19D1M6I1R0_AS403/Os/ArMajorVersion"
        assert child.find("VALUE").text == "5"

    def test_set_integer_value_with_dest(self, writer):
        integer_value = IntegerValue()
        integer_value.setDefinitionRef(_ref("/AUTOSAR/Rte/PositionInTask", "INTEGER-PARAM-DEF"))
        integer_value.setValue(UnlimitedInteger().setValue(5))
        parent = _parent()
        writer.writeIntegerValue(parent, integer_value)
        child = parent[0]
        assert child.tag == "INTEGER-VALUE"
        assert child.find("DEFINITION-REF").attrib["DEST"] == "INTEGER-PARAM-DEF"
        assert child.find("VALUE").text == "5"

    def test_set_integer_value_empty(self, writer):
        integer_value = IntegerValue()
        parent = _parent()
        writer.writeIntegerValue(parent, integer_value)
        child = parent[0]
        assert child.tag == "INTEGER-VALUE"
        assert child.find("DEFINITION-REF") is None
        assert child.find("VALUE") is None


class TestBooleanValueWrite:
    """Tests for writeBooleanValue handler (R3.2.3 BooleanValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.33, p.97 (R3.2 Rev 3)
    """

    def test_set_boolean_value_without_dest(self, writer):
        boolean_value = BooleanValue()
        boolean_value.setDefinitionRef(_ref("/TS_T19D1M6I1R0_AS403/Os/OsStackMonitoring"))
        boolean_value.setValue(Boolean().setValue(False))
        parent = _parent()
        writer.writeBooleanValue(parent, boolean_value)
        child = parent[0]
        assert child.tag == "BOOLEAN-VALUE"
        def_ref = child.find("DEFINITION-REF")
        assert def_ref is not None
        assert "DEST" not in def_ref.attrib
        assert def_ref.text == "/TS_T19D1M6I1R0_AS403/Os/OsStackMonitoring"
        assert child.find("VALUE").text == "false"

    def test_set_boolean_value_with_dest(self, writer):
        boolean_value = BooleanValue()
        boolean_value.setDefinitionRef(_ref("/Defs/Flag", "BOOLEAN-PARAM-DEF"))
        boolean_value.setValue(Boolean().setValue(True))
        parent = _parent()
        writer.writeBooleanValue(parent, boolean_value)
        child = parent[0]
        assert child.tag == "BOOLEAN-VALUE"
        assert child.find("DEFINITION-REF").attrib["DEST"] == "BOOLEAN-PARAM-DEF"
        assert child.find("VALUE").text == "true"

    def test_set_boolean_value_empty(self, writer):
        boolean_value = BooleanValue()
        parent = _parent()
        writer.writeBooleanValue(parent, boolean_value)
        child = parent[0]
        assert child.tag == "BOOLEAN-VALUE"
        assert child.find("DEFINITION-REF") is None
        assert child.find("VALUE") is None


class TestFloatValueWrite:
    """Tests for writeFloatValue handler (R3.2.3 FloatValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.35, p.99 (R3.2 Rev 3)
    """

    def test_set_float_value_without_dest(self, writer):
        float_value = FloatValue()
        float_value.setDefinitionRef(_ref("/Rte/SchedulingPeriod"))
        float_value.setValue(Float().setValue(0.005))
        parent = _parent()
        writer.writeFloatValue(parent, float_value)
        child = parent[0]
        assert child.tag == "FLOAT-VALUE"
        def_ref = child.find("DEFINITION-REF")
        assert def_ref is not None
        assert "DEST" not in def_ref.attrib
        assert def_ref.text == "/Rte/SchedulingPeriod"
        assert child.find("VALUE").text == "0.005"

    def test_set_float_value_with_dest(self, writer):
        float_value = FloatValue()
        float_value.setDefinitionRef(_ref("/Defs/Period", "FLOAT-PARAM-DEF"))
        float_value.setValue(Float().setValue(74.8))
        parent = _parent()
        writer.writeFloatValue(parent, float_value)
        child = parent[0]
        assert child.tag == "FLOAT-VALUE"
        assert child.find("DEFINITION-REF").attrib["DEST"] == "FLOAT-PARAM-DEF"
        assert child.find("VALUE").text == "74.8"

    def test_set_float_value_empty(self, writer):
        float_value = FloatValue()
        parent = _parent()
        writer.writeFloatValue(parent, float_value)
        child = parent[0]
        assert child.tag == "FLOAT-VALUE"
        assert child.find("DEFINITION-REF") is None
        assert child.find("VALUE") is None


class TestStringValueWrite:
    """Tests for writeStringValue handler (R3.2.3 StringValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.36, p.99 (R3.2 Rev 3)
    """

    def test_set_string_value(self, writer):
        string_value = StringValue()
        string_value.setDefinitionRef(_ref("/Os/Release"))
        string_value.setValue(String().setValue("1.0.0"))
        parent = _parent()
        writer.writeStringValue(parent, string_value)
        child = parent[0]
        assert child.tag == "STRING-VALUE"
        def_ref = child.find("DEFINITION-REF")
        assert def_ref is not None
        assert "DEST" not in def_ref.attrib
        assert def_ref.text == "/Os/Release"
        assert child.find("VALUE").text == "1.0.0"

    def test_set_string_value_empty(self, writer):
        string_value = StringValue()
        string_value.setDefinitionRef(_ref("/Os/Release", "STRING-PARAM-DEF"))
        string_value.setValue(String().setValue(""))
        parent = _parent()
        writer.writeStringValue(parent, string_value)
        child = parent[0]
        assert child.tag == "STRING-VALUE"
        assert child.find("DEFINITION-REF").attrib["DEST"] == "STRING-PARAM-DEF"
        assert child.find("VALUE").text == ""

    def test_set_string_value_no_value(self, writer):
        string_value = StringValue()
        parent = _parent()
        writer.writeStringValue(parent, string_value)
        child = parent[0]
        assert child.tag == "STRING-VALUE"
        assert child.find("DEFINITION-REF") is None
        assert child.find("VALUE") is None


class TestLinkerSymbolValueWrite:
    """Tests for writeLinkerSymbolValue handler (R3.2.3 LinkerSymbolValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.37, p.100 (R3.2 Rev 3)
    """

    def test_set_linker_symbol_value_without_dest(self, writer):
        linker_symbol_value = LinkerSymbolValue()
        linker_symbol_value.setDefinitionRef(_ref("/Rte/Resource/Pim/RtePimInitializationSymbol"))
        linker_symbol_value.setValue(String().setValue("RtePimInit"))
        parent = _parent()
        writer.writeLinkerSymbolValue(parent, linker_symbol_value)
        child = parent[0]
        assert child.tag == "LINKER-SYMBOL-VALUE"
        def_ref = child.find("DEFINITION-REF")
        assert def_ref is not None
        assert "DEST" not in def_ref.attrib
        assert def_ref.text == "/Rte/Resource/Pim/RtePimInitializationSymbol"
        assert child.find("VALUE").text == "RtePimInit"

    def test_set_linker_symbol_value_with_dest(self, writer):
        linker_symbol_value = LinkerSymbolValue()
        linker_symbol_value.setDefinitionRef(_ref("/Rte/Resource/Pim/RtePimInitializationSymbol", "LINKER-SYMBOL-DEF"))
        linker_symbol_value.setValue(String().setValue("RtePimInit"))
        parent = _parent()
        writer.writeLinkerSymbolValue(parent, linker_symbol_value)
        child = parent[0]
        assert child.tag == "LINKER-SYMBOL-VALUE"
        assert child.find("DEFINITION-REF").attrib["DEST"] == "LINKER-SYMBOL-DEF"
        assert child.find("VALUE").text == "RtePimInit"

    def test_set_linker_symbol_value_empty(self, writer):
        linker_symbol_value = LinkerSymbolValue()
        parent = _parent()
        writer.writeLinkerSymbolValue(parent, linker_symbol_value)
        child = parent[0]
        assert child.tag == "LINKER-SYMBOL-VALUE"
        assert child.find("DEFINITION-REF") is None
        assert child.find("VALUE") is None


class TestFunctionNameValueWrite:
    """Tests for writeFunctionNameValue handler (R3.2.3 FunctionNameValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.38, p.100 (R3.2 Rev 3)
    """

    def test_set_function_name_value_without_dest(self, writer):
        function_name_value = FunctionNameValue()
        function_name_value.setDefinitionRef(_ref("/Os/OsTask/OsTaskActivation"))
        function_name_value.setValue(String().setValue("OsTaskActivation"))
        parent = _parent()
        writer.writeFunctionNameValue(parent, function_name_value)
        child = parent[0]
        assert child.tag == "FUNCTION-NAME-VALUE"
        def_ref = child.find("DEFINITION-REF")
        assert def_ref is not None
        assert "DEST" not in def_ref.attrib
        assert def_ref.text == "/Os/OsTask/OsTaskActivation"
        assert child.find("VALUE").text == "OsTaskActivation"

    def test_set_function_name_value_with_dest(self, writer):
        function_name_value = FunctionNameValue()
        function_name_value.setDefinitionRef(_ref("/Os/OsTask/OsTaskActivation", "FUNCTION-NAME-DEF"))
        function_name_value.setValue(String().setValue("OsTaskActivation"))
        parent = _parent()
        writer.writeFunctionNameValue(parent, function_name_value)
        child = parent[0]
        assert child.tag == "FUNCTION-NAME-VALUE"
        assert child.find("DEFINITION-REF").attrib["DEST"] == "FUNCTION-NAME-DEF"
        assert child.find("VALUE").text == "OsTaskActivation"

    def test_set_function_name_value_empty(self, writer):
        function_name_value = FunctionNameValue()
        parent = _parent()
        writer.writeFunctionNameValue(parent, function_name_value)
        child = parent[0]
        assert child.tag == "FUNCTION-NAME-VALUE"
        assert child.find("DEFINITION-REF") is None
        assert child.find("VALUE") is None


class TestEnumerationValueWrite:
    """Tests for writeEnumerationValue handler (R3.2.3 EnumerationValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.39, p.101 (R3.2 Rev 3)
    """

    def test_set_enumeration_value_without_dest(self, writer):
        enumeration_value = EnumerationValue()
        enumeration_value.setDefinitionRef(_ref("/TS_T19D1M6I1R0_AS403/Os/OsOS/OsStatus"))
        enumeration_value.setValue(String().setValue("EXTENDED"))
        parent = _parent()
        writer.writeEnumerationValue(parent, enumeration_value)
        child = parent[0]
        assert child.tag == "ENUMERATION-VALUE"
        def_ref = child.find("DEFINITION-REF")
        assert def_ref is not None
        assert "DEST" not in def_ref.attrib
        assert def_ref.text == "/TS_T19D1M6I1R0_AS403/Os/OsOS/OsStatus"
        assert child.find("VALUE").text == "EXTENDED"

    def test_set_enumeration_value_with_dest(self, writer):
        enumeration_value = EnumerationValue()
        enumeration_value.setDefinitionRef(_ref("/AUTOSAR/Rte/RteGeneration/RteGenerationMode", "ENUMERATION-PARAM-DEF"))
        enumeration_value.setValue(String().setValue("CompatibilityMode"))
        parent = _parent()
        writer.writeEnumerationValue(parent, enumeration_value)
        child = parent[0]
        assert child.tag == "ENUMERATION-VALUE"
        assert child.find("DEFINITION-REF").attrib["DEST"] == "ENUMERATION-PARAM-DEF"
        assert child.find("VALUE").text == "CompatibilityMode"

    def test_set_enumeration_value_empty(self, writer):
        enumeration_value = EnumerationValue()
        parent = _parent()
        writer.writeEnumerationValue(parent, enumeration_value)
        child = parent[0]
        assert child.tag == "ENUMERATION-VALUE"
        assert child.find("DEFINITION-REF") is None
        assert child.find("VALUE") is None


class TestConfigReferenceValueWrite:
    """Tests for writeConfigReferenceValue handler (R3.2.3 abstract ConfigReferenceValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.40, p.103 (R3.2 Rev 3)
    """

    def test_write_definition_ref_without_dest(self, writer):
        obj = _R3ConfigReferenceValueStub()
        obj.setDefinitionRef(_ref("/TS_T19D1M6I1R0_AS403/Os/OsOS/OsTask"))
        parent = _parent()
        writer.writeConfigReferenceValue(parent, obj)
        child = parent.find("DEFINITION-REF")
        assert child is not None
        assert "DEST" not in child.attrib
        assert child.text == "/TS_T19D1M6I1R0_AS403/Os/OsOS/OsTask"

    def test_write_definition_ref_with_dest(self, writer):
        obj = _R3ConfigReferenceValueStub()
        obj.setDefinitionRef(_ref("/Defs/Task", "CONTAINER-DEF"))
        parent = _parent()
        writer.writeConfigReferenceValue(parent, obj)
        child = parent.find("DEFINITION-REF")
        assert child is not None
        assert child.attrib["DEST"] == "CONTAINER-DEF"
        assert child.text == "/Defs/Task"

    def test_write_none_definition_ref_omits_element(self, writer):
        obj = _R3ConfigReferenceValueStub()
        parent = _parent()
        writer.writeConfigReferenceValue(parent, obj)
        assert parent.find("DEFINITION-REF") is None

    def test_write_checksum_and_timestamp(self, writer):
        obj = _R3ConfigReferenceValueStub()
        obj.setChecksum(String().setValue("ABCD"))
        obj.setTimestamp(DateTime().setValue("2026-10-05T00:00:00Z"))
        parent = _parent()
        writer.writeConfigReferenceValue(parent, obj)
        assert parent.attrib["S"] == "ABCD"
        assert parent.attrib["T"] == "2026-10-05T00:00:00Z"


class TestReferenceValueWrite:
    """Tests for writeReferenceValue handler (R3.2.3 ReferenceValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.41, p.103 (R3.2 Rev 3)
    """

    def test_set_reference_value_full(self, writer):
        reference_value = ReferenceValue()
        reference_value.setDefinitionRef(_ref("/TS_T19D1M6I1R0_AS403/Os/OsApplication/OsAppAlarmRef"))
        reference_value.setValueRef(_ref("/Os/Os/AlarmIncrementRteCounter"))
        parent = _parent()
        writer.writeReferenceValue(parent, reference_value)
        child = parent[0]
        assert child.tag == "REFERENCE-VALUE"
        def_ref = child.find("DEFINITION-REF")
        assert def_ref is not None
        assert "DEST" not in def_ref.attrib
        assert def_ref.text == "/TS_T19D1M6I1R0_AS403/Os/OsApplication/OsAppAlarmRef"
        value_ref = child.find("VALUE-REF")
        assert value_ref is not None
        assert "DEST" not in value_ref.attrib
        assert value_ref.text == "/Os/Os/AlarmIncrementRteCounter"

    def test_set_reference_value_with_dest(self, writer):
        reference_value = ReferenceValue()
        reference_value.setDefinitionRef(_ref("/Defs/AlarmRef", "REFERENCE-PARAM-DEF"))
        reference_value.setValueRef(_ref("/Os/Os/HwCounter", "COUNTER"))
        parent = _parent()
        writer.writeReferenceValue(parent, reference_value)
        child = parent[0]
        assert child.tag == "REFERENCE-VALUE"
        assert child.find("DEFINITION-REF").attrib["DEST"] == "REFERENCE-PARAM-DEF"
        assert child.find("VALUE-REF").attrib["DEST"] == "COUNTER"

    def test_set_reference_value_empty(self, writer):
        reference_value = ReferenceValue()
        parent = _parent()
        writer.writeReferenceValue(parent, reference_value)
        child = parent[0]
        assert child.tag == "REFERENCE-VALUE"
        assert child.find("DEFINITION-REF") is None
        assert child.find("VALUE-REF") is None


class TestInstanceReferenceValueWrite:
    """Tests for writeInstanceReferenceValue handler (R3.2.3 InstanceReferenceValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.42, p.106 (R3.2 Rev 3)
    """

    def test_set_instance_reference_value_full(self, writer):
        instance_reference_value = InstanceReferenceValue()
        instance_reference_value.setDefinitionRef(_ref("/Defs/InstanceRefParam"))
        iref = AnyInstanceRef()
        iref.addContextElementRef(RefType().setValue("/Os/Os/OsApplication1"))
        iref.setTargetRef(RefType().setValue("/Os/Os/OsTask1"))
        instance_reference_value.setValueIRef(iref)
        parent = _parent()
        writer.writeInstanceReferenceValue(parent, instance_reference_value)
        child = parent[0]
        assert child.tag == "INSTANCE-REFERENCE-VALUE"
        assert child.find("DEFINITION-REF").text == "/Defs/InstanceRefParam"
        value_iref = child.find("VALUE-IREF")
        assert value_iref is not None
        contexts = value_iref.findall("CONTEXT-REF")
        assert len(contexts) == 1
        assert contexts[0].text == "/Os/Os/OsApplication1"
        assert value_iref.find("VALUE-REF").text == "/Os/Os/OsTask1"
        tags = [c.tag for c in value_iref]
        assert tags.index("CONTEXT-REF") < tags.index("VALUE-REF")

    def test_set_instance_reference_value_empty_iref(self, writer):
        instance_reference_value = InstanceReferenceValue()
        instance_reference_value.setDefinitionRef(_ref("/Defs/InstanceRefParam"))
        parent = _parent()
        writer.writeInstanceReferenceValue(parent, instance_reference_value)
        child = parent[0]
        assert child.tag == "INSTANCE-REFERENCE-VALUE"
        assert child.find("VALUE-IREF") is None


class TestContainerWrite:
    """Tests for writeContainer handler (R3.2.3 Container).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.31, p.93 (R3.2 Rev 3)
    """

    def _make_container(self):
        pkg = AUTOSAR.getInstance().createARPackage("R3Pkg")
        container = Container(pkg, "OsOS")
        container.setDefinitionRef(_ref("/TS_T19D1M6I1R0_AS403/Os/OsOS"))
        int_value = IntegerValue()
        int_value.setDefinitionRef(_ref("/Os/OsOS/OsNumberOfCores"))
        int_value.setValue(UnlimitedInteger().setValue(1))
        container.addParameterValue(int_value)
        ref_value = ReferenceValue()
        ref_value.setDefinitionRef(_ref("/Os/OsApplication/OsAppAlarmRef"))
        ref_value.setValueRef(_ref("/Os/Os/AlarmIncrementRteCounter"))
        container.addReferenceValue(ref_value)
        sub = container.createSubContainer("OsScalabilityClass")
        sub.setDefinitionRef(_ref("/Os/OsOS/OsScalabilityClass"))
        return container

    def test_set_container_full_in_xsd_order(self, writer):
        container = self._make_container()
        parent = _parent()
        writer.writeContainer(parent, container)
        child = parent.find("CONTAINER")
        assert child is not None
        assert child.find("SHORT-NAME").text == "OsOS"
        tags = [c.tag for c in child]
        assert tags.index("SHORT-NAME") < tags.index("DEFINITION-REF") < tags.index("PARAMETER-VALUES") < tags.index("REFERENCE-VALUES") < tags.index("SUB-CONTAINERS")
        param_values = child.find("PARAMETER-VALUES")
        assert param_values[0].tag == "INTEGER-VALUE"
        assert param_values[0].find("VALUE").text == "1"
        ref_values = child.find("REFERENCE-VALUES")
        assert ref_values[0].tag == "REFERENCE-VALUE"
        assert ref_values[0].find("VALUE-REF").text == "/Os/Os/AlarmIncrementRteCounter"
        sub_containers = child.find("SUB-CONTAINERS")
        assert sub_containers[0].tag == "CONTAINER"
        assert sub_containers[0].find("SHORT-NAME").text == "OsScalabilityClass"

    def test_set_container_empty_no_wrappers(self, writer):
        pkg = AUTOSAR.getInstance().createARPackage("R3Pkg2")
        container = Container(pkg, "EmptyContainer")
        parent = _parent()
        writer.writeContainer(parent, container)
        child = parent.find("CONTAINER")
        assert child is not None
        assert child.find("SHORT-NAME").text == "EmptyContainer"
        assert child.find("DEFINITION-REF") is None
        assert child.find("PARAMETER-VALUES") is None
        assert child.find("REFERENCE-VALUES") is None
        assert child.find("SUB-CONTAINERS") is None


class TestModuleConfigurationWrite:
    """Tests for writeModuleConfiguration handler (R3.2.3 ModuleConfiguration).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.30, p.86 (R3.2 Rev 3)
    """

    def _make_module_configuration(self):
        pkg = AUTOSAR.getInstance().createARPackage("R3Pkg")
        module_configuration = ModuleConfiguration(pkg, "Os")
        module_configuration.setDefinitionRef(_ref("/TS_T19D1M6I1R0_AS403/Os"))
        module_configuration.setImplementationConfigVariant(ConfigurationVariant().setValue("VARIANT-PRE-COMPILE"))
        module_configuration.setModuleDescriptionRef(_ref("/Vendor/OsImplementation"))
        container = module_configuration.createContainer("OsOS")
        container.setDefinitionRef(_ref("/Os/OsOS"))
        int_value = IntegerValue()
        int_value.setDefinitionRef(_ref("/Os/OsOS/OsNumberOfCores"))
        int_value.setValue(UnlimitedInteger().setValue(1))
        container.addParameterValue(int_value)
        return module_configuration

    def test_set_module_configuration_full_in_xsd_order(self, writer):
        module_configuration = self._make_module_configuration()
        parent = _parent()
        writer.writeModuleConfiguration(parent, module_configuration)
        child = parent.find("MODULE-CONFIGURATION")
        assert child is not None
        assert child.find("SHORT-NAME").text == "Os"
        tags = [c.tag for c in child]
        assert tags.index("DEFINITION-REF") < tags.index("IMPLEMENTATION-CONFIG-VARIANT") < tags.index("MODULE-DESCRIPTION-REF") < tags.index("CONTAINERS")
        assert child.find("IMPLEMENTATION-CONFIG-VARIANT").text == "VARIANT-PRE-COMPILE"
        containers = child.find("CONTAINERS")
        assert containers[0].tag == "CONTAINER"
        assert containers[0].find("SHORT-NAME").text == "OsOS"

    def test_set_module_configuration_minimal(self, writer):
        pkg = AUTOSAR.getInstance().createARPackage("R3Pkg2")
        module_configuration = ModuleConfiguration(pkg, "Os")
        parent = _parent()
        writer.writeModuleConfiguration(parent, module_configuration)
        child = parent.find("MODULE-CONFIGURATION")
        assert child is not None
        assert child.find("SHORT-NAME").text == "Os"
        assert child.find("DEFINITION-REF") is None
        assert child.find("IMPLEMENTATION-CONFIG-VARIANT") is None
        assert child.find("MODULE-DESCRIPTION-REF") is None
        assert child.find("CONTAINERS") is None

    def test_round_trip(self):
        """
        Write an ARPackage holding a ModuleConfiguration, reparse it, and assert
        the field values survive (R3.2.3 Table 3.30; ARPackage.element aggregation).
        The release is 3.2.3: MODULE-CONFIGURATION is an AR-PACKAGE element only in
        the R3.2.3 schema (the R23-11 ELEMENTS choice does not know it), so the
        XSD gate validates against the bundled R3.2.3 schema (Rule 0027).
        """
        document = AUTOSAR.getInstance()
        document.clear()
        # setARRelease AFTER clear(): clear() resets schema_location, and the
        # R3.2.3 schemaLocation is what routes the gate to the bundled
        # R3.2.3 schema (Rule 0027).
        AUTOSAR.getInstance().setARRelease("3.2.3")
        pkg = document.createARPackage("Pkg")
        module_configuration = pkg.createModuleConfiguration("Os")
        module_configuration.setDefinitionRef(_ref("/TS_T19D1M6I1R0_AS403/Os", "MODULE-DEF"))
        module_configuration.setImplementationConfigVariant(ConfigurationVariant().setValue("VARIANT-PRE-COMPILE"))
        module_configuration.setModuleDescriptionRef(_ref("/Vendor/OsImplementation", "BSW-IMPLEMENTATION"))
        container = module_configuration.createContainer("OsOS")
        container.setDefinitionRef(_ref("/Os/OsOS", "PARAM-CONF-CONTAINER-DEF"))
        int_value = IntegerValue()
        int_value.setDefinitionRef(_ref("/Os/OsOS/OsNumberOfCores", "INTEGER-PARAM-DEF"))
        int_value.setValue(UnlimitedInteger().setValue(1))
        container.addParameterValue(int_value)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriter().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            pkg_2 = document_2.getARPackages()[0]
            module_2 = pkg_2.getReferrableElement("Os", ModuleConfiguration)
            assert module_2 is not None
            assert module_2.getShortName() == "Os"
            assert module_2.getDefinitionRef() is not None
            assert module_2.getDefinitionRef().getValue() == "/TS_T19D1M6I1R0_AS403/Os"
            assert module_2.getDefinitionRef().getDest() == "MODULE-DEF"
            assert module_2.getImplementationConfigVariant() is not None
            assert module_2.getImplementationConfigVariant().getValue() == "VARIANT-PRE-COMPILE"
            assert module_2.getModuleDescriptionRef() is not None
            assert module_2.getModuleDescriptionRef().getValue() == "/Vendor/OsImplementation"
            assert module_2.getModuleDescriptionRef().getDest() == "BSW-IMPLEMENTATION"
            containers_2 = module_2.getContainers()
            assert len(containers_2) == 1
            assert containers_2[0].getShortName() == "OsOS"
            assert containers_2[0].getDefinitionRef().getDest() == "PARAM-CONF-CONTAINER-DEF"
            assert containers_2[0].getParameterValues()[0].getDefinitionRef().getValue() == "/Os/OsOS/OsNumberOfCores"
            assert containers_2[0].getParameterValues()[0].getDefinitionRef().getDest() == "INTEGER-PARAM-DEF"
            assert containers_2[0].getParameterValues()[0].getValue().getValue() == 1
        finally:
            os.remove(file_path)
            document.clear()

    def test_round_trip_configuration_variant_wire_tokens(self):
        """ConfigurationVariant (R3.2.3) round-trips through MODULE-CONFIGURATION,
        including the two literals absent from the R23-11 EcucConfigurationVariantEnum."""
        document = AUTOSAR.getInstance()
        document.clear()
        AUTOSAR.getInstance().setARRelease("3.2.3")
        pkg = document.createARPackage("CvPkg")
        module_configuration = pkg.createModuleConfiguration("Os")
        variant = ConfigurationVariant()
        variant.setValue(ConfigurationVariant.VARIANT_POST_BUILD_LOADABLE)
        module_configuration.setImplementationConfigVariant(variant)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriter().save(file_path, document)
            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            module_2 = document_2.getARPackages()[0].getReferrableElement("Os", ModuleConfiguration)
            parsed_variant = module_2.getImplementationConfigVariant()
            assert isinstance(parsed_variant, ConfigurationVariant)
            assert parsed_variant.getValue() == ConfigurationVariant.VARIANT_POST_BUILD_LOADABLE
        finally:
            os.remove(file_path)
            document.clear()
