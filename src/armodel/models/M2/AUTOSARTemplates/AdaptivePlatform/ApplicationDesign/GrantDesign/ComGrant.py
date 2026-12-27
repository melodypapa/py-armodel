"""ComGrant package classes (AdaptivePlatform ApplicationDesign::GrantDesign::ComGrant).

Kept in a separate module to avoid the ARPackage import cycle; re-exported from
ARPackage's lazy bottom-import block.
"""

from __future__ import annotations

from typing import Optional

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.General import RPortPrototypeInExecutableInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement


class ComFindServiceGrantDesign(ARElement):
    """
    This meta-class represents the ability to define a Grant for finding a service. Tags: atp.Status=candidate atp.recommendedPackage=GrantDesigns
    """

    # ComFindServiceGrantDesign method parity checklist:
    # Spec: AUTOSAR_TPS_ManifestSpecification.pdf (R22-11), Table 3.175, p.236
    # Spec verified: R22-11
    # Releases: R19-03 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R22-11
    # [x] getRequiredServicePortIRef [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R22-11
    # [x] setRequiredServicePortIRef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R22-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This instanceRef identifies the RPortPrototype on which the service shall be found. Tags: atp.Status=candidate InstanceRef implemented by: RPortPrototypeInExecutableInstanceRef
        self.requiredServicePortIRef: Optional[RPortPrototypeInExecutableInstanceRef] = None

    def getRequiredServicePortIRef(self) -> Optional[RPortPrototypeInExecutableInstanceRef]:
        """
        This instanceRef identifies the RPortPrototype on which the service shall be found. Tags: atp.Status=candidate InstanceRef implemented by: RPortPrototypeInExecutableInstanceRef
        """
        return self.requiredServicePortIRef

    def setRequiredServicePortIRef(self, value: Optional[RPortPrototypeInExecutableInstanceRef]) -> ComFindServiceGrantDesign:
        """
        This instanceRef identifies the RPortPrototype on which the service shall be found. Tags: atp.Status=candidate InstanceRef implemented by: RPortPrototypeInExecutableInstanceRef
        A None value is a no-op and does not overwrite an existing requiredServicePortIRef.
        """
        if value is not None:
            self.requiredServicePortIRef = value
        return self
