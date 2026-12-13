from __future__ import annotations

from typing import Optional

from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonDiagnostics import DiagnosticCommonElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger

__all__ = ["DiagnosticJ1939Spn"]


class DiagnosticJ1939Spn(DiagnosticCommonElement):
    """This meta-class represents the ability to model a J1939 Suspect Parameter Number (SPN). Tags: atp.recommendedPackage=DiagnosticJ1939Spns"""

    # DiagnosticJ1939Spn method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.219, p.219
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getSpn       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSpn       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This attribute represents the concrete numerical identification for the enclosing SPN.
        self.spn: Optional[PositiveInteger] = None

    def getSpn(self) -> Optional[PositiveInteger]:
        """
        This attribute represents the concrete numerical identification for the enclosing SPN.
        """
        return self.spn

    def setSpn(self, value: Optional[PositiveInteger]) -> DiagnosticJ1939Spn:
        """
        This attribute represents the concrete numerical identification for the enclosing SPN.
        A None value is a no-op and does not overwrite an existing spn.
        """
        if value is not None:
            self.spn = value
        return self
