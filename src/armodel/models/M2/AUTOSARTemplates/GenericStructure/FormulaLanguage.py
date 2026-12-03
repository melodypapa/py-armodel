from abc import ABC
from typing import List, Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import AtpMixedString


class FormulaExpression(ARObject, AtpMixedString, ABC):
    """
    This class represents the syntax of the formula language. The class is modeled as an abstract class in order to be specialized into particular use cases. For each use case the referable objects might be specified in the specialization.
    """

    # FormulaExpression method parity checklist:
    # Spec: R23-11/AUTOSAR_FO_TPS_FeatureModelExchangeFormat.pdf, Table C.5, pp.73-74 (R23-11)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element; getMixedString/setMixedString inherited from the AtpMixedString mixin — no spec rows)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAtpReferenceRefs         [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addAtpReferenceRef          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAtpStringReferenceRefs   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addAtpStringReferenceRef    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        if type(self) is FormulaExpression:
            raise TypeError("FormulaExpression is an abstract class.")

        super().__init__()

        # The referable object shall yield a numerical / boolean value. Stereotypes: atpAbstract
        self.atpReferenceRefs: List[RefType] = []

        # The referable object shall yield a string value. Stereotypes: atpAbstract
        self.atpStringReferenceRefs: List[RefType] = []

    def getAtpReferenceRefs(self) -> List[RefType]:
        """The referable object shall yield a numerical / boolean value. Stereotypes: atpAbstract"""
        return self.atpReferenceRefs

    def addAtpReferenceRef(self, value: Optional[RefType]) -> "FormulaExpression":
        """The referable object shall yield a numerical / boolean value. Stereotypes: atpAbstract A None value is a no-op and does not append anything."""
        if value is not None:
            self.atpReferenceRefs.append(value)
        return self

    def getAtpStringReferenceRefs(self) -> List[RefType]:
        """The referable object shall yield a string value. Stereotypes: atpAbstract"""
        return self.atpStringReferenceRefs

    def addAtpStringReferenceRef(self, value: Optional[RefType]) -> "FormulaExpression":
        """The referable object shall yield a string value. Stereotypes: atpAbstract A None value is a no-op and does not append anything."""
        if value is not None:
            self.atpStringReferenceRefs.append(value)
        return self
