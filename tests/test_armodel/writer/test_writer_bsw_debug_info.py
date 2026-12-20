"""Writer tests for BswDebugInfo (legacy; R4.1.3 AUTOSAR_TPS_BSWModuleDescriptionTemplate.pdf
Table 7.2, p.129; R23-11 XSD BSW-DEBUG-INFO, atp.Status="removed").

The three XSD group elements are emitted in XSD group order inside the
BSW-IMPLEMENTATION DEBUG-INFOS wrapper (atp.Status="removed"). Validation is ON
for both save and load; the Identifiable base state is written via writeIdentifiable.
"""

import xml.etree.ElementTree as ET

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswImplementation import BswImplementation
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _impl_with_debug_info() -> BswImplementation:
    ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
    impl = BswImplementation(ar_root, "test_bsw_implementation")
    debug_info = impl.createDebugInfo("DebugInfo")
    debug_info.createLocalDebugData("LocalData")
    debug_info.addParameterAccessedForDebugRef(_ref("PARAMETER-DATA-PROTOTYPE", "/AUTOSAR/Swc/MyParameter"))
    debug_info.addVariableAccessedForDebugRef(_ref("VARIABLE-DATA-PROTOTYPE", "/AUTOSAR/Swc/MyVariable"))
    return impl


class TestWriteBswDebugInfo:
    """Field-value tests for writeBswDebugInfo via the BswImplementation DEBUG-INFOS wrapper."""

    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_field_values_in_xsd_order(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeBswImplementation(parent, _impl_with_debug_info())
        debug_info_element = parent.find("BSW-IMPLEMENTATION/DEBUG-INFOS/BSW-DEBUG-INFO")
        assert debug_info_element is not None
        assert [child.tag for child in debug_info_element] == [
            "SHORT-NAME",
            "LOCAL-DEBUG-DATAS",
            "PARAMETER-ACCESSED-FOR-DEBUG-REFS",
            "VARIABLE-ACCESSED-FOR-DEBUG-REFS",
        ]
        local_data = debug_info_element.find("LOCAL-DEBUG-DATAS/IMPLEMENTATION-DATA-TYPE-ELEMENT")
        assert local_data is not None
        assert local_data.find("SHORT-NAME").text == "LocalData"
        parameter_ref = debug_info_element.find("PARAMETER-ACCESSED-FOR-DEBUG-REFS/PARAMETER-ACCESSED-FOR-DEBUG-REF")
        assert parameter_ref is not None
        assert parameter_ref.attrib["DEST"] == "PARAMETER-DATA-PROTOTYPE"
        assert parameter_ref.text == "/AUTOSAR/Swc/MyParameter"
        variable_ref = debug_info_element.find("VARIABLE-ACCESSED-FOR-DEBUG-REFS/VARIABLE-ACCESSED-FOR-DEBUG-REF")
        assert variable_ref is not None
        assert variable_ref.attrib["DEST"] == "VARIABLE-DATA-PROTOTYPE"
        assert variable_ref.text == "/AUTOSAR/Swc/MyVariable"

    def test_debug_infos_sits_between_behavior_ref_and_preconfigured_refs(self):
        parent = ET.Element("PARENT")
        impl = _impl_with_debug_info()
        impl.setBehaviorRef(_ref("BSW-BEHAVIOR", "/AUTOSAR/Behavior"))
        ARXMLWriterR4_0_3().writeBswImplementation(parent, impl)
        assert [child.tag for child in parent.find("BSW-IMPLEMENTATION")] == [
            "SHORT-NAME",
            "BEHAVIOR-REF",
            "DEBUG-INFOS",
        ]

    def test_write_unset_debug_info_omits_wrapper(self):
        parent = ET.Element("PARENT")
        ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        ARXMLWriterR4_0_3().writeBswImplementation(parent, BswImplementation(ar_root, "test_bsw_implementation"))
        assert parent.find("BSW-IMPLEMENTATION/DEBUG-INFOS") is None

    def test_write_empty_debug_info_omits_group_tags(self):
        parent = ET.Element("PARENT")
        ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        impl = BswImplementation(ar_root, "test_bsw_implementation")
        impl.createDebugInfo("DebugInfo")
        ARXMLWriterR4_0_3().writeBswImplementation(parent, impl)
        debug_info_element = parent.find("BSW-IMPLEMENTATION/DEBUG-INFOS/BSW-DEBUG-INFO")
        assert debug_info_element is not None
        assert [child.tag for child in debug_info_element] == ["SHORT-NAME"]

    def test_write_then_read_preserves_field_values(self):
        parent = ET.Element("PARENT", {"xmlns": NS})
        ARXMLWriterR4_0_3().writeBswImplementation(parent, _impl_with_debug_info())
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        impl = BswImplementation(ar_root, "test_bsw_implementation")
        ARXMLParser().readBswImplementation(reparsed.find("{%s}BSW-IMPLEMENTATION" % NS), impl)
        debug_info = impl.getDebugInfo()
        assert debug_info is not None
        assert debug_info.shortName == "DebugInfo"
        assert [data.shortName for data in debug_info.getLocalDebugDatas()] == ["LocalData"]
        assert debug_info.getParameterAccessedForDebugRefs()[0].getDest() == "PARAMETER-DATA-PROTOTYPE"
        assert debug_info.getParameterAccessedForDebugRefs()[0].getValue() == "/AUTOSAR/Swc/MyParameter"
        assert debug_info.getVariableAccessedForDebugRefs()[0].getDest() == "VARIABLE-DATA-PROTOTYPE"
        assert debug_info.getVariableAccessedForDebugRefs()[0].getValue() == "/AUTOSAR/Swc/MyVariable"
