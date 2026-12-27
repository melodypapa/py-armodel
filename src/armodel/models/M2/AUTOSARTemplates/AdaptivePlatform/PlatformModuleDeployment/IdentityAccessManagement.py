"""IdentityAccessManagement package classes.

ARPackage-derived classes live in a separate module to avoid the ARPackage import cycle
(ARPackage imports its ARElement subclasses at the bottom of its module).
"""

from __future__ import annotations

from typing import Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType


class ComFindServiceGrant(ARElement):
    """
    This meta-class represents the ability to grant the finding a service. Tags: atp.Status=candidate atp.recommendedPackage=Grants
    """

    # ComFindServiceGrant method parity checklist:
    # Spec: AUTOSAR_TPS_ManifestSpecification.pdf (R22-11), Table 10.80, p.480
    # Spec verified: R22-11
    # Releases: R19-03 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R22-11
    # [x] getDesignRef             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R22-11
    # [x] setDesignRef             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R22-11
    # [x] getServiceInstanceRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R22-11
    # [x] setServiceInstanceRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R22-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This reference identifies the ComFindServiceGrantDesign that the enclosing ComFindServiceGrant was created from. Stereotypes: atpUriDef Tags: atp.Status=candidate
        self.designRef: Optional[RefType] = None

        # This reference identifies the AdaptivePlatformServiceInstances for which the grant applies. Tags: atp.Status=candidate
        self.serviceInstanceRef: Optional[RefType] = None

    def getDesignRef(self) -> Optional[RefType]:
        """
        This reference identifies the ComFindServiceGrantDesign that the enclosing ComFindServiceGrant was created from. Stereotypes: atpUriDef Tags: atp.Status=candidate
        """
        return self.designRef

    def setDesignRef(self, value: Optional[RefType]) -> ComFindServiceGrant:
        """
        This reference identifies the ComFindServiceGrantDesign that the enclosing ComFindServiceGrant was created from. Stereotypes: atpUriDef Tags: atp.Status=candidate
        A None value is a no-op and does not overwrite an existing designRef.
        """
        if value is not None:
            self.designRef = value
        return self

    def getServiceInstanceRef(self) -> Optional[RefType]:
        """
        This reference identifies the AdaptivePlatformServiceInstances for which the grant applies. Tags: atp.Status=candidate
        """
        return self.serviceInstanceRef

    def setServiceInstanceRef(self, value: Optional[RefType]) -> ComFindServiceGrant:
        """
        This reference identifies the AdaptivePlatformServiceInstances for which the grant applies. Tags: atp.Status=candidate
        A None value is a no-op and does not overwrite an existing serviceInstanceRef.
        """
        if value is not None:
            self.serviceInstanceRef = value
        return self
