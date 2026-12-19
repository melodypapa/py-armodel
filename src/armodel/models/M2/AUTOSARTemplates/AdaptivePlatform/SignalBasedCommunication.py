from __future__ import annotations

from typing import Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType


class SignalBasedMethodToISignalTriggeringMapping(Identifiable):
    """
    This meta-class defines the mapping of a ServiceInterface method to a ISignalTriggering. Tags:atp.Status=candidate
    """

    # SignalBasedMethodToISignalTriggeringMapping method parity checklist:
    # Spec: R22-11/AUTOSAR_TPS_ManifestSpecification.pdf, Table 13.6, p.684 (R22-11; no R23-11 table)
    # Spec verified: R22-11
    # Columns: impl / docstring / test / reader / writer / release
    # [x] __init__                        [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R22-11
    # [x] getCallSignalTriggeringRef      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R22-11
    # [x] setCallSignalTriggeringRef      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R22-11
    # [x] getMethodRef                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R22-11
    # [x] setMethodRef                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R22-11
    # [x] getReturnSignalTriggeringRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R22-11
    # [x] setReturnSignalTriggeringRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R22-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Reference to the ISignalTriggering that is used to transport the method call in a signal-based way over a communication channel. Tags:atp.Status=candidate
        self.callSignalTriggeringRef: Optional[RefType] = None

        # Reference to a method defined in the context of a ServiceInterface. Tags:atp.Status=candidate
        self.methodRef: Optional[RefType] = None

        # Reference to the ISignalTriggering that is used to transport the method response in a signal-based way over a communication channel. Tags:atp.Status=candidate
        self.returnSignalTriggeringRef: Optional[RefType] = None

    def getCallSignalTriggeringRef(self) -> Optional[RefType]:
        """
        Reference to the ISignalTriggering that is used to transport the method call in a signal-based way over a communication channel. Tags:atp.Status=candidate
        """
        return self.callSignalTriggeringRef

    def setCallSignalTriggeringRef(self, value: Optional[RefType]) -> SignalBasedMethodToISignalTriggeringMapping:
        """
        Reference to the ISignalTriggering that is used to transport the method call in a signal-based way over a communication channel. Tags:atp.Status=candidate
        A None value is a no-op and does not overwrite an existing callSignalTriggeringRef.
        """
        if value is not None:
            self.callSignalTriggeringRef = value
        return self

    def getMethodRef(self) -> Optional[RefType]:
        """
        Reference to a method defined in the context of a ServiceInterface. Tags:atp.Status=candidate
        """
        return self.methodRef

    def setMethodRef(self, value: Optional[RefType]) -> SignalBasedMethodToISignalTriggeringMapping:
        """
        Reference to a method defined in the context of a ServiceInterface. Tags:atp.Status=candidate
        A None value is a no-op and does not overwrite an existing methodRef.
        """
        if value is not None:
            self.methodRef = value
        return self

    def getReturnSignalTriggeringRef(self) -> Optional[RefType]:
        """
        Reference to the ISignalTriggering that is used to transport the method response in a signal-based way over a communication channel. Tags:atp.Status=candidate
        """
        return self.returnSignalTriggeringRef

    def setReturnSignalTriggeringRef(self, value: Optional[RefType]) -> SignalBasedMethodToISignalTriggeringMapping:
        """
        Reference to the ISignalTriggering that is used to transport the method response in a signal-based way over a communication channel. Tags:atp.Status=candidate
        A None value is a no-op and does not overwrite an existing returnSignalTriggeringRef.
        """
        if value is not None:
            self.returnSignalTriggeringRef = value
        return self
