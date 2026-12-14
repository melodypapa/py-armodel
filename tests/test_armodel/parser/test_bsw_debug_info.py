"""Parser tests for BswDebugInfo (legacy; R4.1.3 AUTOSAR_TPS_BSWModuleDescriptionTemplate.pdf
Table 7.2, p.129; R23-11 XSD BSW-DEBUG-INFO, atp.Status="removed").

XSD group elements: LOCAL-DEBUG-DATAS (wrapper of IMPLEMENTATION-DATA-TYPE-ELEMENT),
PARAMETER-ACCESSED-FOR-DEBUG-REFS, VARIABLE-ACCESSED-FOR-DEBUG-REFS. The class is
attached through the BswImplementation DEBUG-INFOS wrapper (atp.Status="removed").
Identifiable base state (SHORT-NAME etc.) is read via readIdentifiable.
"""

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswImplementation import BswImplementation
from tests.test_armodel.parser._helpers import _snip


def _impl() -> BswImplementation:
    ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
    return BswImplementation(ar_root, "test_bsw_implementation")


class TestReadBswDebugInfo:
    """Field-value tests for readBswDebugInfo via the BswImplementation DEBUG-INFOS wrapper."""

    def test_reads_all_field_values(self, parser):
        inner = (
            "<DEBUG-INFOS>"
            "<BSW-DEBUG-INFO>"
            "<SHORT-NAME>DebugInfo</SHORT-NAME>"
            "<LOCAL-DEBUG-DATAS>"
            "<IMPLEMENTATION-DATA-TYPE-ELEMENT><SHORT-NAME>LocalData</SHORT-NAME></IMPLEMENTATION-DATA-TYPE-ELEMENT>"
            "</LOCAL-DEBUG-DATAS>"
            "<PARAMETER-ACCESSED-FOR-DEBUG-REFS>"
            '<PARAMETER-ACCESSED-FOR-DEBUG-REF DEST="PARAMETER-DATA-PROTOTYPE">/AUTOSAR/Swc/MyParameter</PARAMETER-ACCESSED-FOR-DEBUG-REF>'
            "</PARAMETER-ACCESSED-FOR-DEBUG-REFS>"
            "<VARIABLE-ACCESSED-FOR-DEBUG-REFS>"
            '<VARIABLE-ACCESSED-FOR-DEBUG-REF DEST="VARIABLE-DATA-PROTOTYPE">/AUTOSAR/Swc/MyVariable</VARIABLE-ACCESSED-FOR-DEBUG-REF>'
            "</VARIABLE-ACCESSED-FOR-DEBUG-REFS>"
            "</BSW-DEBUG-INFO>"
            "</DEBUG-INFOS>"
        )
        element = _snip(inner, root_tag="BSW-IMPLEMENTATION")
        impl = _impl()
        parser.readBswImplementation(element, impl)
        debug_info = impl.getDebugInfo()
        assert debug_info is not None
        assert type(debug_info).__name__ == "BswDebugInfo"
        assert debug_info.shortName == "DebugInfo"
        assert len(debug_info.getLocalDebugDatas()) == 1
        assert debug_info.getLocalDebugDatas()[0].shortName == "LocalData"
        assert len(debug_info.getParameterAccessedForDebugRefs()) == 1
        assert debug_info.getParameterAccessedForDebugRefs()[0].getDest() == "PARAMETER-DATA-PROTOTYPE"
        assert debug_info.getParameterAccessedForDebugRefs()[0].getValue() == "/AUTOSAR/Swc/MyParameter"
        assert len(debug_info.getVariableAccessedForDebugRefs()) == 1
        assert debug_info.getVariableAccessedForDebugRefs()[0].getDest() == "VARIABLE-DATA-PROTOTYPE"
        assert debug_info.getVariableAccessedForDebugRefs()[0].getValue() == "/AUTOSAR/Swc/MyVariable"

    def test_empty_debug_infos_leaves_field_unset(self, parser):
        element = _snip("", root_tag="BSW-IMPLEMENTATION")
        impl = _impl()
        parser.readBswImplementation(element, impl)
        assert impl.getDebugInfo() is None

    def test_empty_bsw_debug_info_leaves_members_unset(self, parser):
        inner = "<DEBUG-INFOS>" "<BSW-DEBUG-INFO><SHORT-NAME>DebugInfo</SHORT-NAME></BSW-DEBUG-INFO>" "</DEBUG-INFOS>"
        element = _snip(inner, root_tag="BSW-IMPLEMENTATION")
        impl = _impl()
        parser.readBswImplementation(element, impl)
        debug_info = impl.getDebugInfo()
        assert debug_info is not None
        assert debug_info.getLocalDebugDatas() == []
        assert debug_info.getParameterAccessedForDebugRefs() == []
        assert debug_info.getVariableAccessedForDebugRefs() == []
