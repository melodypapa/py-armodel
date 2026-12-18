from __future__ import annotations

from typing import Optional

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.AdaptiveModuleImplementation import (  # noqa: F401
    PlatformModuleEndpointConfiguration,
    PlatformModuleEthernetEndpointConfiguration,
)
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.CryptoDeployment import (  # noqa: F401
    CryptoKeySlot,
)
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import (  # noqa: F401
    FirewallRule,
    FirewallRuleProps,
    StateDependentFirewall,
)
from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.IntrusionDetectionSystem import (
    # noqa: F401     IdsPlatformInstantiation,
    IdsmModuleInstantiation,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import (  # noqa: F401
    IdsmTrafficLimitation,
    SecurityEventAggregationFilter,
    SecurityEventContextProps,
    SecurityEventStateFilter,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement  # noqa: F401
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject  # noqa: F401
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType  # noqa: F401

# ARPackage re-exports are lazy: an eager import here would close an import-time cycle
# (ARPackage imports this module's ARElement bases transitively); PEP 562 __getattr__
# keeps `from ...PlatformModuleDeployment import X` and wildcard imports working.
from importlib import import_module as _import_module  # noqa: E402

_LAZY_IMPORTS = {
    "ComFindServiceGrant": "armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.IdentityAccessManagement",
    "IdsmInstance": "armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage",
    "SecurityEventContextMapping": "armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage",
    "SecurityEventContextMappingCommConnector": "armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage",
    "SecurityEventFilterChain": "armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage",
}


def __getattr__(name):
    try:
        module_name = _LAZY_IMPORTS[name]
    except KeyError:
        raise AttributeError("module %r has no attribute %r" % (__name__, name))
    return getattr(_import_module(module_name), name)


class ComFindServiceGrant(ARElement):
    """
    This meta-class represents the ability to grant the finding a service.
    """

    # ComFindServiceGrant method parity checklist:
    # Spec: AUTOSAR_AP_TPS_SystemDesign (AdaptivePlatform), class COM-FIND-SERVICE-GRANT, AUTOSAR_00052.xsd line 19381 (XSD-only; no own table in repo corpus)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDesignRef        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDesignRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getServiceInstanceRef [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setServiceInstanceRef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This reference identifies the ComFindServiceGrantDesign that the enclosing ComFindServiceGrant was created from.
        self.designRef: Optional[RefType] = None

        # This reference identifies the AdaptivePlatformServiceInstances for which the grant applies.
        self.serviceInstanceRef: Optional[RefType] = None

    def getDesignRef(self) -> Optional[RefType]:
        """
        This reference identifies the ComFindServiceGrantDesign that the enclosing ComFindServiceGrant was created from.
        """
        return self.designRef

    def setDesignRef(self, value: Optional[RefType]) -> ComFindServiceGrant:
        """
        This reference identifies the ComFindServiceGrantDesign that the enclosing ComFindServiceGrant was created from.
        A None value is a no-op and does not overwrite an existing designRef.
        """
        if value is not None:
            self.designRef = value
        return self

    def getServiceInstanceRef(self) -> Optional[RefType]:
        """
        This reference identifies the AdaptivePlatformServiceInstances for which the grant applies.
        """
        return self.serviceInstanceRef

    def setServiceInstanceRef(self, value: Optional[RefType]) -> ComFindServiceGrant:
        """
        This reference identifies the AdaptivePlatformServiceInstances for which the grant applies.
        A None value is a no-op and does not overwrite an existing serviceInstanceRef.
        """
        if value is not None:
            self.serviceInstanceRef = value
        return self


__all__ = [
    "ComFindServiceGrant",
    "SecurityEventStateFilter",
    "SecurityEventFilterChain",
    "SecurityEventContextProps",
    "SecurityEventContextMappingCommConnector",
    "SecurityEventContextMapping",
    "SecurityEventAggregationFilter",
    "IdsmTrafficLimitation",
    "IdsmInstance",
    "PlatformModuleEndpointConfiguration",
    "PlatformModuleEthernetEndpointConfiguration",
    "CryptoKeySlot",
    "FirewallRule",
    "FirewallRuleProps",
    "StateDependentFirewall",
    "IdsPlatformInstantiation",
    "IdsmModuleInstantiation",
]
