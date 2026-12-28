"""Writer tests for ComFindServiceGrantDesign (R22-11 AUTOSAR_TPS_ManifestSpecification
Table 3.175, p.236).

Checks the REQUIRED-SERVICE-PORT-IREF write/parse round-trip on the active
R19-03–R22-11 writers, the silent skip of the removed member on R23-11–R26-11
(Rule 0044), and the inactive-release refusal (Rule 0039.3).

Round-trip counterpart: tests/test_armodel/parser/test_com_find_service_grant_design.py
"""

import xml.etree.ElementTree as ET

import pytest

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.GrantDesign.ComGrant import ComFindServiceGrantDesign
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.General import RPortPrototypeInExecutableInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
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
ACTIVE_WRITERS = (ARXMLWriterR19_03, ARXMLWriterR19_11, ARXMLWriterR20_11, ARXMLWriterR21_11, ARXMLWriterR22_11)
ACTIVE_IDS = ["R19-03", "R19-11", "R20-11", "R21-11", "R22-11"]
REMOVED_WRITERS = (ARXMLWriterR23_11, ARXMLWriterR24_11, ARXMLWriterR25_11, ARXMLWriterR26_11)
REMOVED_IDS = ["R23-11", "R24-11", "R25-11", "R26-11"]
INACTIVE_WRITERS = (ARXMLWriterR4_0_3, ARXMLWriterR4_3_1, ARXMLWriterR4_4_0)


def _ref(value: str) -> RefType:
    ref = RefType()
    ref.setValue(value)
    return ref


def _make_design() -> ComFindServiceGrantDesign:
    d = AUTOSAR.getInstance()
    d.clear()
    d.setARRelease("R22-11")
    root = d.createARPackage("AUTOSAR")
    design = root.createComFindServiceGrantDesign("Design")
    port = RPortPrototypeInExecutableInstanceRef()
    port.setContextRootSwComponentPrototypeRef(_ref("/A/Root"))
    port.addContextComponentPrototypeRef(_ref("/A/Comp"))
    port.setTargetRPortPrototypeRef(_ref("/A/Port"))
    design.setRequiredServicePortIRef(port)
    return design


class TestWriteComFindServiceGrantDesign:
    def test_validation_is_on(self):
        assert ARXMLWriterR19_03().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    @pytest.mark.parametrize("writer_cls", ACTIVE_WRITERS, ids=ACTIVE_IDS)
    def test_active_writers_emit_member_in_xsd_order(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeComFindServiceGrantDesign(parent, _make_design())

        element = parent.find("COM-FIND-SERVICE-GRANT-DESIGN")
        assert element is not None
        assert [child.tag for child in element] == ["SHORT-NAME", "REQUIRED-SERVICE-PORT-IREF"]
        iref = element.find("REQUIRED-SERVICE-PORT-IREF")
        assert [child.tag for child in iref] == [
            "CONTEXT-ROOT-SW-COMPONENT-PROTOTYPE-REF",
            "CONTEXT-COMPONENT-PROTOTYPE-REF",
            "TARGET-R-PORT-PROTOTYPE-REF",
        ]
        assert iref.find("CONTEXT-ROOT-SW-COMPONENT-PROTOTYPE-REF").text == "/A/Root"
        assert iref.find("CONTEXT-COMPONENT-PROTOTYPE-REF").text == "/A/Comp"
        assert iref.find("TARGET-R-PORT-PROTOTYPE-REF").text == "/A/Port"

    @pytest.mark.parametrize("writer_cls", ACTIVE_WRITERS, ids=ACTIVE_IDS)
    def test_unset_member_omits_tag(self, writer_cls):
        d = AUTOSAR.getInstance()
        d.clear()
        d.setARRelease("R22-11")
        root = d.createARPackage("AUTOSAR")
        design = root.createComFindServiceGrantDesign("Design")

        parent = ET.Element("PARENT")
        writer_cls().writeComFindServiceGrantDesign(parent, design)

        element = parent.find("COM-FIND-SERVICE-GRANT-DESIGN")
        assert [child.tag for child in element] == ["SHORT-NAME"]

    @pytest.mark.parametrize("writer_cls", ACTIVE_WRITERS, ids=ACTIVE_IDS)
    def test_write_then_read_preserves_field_values(self, writer_cls):
        design = _make_design()
        parent = ET.Element("PARENT", {"xmlns": NS})
        writer_cls().writeComFindServiceGrantDesign(parent, design)
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))

        d = AUTOSAR.getInstance()
        d.clear()
        d.setARRelease("R22-11")
        root = d.createARPackage("AUTOSAR")
        result = ComFindServiceGrantDesign(root, "Design")
        ARXMLParser().readComFindServiceGrantDesign(reparsed.find("{%s}COM-FIND-SERVICE-GRANT-DESIGN" % NS), result)

        port = result.getRequiredServicePortIRef()
        assert port is not None
        assert port.getContextRootSwComponentPrototypeRef().getValue() == "/A/Root"
        assert port.getContextComponentPrototypeRefs()[0].getValue() == "/A/Comp"
        assert port.getTargetRPortPrototypeRef().getValue() == "/A/Port"

    @pytest.mark.parametrize("writer_cls", REMOVED_WRITERS, ids=REMOVED_IDS)
    def test_removed_member_is_skipped_silently(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeComFindServiceGrantDesign(parent, _make_design())

        element = parent.find("COM-FIND-SERVICE-GRANT-DESIGN")
        assert element is not None
        assert [child.tag for child in element] == ["SHORT-NAME"]

    def test_inactive_releases_refuse_activation(self):
        design = ComFindServiceGrantDesign(AUTOSAR.getInstance(), "Design")
        for writer_cls in INACTIVE_WRITERS:
            with pytest.raises(NotImplementedError, match="Unsupported ComFindServiceGrantDesign"):
                writer_cls().writeComFindServiceGrantDesign(ET.Element("PARENT"), design)
