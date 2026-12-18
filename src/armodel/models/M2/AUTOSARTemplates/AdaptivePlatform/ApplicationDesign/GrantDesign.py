"""GrantDesign package classes (AdaptivePlatform ApplicationDesign).

XSD-only concrete design classes. Kept in a separate module to avoid the ARPackage
import cycle; re-exported from ARPackage's lazy bottom-import block.
"""

from __future__ import annotations

from typing import Optional

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.General import RPortPrototypeInExecutableInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement


class ComFindServiceGrantDesign(ARElement):
    """
    This meta-class represents the ability to define a Grant for finding a service.
    """

    # ComFindServiceGrantDesign method parity checklist:
    # Spec: AUTOSAR_00052.xsd, complexType COM-FIND-SERVICE-GRANT-DESIGN line 19420 (XSD-only; last live release R22-11)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R22-11
    # [x] getRequiredServicePort [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R22-11
    # [x] setRequiredServicePort [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R22-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This instanceRef identifies the RPortPrototype on which the service shall be found.
        self.requiredServicePort: Optional[RPortPrototypeInExecutableInstanceRef] = None

    def getRequiredServicePort(self) -> Optional[RPortPrototypeInExecutableInstanceRef]:
        """
        This instanceRef identifies the RPortPrototype on which the service shall be found.
        """
        return self.requiredServicePort

    def setRequiredServicePort(self, value: Optional[RPortPrototypeInExecutableInstanceRef]) -> ComFindServiceGrantDesign:
        """
        This instanceRef identifies the RPortPrototype on which the service shall be found.
        A None value is a no-op and does not overwrite an existing requiredServicePort.
        """
        if value is not None:
            self.requiredServicePort = value
        return self
