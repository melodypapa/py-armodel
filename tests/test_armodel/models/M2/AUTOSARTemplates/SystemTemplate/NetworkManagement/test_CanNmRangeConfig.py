"""Model tests for CanNmRangeConfig (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf
Table 6.199, p.336; R23-11 XSD CAN-NM-RANGE-CONFIG, atp.Status="removed").

Table 6.199 members (displayed order): lowerCanId, upperCanId — both
PositiveInteger, multiplicity 1 (modeled Optional per Rule 0001.4).
"""

import typing

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import CanNmRangeConfig


def _positive(value):
    positive = PositiveInteger()
    positive.setValue(value)
    return positive


class TestCanNmRangeConfig:
    def test_initialization(self):
        config = CanNmRangeConfig()
        assert config is not None
        assert config.getLowerCanId() is None
        assert config.getUpperCanId() is None

    def test_get_set_lower_can_id(self):
        config = CanNmRangeConfig()
        value = _positive("11")
        assert config.setLowerCanId(value) is config
        assert config.getLowerCanId() is value
        assert config.getLowerCanId().getValue() == 11
        config.setLowerCanId(None)
        assert config.getLowerCanId() is value

    def test_get_set_upper_can_id(self):
        config = CanNmRangeConfig()
        value = _positive("14")
        assert config.setUpperCanId(value) is config
        assert config.getUpperCanId() is value
        assert config.getUpperCanId().getValue() == 14
        config.setUpperCanId(None)
        assert config.getUpperCanId() is value

    def test_annotations(self):
        assert typing.get_type_hints(CanNmRangeConfig.getLowerCanId).get("return") == typing.Optional[PositiveInteger]
        assert typing.get_type_hints(CanNmRangeConfig.setLowerCanId).get("return") is CanNmRangeConfig
        assert typing.get_type_hints(CanNmRangeConfig.getUpperCanId).get("return") == typing.Optional[PositiveInteger]
        assert typing.get_type_hints(CanNmRangeConfig.setUpperCanId).get("return") is CanNmRangeConfig
