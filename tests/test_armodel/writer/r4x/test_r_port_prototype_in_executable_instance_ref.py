"""Writer tests for RPortPrototypeInExecutableInstanceRef (R26-11
AUTOSAR_AP_TPS_ManifestSpecification Table D.12, p.1036).

Checks the active R4.3.1–R26-11 writers emit the three refs in XSD sequence order and
round-trip through the parser, and that inactive releases refuse activation (Rule
0039.3).

Round-trip counterpart: tests/test_armodel/parser/test_r_port_prototype_in_executable_instance_ref.py
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.General import RPortPrototypeInExecutableInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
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

NS = "http://autosar.org/schema/r4.0"
ACTIVE_WRITERS = (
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
ACTIVE_IDS = ["R4.3.1", "R4.4.0", "R19-03", "R19-11", "R20-11", "R21-11", "R22-11", "R23-11", "R24-11", "R25-11", "R26-11"]
INACTIVE_WRITERS = (ARXMLWriterR4_0_3, ARXMLWriterR4_3_0)


def _ref(value: str) -> RefType:
    ref = RefType()
    ref.setValue(value)
    return ref


def _make_iref() -> RPortPrototypeInExecutableInstanceRef:
    ref = RPortPrototypeInExecutableInstanceRef()
    ref.setContextRootSwComponentPrototypeRef(_ref("/A/Root"))
    ref.addContextComponentPrototypeRef(_ref("/A/Comp1"))
    ref.addContextComponentPrototypeRef(_ref("/A/Comp2"))
    ref.setTargetRPortPrototypeRef(_ref("/A/Port"))
    return ref


class TestWriteRPortPrototypeInExecutableInstanceRef:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_3_1().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    @pytest.mark.parametrize("writer_cls", ACTIVE_WRITERS, ids=ACTIVE_IDS)
    def test_active_writers_emit_refs_in_xsd_order(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeRPortPrototypeInExecutableInstanceRef(parent, _make_iref())

        element = parent.find("REQUIRED-SERVICE-PORT-IREF")
        assert element is not None
        assert [child.tag for child in element] == [
            "CONTEXT-ROOT-SW-COMPONENT-PROTOTYPE-REF",
            "CONTEXT-COMPONENT-PROTOTYPE-REF",
            "CONTEXT-COMPONENT-PROTOTYPE-REF",
            "TARGET-R-PORT-PROTOTYPE-REF",
        ]
        assert element.find("CONTEXT-ROOT-SW-COMPONENT-PROTOTYPE-REF").text == "/A/Root"
        assert [c.text for c in element.findall("CONTEXT-COMPONENT-PROTOTYPE-REF")] == ["/A/Comp1", "/A/Comp2"]
        assert element.find("TARGET-R-PORT-PROTOTYPE-REF").text == "/A/Port"

    @pytest.mark.parametrize("writer_cls", ACTIVE_WRITERS, ids=ACTIVE_IDS)
    def test_unset_refs_emit_empty_wrapper(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeRPortPrototypeInExecutableInstanceRef(parent, RPortPrototypeInExecutableInstanceRef())

        element = parent.find("REQUIRED-SERVICE-PORT-IREF")
        assert element is not None
        assert list(element) == []

    @pytest.mark.parametrize("writer_cls", ACTIVE_WRITERS, ids=ACTIVE_IDS)
    def test_write_then_read_preserves_ref_values(self, writer_cls):
        parent = ET.Element("PARENT", {"xmlns": NS})
        writer_cls().writeRPortPrototypeInExecutableInstanceRef(parent, _make_iref())
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))

        result = RPortPrototypeInExecutableInstanceRef()
        ARXMLParser().readRPortPrototypeInExecutableInstanceRef(reparsed.find("{%s}REQUIRED-SERVICE-PORT-IREF" % NS), result)

        assert result.getContextRootSwComponentPrototypeRef().getValue() == "/A/Root"
        assert [c.getValue() for c in result.getContextComponentPrototypeRefs()] == ["/A/Comp1", "/A/Comp2"]
        assert result.getTargetRPortPrototypeRef().getValue() == "/A/Port"

    def test_inactive_releases_refuse_activation(self):
        ref = RPortPrototypeInExecutableInstanceRef()
        for writer_cls in INACTIVE_WRITERS:
            with pytest.raises(NotImplementedError, match="Unsupported RPortPrototypeInExecutableInstanceRef"):
                writer_cls().writeRPortPrototypeInExecutableInstanceRef(ET.Element("PARENT"), ref)
