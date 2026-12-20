"""Tests for writer data types and compu method handlers."""

import xml.etree.cElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure import (
    ApplicationRuleBasedValueSpecification,
    ApplicationValueSpecification,
    ArrayValueSpecification,
    CompositeRuleBasedValueSpecification,
    NumericalValueSpecification,
    RecordValueSpecification,
    RuleArguments,
    RuleBasedAxisCont,
    RuleBasedValueCont,
    RuleBasedValueSpecification,
    TextValueSpecification,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    ARLiteral,
    Boolean,
    ByteOrderEnum,
    DateTime,
    Float,
    Identifier,
    Integer,
    IntervalTypeEnum,
    Limit,
    MonotonyEnum,
    Numerical,
    PositiveInteger,
    RefType,
    String,
    VerbatimString,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.Datatypes import ApplicationRecordDataType
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements import AutosarParameterRef, AutosarVariableRef
from armodel.models.M2.MSR.AsamHdo.BaseTypes import BaseTypeDirectDefinition
from armodel.models.M2.MSR.AsamHdo.ComputationMethod import (
    Compu,
    CompuConst,
    CompuConstFormulaContent,
    CompuConstNumericContent,
    CompuConstTextContent,
    CompuNominatorDenominator,
    CompuRationalCoeffs,
    CompuScale,
    CompuScaleConstantContents,
    CompuScaleRationalFormula,
    CompuScales,
)
from armodel.models.M2.MSR.AsamHdo.Constraints.GlobalConstraints import (
    DataConstrRule,
    InternalConstrs,
    PhysConstrs,
    ScaleConstr,
    ScaleConstrValidityEnum,
)
from armodel.models.M2.MSR.AsamHdo.Units import SingleLanguageUnitNames
from armodel.models.M2.MSR.DataDictionary.Axis import SwAxisGeneric, SwAxisGrouped, SwAxisIndividual, SwGenericAxisParam, SwGenericAxisParamType
from armodel.models.M2.MSR.DataDictionary.CalibrationParameter import (
    CalprmAxisCategoryEnum,
    SwCalprmAxis,
    SwCalprmAxisSet,
)
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import (
    SwCalibrationAccessEnum,
    SwDataDefProps,
    SwPointerTargetProps,
    ValueList,
)
from armodel.models.M2.MSR.DataDictionary.DatadictionaryProxies import SwCalprmRefProxy, SwVariableRefProxy
from armodel.models.M2.MSR.Documentation.TextModel.InlineTextElements import Superscript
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


def _parent():
    return ET.Element("PARENT")


def _ref(dest, value):
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _literal(text):
    literal = ARLiteral()
    literal.setValue(text)
    return literal


def _numerical(text):
    num = Numerical()
    num.value = text
    return num


def _identifier(text):
    ident = Identifier()
    ident.setValue(text)
    return ident


def _verbatim(text):
    verbatim = VerbatimString()
    verbatim.setValue(text)
    return verbatim


def _float(text):
    num = Float()
    num.value = text
    return num


def _text_scale_contents(text):
    contents = CompuScaleConstantContents()
    const = CompuConst()
    text_content = CompuConstTextContent()
    text_content.vt = _literal(text)
    const.setCompuConstContentType(text_content)
    contents.setCompuConst(const)
    return contents


class TestSwAxisIndividualWriter:
    def test_set_sw_axis_individual_full(self, writer):
        props = SwAxisIndividual()
        props.setInputVariableTypeRef(_ref("VARIABLE-DATA-PROTOTYPE", "/iv"))
        props.setCompuMethodRef(_ref("COMPU-METHOD", "/cm"))
        props.setSwMaxAxisPoints(_numerical("100"))
        props.setSwMinAxisPoints(_numerical("10"))
        props.setDataConstrRef(_ref("DATA-CONSTR", "/dc"))

        parent = _parent()
        writer.writeSwAxisIndividual(parent, props)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SW-AXIS-INDIVIDUAL"
        assert child.find("INPUT-VARIABLE-TYPE-REF").text == "/iv"
        assert child.find("COMPU-METHOD-REF").text == "/cm"
        assert child.find("SW-MAX-AXIS-POINTS").text == "100"
        assert child.find("SW-MIN-AXIS-POINTS").text == "10"
        assert child.find("DATA-CONSTR-REF").text == "/dc"

    def test_set_sw_axis_individual_empty(self, writer):
        props = SwAxisIndividual()
        parent = _parent()
        writer.writeSwAxisIndividual(parent, props)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SW-AXIS-INDIVIDUAL"
        assert child.find("INPUT-VARIABLE-TYPE-REF") is None
        assert child.find("SW-MAX-AXIS-POINTS") is None

    def test_set_sw_axis_individual_writes_variable_refs_and_unit(self, writer):
        props = SwAxisIndividual()
        first = SwVariableRefProxy().setMcDataInstanceVarRef(_ref("MC-DATA-INSTANCE", "/v1"))
        second = SwVariableRefProxy().setMcDataInstanceVarRef(_ref("MC-DATA-INSTANCE", "/v2"))
        props.addSwVariableRef(first).addSwVariableRef(second)
        props.setUnitRef(_ref("UNIT", "/units/u"))

        parent = _parent()
        writer.writeSwAxisIndividual(parent, props)

        child = parent[0]
        assert [proxy.text for proxy in child.findall("SW-VARIABLE-REFS/MC-DATA-INSTANCE-VAR-REF")] == ["/v1", "/v2"]
        assert child.find("UNIT-REF").text == "/units/u"

    def test_set_sw_axis_individual_writes_variable_refs_full_content(self, writer):
        """Each SW-VARIABLE-REF-PROXY group instance is written inline in XSD group order (AUTOSAR-VARIABLE then MC-DATA-INSTANCE-VAR-REF) — no wrapper element named after the group."""
        props = SwAxisIndividual()
        first = SwVariableRefProxy()
        first.setAutosarVariable(AutosarVariableRef().setLocalVariableRef(_ref("VARIABLE-DATA-PROTOTYPE", "/variables/temp")))
        first.setMcDataInstanceVarRef(_ref("MC-DATA-INSTANCE", "/mc/instances/v1"))
        second = SwVariableRefProxy()
        second.setAutosarVariable(AutosarVariableRef().setLocalVariableRef(_ref("VARIABLE-DATA-PROTOTYPE", "/variables/pressure")))
        second.setMcDataInstanceVarRef(_ref("MC-DATA-INSTANCE", "/mc/instances/v2"))
        props.addSwVariableRef(first).addSwVariableRef(second)

        parent = _parent()
        writer.writeSwAxisIndividual(parent, props)

        child = parent[0]
        variables_element = child.find("SW-VARIABLE-REFS")
        assert variables_element is not None
        assert variables_element.find("SW-VARIABLE-REF-PROXY") is None
        assert [element.tag for element in variables_element] == [
            "AUTOSAR-VARIABLE",
            "MC-DATA-INSTANCE-VAR-REF",
            "AUTOSAR-VARIABLE",
            "MC-DATA-INSTANCE-VAR-REF",
        ]
        local_refs = variables_element.findall("AUTOSAR-VARIABLE/LOCAL-VARIABLE-REF")
        assert [ref.text for ref in local_refs] == ["/variables/temp", "/variables/pressure"]
        assert local_refs[0].attrib.get("DEST") == "VARIABLE-DATA-PROTOTYPE"
        assert [ref.text for ref in variables_element.findall("MC-DATA-INSTANCE-VAR-REF")] == ["/mc/instances/v1", "/mc/instances/v2"]


class TestSwAxisGroupedWriter:
    def test_set_sw_axis_grouped(self, writer):
        props = SwAxisGrouped()
        props.setSharedAxisTypeRef(_ref("APPLICATION-PRIMITIVE-DATA-TYPE", "/shared"))
        props.setSwAxisIndex(_literal("1"))
        props.setSwCalprmRef(SwCalprmRefProxy().setMcDataInstanceRef(_ref("MC-DATA-INSTANCE", "/calprm")))

        parent = _parent()
        writer.writeSwAxisGrouped(parent, props)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SW-AXIS-GROUPED"
        ref_el = child.find("SHARED-AXIS-TYPE-REF")
        assert ref_el is not None
        assert ref_el.text == "/shared"
        assert ref_el.attrib.get("DEST") == "APPLICATION-PRIMITIVE-DATA-TYPE"
        assert child.find("SW-AXIS-INDEX").text == "1"
        assert child.find("MC-DATA-INSTANCE-REF").text == "/calprm"

    def test_set_sw_generic_axis_param_type_writes_data_constraint(self, writer):
        param_type = SwGenericAxisParamType(parent=AUTOSAR.getInstance(), short_name="param")
        param_type.setDataConstrRef(_ref("DATA-CONSTR", "/constraints/axis"))

        parent = _parent()
        writer.writeSwGenericAxisParamType(parent, param_type)

        child = parent[0]
        assert child.tag == "SW-GENERIC-AXIS-PARAM-TYPE"
        assert child.find("SHORT-NAME").text == "param"
        assert child.find("DATA-CONSTR-REF").text == "/constraints/axis"

    def test_set_sw_axis_grouped_writes_calprm_ref_proxy_content_inline(self, writer):
        """The SW-CALPRM-REF-PROXY group members (AR-PARAMETER, MC-DATA-INSTANCE-REF) are written inline in XSD group order — no wrapper element named after the group."""
        proxy = SwCalprmRefProxy()
        proxy.setArParameter(AutosarParameterRef().setLocalParameterRef(_ref("PARAMETER-DATA-PROTOTYPE", "/params/shift")))
        proxy.setMcDataInstanceRef(_ref("MC-DATA-INSTANCE", "/mc/instances/axis1"))
        props = SwAxisGrouped()
        props.setSwCalprmRef(proxy)

        parent = _parent()
        writer.writeSwAxisGrouped(parent, props)

        child = parent[0]
        assert child.tag == "SW-AXIS-GROUPED"
        assert child.find("SW-CALPRM-REF-PROXY") is None
        assert [element.tag for element in child if element.tag in ("AR-PARAMETER", "MC-DATA-INSTANCE-REF")] == ["AR-PARAMETER", "MC-DATA-INSTANCE-REF"]
        local_ref = child.find("AR-PARAMETER/LOCAL-PARAMETER-REF")
        assert local_ref.text == "/params/shift"
        assert local_ref.attrib.get("DEST") == "PARAMETER-DATA-PROTOTYPE"
        mc_ref = child.find("MC-DATA-INSTANCE-REF")
        assert mc_ref.text == "/mc/instances/axis1"
        assert mc_ref.attrib.get("DEST") == "MC-DATA-INSTANCE"


class TestSwCalprmRefProxyRoundTrip:
    def test_round_trip_via_sw_axis_grouped(self):
        import os
        import tempfile

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        pkg = document.createARPackage("AUTOSAR")
        data_type = pkg.createApplicationPrimitiveDataType("SharedAxisParam")
        axis_set = SwCalprmAxisSet()
        axis = SwCalprmAxis()
        props = SwAxisGrouped()
        props.setSharedAxisTypeRef(_ref("APPLICATION-PRIMITIVE-DATA-TYPE", "/axis/types/shared"))
        props.setSwAxisIndex(_literal("1"))
        proxy = SwCalprmRefProxy()
        proxy.setArParameter(AutosarParameterRef().setLocalParameterRef(_ref("PARAMETER-DATA-PROTOTYPE", "/params/shift")))
        proxy.setMcDataInstanceRef(_ref("MC-DATA-INSTANCE", "/mc/instances/axis1"))
        props.setSwCalprmRef(proxy)
        axis.setSwCalprmAxisTypeProps(props)
        axis_set.addSwCalprmAxis(axis)
        sw_data_def_props = SwDataDefProps()
        sw_data_def_props.setSwCalprmAxisSet(axis_set)
        data_type.setSwDataDefProps(sw_data_def_props)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            data_type_2 = document_2.getARPackages()[0].getApplicationPrimitiveDataTypes()[0]
            axis_2 = data_type_2.getSwDataDefProps().getSwCalprmAxisSet().getSwCalprmAxises()[0]
            props_2 = axis_2.getSwCalprmAxisTypeProps()
            assert isinstance(props_2, SwAxisGrouped)
            assert props_2.getSharedAxisTypeRef().getValue() == "/axis/types/shared"
            assert props_2.getSwAxisIndex().getValue() == "1"
            proxy_2 = props_2.getSwCalprmRef()
            assert proxy_2 is not None
            local_ref_2 = proxy_2.getArParameter().getLocalParameterRef()
            assert local_ref_2.getValue() == "/params/shift"
            assert local_ref_2.getDest() == "PARAMETER-DATA-PROTOTYPE"
            assert proxy_2.getMcDataInstanceRef().getValue() == "/mc/instances/axis1"
            assert proxy_2.getMcDataInstanceRef().getDest() == "MC-DATA-INSTANCE"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestSwVariableRefProxyRoundTrip:
    def test_round_trip_variable_refs_via_sw_axis_individual(self):
        import os
        import tempfile

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        pkg = document.createARPackage("AUTOSAR")
        data_type = pkg.createApplicationPrimitiveDataType("AxisParam")
        axis_set = SwCalprmAxisSet()
        axis = SwCalprmAxis()
        props = SwAxisIndividual()
        first = SwVariableRefProxy()
        first.setAutosarVariable(AutosarVariableRef().setLocalVariableRef(_ref("VARIABLE-DATA-PROTOTYPE", "/variables/temp")))
        first.setMcDataInstanceVarRef(_ref("MC-DATA-INSTANCE", "/mc/instances/v1"))
        second = SwVariableRefProxy()
        second.setAutosarVariable(AutosarVariableRef().setLocalVariableRef(_ref("VARIABLE-DATA-PROTOTYPE", "/variables/pressure")))
        second.setMcDataInstanceVarRef(_ref("MC-DATA-INSTANCE", "/mc/instances/v2"))
        props.addSwVariableRef(first).addSwVariableRef(second)
        axis.setSwCalprmAxisTypeProps(props)
        axis_set.addSwCalprmAxis(axis)
        sw_data_def_props = SwDataDefProps()
        sw_data_def_props.setSwCalprmAxisSet(axis_set)
        data_type.setSwDataDefProps(sw_data_def_props)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            data_type_2 = document_2.getARPackages()[0].getApplicationPrimitiveDataTypes()[0]
            axis_2 = data_type_2.getSwDataDefProps().getSwCalprmAxisSet().getSwCalprmAxises()[0]
            props_2 = axis_2.getSwCalprmAxisTypeProps()
            assert isinstance(props_2, SwAxisIndividual)
            refs_2 = props_2.getSwVariableRefs()
            assert len(refs_2) == 2
            assert refs_2[0].getAutosarVariable().getLocalVariableRef().getValue() == "/variables/temp"
            assert refs_2[0].getMcDataInstanceVarRef().getValue() == "/mc/instances/v1"
            assert refs_2[1].getAutosarVariable().getLocalVariableRef().getValue() == "/variables/pressure"
            assert refs_2[1].getMcDataInstanceVarRef().getValue() == "/mc/instances/v2"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_sw_host_variable_with_ar_object_attributes(self):
        """SW-HOST-VARIABLE is typed by the SW-VARIABLE-REF-PROXY complexType — the proxy's S/T (writeARObject on the element) survive a save/load round-trip."""
        import os
        import tempfile

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        pkg = document.createARPackage("AUTOSAR")
        data_type = pkg.createApplicationPrimitiveDataType("HostVarParam")
        checksum = String()
        checksum.setValue("4321")
        timestamp = DateTime()
        timestamp.setValue("2024-06-01T12:00:00Z")
        host_variable = SwVariableRefProxy()
        host_variable.setChecksum(checksum)
        host_variable.setTimestamp(timestamp)
        host_variable.setAutosarVariable(AutosarVariableRef().setLocalVariableRef(_ref("VARIABLE-DATA-PROTOTYPE", "/variables/host")))
        host_variable.setMcDataInstanceVarRef(_ref("MC-DATA-INSTANCE", "/mc/instances/host"))
        sw_data_def_props = SwDataDefProps()
        sw_data_def_props.setSwHostVariable(host_variable)
        data_type.setSwDataDefProps(sw_data_def_props)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            xml = open(file_path, encoding="utf-8").read()
            assert 'SW-HOST-VARIABLE S="4321"' in xml

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            data_type_2 = document_2.getARPackages()[0].getApplicationPrimitiveDataTypes()[0]
            host_variable_2 = data_type_2.getSwDataDefProps().getSwHostVariable()
            assert host_variable_2 is not None
            assert host_variable_2.getChecksum() is not None
            assert host_variable_2.getChecksum().getValue() == "4321"
            assert host_variable_2.getTimestamp() is not None
            assert host_variable_2.getTimestamp().getValue() == "2024-06-01T12:00:00Z"
            assert host_variable_2.getAutosarVariable().getLocalVariableRef().getValue() == "/variables/host"
            assert host_variable_2.getMcDataInstanceVarRef().getValue() == "/mc/instances/host"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestSwGenericAxisParamWriter:
    def test_set_sw_generic_axis_param_element_order_and_values(self, writer):
        """SW-GENERIC-AXIS-PARAM-TYPE-REF (sequenceOffset 20) precedes the VF list (30) per XSD group SW-GENERIC-AXIS-PARAM."""
        param = SwGenericAxisParam()
        param.setSwGenericAxisParamTypeRef(_ref("SW-GENERIC-AXIS-PARAM-TYPE", "/axis/types/fixed/shift"))
        param.addVf(_numerical("1.5"))
        param.addVf(_numerical("-2.25e-3"))

        parent = _parent()
        writer.writeSwGenericAxisParam(parent, param)

        child = parent[0]
        assert child.tag == "SW-GENERIC-AXIS-PARAM"
        assert [element.tag for element in child] == ["SW-GENERIC-AXIS-PARAM-TYPE-REF", "VF", "VF"]
        ref_el = child.find("SW-GENERIC-AXIS-PARAM-TYPE-REF")
        assert ref_el.text == "/axis/types/fixed/shift"
        assert ref_el.attrib.get("DEST") == "SW-GENERIC-AXIS-PARAM-TYPE"
        assert [vf.text for vf in child.findall("VF")] == ["1.5", "-2.25e-3"]

    def test_set_sw_generic_axis_param_omits_unset_members(self, writer):
        param = SwGenericAxisParam()
        parent = _parent()
        writer.writeSwGenericAxisParam(parent, param)

        child = parent[0]
        assert child.tag == "SW-GENERIC-AXIS-PARAM"
        assert len(list(child)) == 0


class TestSwGenericAxisParamRoundTrip:
    def test_round_trip_via_sw_axis_individual(self):
        import os
        import tempfile

        from armodel.parser.arxml_parser import ARXMLParser

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        pkg = document.createARPackage("AUTOSAR")
        data_type = pkg.createApplicationPrimitiveDataType("AxisParam")
        axis_set = SwCalprmAxisSet()
        axis = SwCalprmAxis()
        props = SwAxisIndividual()
        generic = SwAxisGeneric()
        generic.setSwAxisTypeRef(_ref("SW-AXIS-TYPE", "/axis/types/fixed"))
        param = SwGenericAxisParam()
        param.setSwGenericAxisParamTypeRef(_ref("SW-GENERIC-AXIS-PARAM-TYPE", "/axis/types/fixed/shift"))
        param.addVf(_numerical("1.5"))
        param.addVf(_numerical("2.5"))
        generic.addSwGenericAxisParam(param)
        props.setSwAxisGeneric(generic)
        axis.setSwCalprmAxisTypeProps(props)
        axis_set.addSwCalprmAxis(axis)
        sw_data_def_props = SwDataDefProps()
        sw_data_def_props.setSwCalprmAxisSet(axis_set)
        data_type.setSwDataDefProps(sw_data_def_props)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            data_type_2 = document_2.getARPackages()[0].getApplicationPrimitiveDataTypes()[0]
            axis_2 = data_type_2.getSwDataDefProps().getSwCalprmAxisSet().getSwCalprmAxises()[0]
            props_2 = axis_2.getSwCalprmAxisTypeProps()
            assert isinstance(props_2, SwAxisIndividual)
            generic_2 = props_2.getSwAxisGeneric()
            assert generic_2 is not None
            assert generic_2.getSwAxisTypeRef().getValue() == "/axis/types/fixed"
            assert generic_2.getSwAxisTypeRef().getDest() == "SW-AXIS-TYPE"
            params_2 = generic_2.getSwGenericAxisParams()
            assert len(params_2) == 1
            param_2 = params_2[0]
            assert param_2.getSwGenericAxisParamTypeRef().getValue() == "/axis/types/fixed/shift"
            assert param_2.getSwGenericAxisParamTypeRef().getDest() == "SW-GENERIC-AXIS-PARAM-TYPE"
            vfs_2 = param_2.getVfs()
            assert len(vfs_2) == 2
            assert vfs_2[0].getValue() == 1.5
            assert vfs_2[1].getValue() == 2.5
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestSwCalprmAxisWriter:
    def test_set_sw_calprm_axis_none(self, writer):
        parent = _parent()
        writer.setSwCalprmAxis(parent, None)
        assert len(parent) == 0

    def test_set_sw_calprm_axis_individual(self, writer):
        axis = SwCalprmAxis()
        axis.setSwAxisIndex(_literal("1"))
        axis.setCategory(CalprmAxisCategoryEnum().setValue(CalprmAxisCategoryEnum.FIX_AXIS))
        individual = SwAxisIndividual()
        individual.setSwMaxAxisPoints(_numerical("50"))
        axis.setSwCalprmAxisTypeProps(individual)

        parent = _parent()
        writer.setSwCalprmAxis(parent, axis)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SW-CALPRM-AXIS"
        assert child.find("SW-AXIS-INDEX").text == "1"
        assert child.find("CATEGORY").text == "FIX_AXIS"
        assert child.find("SW-AXIS-INDIVIDUAL") is not None
        assert child.find("SW-AXIS-INDIVIDUAL/SW-MAX-AXIS-POINTS").text == "50"

    def test_set_sw_calprm_axis_grouped(self, writer):
        axis = SwCalprmAxis()
        axis.setSwAxisIndex(_literal("2"))
        axis.setCategory(CalprmAxisCategoryEnum().setValue(CalprmAxisCategoryEnum.STD_AXIS))
        grouped = SwAxisGrouped()
        grouped.setSharedAxisTypeRef(_ref("SW-CALPRM-AXIS", "/g"))
        axis.setSwCalprmAxisTypeProps(grouped)

        parent = _parent()
        writer.setSwCalprmAxis(parent, axis)

        child = parent[0]
        assert child.tag == "SW-CALPRM-AXIS"
        assert child.find("SW-AXIS-INDEX").text == "2"
        assert child.find("CATEGORY").text == "STD_AXIS"
        assert child.find("SW-AXIS-GROUPED") is not None
        assert child.find("SW-AXIS-GROUPED/SHARED-AXIS-TYPE-REF").text == "/g"

    def test_set_sw_calprm_axis_unsupported_props_warning(self):
        w = ARXMLWriterR4_0_3(options={"warning": True})

        class FakeProps:
            pass

        axis = SwCalprmAxis()
        axis.setSwCalprmAxisTypeProps(FakeProps())

        parent = _parent()
        w.setSwCalprmAxis(parent, axis)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SW-CALPRM-AXIS"


class TestSwCalprmAxisSetWriter:
    def test_set_sw_calprm_axis_set_empty(self, writer):
        ax_set = SwCalprmAxisSet()
        parent = _parent()
        writer.setSwCalprmAxisSet(parent, "SW-CALPRM-AXIS-SET", ax_set)
        assert len(parent) == 0

    def test_set_sw_calprm_axis_set_with_axes(self, writer):
        ax_set = SwCalprmAxisSet()
        axis1 = SwCalprmAxis()
        axis1.category = CalprmAxisCategoryEnum().setValue(CalprmAxisCategoryEnum.FIX_AXIS)
        axis2 = SwCalprmAxis()
        axis2.category = CalprmAxisCategoryEnum().setValue(CalprmAxisCategoryEnum.STD_AXIS)
        ax_set.addSwCalprmAxis(axis1)
        ax_set.addSwCalprmAxis(axis2)

        parent = _parent()
        writer.setSwCalprmAxisSet(parent, "SW-CALPRM-AXIS-SET", ax_set)

        assert len(parent) == 1
        outer = parent[0]
        assert outer.tag == "SW-CALPRM-AXIS-SET"
        axes = outer.findall("SW-CALPRM-AXIS")
        assert len(axes) == 2
        assert axes[0].find("CATEGORY").text == "FIX_AXIS"
        assert axes[1].find("CATEGORY").text == "STD_AXIS"


class TestSwPointerTargetPropsWriter:
    def test_set_sw_pointer_target_props_none(self, writer):
        parent = _parent()
        writer.setSwPointerTargetProps(parent, "SW-POINTER-TARGET-PROPS", None)
        assert len(parent) == 0

    def test_set_sw_pointer_target_props_with_data_def(self, writer):
        props = SwPointerTargetProps()
        props.setTargetCategory(_literal("VOID"))
        sub_props = SwDataDefProps()
        sub_ref = _ref("SW-BASE-TYPE", "/bt")
        sub_props.setBaseTypeRef(sub_ref)
        sub_props.setSwCalprmAxisSet(SwCalprmAxisSet())
        props.setSwDataDefProps(sub_props)

        parent = _parent()
        writer.setSwPointerTargetProps(parent, "SW-POINTER-TARGET-PROPS", props)

        assert len(parent) == 1
        outer = parent[0]
        assert outer.tag == "SW-POINTER-TARGET-PROPS"
        assert outer.find("TARGET-CATEGORY").text == "VOID"
        sddp = outer.find("SW-DATA-DEF-PROPS")
        assert sddp is not None
        cond = sddp.find("SW-DATA-DEF-PROPS-VARIANTS/SW-DATA-DEF-PROPS-CONDITIONAL")
        assert cond is not None
        assert cond.find("BASE-TYPE-REF").text == "/bt"


class TestSwDataDefPropsWriter:
    def test_set_sw_data_def_props_none(self, writer):
        parent = _parent()
        writer.setSwDataDefProps(parent, "SW-DATA-DEF-PROPS", None)
        assert len(parent) == 0

    def test_set_sw_data_def_props_full(self, writer):
        props = SwDataDefProps()
        props.setBaseTypeRef(_ref("SW-BASE-TYPE", "/bt"))
        props.setSwAddrMethodRef(_ref("SW-ADDR-METHOD", "/am"))
        props.setSwCalibrationAccess(SwCalibrationAccessEnum().setValue(SwCalibrationAccessEnum.READ_ONLY))
        props.setCompuMethodRef(_ref("COMPU-METHOD", "/cm"))
        props.setStepSize(_float("0.5"))
        props.setDataConstrRef(_ref("DATA-CONSTR", "/dc"))
        props.setImplementationDataTypeRef(_ref("IMPLEMENTATION-DATA-TYPE", "/idt"))
        props.setSwImplPolicy(_literal("STANDARD"))
        props.setSwIntendedResolution(_numerical("8"))
        props.setSwRecordLayoutRef(_ref("SW-RECORD-LAYOUT", "/rl"))
        props.setValueAxisDataTypeRef(_ref("APPLICATION-PRIMITIVE-DATA-TYPE", "/vad"))
        props.setUnitRef(_ref("UNIT", "/u"))

        ax_set = SwCalprmAxisSet()
        ax = SwCalprmAxis()
        ax.category = CalprmAxisCategoryEnum().setValue(CalprmAxisCategoryEnum.FIX_AXIS)
        ax_set.addSwCalprmAxis(ax)
        props.setSwCalprmAxisSet(ax_set)

        ptr_props = SwPointerTargetProps()
        ptr_props.setTargetCategory(_literal("PTR"))
        props.setSwPointerTargetProps(ptr_props)

        parent = _parent()
        writer.setSwDataDefProps(parent, "SW-DATA-DEF-PROPS", props)

        outer = parent.find("SW-DATA-DEF-PROPS")
        assert outer is not None
        variants = outer.find("SW-DATA-DEF-PROPS-VARIANTS")
        assert variants is not None
        cond = variants.find("SW-DATA-DEF-PROPS-CONDITIONAL")
        assert cond is not None
        assert cond.find("BASE-TYPE-REF").text == "/bt"
        assert cond.find("SW-ADDR-METHOD-REF").text == "/am"
        assert cond.find("SW-CALIBRATION-ACCESS").text == "READ-ONLY"
        assert cond.find("COMPU-METHOD-REF").text == "/cm"
        assert cond.find("STEP-SIZE").text == "0.5"
        assert cond.find("DATA-CONSTR-REF").text == "/dc"
        assert cond.find("IMPLEMENTATION-DATA-TYPE-REF").text == "/idt"
        assert cond.find("SW-IMPL-POLICY").text == "STANDARD"
        assert cond.find("SW-INTENDED-RESOLUTION").text == "8"
        assert cond.find("SW-RECORD-LAYOUT-REF").text == "/rl"
        assert cond.find("VALUE-AXIS-DATA-TYPE-REF").text == "/vad"
        assert cond.find("UNIT-REF").text == "/u"
        assert cond.find("SW-CALPRM-AXIS-SET") is not None
        assert cond.find("SW-POINTER-TARGET-PROPS/TARGET-CATEGORY").text == "PTR"


class TestApplicationPrimitiveDataTypeWriter:
    def test_write_application_primitive_data_type(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        data_type = pkg.createApplicationPrimitiveDataType("Speed")

        parent = _parent()
        writer.writeApplicationPrimitiveDataType(parent, data_type)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "APPLICATION-PRIMITIVE-DATA-TYPE"
        assert child.find("SHORT-NAME").text == "Speed"

    def test_write_application_primitive_data_type_with_props(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        data_type = pkg.createApplicationPrimitiveDataType("Speed")
        props = SwDataDefProps()
        props.setCompuMethodRef(_ref("COMPU-METHOD", "/cm"))
        props.setSwCalprmAxisSet(SwCalprmAxisSet())
        data_type.setSwDataDefProps(props)

        parent = _parent()
        writer.writeApplicationPrimitiveDataType(parent, data_type)

        child = parent[0]
        sddp = child.find("SW-DATA-DEF-PROPS")
        assert sddp is not None
        cond = sddp.find("SW-DATA-DEF-PROPS-VARIANTS/SW-DATA-DEF-PROPS-CONDITIONAL")
        assert cond.find("COMPU-METHOD-REF").text == "/cm"

    def test_write_application_data_type_inherited_shape(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        data_type = pkg.createApplicationPrimitiveDataType("Speed")

        parent = _parent()
        writer.setApplicationDataType(parent, data_type)

        assert parent.find("SHORT-NAME").text == "Speed"
        assert parent.find("SW-DATA-DEF-PROPS") is None


class TestDataPrototypeWriter:
    def test_write_dataprototype(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        record = pkg.createApplicationRecordDataType("Record")
        element = record.createApplicationRecordElement("Field")

        parent = ET.Element("ELEMENT")
        writer.writeDataPrototype(parent, element)

        assert parent.find("SHORT-NAME").text == "Field"


class TestApplicationRecordElementWriter:
    def test_write_application_record_element(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        record = pkg.createApplicationRecordDataType("Record")
        element = record.createApplicationRecordElement("Field")
        element.setTypeTRef(_ref("APPLICATION-PRIMITIVE-DATA-TYPE", "/apt"))

        parent = ET.Element("ELEMENTS")
        writer.writeApplicationRecordElement(parent, element)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "APPLICATION-RECORD-ELEMENT"
        assert child.find("SHORT-NAME").text == "Field"
        assert child.find("TYPE-TREF").text == "/apt"

    def test_write_application_record_element_is_optional(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        record_element = pkg.createApplicationRecordDataType("Record").createApplicationRecordElement("Element")
        record_element.setIsOptional(Boolean().setValue(True))

        parent = ET.Element("ELEMENTS")
        writer.writeApplicationRecordElement(parent, record_element)

        child = parent[0]
        assert child.tag == "APPLICATION-RECORD-ELEMENT"
        assert child.find("IS-OPTIONAL").text == "true"

    def test_write_application_composite_element_data_prototype_type_tref(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        record = pkg.createApplicationRecordDataType("Record")
        element = record.createApplicationRecordElement("Field")
        element.setTypeTRef(_ref("APPLICATION-DATA-TYPE", "/apt"))

        parent = ET.Element("ELEMENT")
        writer.writeApplicationCompositeElementDataPrototype(parent, element)

        assert parent.find("SHORT-NAME").text == "Field"
        assert parent.find("TYPE-TREF").text == "/apt"
        assert parent.find("TYPE-TREF").get("DEST") == "APPLICATION-DATA-TYPE"

    def test_write_application_composite_element_data_prototype_without_type(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        record = pkg.createApplicationRecordDataType("Record")
        element = record.createApplicationRecordElement("Field")

        parent = ET.Element("ELEMENT")
        writer.writeApplicationCompositeElementDataPrototype(parent, element)

        assert parent.find("SHORT-NAME").text == "Field"
        assert parent.find("TYPE-TREF") is None


class TestApplicationArrayElementRoundTrip:
    def test_round_trip_application_array_element(self):
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR as _AUTOSAR
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger
        from armodel.parser.arxml_parser import ARXMLParser

        _AUTOSAR.getInstance().setARRelease("R23-11")
        document = _AUTOSAR.getInstance()
        document.clear()
        pkg = document.createARPackage("AUTOSAR")
        array_type = pkg.createApplicationArrayDataType("MyArrayType")
        array_type.setDynamicArraySizeProfile(_literal("myProfile"))
        element = array_type.createApplicationArrayElement("MyArrayElement")
        element.setArraySizeHandling(_literal("ALL-INDICES-SAME-ARRAY-SIZE"))
        element.setArraySizeSemantics(_literal("FIXED-SIZE"))
        element.setIndexDataTypeRef(_ref("APPLICATION-PRIMITIVE-DATA-TYPE", "/AUTOSAR/myIndexDataType"))
        element.setMaxNumberOfElements(PositiveInteger().setValue("8"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = _AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            array_type_2 = document_2.getARPackages()[0].getApplicationArrayDataTypes()[0]
            assert array_type_2.getDynamicArraySizeProfile().getValue() == "myProfile"
            element_2 = array_type_2.getApplicationArrayElement()
            assert element_2 is not None
            assert element_2.getShortName() == "MyArrayElement"
            assert element_2.getArraySizeHandling().getValue() == "ALL-INDICES-SAME-ARRAY-SIZE"
            assert element_2.getArraySizeSemantics().getValue() == "FIXED-SIZE"
            assert element_2.getIndexDataTypeRef().getValue() == "/AUTOSAR/myIndexDataType"
            assert element_2.getIndexDataTypeRef().getDest() == "APPLICATION-PRIMITIVE-DATA-TYPE"
            assert element_2.getMaxNumberOfElements().getValue() == 8
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestApplicationRecordDataTypeWriter:
    def test_write_application_record_data_type(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        record = pkg.createApplicationRecordDataType("Point")
        record.createApplicationRecordElement("X")
        record.createApplicationRecordElement("Y")

        parent = _parent()
        writer.writeApplicationRecordDataType(parent, record)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "APPLICATION-RECORD-DATA-TYPE"
        assert child.find("SHORT-NAME").text == "Point"
        elements = child.find("ELEMENTS")
        assert elements is not None
        assert len(elements.findall("APPLICATION-RECORD-ELEMENT")) == 2

    def test_write_application_record_data_type_no_elements(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        record = pkg.createApplicationRecordDataType("Empty")

        parent = _parent()
        writer.writeApplicationRecordDataType(parent, record)

        child = parent[0]
        assert child.tag == "APPLICATION-RECORD-DATA-TYPE"
        assert child.find("ELEMENTS") is None

    def test_write_application_record_data_type_unsupported_element_warning(self):
        w = ARXMLWriterR4_0_3(options={"warning": True})
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        record = pkg.createApplicationRecordDataType("WithBad")

        record.elements.append("not-an-element")

        parent = _parent()
        w.writeApplicationRecordDataType(parent, record)

        child = parent[0]
        assert child.tag == "APPLICATION-RECORD-DATA-TYPE"
        assert child.find("ELEMENTS") is not None

    def test_write_application_record_data_type_element_field_values(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        record = pkg.createApplicationRecordDataType("Point")
        x = record.createApplicationRecordElement("X")
        x.setTypeTRef(_ref("APPLICATION-PRIMITIVE-DATA-TYPE", "/apt"))
        x.setIsOptional(Boolean().setValue(True))
        y = record.createApplicationRecordElement("Y")
        y.setTypeTRef(_ref("APPLICATION-RECORD-DATA-TYPE", "/apt2"))

        parent = _parent()
        writer.writeApplicationRecordDataType(parent, record)

        elements = parent[0].find("ELEMENTS")
        assert elements is not None
        written = elements.findall("APPLICATION-RECORD-ELEMENT")
        assert [e.find("SHORT-NAME").text for e in written] == ["X", "Y"]
        assert written[0].find("TYPE-TREF").text == "/apt"
        assert written[0].find("TYPE-TREF").get("DEST") == "APPLICATION-PRIMITIVE-DATA-TYPE"
        assert written[0].find("IS-OPTIONAL").text == "true"
        assert written[1].find("TYPE-TREF").text == "/apt2"
        assert written[1].find("TYPE-TREF").get("DEST") == "APPLICATION-RECORD-DATA-TYPE"
        assert written[1].find("IS-OPTIONAL") is None

    def test_application_record_data_type_round_trip_preserves_element_fields(self):
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR as _AUTOSAR
        from armodel.parser.arxml_parser import ARXMLParser

        _AUTOSAR.getInstance().setARRelease("R23-11")
        document = _AUTOSAR.getInstance()
        document.clear()
        pkg = document.createARPackage("AUTOSAR")
        record_type = pkg.createApplicationRecordDataType("Point")
        x = record_type.createApplicationRecordElement("X")
        x.setTypeTRef(_ref("APPLICATION-PRIMITIVE-DATA-TYPE", "/AUTOSAR/apt"))
        x.setIsOptional(Boolean().setValue(True))
        y = record_type.createApplicationRecordElement("Y")
        y.setTypeTRef(_ref("APPLICATION-PRIMITIVE-DATA-TYPE", "/AUTOSAR/apt2"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = _AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            record_type_2 = document_2.getARPackages()[0].getApplicationDataType()[0]
            assert isinstance(record_type_2, ApplicationRecordDataType)
            elements = record_type_2.getElements()
            assert [e.getShortName() for e in elements] == ["X", "Y"]
            assert elements[0].getTypeTRef().getValue() == "/AUTOSAR/apt"
            assert elements[0].getTypeTRef().getDest() == "APPLICATION-PRIMITIVE-DATA-TYPE"
            assert elements[0].getIsOptional().getValue() is True
            assert elements[1].getTypeTRef().getValue() == "/AUTOSAR/apt2"
            assert elements[1].getIsOptional() is None
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_application_record_data_type_round_trip_without_elements(self):
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR as _AUTOSAR
        from armodel.parser.arxml_parser import ARXMLParser

        _AUTOSAR.getInstance().setARRelease("R23-11")
        document = _AUTOSAR.getInstance()
        document.clear()
        pkg = document.createARPackage("AUTOSAR")
        pkg.createApplicationRecordDataType("Empty")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = _AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            record_type_2 = document_2.getARPackages()[0].getApplicationDataType()[0]
            assert record_type_2.getElements() == []
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestSetApplicationCompositeDataTypeWriter:
    def test_set_application_composite_data_type(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        record = pkg.createApplicationRecordDataType("Comp")

        parent = ET.Element("WRAPPER")
        writer.setApplicationCompositeDataType(parent, record)

        assert parent.find("SW-DATA-DEF-PROPS") is None


class TestWriteApplicationDataTypesWriter:
    def test_write_application_data_types_dispatch(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        pkg.createApplicationPrimitiveDataType("Primitive")
        pkg.createApplicationRecordDataType("Record")

        parent = ET.Element("ELEMENTS")
        writer.writeApplicationDataTypes(parent, pkg)

        tags = [child.tag for child in parent]
        assert "APPLICATION-PRIMITIVE-DATA-TYPE" in tags
        assert "APPLICATION-RECORD-DATA-TYPE" in tags

    def test_write_application_data_types_unsupported_warning(self):
        w = ARXMLWriterR4_0_3(options={"warning": True})
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("AppPkg")
        pkg.createApplicationArrayDataType("Array")

        parent = ET.Element("ELEMENTS")
        w.writeApplicationDataTypes(parent, pkg)

        assert len(parent) == 0


class TestBaseTypeDirectDefinitionWriter:
    def test_set_base_type_direct_definition(self, writer):
        btd = BaseTypeDirectDefinition()
        btd.setBaseTypeSize(_numerical("32"))
        btd.setBaseTypeEncoding(_literal("IEEE754"))
        btd.setByteOrder(ByteOrderEnum().setValue(ByteOrderEnum.OPAQUE))
        btd.setMemAlignment(_numerical("4"))
        btd.setNativeDeclaration(_literal("FLOAT"))

        parent = _parent()
        writer.setBaseTypeDirectDefinition(parent, btd)

        assert parent.find("BASE-TYPE-SIZE").text == "32"
        assert parent.find("BASE-TYPE-ENCODING").text == "IEEE754"
        assert parent.find("BYTE-ORDER").text == "OPAQUE"
        assert parent.find("MEM-ALIGNMENT").text == "4"
        assert parent.find("NATIVE-DECLARATION").text == "FLOAT"

        # Elements are emitted in XSD sequenceOffset order (70, 90, 100, 110, 120)
        assert [child.tag for child in parent] == [
            "BASE-TYPE-SIZE",
            "BASE-TYPE-ENCODING",
            "MEM-ALIGNMENT",
            "BYTE-ORDER",
            "NATIVE-DECLARATION",
        ]

    def test_set_base_type_direct_definition_empty(self, writer):
        btd = BaseTypeDirectDefinition()
        parent = _parent()
        writer.setBaseTypeDirectDefinition(parent, btd)
        assert len(parent) == 0


class TestSwBaseTypeWriter:
    def test_write_sw_base_type(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("BaseTypes")
        base = pkg.createSwBaseType("uint8")
        base.getBaseTypeDefinition().setBaseTypeSize(_numerical("8"))
        base.getBaseTypeDefinition().setNativeDeclaration(_literal("uint8_t"))

        parent = _parent()
        writer.writeSwBaseType(parent, base)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "SW-BASE-TYPE"
        assert child.find("SHORT-NAME").text == "uint8"
        assert child.find("BASE-TYPE-SIZE").text == "8"
        assert child.find("NATIVE-DECLARATION").text == "uint8_t"


class TestCompuNominatorDenominatorWriter:
    def test_write_compu_nominator_denominator(self, writer):
        nd = CompuNominatorDenominator()
        nd.addV(Numerical().setValue("1.0"))
        nd.addV(Numerical().setValue("2.0"))

        parent = _parent()
        writer.writeCompuNominatorDenominator(parent, "COMPU-NUMERATOR", nd)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "COMPU-NUMERATOR"
        vs = child.findall("V")
        assert len(vs) == 2
        assert vs[0].text == "1.0"
        assert vs[1].text == "2.0"

    def test_write_compu_nominator_denominator_empty(self, writer):
        nd = CompuNominatorDenominator()
        parent = _parent()
        writer.writeCompuNominatorDenominator(parent, "COMPU-DENOMINATOR", nd)

        child = parent[0]
        assert child.tag == "COMPU-DENOMINATOR"
        assert child.findall("V") == []


class TestCompuScaleRationalFormulaWriter:
    def test_write_compu_scale_rational_formula_no_coeffs(self, writer):
        contents = CompuScaleRationalFormula()
        parent = _parent()
        writer.writeCompuScaleRationalFormula(parent, contents)
        assert len(parent) == 0

    def test_write_compu_scale_rational_formula_with_coeffs(self, writer):
        contents = CompuScaleRationalFormula()
        coeffs = CompuRationalCoeffs()
        num = CompuNominatorDenominator()
        num.addV(Numerical().setValue("1.0"))
        num.addV(Numerical().setValue("2.0"))
        den = CompuNominatorDenominator()
        den.addV(Numerical().setValue("3.0"))
        coeffs.setCompuNumerator(num)
        coeffs.setCompuDenominator(den)
        contents.setCompuRationalCoeffs(coeffs)

        parent = _parent()
        writer.writeCompuScaleRationalFormula(parent, contents)

        assert len(parent) == 1
        coeffs_tag = parent[0]
        assert coeffs_tag.tag == "COMPU-RATIONAL-COEFFS"
        num_tag = coeffs_tag.find("COMPU-NUMERATOR")
        assert num_tag is not None
        assert [v.text for v in num_tag.findall("V")] == ["1.0", "2.0"]
        den_tag = coeffs_tag.find("COMPU-DENOMINATOR")
        assert den_tag is not None
        assert [v.text for v in den_tag.findall("V")] == ["3.0"]


class TestCompuScaleConstantContentsWriter:
    def test_write_compu_scale_constant_contents_text(self, writer):
        contents = CompuScaleConstantContents()
        const = CompuConst()
        text_content = CompuConstTextContent()
        text_content.setVt(_verbatim("Active"))
        const.setCompuConstContentType(text_content)
        contents.setCompuConst(const)

        parent = _parent()
        writer.writeCompuScaleConstantContents(parent, contents)

        assert len(parent) == 1
        const_tag = parent[0]
        assert const_tag.tag == "COMPU-CONST"
        vt = const_tag.find("VT")
        assert vt is not None
        assert vt.text == "Active"

    def test_write_compu_const_text_content_without_vt(self, writer):
        contents = CompuScaleConstantContents()
        const = CompuConst()
        const.setCompuConstContentType(CompuConstTextContent())
        contents.setCompuConst(const)

        parent = _parent()
        writer.writeCompuScaleConstantContents(parent, contents)

        assert parent.find("COMPU-CONST/VT") is None


class TestCompuScaleContentsWriter:
    def test_write_compu_scale_contents_constant(self, writer):
        scale = CompuScale()
        contents = CompuScaleConstantContents()
        const = CompuConst()
        text_content = CompuConstTextContent()
        text_content.vt = _literal("On")
        const.setCompuConstContentType(text_content)
        contents.setCompuConst(const)
        scale.compuScaleContents = contents

        parent = _parent()
        writer.writeCompuScaleContents(parent, scale)

        assert parent.find("COMPU-CONST/VT").text == "On"

    def test_write_compu_scale_contents_rational(self, writer):
        scale = CompuScale()
        contents = CompuScaleRationalFormula()
        coeffs = CompuRationalCoeffs()
        num = CompuNominatorDenominator()
        num.addV(Numerical().setValue("1.0"))
        coeffs.setCompuNumerator(num)
        contents.setCompuRationalCoeffs(coeffs)
        scale.compuScaleContents = contents

        parent = _parent()
        writer.writeCompuScaleContents(parent, scale)

        assert parent.find("COMPU-RATIONAL-COEFFS/COMPU-NUMERATOR/V").text == "1.0"

    def test_write_compu_scale_contents_unsupported_warning(self):
        w = ARXMLWriterR4_0_3(options={"warning": True})
        scale = CompuScale()
        scale.compuScaleContents = None

        parent = _parent()
        w.writeCompuScaleContents(parent, scale)
        assert len(parent) == 0


class TestSetCompuConstContentWriter:
    def test_set_compu_const_content_none(self, writer):
        parent = _parent()
        writer.setCompuConstContent(parent, None)
        assert len(parent) == 0

    def test_set_compu_const_content_formula(self, writer):
        content = CompuConstFormulaContent()
        content.setVf(_numerical("42"))
        parent = _parent()
        writer.setCompuConstContent(parent, content)
        assert parent.find("VF").text == "42"

    def test_set_compu_const_content_numeric(self, writer):
        content = CompuConstNumericContent()
        content.setV(_numerical("42"))
        parent = _parent()
        writer.setCompuConstContent(parent, content)
        assert parent.find("V").text == "42"

    def test_set_compu_const_content_text(self, writer):
        content = CompuConstTextContent()
        content.setVt(_literal("ON"))
        parent = _parent()
        writer.setCompuConstContent(parent, content)
        assert parent.find("VT").text == "ON"

    def test_set_compu_const_content_unsupported_warning(self):
        w = ARXMLWriterR4_0_3(options={"warning": True})

        class Fake:
            pass

        parent = _parent()
        w.setCompuConstContent(parent, Fake())
        assert len(parent) == 0


class TestWriteCompuScaleWriter:
    def test_write_compu_scale_none(self, writer):
        parent = _parent()
        writer.writeCompuScale(parent, "COMPU-SCALE", None)
        assert len(parent) == 0

    def test_write_compu_scale_full(self, writer):
        scale = CompuScale()
        scale.setShortLabel(_literal("Low"))
        scale.setSymbol(_literal("LOW"))
        mask = Numerical()
        mask.value = "255"
        scale.setMask(mask)
        lower = Limit()
        lower.value = "0"
        lower.setIntervalType(IntervalTypeEnum().setValue(IntervalTypeEnum.CLOSED))
        scale.setLowerLimit(lower)
        upper = Limit()
        upper.value = "10"
        upper.setIntervalType(IntervalTypeEnum().setValue(IntervalTypeEnum.CLOSED))
        scale.setUpperLimit(upper)

        contents = CompuScaleConstantContents()
        const = CompuConst()
        text_content = CompuConstTextContent()
        text_content.vt = _literal("Low")
        const.setCompuConstContentType(text_content)
        contents.setCompuConst(const)
        scale.setCompuScaleContents(contents)

        parent = _parent()
        writer.writeCompuScale(parent, "COMPU-SCALE", scale)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "COMPU-SCALE"
        assert child.find("SHORT-LABEL").text == "Low"
        assert child.find("SYMBOL").text == "LOW"
        assert child.find("MASK").text == "255"
        assert child.find("LOWER-LIMIT").text == "0"
        assert child.find("UPPER-LIMIT").text == "10"
        assert child.find("COMPU-CONST/VT").text == "Low"

    def test_write_compu_scale_writes_a2l_and_inverse_value(self, writer):
        scale = CompuScale()
        scale.setA2lDisplayText(_literal("display"))
        inverse = CompuConst()
        content = CompuConstTextContent()
        content.setVt(_literal("inverse"))
        inverse.setCompuConstContentType(content)
        scale.setCompuInverseValue(inverse)

        parent = _parent()
        writer.writeCompuScale(parent, "COMPU-SCALE", scale)

        child = parent[0]
        assert child.find("A-2-L-DISPLAY-TEXT").text == "display"
        assert child.find("COMPU-INVERSE-VALUE/VT").text == "inverse"


class TestSetCompuScalesWriter:
    def test_set_compu_scales_none(self, writer):
        parent = _parent()
        writer.setCompuScales(parent, None)
        assert len(parent) == 0

    def test_set_compu_scales_empty(self, writer):
        scales = CompuScales()
        parent = _parent()
        writer.setCompuScales(parent, scales)
        assert len(parent) == 1
        assert parent[0].tag == "COMPU-SCALES"
        assert parent[0].findall("COMPU-SCALE") == []

    def test_set_compu_scales_with_entries(self, writer):
        scales = CompuScales()
        s1 = CompuScale()
        s1.setShortLabel(_literal("A"))
        s1.setCompuScaleContents(_text_scale_contents("A"))
        s2 = CompuScale()
        s2.setShortLabel(_literal("B"))
        s2.setCompuScaleContents(_text_scale_contents("B"))
        scales.addCompuScale(s1)
        scales.addCompuScale(s2)

        parent = _parent()
        writer.setCompuScales(parent, scales)

        outer = parent[0]
        assert outer.tag == "COMPU-SCALES"
        assert [scale.find("SHORT-LABEL").text for scale in outer.findall("COMPU-SCALE")] == ["A", "B"]


class TestSetCompuConstWriter:
    def test_set_compu_const_none(self, writer):
        parent = _parent()
        writer.setCompuConst(parent, "COMPU-DEFAULT-VALUE", None)
        assert len(parent) == 0

    def test_set_compu_const_with_content(self, writer):
        const = CompuConst()
        content = CompuConstTextContent()
        content.setVt(_literal("Default"))
        const.setCompuConstContentType(content)

        parent = _parent()
        writer.setCompuConst(parent, "COMPU-DEFAULT-VALUE", const)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "COMPU-DEFAULT-VALUE"
        assert child.find("VT").text == "Default"


class TestSetCompuWriter:
    def test_set_compu_none(self, writer):
        parent = _parent()
        writer.setCompu(parent, "COMPU-INTERNAL-TO-PHYS", None)
        assert len(parent) == 0

    def test_set_compu_full(self, writer):
        compu = Compu()
        scales = CompuScales()
        s1 = CompuScale()
        s1.setShortLabel(_literal("Scale1"))
        s1.setCompuScaleContents(_text_scale_contents("S1"))
        scales.addCompuScale(s1)
        compu.setCompuContent(scales)

        default = CompuConst()
        content = CompuConstTextContent()
        content.setVt(_literal("Def"))
        default.setCompuConstContentType(content)
        compu.setCompuDefaultValue(default)

        parent = _parent()
        writer.setCompu(parent, "COMPU-INTERNAL-TO-PHYS", compu)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "COMPU-INTERNAL-TO-PHYS"
        assert child.find("COMPU-SCALES/COMPU-SCALE/SHORT-LABEL").text == "Scale1"
        assert child.find("COMPU-DEFAULT-VALUE/VT").text == "Def"

    def test_set_compu_preserves_both_spec_members(self, writer):
        compu = Compu().setCompuContent(CompuScales()).setCompuDefaultValue(CompuConst())
        parent = _parent()

        writer.setCompu(parent, "COMPU-INTERNAL-TO-PHYS", compu)

        child = parent[0]
        assert child.find("COMPU-SCALES") is not None
        assert child.find("COMPU-DEFAULT-VALUE") is not None


class TestWriteCompuMethodWriter:
    def test_write_compu_method_basic(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Compu")
        cm = pkg.createCompuMethod("SpeedConv")
        cm.setUnitRef(_ref("UNIT", "/units/kmh"))

        parent = _parent()
        writer.writeCompuMethod(parent, cm)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "COMPU-METHOD"
        assert child.find("SHORT-NAME").text == "SpeedConv"
        assert child.find("UNIT-REF").text == "/units/kmh"

    def test_write_compu_method_with_compu(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Compu")
        cm = pkg.createCompuMethod("TempConv")

        compu = Compu()
        scales = CompuScales()
        s = CompuScale()
        s.setShortLabel(_literal("Cold"))
        s.setCompuScaleContents(_text_scale_contents("Cold"))
        scales.addCompuScale(s)
        compu.setCompuContent(scales)
        cm.setCompuInternalToPhys(compu)

        parent = _parent()
        writer.writeCompuMethod(parent, cm)

        child = parent[0]
        assert child.find("COMPU-INTERNAL-TO-PHYS/COMPU-SCALES/COMPU-SCALE/SHORT-LABEL").text == "Cold"

    def test_write_compu_method_covers_all_spec_members(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Compu")
        cm = pkg.createCompuMethod("Complete")
        cm.setDisplayFormat(_literal("%1.2"))
        cm.setUnitRef(_ref("UNIT", "/units/kmh"))
        cm.setCompuInternalToPhys(Compu())
        cm.setCompuPhysToInternal(Compu())

        parent = _parent()
        writer.writeCompuMethod(parent, cm)

        child = parent[0]
        assert child.find("DISPLAY-FORMAT").text == "%1.2"
        assert child.find("UNIT-REF").text == "/units/kmh"
        assert child.find("COMPU-INTERNAL-TO-PHYS") is not None
        assert child.find("COMPU-PHYS-TO-INTERNAL") is not None


class TestApplicationValueSpecificationWriter:
    def test_write_application_value_specification_none(self, writer):
        parent = _parent()
        writer.writeApplicationValueSpecification(parent, None)
        assert len(parent) == 0

    def test_write_application_value_specification_basic(self, writer):
        spec = ApplicationValueSpecification()
        spec.setShortLabel(_literal("Label"))
        spec.setCategory(_literal("CONST"))
        spec.setSwValueCont(None)

        parent = _parent()
        writer.writeApplicationValueSpecification(parent, spec)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "APPLICATION-VALUE-SPECIFICATION"
        assert child.find("SHORT-LABEL").text == "Label"
        assert child.find("CATEGORY").text == "CONST"


class TestRuleBasedValueSpecificationWriter:
    def test_write_application_rule_based_value_specification_none(self, writer):
        parent = _parent()
        writer.writeApplicationRuleBasedValueSpecification(parent, None)
        assert len(parent) == 0

    def test_write_application_rule_based_value_specification_full(self, writer):
        spec = ApplicationRuleBasedValueSpecification()
        spec.setCategory(_literal("ARRAY"))

        axis = RuleBasedAxisCont()
        axis.setCategory(CalprmAxisCategoryEnum().setValue(CalprmAxisCategoryEnum.STD_AXIS))
        axis.setUnitRef(_ref("UNIT", "/p/u"))
        size = ValueList()
        size.setV(_float("3"))
        axis.setSwArraysize(size)
        axis.setSwAxisIndex(_literal("1"))
        axis_rule = RuleBasedValueSpecification()
        axis_rule.setRule(_identifier("FILL_UNTIL_END"))
        axis_args = RuleArguments()
        axis_args.setV(_numerical("1"))
        axis_args.setVf(_numerical("2"))
        axis_rule.addArgument(axis_args)
        axis.setRuleBasedValues(axis_rule)
        spec.addSwAxisCont(axis)

        cont = RuleBasedValueCont()
        cont.setUnitRef(_ref("UNIT", "/p/u"))
        cont_size = ValueList()
        cont_size.setV(_float("10"))
        cont.setSwArraysize(cont_size)
        cont_rule = RuleBasedValueSpecification()
        cont_rule.setRule(_identifier("FILL_UNTIL_END"))
        max_size = Integer()
        max_size.setValue("8")
        cont_rule.setMaxSizeToFill(max_size)
        cont.setRuleBasedValues(cont_rule)
        spec.setSwValueCont(cont)

        parent = _parent()
        writer.writeApplicationRuleBasedValueSpecification(parent, spec)

        child = parent[0]
        assert child.tag == "APPLICATION-RULE-BASED-VALUE-SPECIFICATION"
        assert child.find("CATEGORY").text == "ARRAY"
        assert child.find("SW-AXIS-CONTS/RULE-BASED-AXIS-CONT/CATEGORY").text == "STD_AXIS"
        assert child.find("SW-AXIS-CONTS/RULE-BASED-AXIS-CONT/UNIT-REF").text == "/p/u"
        assert child.find("SW-AXIS-CONTS/RULE-BASED-AXIS-CONT/SW-ARRAYSIZE/V").text == "3"
        assert child.find("SW-AXIS-CONTS/RULE-BASED-AXIS-CONT/SW-AXIS-INDEX").text == "1"
        assert child.find("SW-AXIS-CONTS/RULE-BASED-AXIS-CONT/RULE-BASED-VALUES/RULE").text == "FILL_UNTIL_END"
        argss = child.find("SW-AXIS-CONTS/RULE-BASED-AXIS-CONT/RULE-BASED-VALUES/ARGUMENTSS")
        assert argss is not None
        assert argss.find("RULE-ARGUMENTS/V").text == "1"
        assert argss.find("RULE-ARGUMENTS/VF").text == "2"
        assert child.find("SW-VALUE-CONT/RULE-BASED-VALUES/MAX-SIZE-TO-FILL").text == "8"

    def test_write_rule_based_axis_cont_with_vt(self, writer):
        axis = RuleBasedAxisCont()
        rule = RuleBasedValueSpecification()
        rule.setRule(_identifier("FILL_UNTIL_END"))
        args = RuleArguments()
        args.setV(_numerical("1.5"))
        args.setVt(_verbatim("label"))
        rule.addArgument(args)
        axis.setRuleBasedValues(rule)

        parent = _parent()
        writer.writeRuleBasedAxisCont(parent, axis)

        argss = parent[0].find("RULE-BASED-VALUES/ARGUMENTSS")
        rule_args = argss.find("RULE-ARGUMENTS")
        assert rule_args.find("V").text == "1.5"
        assert rule_args.find("VT").text == "label"


class TestCompositeRuleBasedValueSpecificationWriter:
    def test_write_composite_rule_based_value_specification_none(self, writer):
        parent = _parent()
        writer.writeCompositeRuleBasedValueSpecification(parent, None)
        assert len(parent) == 0

    def test_write_composite_rule_based_value_specification_full(self, writer):
        spec = CompositeRuleBasedValueSpecification()
        spec.setRule(_identifier("FILL_UNTIL_END"))

        argument = ArrayValueSpecification()
        argument.setShortLabel(_literal("arg"))
        element = NumericalValueSpecification()
        element.setValue(_numerical("1"))
        argument.addElement(element)
        spec.addArgument(argument)

        compound = ApplicationRuleBasedValueSpecification()
        compound.setCategory(_literal("ARRAY"))
        spec.addCompoundPrimitiveArgument(compound)

        max_size = PositiveInteger()
        max_size.setValue("16")
        spec.setMaxSizeToFill(max_size)

        parent = _parent()
        writer.writeCompositeRuleBasedValueSpecification(parent, spec)

        child = parent[0]
        assert child.tag == "COMPOSITE-RULE-BASED-VALUE-SPECIFICATION"
        assert child.find("RULE").text == "FILL_UNTIL_END"
        assert child.find("ARGUMENTS/ARRAY-VALUE-SPECIFICATION/SHORT-LABEL").text == "arg"
        assert child.find("ARGUMENTS/ARRAY-VALUE-SPECIFICATION/ELEMENTS/NUMERICAL-VALUE-SPECIFICATION/VALUE").text == "1"
        assert child.find("COMPOUND-PRIMITIVE-ARGUMENTS/APPLICATION-RULE-BASED-VALUE-SPECIFICATION/CATEGORY").text == "ARRAY"
        assert child.find("MAX-SIZE-TO-FILL").text == "16"

    def test_write_rule_based_axis_cont_none(self, writer):
        parent = _parent()
        writer.writeRuleBasedAxisCont(parent, None)
        assert len(parent) == 0

    def test_write_rule_based_value_cont_none(self, writer):
        parent = _parent()
        writer.writeRuleBasedValueCont(parent, None)
        assert len(parent) == 0

    def test_write_rule_based_value_specification_none(self, writer):
        parent = _parent()
        writer.writeRuleBasedValueSpecification(parent, "RULE-BASED-VALUES", None)
        assert len(parent) == 0

    def test_write_rule_based_value_specification_empty_arguments_no_wrapper(self, writer):
        spec = RuleBasedValueSpecification()
        spec.setRule(_identifier("FILL_UNTIL_END"))
        parent = _parent()
        writer.writeRuleBasedValueSpecification(parent, "RULE-BASED-VALUES", spec)
        child = parent[0]
        assert child.find("RULE").text == "FILL_UNTIL_END"
        assert child.find("ARGUMENTSS") is None

    def test_write_rule_arguments_none(self, writer):
        parent = _parent()
        writer.writeRuleArguments(parent, None)
        assert len(parent) == 0

    def test_set_child_value_specification_dispatches_rule_based(self, writer):
        spec = ApplicationRuleBasedValueSpecification()
        spec.setCategory(_literal("ARRAY"))
        parent = _parent()
        writer.setChildValueSpecification(parent, "VALUE-SPEC", spec)
        child = parent[0]
        assert child.tag == "VALUE-SPEC"
        assert child.find("APPLICATION-RULE-BASED-VALUE-SPECIFICATION/CATEGORY").text == "ARRAY"

    def test_write_array_value_specification_dispatches_rule_based(self, writer):
        array = ArrayValueSpecification()
        rule_spec = ApplicationRuleBasedValueSpecification()
        rule_spec.setCategory(_literal("ARRAY"))
        array.addElement(rule_spec)

        parent = _parent()
        writer.writeArrayValueSpecification(parent, array)

        child = parent[0]
        assert child.tag == "ARRAY-VALUE-SPECIFICATION"
        assert child.find("ELEMENTS/APPLICATION-RULE-BASED-VALUE-SPECIFICATION/CATEGORY").text == "ARRAY"

    def test_write_record_value_specification_dispatches_rule_based(self, writer):
        rec = RecordValueSpecification()
        rule_spec = ApplicationRuleBasedValueSpecification()
        rule_spec.setCategory(_literal("ARRAY"))
        rec.addField(rule_spec)

        parent = _parent()
        writer.writeRecordValueSpecification(parent, rec)

        child = parent[0]
        assert child.tag == "RECORD-VALUE-SPECIFICATION"
        assert child.find("FIELDS/APPLICATION-RULE-BASED-VALUE-SPECIFICATION/CATEGORY").text == "ARRAY"

    def test_write_numerical_or_text(self, writer):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import NumericalOrText

        not_text = NumericalOrText()
        not_text.setVf(_numerical("1.5"))
        not_text.setVt(_literal("label"))

        parent = _parent()
        writer.writeNumericalOrText(parent, "VTF", not_text)

        child = parent[0]
        assert child.tag == "VTF"
        assert child.find("VF").text == "1.5"
        assert child.find("VT").text == "label"


class TestRecordValueSpecificationWriter:
    def test_write_record_value_specification_with_text_field(self, writer):
        rec = RecordValueSpecification()
        rec.setShortLabel(_literal("Rec"))
        text = TextValueSpecification()
        text.setShortLabel(_literal("T"))
        text.setValue(_literal("v"))
        rec.addField(text)

        parent = _parent()
        writer.writeRecordValueSpecification(parent, rec)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "RECORD-VALUE-SPECIFICATION"
        assert child.find("SHORT-LABEL").text == "Rec"
        fields = child.find("FIELDS")
        assert fields is not None
        assert fields.find("TEXT-VALUE-SPECIFICATION/SHORT-LABEL").text == "T"

    def test_write_record_value_specification_with_numerical_field(self, writer):
        rec = RecordValueSpecification()
        num = NumericalValueSpecification()
        num.setShortLabel(_literal("N"))
        nv = Numerical()
        nv.value = "5"
        num.setValue(nv)
        rec.addField(num)

        parent = _parent()
        writer.writeRecordValueSpecification(parent, rec)

        child = parent[0]
        assert child.find("FIELDS/NUMERICAL-VALUE-SPECIFICATION/SHORT-LABEL").text == "N"

    def test_write_record_value_specification_with_app_value_field(self, writer):
        rec = RecordValueSpecification()
        av = ApplicationValueSpecification()
        av.setShortLabel(_literal("A"))
        av.setCategory(_literal("CONST"))
        rec.addField(av)

        parent = _parent()
        writer.writeRecordValueSpecification(parent, rec)

        child = parent[0]
        assert child.find("FIELDS/APPLICATION-VALUE-SPECIFICATION/CATEGORY").text == "CONST"

    def test_write_record_value_specification_with_nested_record(self, writer):
        rec = RecordValueSpecification()
        rec.setShortLabel(_literal("Outer"))
        inner = RecordValueSpecification()
        inner.setShortLabel(_literal("Inner"))
        rec.addField(inner)

        parent = _parent()
        writer.writeRecordValueSpecification(parent, rec)

        child = parent[0]
        assert child.find("FIELDS/RECORD-VALUE-SPECIFICATION/SHORT-LABEL").text == "Inner"

    def test_write_record_value_specification_with_array_field(self, writer):
        rec = RecordValueSpecification()
        rec.setShortLabel(_literal("WithArray"))
        arr = ArrayValueSpecification()
        arr.setShortLabel(_literal("Arr"))
        nv = NumericalValueSpecification()
        nv.setShortLabel(_literal("Item"))
        val = Numerical()
        val.value = "1"
        nv.setValue(val)
        arr.addElement(nv)
        rec.addField(arr)

        parent = _parent()
        writer.writeRecordValueSpecification(parent, rec)

        child = parent[0]
        assert child.find("FIELDS/ARRAY-VALUE-SPECIFICATION/SHORT-LABEL").text == "Arr"

    def test_write_record_value_specification_unsupported_field_warning(self):
        w = ARXMLWriterR4_0_3(options={"warning": True})
        rec = RecordValueSpecification()
        rec.setShortLabel(_literal("WithBad"))

        class Fake:
            pass

        rec.addField(Fake())

        parent = _parent()
        w.writeRecordValueSpecification(parent, rec)

        child = parent[0]
        assert child.tag == "RECORD-VALUE-SPECIFICATION"
        assert child.find("FIELDS") is not None

    def test_write_record_value_specification_no_fields(self, writer):
        rec = RecordValueSpecification()
        parent = _parent()
        writer.writeRecordValueSpecification(parent, rec)

        child = parent[0]
        assert child.tag == "RECORD-VALUE-SPECIFICATION"
        assert child.find("FIELDS") is None

    def test_write_record_value_specification_preserves_field_values(self, writer):
        rec = RecordValueSpecification()
        rec.setShortLabel(_literal("Record"))
        field = TextValueSpecification()
        field.setShortLabel(_literal("Field"))
        field.setValue(_literal("value"))
        assert rec.addField(field) is rec

        parent = _parent()
        writer.writeRecordValueSpecification(parent, rec)

        child = parent[0]
        assert child.find("SHORT-LABEL").text == "Record"
        assert child.find("FIELDS/TEXT-VALUE-SPECIFICATION/SHORT-LABEL").text == "Field"
        assert child.find("FIELDS/TEXT-VALUE-SPECIFICATION/VALUE").text == "value"


class TestConstantSpecificationWriter:
    def test_write_constant_specification_no_value(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Consts")
        spec = pkg.createConstantSpecification("MyConst")

        parent = _parent()
        writer.writeConstantSpecification(parent, spec)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "CONSTANT-SPECIFICATION"
        assert child.find("SHORT-NAME").text == "MyConst"
        assert child.find("VALUE-SPEC") is None

    def test_write_constant_specification_with_value(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Consts")
        spec = pkg.createConstantSpecification("WithVal")

        nv = NumericalValueSpecification()
        nv.setShortLabel(_literal("Init"))
        val = Numerical()
        val.value = "10"
        nv.setValue(val)
        spec.setValueSpec(nv)

        parent = _parent()
        writer.writeConstantSpecification(parent, spec)

        child = parent[0]
        vs = child.find("VALUE-SPEC")
        assert vs is not None
        assert vs.find("NUMERICAL-VALUE-SPECIFICATION/SHORT-LABEL").text == "Init"


class TestInternalConstrsWriter:
    def test_set_internal_constrs_none(self, writer):
        parent = _parent()
        writer.writeInternalConstrs(parent, None)
        assert len(parent) == 0

    def test_set_internal_constrs_with_limits(self, writer):
        constrs = InternalConstrs()
        lower = Limit()
        lower.value = "0"
        lower.setIntervalType(IntervalTypeEnum().setValue(IntervalTypeEnum.CLOSED))
        constrs.setLowerLimit(lower)
        upper = Limit()
        upper.value = "100"
        upper.setIntervalType(IntervalTypeEnum().setValue(IntervalTypeEnum.CLOSED))
        constrs.setUpperLimit(upper)

        parent = _parent()
        writer.writeInternalConstrs(parent, constrs)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "INTERNAL-CONSTRS"
        assert child.find("LOWER-LIMIT").text == "0"
        assert child.find("UPPER-LIMIT").text == "100"

    def test_set_internal_constrs_no_limits(self, writer):
        constrs = InternalConstrs()
        parent = _parent()
        writer.writeInternalConstrs(parent, constrs)

        child = parent[0]
        assert child.tag == "INTERNAL-CONSTRS"
        assert child.find("LOWER-LIMIT") is None
        assert child.find("UPPER-LIMIT") is None
        assert child.find("SCALE-CONSTRS") is None
        assert child.find("MAX-GRADIENT") is None
        assert child.find("MAX-DIFF") is None
        assert child.find("MONOTONY") is None

    def test_set_internal_constrs_full(self, writer):
        constrs = InternalConstrs()
        lower = Limit()
        lower.value = "0"
        constrs.setLowerLimit(lower)
        upper = Limit()
        upper.value = "100"
        constrs.setUpperLimit(upper)
        constrs.setMaxGradient(_numerical("1.5"))
        constrs.setMaxDiff(_numerical("0.5"))
        constrs.setMonotony(MonotonyEnum().setValue(MonotonyEnum.INCREASING))
        scale = ScaleConstr()
        scale.setShortLabel(_identifier("s1"))
        scale_lower = Limit()
        scale_lower.value = "5.0"
        scale.setLowerLimit(scale_lower)
        scale_upper = Limit()
        scale_upper.value = "50.0"
        scale.setUpperLimit(scale_upper)
        scale.setValidity(ScaleConstrValidityEnum().setValue(ScaleConstrValidityEnum.VALID))
        constrs.addScaleConstr(scale)

        parent = _parent()
        writer.writeInternalConstrs(parent, constrs)

        child = parent[0]
        assert child.tag == "INTERNAL-CONSTRS"
        assert child.find("LOWER-LIMIT").text == "0"
        assert child.find("UPPER-LIMIT").text == "100"
        scales = child.find("SCALE-CONSTRS")
        assert scales is not None
        scale_tag = scales.find("SCALE-CONSTR")
        assert scale_tag.attrib["VALIDITY"] == "VALID"
        assert scale_tag.find("SHORT-LABEL").text == "s1"
        assert scale_tag.find("LOWER-LIMIT").text == "5.0"
        assert scale_tag.find("UPPER-LIMIT").text == "50.0"
        assert child.find("MAX-GRADIENT").text == "1.5"
        assert child.find("MAX-DIFF").text == "0.5"
        assert child.find("MONOTONY").text == "INCREASING"


class TestPhysConstrsWriter:
    def test_set_phys_constrs_none(self, writer):
        parent = _parent()
        writer.writePhysConstrs(parent, None)
        assert len(parent) == 0

    def test_set_phys_constrs_with_unit(self, writer):
        constrs = PhysConstrs()
        lower = Limit()
        lower.value = "-50.0"
        constrs.setLowerLimit(lower)
        upper = Limit()
        upper.value = "150.0"
        constrs.setUpperLimit(upper)
        constrs.setUnitRef(_ref("UNIT", "/units/c"))

        parent = _parent()
        writer.writePhysConstrs(parent, constrs)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "PHYS-CONSTRS"
        assert child.find("LOWER-LIMIT").text == "-50.0"
        assert child.find("UPPER-LIMIT").text == "150.0"
        assert child.find("UNIT-REF").text == "/units/c"

    def test_set_phys_constrs_full(self, writer):
        from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LOverviewParagraph
        from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultiLanguageOverviewParagraph

        constrs = PhysConstrs()
        constrs.setMaxDiff(_numerical("0.5"))
        constrs.setMaxGradient(_numerical("1.0"))
        constrs.setMonotony(MonotonyEnum().setValue(MonotonyEnum.INCREASING))
        scale = ScaleConstr()
        scale.setShortLabel(_identifier("s1"))
        desc = MultiLanguageOverviewParagraph()
        desc.addL2(LOverviewParagraph().setL("EN").setValue("scale desc"))
        scale.setDesc(desc)
        lower = Limit()
        lower.value = "5.0"
        scale.setLowerLimit(lower)
        upper = Limit()
        upper.value = "10.0"
        scale.setUpperLimit(upper)
        scale.setValidity(ScaleConstrValidityEnum().setValue(ScaleConstrValidityEnum.VALID))
        constrs.addScaleConstr(scale)

        parent = _parent()
        writer.writePhysConstrs(parent, constrs)

        child = parent[0]
        assert child.find("MAX-DIFF").text == "0.5"
        assert child.find("MAX-GRADIENT").text == "1.0"
        assert child.find("MONOTONY").text == "INCREASING"
        scales = child.find("SCALE-CONSTRS")
        assert scales is not None
        scale_tag = scales.find("SCALE-CONSTR")
        assert scale_tag.attrib["VALIDITY"] == "VALID"
        assert scale_tag.find("SHORT-LABEL").text == "s1"
        assert scale_tag.find("DESC/L-2").text == "scale desc"
        assert scale_tag.find("LOWER-LIMIT").text == "5.0"
        assert scale_tag.find("UPPER-LIMIT").text == "10.0"


class TestDataConstrRulesWriter:
    def test_write_data_constr_rules_empty(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Constrs")
        constr = pkg.createDataConstr("Empty")

        parent = _parent()
        writer.writeDataConstrRules(parent, constr)

        assert len(parent) == 0

    def test_write_data_constr_rules_with_rules(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Constrs")
        constr = pkg.createDataConstr("WithRules")

        rule = DataConstrRule()
        rule.setConstrLevel(_numerical("1"))
        rule.setPhysConstrs(PhysConstrs())
        rule.getPhysConstrs().setLowerLimit(Limit())
        rule.getPhysConstrs().getLowerLimit().value = "0"
        rule.setInternalConstrs(InternalConstrs())
        internal_lower = Limit()
        internal_lower.value = "0"
        rule.getInternalConstrs().setLowerLimit(internal_lower)
        constr.addDataConstrRule(rule)

        parent = _parent()
        writer.writeDataConstrRules(parent, constr)

        assert len(parent) == 1
        rules_tag = parent[0]
        assert rules_tag.tag == "DATA-CONSTR-RULES"
        rule_tag = rules_tag.find("DATA-CONSTR-RULE")
        assert rule_tag is not None
        assert rule_tag.find("CONSTR-LEVEL").text == "1"
        assert rule_tag.find("PHYS-CONSTRS/LOWER-LIMIT").text == "0"
        assert rule_tag.find("INTERNAL-CONSTRS/LOWER-LIMIT").text == "0"


class TestDataConstrWriter:
    def test_write_data_constr(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Constrs")
        constr = pkg.createDataConstr("MyConstr")

        rule = DataConstrRule()
        rule.constrLevel = _numerical("0")
        rule.physConstrs = PhysConstrs()
        upper = Limit()
        upper.value = "100"
        rule.physConstrs.setUpperLimit(upper)
        constr.addDataConstrRule(rule)

        parent = _parent()
        writer.writeDataConstr(parent, constr)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "DATA-CONSTR"
        assert child.find("SHORT-NAME").text == "MyConstr"
        assert child.find("DATA-CONSTR-RULES/DATA-CONSTR-RULE/CONSTR-LEVEL").text == "0"
        assert child.find("DATA-CONSTR-RULES/DATA-CONSTR-RULE/PHYS-CONSTRS/UPPER-LIMIT").text == "100"


class TestUnitWriter:
    def test_write_unit_basic(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Units")
        unit = pkg.createUnit("Kilometre")

        parent = _parent()
        writer.writeUnit(parent, unit)

        assert len(parent) == 1
        child = parent[0]
        assert child.tag == "UNIT"
        assert child.find("SHORT-NAME").text == "Kilometre"

    def test_write_unit_full(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Units")
        unit = pkg.createUnit("Metre")
        unit.setDisplayName(SingleLanguageUnitNames().setMixedString("m"))
        unit.setFactorSiToUnit(_float("1.0"))
        unit.setOffsetSiToUnit(_float("0.0"))
        unit.setPhysicalDimensionRef(_ref("PHYSICAL-DIMENSION", "/pd/length"))

        parent = _parent()
        writer.writeUnit(parent, unit)

        child = parent[0]
        assert child.find("DISPLAY-NAME").text == "m"
        assert child.find("FACTOR-SI-TO-UNIT").text == "1.0"
        assert child.find("OFFSET-SI-TO-UNIT").text == "0.0"
        assert child.find("PHYSICAL-DIMENSION-REF").text == "/pd/length"

    def test_write_unit_display_name_sub_sup(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Units")
        unit = pkg.createUnit("Metre")
        names = SingleLanguageUnitNames().setMixedString("m")
        names.setSub(Superscript().setValue("2"))
        names.setSup(Superscript().setValue("n"))
        unit.setDisplayName(names)

        parent = _parent()
        writer.writeUnit(parent, unit)

        child = parent[0]
        display_name = child.find("DISPLAY-NAME")
        assert display_name.text == "m"
        assert display_name.find("SUB").text == "2"
        assert display_name.find("SUP").text == "n"

    def test_write_unit_display_name_without_sub_sup_omits_attribs(self, writer):
        autosar = AUTOSAR.getInstance()
        pkg = autosar.createARPackage("Units")
        unit = pkg.createUnit("Second")
        unit.setDisplayName(SingleLanguageUnitNames().setMixedString("s"))

        parent = _parent()
        writer.writeUnit(parent, unit)

        display_name = parent[0].find("DISPLAY-NAME")
        assert display_name.text == "s"
        assert display_name.find("SUB") is None
        assert display_name.find("SUP") is None

    def test_unit_display_name_round_trip(self):
        import os
        import tempfile

        from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR as _AUTOSAR
        from armodel.parser.arxml_parser import ARXMLParser

        _AUTOSAR.getInstance().setARRelease("R23-11")
        document = _AUTOSAR.getInstance()
        document.clear()
        pkg = document.createARPackage("AUTOSAR")
        unit = pkg.createUnit("Metre")
        names = SingleLanguageUnitNames().setMixedString("m")
        names.setSub(Superscript().setValue("2"))
        names.setSup(Superscript().setValue("n"))
        unit.setDisplayName(names)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = _AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            unit_2 = document_2.getARPackages()[0].getUnits()[0]
            names_2 = unit_2.getDisplayName()
            assert names_2 is not None
            assert names_2.getMixedString() == "m"
            assert names_2.getSub().getValue() == "2"
            assert names_2.getSup().getValue() == "n"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
