"""Model tests for BswDebugInfo (legacy; R4.1.3 AUTOSAR_TPS_BSWModuleDescriptionTemplate.pdf
Table 7.2, p.129; R23-11 XSD BSW-DEBUG-INFO, atp.Status="removed")."""

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswImplementation import BswDebugInfo
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ImplementationDataTypes import ImplementationDataTypeElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _parent():
    return AUTOSAR.getInstance().createARPackage("AUTOSAR")


class TestBswDebugInfo:
    def test_initialization(self):
        debug_info = BswDebugInfo(_parent(), "DebugInfo")
        assert debug_info is not None
        assert debug_info.shortName == "DebugInfo"
        assert debug_info.getLocalDebugDatas() == []
        assert debug_info.getParameterAccessedForDebugRefs() == []
        assert debug_info.getVariableAccessedForDebugRefs() == []

    def test_create_local_debug_data(self):
        debug_info = BswDebugInfo(_parent(), "DebugInfo")
        local_data = debug_info.createLocalDebugData("LocalDebugData")
        assert isinstance(local_data, ImplementationDataTypeElement)
        assert local_data.shortName == "LocalDebugData"
        assert debug_info.getLocalDebugDatas() == [local_data]

    def test_create_local_debug_data_duplicate_returns_existing(self):
        debug_info = BswDebugInfo(_parent(), "DebugInfo")
        local_data = debug_info.createLocalDebugData("LocalDebugData")
        assert debug_info.createLocalDebugData("LocalDebugData") is local_data
        assert len(debug_info.getLocalDebugDatas()) == 1

    def test_get_add_parameterAccessedForDebugRefs(self):
        debug_info = BswDebugInfo(_parent(), "DebugInfo")
        parameter_ref = _ref("PARAMETER-DATA-PROTOTYPE", "/AUTOSAR/Swc/MyParameter")
        assert debug_info.addParameterAccessedForDebugRef(parameter_ref) is debug_info
        assert debug_info.getParameterAccessedForDebugRefs() == [parameter_ref]

    def test_add_parameterAccessedForDebugRef_none_no_op(self):
        debug_info = BswDebugInfo(_parent(), "DebugInfo")
        debug_info.addParameterAccessedForDebugRef(None)
        assert debug_info.getParameterAccessedForDebugRefs() == []

    def test_get_add_variableAccessedForDebugRefs(self):
        debug_info = BswDebugInfo(_parent(), "DebugInfo")
        variable_ref = _ref("VARIABLE-DATA-PROTOTYPE", "/AUTOSAR/Swc/MyVariable")
        assert debug_info.addVariableAccessedForDebugRef(variable_ref) is debug_info
        assert debug_info.getVariableAccessedForDebugRefs() == [variable_ref]

    def test_add_variableAccessedForDebugRef_none_no_op(self):
        debug_info = BswDebugInfo(_parent(), "DebugInfo")
        debug_info.addVariableAccessedForDebugRef(None)
        assert debug_info.getVariableAccessedForDebugRefs() == []
