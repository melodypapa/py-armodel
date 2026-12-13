from __future__ import annotations

from typing import List, Optional

from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonDiagnostics import DiagnosticCommonElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger, RefType

__all__ = ["DiagnosticJ1939FreezeFrame", "DiagnosticJ1939Spn"]


class DiagnosticJ1939FreezeFrame(DiagnosticCommonElement):
    """This meta-class represents the ability to model a J1939 Freeze Frame. Tags: atp.recommendedPackage=DiagnosticJ1939FreezeFrames"""

    # DiagnosticJ1939FreezeFrame method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.220, p.220
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addSpnRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSpnRefs   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getNodeRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setNodeRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents the DiagnosticJ1939Node to which the J1939 freeze frame is associated.
        self.nodeRef: Optional[RefType] = None

        # This represents the collection of SPNs that make the J1939 Freeze Frame.
        self.spnRefs: List[RefType] = []

    def addSpnRef(self, value: Optional[RefType]) -> DiagnosticJ1939FreezeFrame:
        """
        This represents the collection of SPNs that make the J1939 Freeze Frame.
        A None value is a no-op and does not append an spnRef.
        """
        if value is not None:
            self.spnRefs.append(value)
        return self

    def getSpnRefs(self) -> List[RefType]:
        """
        This represents the collection of SPNs that make the J1939 Freeze Frame.
        """
        return self.spnRefs

    def getNodeRef(self) -> Optional[RefType]:
        """
        This represents the DiagnosticJ1939Node to which the J1939 freeze frame is associated.
        """
        return self.nodeRef

    def setNodeRef(self, value: Optional[RefType]) -> DiagnosticJ1939FreezeFrame:
        """
        This represents the DiagnosticJ1939Node to which the J1939 freeze frame is associated.
        A None value is a no-op and does not overwrite an existing node reference.
        """
        if value is not None:
            self.nodeRef = value
        return self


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
