from __future__ import annotations

from typing import List, Optional

from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.CommonDiagnostics import DiagnosticCommonElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum, RefType

__all__ = ["DiagnosticFimEventGroup", "DiagnosticInhibitionMaskEnum"]


class DiagnosticInhibitionMaskEnum(AREnum):
    """
    This meta-class represents the ability to define different kinds of inhibition mask behavior.
    """

    # DiagnosticInhibitionMaskEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.217, p.216
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # This represents the inhibition mask behavior "last failed". Tags: atp.EnumerationLiteralIndex=0
    LAST_FAILED = "LAST-FAILED"

    # This represents the inhibition mask behavior "not tested". Tags: atp.EnumerationLiteralIndex=1
    NOT_TESTED = "NOT-TESTED"

    # This represents the inhibition mask behavior "TESTED". Tags: atp.EnumerationLiteralIndex=3
    TESTED = "TESTED"

    # This represents the inhibition mask behavior "tested and failed". Tags: atp.EnumerationLiteralIndex=2
    TESTED_AND_FAILED = "TESTED-AND-FAILED"

    def __init__(self):
        super().__init__(
            [
                DiagnosticInhibitionMaskEnum.LAST_FAILED,
                DiagnosticInhibitionMaskEnum.NOT_TESTED,
                DiagnosticInhibitionMaskEnum.TESTED,
                DiagnosticInhibitionMaskEnum.TESTED_AND_FAILED,
            ]
        )


class DiagnosticFimEventGroup(DiagnosticCommonElement):
    """This meta-class represents the ability to model a Fim event group, also known as a summary event in Fim terminology. This represents a group of single diagnostic events. Tags: atp.recommendedPackage=DiagnosticFimEventGroups"""

    # DiagnosticFimEventGroup method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.218, p.217
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addEventRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getEventRefs   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This reference represents the way of grouping diagnostic events into a summary event in the context of the Fim.
        self.eventRefs: List[RefType] = []

    def addEventRef(self, value: Optional[RefType]) -> DiagnosticFimEventGroup:
        """
        This reference represents the way of grouping diagnostic events into a summary event in the context of the Fim.
        A None value is a no-op and does not append an eventRef.
        """
        if value is not None:
            self.eventRefs.append(value)
        return self

    def getEventRefs(self) -> List[RefType]:
        """
        This reference represents the way of grouping diagnostic events into a summary event in the context of the Fim.
        """
        return self.eventRefs
