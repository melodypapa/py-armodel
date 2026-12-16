"""SomethingInExecutableInstanceRef package classes (AdaptivePlatform General).

XSD-only concrete instance refs. Kept in a separate module to avoid the ARPackage
import cycle; re-exported from ARPackage's lazy bottom-import block.
"""

from __future__ import annotations

from typing import List, Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.AbstractStructure import AtpInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType


class RPortPrototypeInExecutableInstanceRef(AtpInstanceRef):
    """
    This instanceRef identifies the RPortPrototype on which the service shall be found.
    """

    # RPortPrototypeInExecutableInstanceRef method parity checklist:
    # Spec: AUTOSAR_00052.xsd, complexType R-PORT-PROTOTYPE-IN-EXECUTABLE-INSTANCE-REF line 95350 (XSD-only; last live release R22-11)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R22-11
    # [x] getContextRootSwComponentPrototype [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R22-11
    # [x] setContextRootSwComponentPrototype [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R22-11
    # [x] addContextComponentPrototype      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R22-11
    # [x] getContextComponentPrototypes     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R22-11
    # [x] getTargetRPortPrototype           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R22-11
    # [x] setTargetRPortPrototype           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R22-11

    def __init__(self):
        super().__init__()

        # This instanceRef identifies the RPortPrototype on which the service shall be found.
        self.contextRootSwComponentPrototype: Optional[RefType] = None

        # This instanceRef identifies the RPortPrototype on which the service shall be found.
        self.contextComponentPrototypes: List[RefType] = []

        # This instanceRef identifies the RPortPrototype on which the service shall be found.
        self.targetRPortPrototype: Optional[RefType] = None

    def getContextRootSwComponentPrototype(self) -> Optional[RefType]:
        """
        This instanceRef identifies the RPortPrototype on which the service shall be found.
        """
        return self.contextRootSwComponentPrototype

    def setContextRootSwComponentPrototype(self, value: Optional[RefType]) -> RPortPrototypeInExecutableInstanceRef:
        """
        This instanceRef identifies the RPortPrototype on which the service shall be found.
        A None value is a no-op and does not overwrite an existing contextRootSwComponentPrototype.
        """
        if value is not None:
            self.contextRootSwComponentPrototype = value
        return self

    def addContextComponentPrototype(self, value: Optional[RefType]) -> RPortPrototypeInExecutableInstanceRef:
        """
        This instanceRef identifies the RPortPrototype on which the service shall be found.
        A None value is a no-op and does not append anything.
        """
        if value is not None:
            self.contextComponentPrototypes.append(value)
        return self

    def getContextComponentPrototypes(self) -> List[RefType]:
        """
        This instanceRef identifies the RPortPrototype on which the service shall be found.
        """
        return self.contextComponentPrototypes

    def getTargetRPortPrototype(self) -> Optional[RefType]:
        """
        This instanceRef identifies the RPortPrototype on which the service shall be found.
        """
        return self.targetRPortPrototype

    def setTargetRPortPrototype(self, value: Optional[RefType]) -> RPortPrototypeInExecutableInstanceRef:
        """
        This instanceRef identifies the RPortPrototype on which the service shall be found.
        A None value is a no-op and does not overwrite an existing targetRPortPrototype.
        """
        if value is not None:
            self.targetRPortPrototype = value
        return self
