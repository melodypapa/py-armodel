from abc import ABC

import pytest

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.FormulaLanguage import FormulaExpression
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Referrable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import AtpMixedString


class _RefProbe(Referrable):
    """Probe subclass — Referrable itself is abstract."""


class _ConcreteFormulaExpression(FormulaExpression):
    """Probe subclass — FormulaExpression itself is abstract (spec: abstract)."""


class TestFormulaExpression:
    def test_abstract(self):
        assert issubclass(FormulaExpression, AtpMixedString)
        assert issubclass(FormulaExpression, ARObject)
        assert issubclass(FormulaExpression, ABC)
        with pytest.raises(TypeError):
            FormulaExpression()

    def test_initialization(self):
        formula = _ConcreteFormulaExpression()
        assert formula.getAtpReferenceRefs() == []
        assert formula.getAtpStringReferenceRefs() == []

    def test_add_atp_reference(self):
        formula = _ConcreteFormulaExpression()
        ref = _RefProbe(AUTOSAR.getInstance(), "ref")
        assert formula.addAtpReferenceRef(ref) is formula
        assert formula.getAtpReferenceRefs() == [ref]
        formula.addAtpReferenceRef(None)
        assert formula.getAtpReferenceRefs() == [ref]

    def test_add_atp_string_reference(self):
        formula = _ConcreteFormulaExpression()
        ref = _RefProbe(AUTOSAR.getInstance(), "ref")
        assert formula.addAtpStringReferenceRef(ref) is formula
        assert formula.getAtpStringReferenceRefs() == [ref]
        formula.addAtpStringReferenceRef(None)
        assert formula.getAtpStringReferenceRefs() == [ref]

    def test_multiple_references_appended(self):
        formula = _ConcreteFormulaExpression()
        ref1 = _RefProbe(AUTOSAR.getInstance(), "ref1")
        ref2 = _RefProbe(AUTOSAR.getInstance(), "ref2")
        formula.addAtpReferenceRef(ref1).addAtpStringReferenceRef(ref2)
        assert formula.getAtpReferenceRefs() == [ref1]
        assert formula.getAtpStringReferenceRefs() == [ref2]
