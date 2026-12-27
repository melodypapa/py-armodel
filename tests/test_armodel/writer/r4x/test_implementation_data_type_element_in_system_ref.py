"""Reader/writer tests for ImplementationDataTypeElementInSystemRef (legacy;
R4.3.1 AUTOSAR_TPS_SystemTemplate.pdf Table 7.21, p.474; R23-11 XSD
IMPLEMENTATION-DATA-TYPE-ELEMENT-IN-SYSTEM-REF, atp.Status="removed").

Elements are emitted in XSD group sequence order. Validation is ON for both
save and load. Writer activation is additive opt-in on R4.3.0 - R26-11
(Rule 0039.3); BASE-REF is obsolete in R4.3.1 and removed from R4.4.0 onward,
and the class group is removed on R19-11 - R26-11 (Rule 0044).
"""

import logging
import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, RefType, String
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import ImplementationDataTypeElementInSystemRef
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_2_2 import ARXMLWriterR4_2_2
from armodel.writer.r4x.arxml_writer_r4_3_0 import ARXMLWriterR4_3_0
from armodel.writer.r4x.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.r4x.arxml_writer_r4_4_0 import ARXMLWriterR4_4_0
from armodel.writer.r4x.arxml_writer_r19_03 import ARXMLWriterR19_03
from armodel.writer.r4x.arxml_writer_r19_11 import ARXMLWriterR19_11
from armodel.writer.r4x.arxml_writer_r20_11 import ARXMLWriterR20_11
from armodel.writer.r4x.arxml_writer_r21_11 import ARXMLWriterR21_11
from armodel.writer.r4x.arxml_writer_r22_11 import ARXMLWriterR22_11
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11
from armodel.writer.r4x.arxml_writer_r24_11 import ARXMLWriterR24_11
from armodel.writer.r4x.arxml_writer_r25_11 import ARXMLWriterR25_11
from armodel.writer.r4x.arxml_writer_r26_11 import ARXMLWriterR26_11

ACTIVE_MEMBER_WRITERS = (ARXMLWriterR4_3_0, ARXMLWriterR4_3_1, ARXMLWriterR4_4_0, ARXMLWriterR19_03)
BASE_ACTIVE_WRITERS = (ARXMLWriterR4_3_0,)
BASE_OBSOLETE_WRITERS = (ARXMLWriterR4_3_1,)
BASE_REMOVED_WRITERS = (ARXMLWriterR4_4_0, ARXMLWriterR19_03)
REMOVED_MEMBER_WRITERS = (
    ARXMLWriterR19_11,
    ARXMLWriterR20_11,
    ARXMLWriterR21_11,
    ARXMLWriterR22_11,
    ARXMLWriterR23_11,
    ARXMLWriterR24_11,
    ARXMLWriterR25_11,
    ARXMLWriterR26_11,
)
INACTIVE_WRITERS = (ARXMLWriterR4_0_3, ARXMLWriterR4_2_2)


def _ref(value: str) -> RefType:
    ref = RefType()
    ref.setValue(value)
    return ref


def _populated_iref() -> ImplementationDataTypeElementInSystemRef:
    iref = ImplementationDataTypeElementInSystemRef()
    iref.setChecksum(String().setValue("12345"))
    iref.setTimestamp(DateTime().setValue("2026-12-28T12:00:00Z"))
    iref.setBaseRef(_ref("/AUTOSAR/System"))
    iref.addContextSwcPrototypeRef(_ref("/AUTOSAR/System/Comp1/Sw1"))
    iref.setContextPortPrototypeRef(_ref("/AUTOSAR/System/Comp1/Sw1/dataPort"))
    iref.setRootDataPrototypeRef(_ref("/AUTOSAR/System/RootVdp"))
    iref.addContextImplementationDataElementRef(_ref("/AUTOSAR/DataTypes/Impl/Elem1"))
    iref.addContextImplementationDataElementRef(_ref("/AUTOSAR/DataTypes/Impl/Elem1/Sub"))
    iref.setTargetImplementationDataTypeElementRef(_ref("/AUTOSAR/DataTypes/Impl/Elem1/Sub/Target"))
    return iref


class TestImplementationDataTypeElementInSystemRef:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_3_0().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    @pytest.mark.parametrize("writer_cls", BASE_ACTIVE_WRITERS + BASE_OBSOLETE_WRITERS)
    def test_write_field_values_in_xsd_order_with_base(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeImplementationDataTypeElementInSystemRef(parent, _populated_iref())
        assert parent.attrib["S"] == "12345"
        assert parent.attrib["T"] == "2026-12-28T12:00:00Z"
        assert parent.find("TAG-ID") is None
        assert [child.tag for child in parent] == [
            "BASE-REF",
            "CONTEXT-SWC-PROTOTYPE-REFS",
            "CONTEXT-PORT-PROTOTYPE-REF",
            "ROOT-DATA-PROTOTYPE-REF",
            "CONTEXT-IMPLEMENTATION-DATA-ELEMENT-REFS",
            "TARGET-IMPLEMENTATION-DATA-TYPE-ELEMENT-REF",
        ]
        assert parent.find("BASE-REF").text == "/AUTOSAR/System"
        assert [r.text for r in parent.findall("CONTEXT-SWC-PROTOTYPE-REFS/CONTEXT-SWC-PROTOTYPE-REF")] == ["/AUTOSAR/System/Comp1/Sw1"]
        assert parent.find("CONTEXT-PORT-PROTOTYPE-REF").text == "/AUTOSAR/System/Comp1/Sw1/dataPort"
        assert parent.find("ROOT-DATA-PROTOTYPE-REF").text == "/AUTOSAR/System/RootVdp"
        assert [r.text for r in parent.findall("CONTEXT-IMPLEMENTATION-DATA-ELEMENT-REFS/CONTEXT-IMPLEMENTATION-DATA-ELEMENT-REF")] == [
            "/AUTOSAR/DataTypes/Impl/Elem1",
            "/AUTOSAR/DataTypes/Impl/Elem1/Sub",
        ]
        assert parent.find("TARGET-IMPLEMENTATION-DATA-TYPE-ELEMENT-REF").text == "/AUTOSAR/DataTypes/Impl/Elem1/Sub/Target"

    @pytest.mark.parametrize("writer_cls", BASE_REMOVED_WRITERS)
    def test_write_field_values_in_xsd_order_without_base(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeImplementationDataTypeElementInSystemRef(parent, _populated_iref())
        assert parent.attrib["S"] == "12345"
        assert parent.attrib["T"] == "2026-12-28T12:00:00Z"
        assert parent.find("TAG-ID") is None
        assert [child.tag for child in parent] == [
            "CONTEXT-SWC-PROTOTYPE-REFS",
            "CONTEXT-PORT-PROTOTYPE-REF",
            "ROOT-DATA-PROTOTYPE-REF",
            "CONTEXT-IMPLEMENTATION-DATA-ELEMENT-REFS",
            "TARGET-IMPLEMENTATION-DATA-TYPE-ELEMENT-REF",
        ]
        assert parent.find("BASE-REF") is None

    @pytest.mark.parametrize("writer_cls", ACTIVE_MEMBER_WRITERS)
    def test_write_unset_members_omits_tags(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeImplementationDataTypeElementInSystemRef(parent, ImplementationDataTypeElementInSystemRef())
        assert list(parent) == []
        assert parent.find("TAG-ID") is None

    @pytest.mark.parametrize("writer_cls", ACTIVE_MEMBER_WRITERS)
    def test_write_then_read_preserves_field_values(self, writer_cls):
        parent = ET.Element("PARENT", {"xmlns": "http://autosar.org/schema/r4.0"})
        writer_cls().writeImplementationDataTypeElementInSystemRef(parent, _populated_iref())
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        iref = ImplementationDataTypeElementInSystemRef()
        ARXMLParser().readImplementationDataTypeElementInSystemRef(reparsed, iref)
        assert iref.getChecksum().getValue() == "12345"
        assert iref.getTimestamp().getValue() == "2026-12-28T12:00:00Z"
        if writer_cls in BASE_ACTIVE_WRITERS + BASE_OBSOLETE_WRITERS:
            assert iref.getBaseRef().getValue() == "/AUTOSAR/System"
        else:
            assert iref.getBaseRef() is None
        assert [r.getValue() for r in iref.getContextSwcPrototypeRefs()] == ["/AUTOSAR/System/Comp1/Sw1"]
        assert iref.getContextPortPrototypeRef().getValue() == "/AUTOSAR/System/Comp1/Sw1/dataPort"
        assert iref.getRootDataPrototypeRef().getValue() == "/AUTOSAR/System/RootVdp"
        assert [r.getValue() for r in iref.getContextImplementationDataElementRefs()] == ["/AUTOSAR/DataTypes/Impl/Elem1", "/AUTOSAR/DataTypes/Impl/Elem1/Sub"]
        assert iref.getTargetImplementationDataTypeElementRef().getValue() == "/AUTOSAR/DataTypes/Impl/Elem1/Sub/Target"

    def test_base_ref_obsolete_warning_is_deduped(self, caplog):
        writer = ARXMLWriterR4_3_1()
        with caplog.at_level(logging.WARNING):
            writer.writeImplementationDataTypeElementInSystemRef(ET.Element("PARENT"), _populated_iref())
            writer.writeImplementationDataTypeElementInSystemRef(ET.Element("PARENT"), _populated_iref())
        warnings = [rec.getMessage() for rec in caplog.records if 'atp.Status="obsolete"' in rec.getMessage()]
        assert len(warnings) == 1
        assert "4.3.1" in warnings[0]
        assert "BASE-REF" in warnings[0]

    @pytest.mark.parametrize("writer_cls", BASE_REMOVED_WRITERS)
    def test_base_ref_removed_silent(self, writer_cls, caplog):
        with caplog.at_level(logging.WARNING):
            parent = ET.Element("PARENT")
            writer_cls().writeImplementationDataTypeElementInSystemRef(parent, _populated_iref())
        assert parent.find("BASE-REF") is None
        assert caplog.records == []

    @pytest.mark.parametrize("writer_cls", REMOVED_MEMBER_WRITERS)
    def test_removed_member_skipped_silently(self, writer_cls, caplog):
        with caplog.at_level(logging.WARNING):
            parent = ET.Element("PARENT")
            writer_cls().writeImplementationDataTypeElementInSystemRef(parent, _populated_iref())
        assert parent.attrib["S"] == "12345"
        assert parent.attrib["T"] == "2026-12-28T12:00:00Z"
        assert list(parent) == []
        assert caplog.records == []

    @pytest.mark.parametrize("writer_cls", INACTIVE_WRITERS)
    def test_inactive_releases_refuse_activation(self, writer_cls):
        with pytest.raises(NotImplementedError, match="Unsupported ImplementationDataTypeElementInSystemRef"):
            writer_cls().writeImplementationDataTypeElementInSystemRef(ET.Element("PARENT"), _populated_iref())
