"""SoftwareDistribution package classes (AdaptivePlatform).

XSD-only concrete diagnostic address classes. Kept in a separate module to avoid the
ARPackage import cycle; re-exported from ARPackage's lazy bottom-import block.
"""

from __future__ import annotations

from typing import Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger


class SoftwareClusterDoipDiagnosticAddress(ARObject):
    """
    This meta-class represents the ability to define a diagnostic address specifically for the DoIP case.
    """

    # SoftwareClusterDoipDiagnosticAddress method parity checklist:
    # Spec: AUTOSAR_00051.xsd, group SOFTWARE-CLUSTER-DOIP-DIAGNOSTIC-ADDRESS line 103919 (XSD-only; last live release R22-11)
    # XSD verified: AUTOSAR_00052.xsd
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R22-11
    # [x] getDiagnosticAddress  [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R22-11
    # [x] setDiagnosticAddress  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R22-11

    def __init__(self):
        super().__init__()

        # This attribute represents the collection of diagnostic addresses the SoftwareCluster occupies.
        self.diagnosticAddress: Optional[PositiveInteger] = None

    def getDiagnosticAddress(self) -> Optional[PositiveInteger]:
        """
        This attribute represents the collection of diagnostic addresses the SoftwareCluster occupies.
        """
        return self.diagnosticAddress

    def setDiagnosticAddress(self, value: Optional[PositiveInteger]) -> SoftwareClusterDoipDiagnosticAddress:
        """
        This attribute represents the collection of diagnostic addresses the SoftwareCluster occupies.
        A None value is a no-op and does not overwrite an existing diagnosticAddress.
        """
        if value is not None:
            self.diagnosticAddress = value
        return self
