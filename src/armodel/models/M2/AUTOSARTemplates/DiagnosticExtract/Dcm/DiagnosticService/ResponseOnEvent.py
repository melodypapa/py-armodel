from abc import ABC
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum, RefType

__all__ = ["DiagnosticDataChangeTrigger", "DiagnosticInitialEventStatusEnum", "DiagnosticResponseOnEventTrigger"]


class DiagnosticInitialEventStatusEnum(AREnum):
    """This represents the ability to define an initial status for the ROE service."""

    # DiagnosticInitialEventStatusEnum method parity checklist:
    # Spec: R4.3.1/AUTOSAR_TPS_DiagnosticExtractTemplate.pdf, Table 5.70, p.129 (R4.3.1)
    # Spec verified: R4.3.1
    # Releases: R4.2.1 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on DiagnosticResponseOnEventTrigger.initialEventStatus
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1

    # This means that the ResponseOnEvent is initially cleared. Tags: atp.EnumerationValue=0
    # Active PDF literal (R4.2.1 Table 5.53, R4.3.1 Table 5.70); atp.Status=removed in R21-11–R26-11 XSD (since R21-11)
    ENUM_RETURN_ON_EVENT_CLEARED = "RETURN-ON-EVENT-CLEARED"

    # This means that the ResponseOnEvent is initially stopped. Tags: atp.EnumerationValue=1
    # Active PDF literal (R4.2.1 Table 5.53, R4.3.1 Table 5.70); atp.Status=removed in R21-11–R26-11 XSD (since R21-11)
    ENUM_RETURN_ON_EVENT_STOPPED = "RETURN-ON-EVENT-STOPPED"

    def __init__(self):
        super().__init__(
            [
                DiagnosticInitialEventStatusEnum.ENUM_RETURN_ON_EVENT_CLEARED,
                DiagnosticInitialEventStatusEnum.ENUM_RETURN_ON_EVENT_STOPPED,
            ]
        )


class DiagnosticResponseOnEventTrigger(ARObject, ABC):
    """This represents the ability to further specify the events that are associated with the execution of the diagnostic service."""

    # DiagnosticResponseOnEventTrigger method parity checklist:
    # Spec: AUTOSAR_TPS_DiagnosticExtractTemplate.pdf (R4.3.1), Table 5.67, p.128
    # Spec verified: R4.3.1
    # Releases: R4.2.1 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1
    # [x] getInitialEventStatus  [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.3.1
    # [x] setInitialEventStatus  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1

    def __init__(self):
        if type(self) is DiagnosticResponseOnEventTrigger:
            raise TypeError("DiagnosticResponseOnEventTrigger is an abstract class.")
        super().__init__()

        # This represents the initial status of the enclosing DiagnosticResponseOnEventTrigger.
        self.initialEventStatus: Optional[DiagnosticInitialEventStatusEnum] = None

    def getInitialEventStatus(self) -> Optional[DiagnosticInitialEventStatusEnum]:
        """
        This represents the initial status of the enclosing DiagnosticResponseOnEventTrigger.
        """
        return self.initialEventStatus

    def setInitialEventStatus(self, value: Optional[DiagnosticInitialEventStatusEnum]):
        """
        This represents the initial status of the enclosing DiagnosticResponseOnEventTrigger.

        A None value is a no-op and does not overwrite an existing initialEventStatus.
        """
        if value is not None:
            self.initialEventStatus = value
        return self


class DiagnosticDataChangeTrigger(DiagnosticResponseOnEventTrigger):
    """This represents the ability to define a trigger based on the change of a given DiagnosticDataIdentifier."""

    # DiagnosticDataChangeTrigger method parity checklist:
    # Spec: AUTOSAR_TPS_DiagnosticExtractTemplate.pdf (R4.3.1), Table 5.68, p.128
    # Spec verified: R4.3.1
    # Releases: R4.2.1 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1
    # [x] getDataIdentifierRef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] setDataIdentifierRef [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1

    def __init__(self):
        super().__init__()

        # This represents the corresponding DiagnosticDataIdentifier.
        self.dataIdentifierRef: Optional[RefType] = None

    def getDataIdentifierRef(self) -> Optional[RefType]:
        """
        This represents the corresponding DiagnosticDataIdentifier.
        """
        return self.dataIdentifierRef

    def setDataIdentifierRef(self, value: Optional[RefType]):
        """
        This represents the corresponding DiagnosticDataIdentifier.

        A None value is a no-op and does not overwrite an existing dataIdentifierRef.
        """
        if value is not None:
            self.dataIdentifierRef = value
        return self
