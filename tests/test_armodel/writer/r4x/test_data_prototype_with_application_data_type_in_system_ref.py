"""Reader/writer tests for DataPrototypeWithApplicationDataTypeInSystemRef (legacy;
R4.3.1 AUTOSAR_TPS_SystemTemplate.pdf Table 7.20, p.473; R23-11 XSD
DATA-PROTOTYPE-WITH-APPLICATION-DATA-TYPE-IN-SYSTEM-REF, atp.Status="removed").

Elements are emitted in XSD group sequence order. Validation is ON for both
save and load. Writer activation is additive opt-in on R4.3.0 - R26-11
(Rule 0039.3); the removed DATA-PROTOTYPE-IREF element is skipped on
R19-11 - R26-11 (Rule 0044).
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, RefType, String
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import DataPrototypeWithApplicationDataTypeInSystemRef
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer.InstanceRef import ApplicationDataPrototypeInSystemInstanceRef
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

ACTIVE_WRITERS = (
    ARXMLWriterR4_3_0,
    ARXMLWriterR4_3_1,
    ARXMLWriterR4_4_0,
    ARXMLWriterR19_03,
    ARXMLWriterR19_11,
    ARXMLWriterR20_11,
    ARXMLWriterR21_11,
    ARXMLWriterR22_11,
    ARXMLWriterR23_11,
    ARXMLWriterR24_11,
    ARXMLWriterR25_11,
    ARXMLWriterR26_11,
)
ACTIVE_MEMBER_WRITERS = (ARXMLWriterR4_3_0, ARXMLWriterR4_3_1, ARXMLWriterR4_4_0, ARXMLWriterR19_03)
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


def _populated_iref() -> DataPrototypeWithApplicationDataTypeInSystemRef:
    iref = DataPrototypeWithApplicationDataTypeInSystemRef()
    iref.setChecksum(String().setValue("12345"))
    iref.setTimestamp(DateTime().setValue("2026-12-27T12:00:00Z"))
    inner = ApplicationDataPrototypeInSystemInstanceRef()
    inner.setContextCompositionRef(_ref("/AUTOSAR/System/RootComposition"))
    inner.addContextComponentRef(_ref("/AUTOSAR/System/Comp1"))
    inner.addContextComponentRef(_ref("/AUTOSAR/System/Comp1/Sw1/InnerComp"))
    inner.setContextPortRef(_ref("/AUTOSAR/System/Comp1/Sw1/dataPort"))
    inner.setRootDataPrototypeRef(_ref("/AUTOSAR/System/RootVdp"))
    inner.addContextDataPrototypeRef(_ref("/AUTOSAR/System/Ade1"))
    inner.addContextDataPrototypeRef(_ref("/AUTOSAR/System/Part1/Ade2"))
    inner.setTargetDataPrototypeRef(_ref("/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1"))
    iref.setDataPrototypeIRef(inner)
    return iref


class TestDataPrototypeWithApplicationDataTypeInSystemRef:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_3_0().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    @pytest.mark.parametrize("writer_cls", ACTIVE_MEMBER_WRITERS)
    def test_write_field_values_in_xsd_order(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeDataPrototypeWithApplicationDataTypeInSystemRef(parent, _populated_iref())
        element = parent.find("DATA-PROTOTYPE-WITH-APPLICATION-DATA-TYPE-IN-SYSTEM-REF")
        assert element is not None
        assert element.attrib["S"] == "12345"
        assert element.attrib["T"] == "2026-12-27T12:00:00Z"
        assert element.find("TAG-ID") is None
        dp_el = element.find("DATA-PROTOTYPE-IREF")
        assert dp_el is not None
        assert [child.tag for child in dp_el] == [
            "CONTEXT-COMPOSITION-REF",
            "CONTEXT-COMPONENT-REF",
            "CONTEXT-COMPONENT-REF",
            "CONTEXT-PORT-REF",
            "ROOT-DATA-PROTOTYPE-REF",
            "CONTEXT-DATA-PROTOTYPE-REF",
            "CONTEXT-DATA-PROTOTYPE-REF",
            "TARGET-DATA-PROTOTYPE-REF",
        ]
        assert dp_el.find("CONTEXT-COMPOSITION-REF").text == "/AUTOSAR/System/RootComposition"
        assert [r.text for r in dp_el.findall("CONTEXT-COMPONENT-REF")] == ["/AUTOSAR/System/Comp1", "/AUTOSAR/System/Comp1/Sw1/InnerComp"]
        assert dp_el.find("CONTEXT-PORT-REF").text == "/AUTOSAR/System/Comp1/Sw1/dataPort"
        assert dp_el.find("ROOT-DATA-PROTOTYPE-REF").text == "/AUTOSAR/System/RootVdp"
        assert [r.text for r in dp_el.findall("CONTEXT-DATA-PROTOTYPE-REF")] == ["/AUTOSAR/System/Ade1", "/AUTOSAR/System/Part1/Ade2"]
        assert dp_el.find("TARGET-DATA-PROTOTYPE-REF").text == "/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1"

    @pytest.mark.parametrize("writer_cls", ACTIVE_MEMBER_WRITERS)
    def test_write_unset_member_omits_tag(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeDataPrototypeWithApplicationDataTypeInSystemRef(parent, DataPrototypeWithApplicationDataTypeInSystemRef())
        element = parent.find("DATA-PROTOTYPE-WITH-APPLICATION-DATA-TYPE-IN-SYSTEM-REF")
        assert element is not None
        assert element.find("DATA-PROTOTYPE-IREF") is None
        assert element.find("TAG-ID") is None

    @pytest.mark.parametrize("writer_cls", ACTIVE_MEMBER_WRITERS)
    def test_write_then_read_preserves_field_values(self, writer_cls):
        ns = "http://autosar.org/schema/r4.0"
        parent = ET.Element("PARENT", {"xmlns": ns})
        writer_cls().writeDataPrototypeWithApplicationDataTypeInSystemRef(parent, _populated_iref())
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        iref = DataPrototypeWithApplicationDataTypeInSystemRef()
        ARXMLParser().readDataPrototypeWithApplicationDataTypeInSystemRef(reparsed.find("{%s}%s" % (ns, "DATA-PROTOTYPE-WITH-APPLICATION-DATA-TYPE-IN-SYSTEM-REF")), iref)
        assert iref.getChecksum().getValue() == "12345"
        assert iref.getTimestamp().getValue() == "2026-12-27T12:00:00Z"
        inner = iref.getDataPrototypeIRef()
        assert inner is not None
        assert inner.getContextCompositionRef().getValue() == "/AUTOSAR/System/RootComposition"
        assert [r.getValue() for r in inner.getContextComponentRefs()] == ["/AUTOSAR/System/Comp1", "/AUTOSAR/System/Comp1/Sw1/InnerComp"]
        assert inner.getContextPortRef().getValue() == "/AUTOSAR/System/Comp1/Sw1/dataPort"
        assert inner.getRootDataPrototypeRef().getValue() == "/AUTOSAR/System/RootVdp"
        assert [r.getValue() for r in inner.getContextDataPrototypeRefs()] == ["/AUTOSAR/System/Ade1", "/AUTOSAR/System/Part1/Ade2"]
        assert inner.getTargetDataPrototypeRef().getValue() == "/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1"

    @pytest.mark.parametrize("writer_cls", REMOVED_MEMBER_WRITERS)
    def test_removed_member_skipped_silently(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeDataPrototypeWithApplicationDataTypeInSystemRef(parent, _populated_iref())
        element = parent.find("DATA-PROTOTYPE-WITH-APPLICATION-DATA-TYPE-IN-SYSTEM-REF")
        assert element is not None
        assert element.attrib["S"] == "12345"
        assert element.attrib["T"] == "2026-12-27T12:00:00Z"
        assert element.find("DATA-PROTOTYPE-IREF") is None
        assert element.find("TAG-ID") is None

    @pytest.mark.parametrize("writer_cls", INACTIVE_WRITERS)
    def test_inactive_releases_refuse_activation(self, writer_cls):
        with pytest.raises(NotImplementedError, match="Unsupported DataPrototypeWithApplicationDataTypeInSystemRef"):
            writer_cls().writeDataPrototypeWithApplicationDataTypeInSystemRef(ET.Element("PARENT"), _populated_iref())

    @pytest.mark.parametrize("writer_cls", ACTIVE_MEMBER_WRITERS)
    def test_parent_combine_round_trip(self, writer_cls):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import DataPrototypeTransformationProps

        props = DataPrototypeTransformationProps()
        props.setDataPrototypeRef(_populated_iref())
        parent = ET.Element("PARENT", {"xmlns": "http://autosar.org/schema/r4.0"})
        writer_cls().writeDataPrototypeTransformationProps(parent, props)
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        ns = "{http://autosar.org/schema/r4.0}"
        ref_el = reparsed.find(ns + "DATA-PROTOTYPE-TRANSFORMATION-PROPS/" + ns + "DATA-PROTOTYPE-REF")
        assert ref_el is not None
        assert ref_el.find(ns + "DATA-PROTOTYPE-WITH-APPLICATION-DATA-TYPE-IN-SYSTEM-REF/" + ns + "DATA-PROTOTYPE-IREF") is not None
        props_2 = DataPrototypeTransformationProps()
        ARXMLParser().readDataPrototypeTransformationProps(reparsed.find(ns + "DATA-PROTOTYPE-TRANSFORMATION-PROPS"), props_2)
        iref = props_2.getDataPrototypeRef()
        assert iref is not None
        assert iref.getDataPrototypeIRef().getRootDataPrototypeRef().getValue() == "/AUTOSAR/System/RootVdp"

    @pytest.mark.parametrize("writer_cls", REMOVED_MEMBER_WRITERS)
    def test_parent_combine_removed_member_skipped(self, writer_cls):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import DataPrototypeTransformationProps

        props = DataPrototypeTransformationProps()
        props.setDataPrototypeRef(_populated_iref())
        parent = ET.Element("PARENT", {"xmlns": "http://autosar.org/schema/r4.0"})
        writer_cls().writeDataPrototypeTransformationProps(parent, props)
        assert parent.find("DATA-PROTOTYPE-TRANSFORMATION-PROPS/DATA-PROTOTYPE-REF") is None
