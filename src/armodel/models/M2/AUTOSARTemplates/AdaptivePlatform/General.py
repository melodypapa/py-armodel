"""SomethingInExecutableInstanceRef package classes (AdaptivePlatform General).

Kept in a separate module to avoid the ARPackage import cycle; re-exported from
ARPackage's lazy bottom-import block.
"""

from __future__ import annotations

from typing import List, Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.AbstractStructure import AtpInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType


class RPortPrototypeInExecutableInstanceRef(AtpInstanceRef):
    """
    This Class is only used by the AUTOSAR Adaptive Platform.
    """

    # RPortPrototypeInExecutableInstanceRef method parity checklist:
    # Spec: AUTOSAR_AP_TPS_ManifestSpecification.pdf (R26-11), Table D.12, p.1036
    # Spec verified: R26-11
    # Releases: R4.3.1 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getContextComponentPrototypeRefs  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] addContextComponentPrototypeRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getContextRootSwComponentPrototypeRef [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setContextRootSwComponentPrototypeRef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getTargetRPortPrototypeRef        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setTargetRPortPrototypeRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # Stereotypes: atpUriDef Tags: xml.sequenceOffset=20
        self.contextComponentPrototypeRefs: List[RefType] = []

        # Stereotypes: atpUriDef Tags: xml.sequenceOffset=10
        self.contextRootSwComponentPrototypeRef: Optional[RefType] = None

        # Stereotypes: atpUriDef Tags: xml.sequenceOffset=30
        self.targetRPortPrototypeRef: Optional[RefType] = None

    def getContextComponentPrototypeRefs(self) -> List[RefType]:
        """
        Stereotypes: atpUriDef Tags: xml.sequenceOffset=20
        """
        return self.contextComponentPrototypeRefs

    def addContextComponentPrototypeRef(self, value: Optional[RefType]) -> RPortPrototypeInExecutableInstanceRef:
        """
        Stereotypes: atpUriDef Tags: xml.sequenceOffset=20
        A None value is a no-op and does not append anything.
        """
        if value is not None:
            self.contextComponentPrototypeRefs.append(value)
        return self

    def getContextRootSwComponentPrototypeRef(self) -> Optional[RefType]:
        """
        Stereotypes: atpUriDef Tags: xml.sequenceOffset=10
        """
        return self.contextRootSwComponentPrototypeRef

    def setContextRootSwComponentPrototypeRef(self, value: Optional[RefType]) -> RPortPrototypeInExecutableInstanceRef:
        """
        Stereotypes: atpUriDef Tags: xml.sequenceOffset=10
        A None value is a no-op and does not overwrite an existing contextRootSwComponentPrototypeRef.
        """
        if value is not None:
            self.contextRootSwComponentPrototypeRef = value
        return self

    def getTargetRPortPrototypeRef(self) -> Optional[RefType]:
        """
        Stereotypes: atpUriDef Tags: xml.sequenceOffset=30
        """
        return self.targetRPortPrototypeRef

    def setTargetRPortPrototypeRef(self, value: Optional[RefType]) -> RPortPrototypeInExecutableInstanceRef:
        """
        Stereotypes: atpUriDef Tags: xml.sequenceOffset=30
        A None value is a no-op and does not overwrite an existing targetRPortPrototypeRef.
        """
        if value is not None:
            self.targetRPortPrototypeRef = value
        return self
