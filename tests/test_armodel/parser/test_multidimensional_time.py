"""Parser tests for the MultidimensionalTime keyed getter (MULTIDIMENSIONAL-TIME: CSE-CODE + CSE-CODE-FACTOR)."""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import CseCodeType, Integer
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def parser():
    return ARXMLParser()


class TestGetMultidimensionalTime:
    def _parent(self, inner: str = "<CSE-CODE>100</CSE-CODE><CSE-CODE-FACTOR>360</CSE-CODE-FACTOR>") -> ET.Element:
        return ET.fromstring(f"<ROOT xmlns='{NS}'><MAXIMUM>{inner}</MAXIMUM></ROOT>")

    def test_get_cse_code(self, parser):
        """Test that CSE-CODE is read into a CseCodeType-typed cseCode."""
        element = self._parent()
        time = parser.getMultidimensionalTime(element, "MAXIMUM")
        assert time is not None
        assert isinstance(time.getCseCode(), CseCodeType)
        assert time.getCseCode().getValue() == "100"

    def test_get_cse_code_factor(self, parser):
        """Test that CSE-CODE-FACTOR is read into an Integer-typed cseCodeFactor."""
        element = self._parent()
        time = parser.getMultidimensionalTime(element, "MAXIMUM")
        assert time is not None
        assert isinstance(time.getCseCodeFactor(), Integer)
        assert time.getCseCodeFactor().getValue() == 360

    def test_get_absent_key_returns_none(self, parser):
        """Test that a missing wrapper element returns None."""
        element = ET.fromstring(f"<ROOT xmlns='{NS}'/>")
        assert parser.getMultidimensionalTime(element, "MAXIMUM") is None

    def test_get_empty_wrapper_returns_empty_time(self, parser):
        """Test that an empty wrapper element leaves both fields None."""
        element = self._parent(inner="")
        time = parser.getMultidimensionalTime(element, "MAXIMUM")
        assert time is not None
        assert time.getCseCode() is None
        assert time.getCseCodeFactor() is None
