"""Parser tests for CanNmRangeConfig (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf
Table 6.199, p.336; R23-11 XSD CAN-NM-RANGE-CONFIG, atp.Status="removed").

The class is attached directly through the CAN-NM-NODE NM-RANGE-CONFIG element
(atp.Status="removed"), with no SHORT-NAME. ARObject base state (S/T) is read
via readARObject.
"""

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import CanNmNode
from tests.test_armodel.parser._helpers import _snip


def _node() -> CanNmNode:
    ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
    return CanNmNode(ar_root, "CanNmNode")


class TestReadCanNmRangeConfig:
    """Field-value tests for readCanNmRangeConfig via CanNmNode.NM-RANGE-CONFIG."""

    def test_reads_all_field_values(self, parser):
        inner = "<NM-RANGE-CONFIG><LOWER-CAN-ID>11</LOWER-CAN-ID><UPPER-CAN-ID>14</UPPER-CAN-ID></NM-RANGE-CONFIG>"
        element = _snip(inner, root_tag="CAN-NM-NODE")
        node = _node()
        parser.readCanNmNode(element, node)
        config = node.getNmRangeConfig()
        assert config is not None
        assert type(config).__name__ == "CanNmRangeConfig"
        assert config.getLowerCanId().getValue() == 11
        assert config.getUpperCanId().getValue() == 14

    def test_absent_element_leaves_field_unset(self, parser):
        element = _snip("", root_tag="CAN-NM-NODE")
        node = _node()
        parser.readCanNmNode(element, node)
        assert node.getNmRangeConfig() is None

    def test_empty_config_leaves_members_unset(self, parser):
        element = _snip("<NM-RANGE-CONFIG/>", root_tag="CAN-NM-NODE")
        node = _node()
        parser.readCanNmNode(element, node)
        config = node.getNmRangeConfig()
        assert config is not None
        assert config.getLowerCanId() is None
        assert config.getUpperCanId() is None
