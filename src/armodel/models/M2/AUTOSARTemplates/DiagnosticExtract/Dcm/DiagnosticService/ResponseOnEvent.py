from abc import ABC
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject

__all__ = ["DiagnosticResponseOnEventTrigger"]


class DiagnosticResponseOnEventTrigger(ARObject, ABC):
    """This represents the ability to further specify the events that are associated with the execution of the diagnostic service."""

    # DiagnosticResponseOnEventTrigger method parity checklist:
    # Spec: AUTOSAR_TPS_DiagnosticExtractTemplate.pdf (R4.3.1), Table 5.67, p.128
    # Releases: R4.2.1 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1
    # [ ] getInitialEventStatus  [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.3.1
    # [ ] setInitialEventStatus  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1

    # Placeholder str type for DiagnosticInitialEventStatusEnum (Rule 0001.10); rows stay open until the enum is synced.

    def __init__(self):
        if type(self) is DiagnosticResponseOnEventTrigger:
            raise TypeError("DiagnosticResponseOnEventTrigger is an abstract class.")
        super().__init__()

        # This represents the initial status of the enclosing DiagnosticResponseOnEventTrigger.
        self.initialEventStatus: Optional[str] = None

    def getInitialEventStatus(self) -> Optional[str]:
        """
        This represents the initial status of the enclosing DiagnosticResponseOnEventTrigger.
        """
        return self.initialEventStatus

    def setInitialEventStatus(self, value: Optional[str]):
        """
        This represents the initial status of the enclosing DiagnosticResponseOnEventTrigger.

        A None value is a no-op and does not overwrite an existing initialEventStatus.
        """
        if value is not None:
            self.initialEventStatus = value
        return self
