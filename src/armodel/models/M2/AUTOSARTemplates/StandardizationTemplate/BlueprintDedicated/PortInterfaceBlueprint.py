from typing import Optional

from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import (
    AtpBlueprintMapping,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

__all__ = ["PortInterfaceBlueprintMapping"]


class PortInterfaceBlueprintMapping(AtpBlueprintMapping):
    """
    This meta-class represents the ability to map two PortInterfaces of which one acts as the blueprint for the other. Tags: atp.Status=obsolete
    """

    # PortInterfaceBlueprintMapping method parity checklist:
    # Spec: AUTOSAR_TPS_StandardizationTemplate.pdf (R4.1.3), Table C.45, p.118 (atp.Status=obsolete)
    # Spec verified: R4.1.3
    # Releases: R4.0.3 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3
    # [x] getDerivedPortInterfaceRef     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setDerivedPortInterfaceRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getPortInterfaceBlueprintRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setPortInterfaceBlueprintRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3

    def __init__(self):
        super().__init__()

        # This represents the derived interface. Tags: xml.sequenceOffset=30
        self.derivedPortInterfaceRef: Optional[RefType] = None

        # This represents the interface blueprint. Note that this interface needs to live in a package of category BLUEPRINT. Stereotypes: atpUriDef Tags: xml.sequenceOffset=20
        self.portInterfaceBlueprintRef: Optional[RefType] = None

    def getDerivedPortInterfaceRef(self) -> Optional[RefType]:
        """
        This represents the derived interface. Tags: xml.sequenceOffset=30
        """
        return self.derivedPortInterfaceRef

    def setDerivedPortInterfaceRef(self, value: Optional[RefType]) -> "PortInterfaceBlueprintMapping":
        """
        This represents the derived interface. Tags: xml.sequenceOffset=30
        A None value is a no-op and does not overwrite an existing derivedPortInterfaceRef.
        """
        if value is not None:
            self.derivedPortInterfaceRef = value
        return self

    def getPortInterfaceBlueprintRef(self) -> Optional[RefType]:
        """
        This represents the interface blueprint. Note that this interface needs to live in a package of category BLUEPRINT. Stereotypes: atpUriDef Tags: xml.sequenceOffset=20
        """
        return self.portInterfaceBlueprintRef

    def setPortInterfaceBlueprintRef(self, value: Optional[RefType]) -> "PortInterfaceBlueprintMapping":
        """
        This represents the interface blueprint. Note that this interface needs to live in a package of category BLUEPRINT. Stereotypes: atpUriDef Tags: xml.sequenceOffset=20
        A None value is a no-op and does not overwrite an existing portInterfaceBlueprintRef.
        """
        if value is not None:
            self.portInterfaceBlueprintRef = value
        return self
