"""Tests for the XrefTarget inline text element."""

from armodel import AUTOSAR
from armodel.models.M2.MSR.Documentation.TextModel.InlineTextElements import XrefTarget


class TestXrefTarget:
    def test_xref_target_initialization(self):
        target = XrefTarget(AUTOSAR.getInstance(), "TARGET")

        assert target.getParent() is AUTOSAR.getInstance()
        assert target.getShortName() == "TARGET"
        assert target.getLongName1() is None
