from __future__ import annotations

from typing import Optional

from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonService import DiagnosticServiceInstance
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

__all__ = ["DiagnosticCustomServiceInstance"]


class DiagnosticCustomServiceInstance(DiagnosticServiceInstance):
    """
    This meta-class has the ability to define an instance of a custom diagnostic service.
    """

    # DiagnosticCustomServiceInstance method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.27, p.70
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCustomServiceClassRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCustomServiceClassRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Reference to the corresponding DiagnosticCustomServiceClass.
        self.customServiceClassRef: Optional[RefType] = None

    def getCustomServiceClassRef(self) -> Optional[RefType]:
        """
        Reference to the corresponding DiagnosticCustomServiceClass.
        """
        return self.customServiceClassRef

    def setCustomServiceClassRef(self, value: Optional[RefType]):
        """
        Reference to the corresponding DiagnosticCustomServiceClass.

        A None value is a no-op and does not overwrite an existing customServiceClassRef.
        """
        if value is not None:
            self.customServiceClassRef = value
        return self
