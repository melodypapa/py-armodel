"""Writer tests for CanNmRangeConfig (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf
Table 6.199, p.336; R23-11 XSD CAN-NM-RANGE-CONFIG, atp.Status="removed").

LOWER-CAN-ID / UPPER-CAN-ID are emitted in XSD group order inside the direct
CAN-NM-NODE NM-RANGE-CONFIG element (no wrapper, no SHORT-NAME). Validation is
ON for both save and load; ARObject base state is written via writeARObject.
"""

import xml.etree.ElementTree as ET

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger, TimeValue
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import CanNmNode, CanNmRangeConfig
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


def _positive(value: str) -> PositiveInteger:
    result = PositiveInteger()
    result.setValue(value)
    return result


def _node_with_config() -> CanNmNode:
    ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
    node = CanNmNode(ar_root, "CanNmNode")
    config = CanNmRangeConfig()
    config.setLowerCanId(_positive("11"))
    config.setUpperCanId(_positive("14"))
    node.setNmRangeConfig(config)
    return node


class TestWriteCanNmRangeConfig:
    """Field-value tests for writeCanNmRangeConfig via CanNmNode.NM-RANGE-CONFIG."""

    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_field_values_in_xsd_order(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeCanNmNode(parent, _node_with_config())
        config_element = parent.find("CAN-NM-NODE/NM-RANGE-CONFIG")
        assert config_element is not None
        assert [child.tag for child in config_element] == ["LOWER-CAN-ID", "UPPER-CAN-ID"]
        assert config_element.find("LOWER-CAN-ID").text == "11"
        assert config_element.find("UPPER-CAN-ID").text == "14"

    def test_nm_range_config_is_last_in_xsd_sequence(self):
        parent = ET.Element("PARENT")
        node = _node_with_config()
        node.setNmMsgCycleOffset(TimeValue().setValue("0.02"))
        ARXMLWriterR4_0_3().writeCanNmNode(parent, node)
        tags = [child.tag for child in parent.find("CAN-NM-NODE")]
        assert tags[-1] == "NM-RANGE-CONFIG"

    def test_write_unset_config_omits_element(self):
        parent = ET.Element("PARENT")
        ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        ARXMLWriterR4_0_3().writeCanNmNode(parent, CanNmNode(ar_root, "CanNmNode"))
        assert parent.find("CAN-NM-NODE/NM-RANGE-CONFIG") is None

    def test_write_empty_config_emits_no_group_tags(self):
        parent = ET.Element("PARENT")
        ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        node = CanNmNode(ar_root, "CanNmNode")
        node.setNmRangeConfig(CanNmRangeConfig())
        ARXMLWriterR4_0_3().writeCanNmNode(parent, node)
        assert parent.find("CAN-NM-NODE/NM-RANGE-CONFIG") is not None
        assert list(parent.find("CAN-NM-NODE/NM-RANGE-CONFIG")) == []

    def test_write_then_read_preserves_field_values(self):
        parent = ET.Element("PARENT", {"xmlns": NS})
        ARXMLWriterR4_0_3().writeCanNmNode(parent, _node_with_config())
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        node = CanNmNode(ar_root, "CanNmNode")
        ARXMLParser().readCanNmNode(reparsed.find("{%s}CAN-NM-NODE" % NS), node)
        config = node.getNmRangeConfig()
        assert config is not None
        assert config.getLowerCanId().getValue() == 11
        assert config.getUpperCanId().getValue() == 14
