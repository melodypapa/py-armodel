"""Gate: every AREnum class mirrors its release XSD enumeration type.

Each enum class is compared with the XSD ``*--SIMPLE`` simpleType of the same
name (case-insensitive, dashes and underscores removed) in both directions and
for both releases. The model is the union of R4.3.1 and R23-11, so a literal
may be active in one release only; every active literal of a release must still
be representable by the model — either in ``getEnumValues()`` or as a declared
class constant accepted by ``validateEnumValue()`` (the compatibility path for
literals removed in a newer release).
"""

import importlib
import pkgutil
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Set, Type

import pytest

from armodel.models import M2
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum

XS = "{http://www.w3.org/2001/XMLSchema}"
SIMPLE_SUFFIX = "--SIMPLE"
REMOVED_STATUS = 'atp.Status="removed"'

REPO_ROOT = Path(__file__).resolve().parents[2]

RELEASE_XSDS = {
    "R4.3.1": REPO_ROOT / "src/armodel/validation/schemas/R4.3.1/AUTOSAR_00044.xsd",
    "R23-11": REPO_ROOT / "src/armodel/validation/schemas/R23-11/AUTOSAR_00052.xsd",
    "R26-11": REPO_ROOT / "src/armodel/validation/schemas/R26-11/AUTOSAR_00055.xsd",
}

#: Enum classes whose R26-11 XSD carries active literals the model does not yet
#: cover — R26-11 drift, resolved one class per re-sync session (Rule 0011 full
#: corpus rebuild); remove a class from this allowlist when its sync adds the
#: literal to the active tuple or the compatibility path.
R26_11_DRIFT_ENUMS = frozenset(
    {
        "CanAddressingModeType",
        "DiagnosticEventCombinationReportingBehaviorEnum",
        "DiagnosticOperationCycleTypeEnum",
        "EthernetCouplingPortSchedulerEnum",
        "EthernetPhysicalLayerTypeEnum",
        "EventGroupControlTypeEnum",
        "ProgramminglanguageEnum",
        "SwitchStreamFilterActionPortModificationEnum",
        "TransmissionModeDefinitionEnum",
    }
)

#: Enum classes excluded from the R4.3.1/R23-11 XSD gate. ConfigurationVariant is
#: an R3.2.3-only type (XSD simpleType CONFIGURATION-VARIANT); neither gated
#: release declares a same-named simpleType, so it cannot be compared here.
NON_GATE_ENUMS = frozenset({"ConfigurationVariant"})

#: Enum classes whose XSD type exists in R23-11 only.
R23_11_ONLY_ENUMS = frozenset(
    {
        "ArrayImplPolicyEnum",
        "CryptoCertificateAlgorithmFamilyEnum",
        "CryptoCertificateFormatEnum",
        "CryptoKeySlotTypeEnum",
        "CryptoObjectTypeEnum",
        "CryptoServiceKeyGenerationEnum",
        "DataConsistencyPolicyEnum",
        "DataTransformationStatusForwardingEnum",
        "DdsDestinationOrderKindEnum",
        "DdsDurabilityKindEnum",
        "DdsDurabilityServiceHistoryKindEnum",
        "DdsHistoryKindEnum",
        "DdsLivenessKindEnum",
        "DdsOwnershipKindEnum",
        "DdsReliabilityKindEnum",
        "DiagnosticClearDtcNotificationEnum",
        "DiagnosticClearEventAllowedBehaviorEnum",
        "DiagnosticDenominatorConditionEnum",
        "DiagnosticEventCombinationBehaviorEnum",
        "DiagnosticEventCombinationReportingBehaviorEnum",
        "DiagnosticIumprKindEnum",
        "DiagnosticMonitorUpdateKindEnum",
        "DiagnosticResponseOnEventActionEnum",
        "DisplayPresentationEnum",
        "DltDefaultTraceStateEnum",
        "FirewallActionEnum",
        "FlowMeteringColorModeEnum",
        "GlobalTimeIcvSupportEnum",
        "GlobalTimeIcvVerificationEnum",
        "GlobalTimePortRoleEnum",
        "IEEE1722TpAafAes3DataTypeEnum",
        "IEEE1722TpAafFormatEnum",
        "IEEE1722TpAafNominalRateEnum",
        "IEEE1722TpAcfCanMessageTypeEnum",
        "IEEE1722TpCrfPullEnum",
        "IEEE1722TpCrfTypeEnum",
        "IEEE1722TpRvfColorSpaceEnum",
        "IEEE1722TpRvfFrameRateEnum",
        "IEEE1722TpRvfPixelDepthEnum",
        "IEEE1722TpRvfPixelFormatEnum",
        "IPsecDpdActionEnum",
        "IPsecHeaderTypeEnum",
        "IPsecIpProtocolEnum",
        "IPsecModeEnum",
        "IPsecPolicyEnum",
        "J1939NmAddressConfigurationCapabilityEnum",
        "LetDataExchangeParadigmEnum",
        "LogTraceDefaultLogLevelEnum",
        "MacSecCapabilityEnum",
        "MacSecConfidentialityOffsetEnum",
        "MacSecFailPermissiveModeEnum",
        "MacSecRoleEnum",
        "MirroringProtocolEnum",
        "OsTaskPreemptabilityEnum",
        "RteApiReturnValueProvisionEnum",
        "SecurityEventContextDataSourceEnum",
        "SecurityEventReportingModeEnum",
        "SendIndicationEnum",
        "ServiceDiagnosticRelevanceEnum",
        "ServiceVersionAcceptanceKindEnum",
        "SignalServiceTranslationControlEnum",
        "SwitchStreamFilterActionPortModificationEnum",
        "TcpRoleEnum",
        "TlsVersionEnum",
        "TransmissionModeDefinitionEnum",
        "VerificationStatusIndicationModeEnum",
    }
)


#: Enum classes whose XSD type exists in R4.3.1 only.
R4_3_1_ONLY_ENUMS = frozenset({"HandleTerminationAndRestartEnum"})


def _xsd_key(name: str) -> str:
    return re.sub("[-_]", "", name).upper()


def _release_enum_types(path: Path) -> Dict[str, Dict[str, bool]]:
    types: Dict[str, Dict[str, bool]] = {}
    for simple_type in ET.parse(str(path)).getroot().iter(XS + "simpleType"):
        name = simple_type.get("name") or ""
        if not name.endswith(SIMPLE_SUFFIX):
            continue
        literals: Dict[str, bool] = {}
        for item in simple_type.iter(XS + "enumeration"):
            removed = any(REMOVED_STATUS in (appinfo.text or "") for appinfo in item.iter(XS + "appinfo"))
            literals[item.get("value") or ""] = removed
        types[_xsd_key(name[: -len(SIMPLE_SUFFIX)])] = literals
    return types


def _enum_classes() -> List[Type[AREnum]]:
    for module_info in pkgutil.walk_packages(M2.__path__, M2.__name__ + "."):
        if not module_info.ispkg:
            importlib.import_module(module_info.name)
    classes: List[Type[AREnum]] = []

    def collect(cls: type) -> None:
        for subclass in cls.__subclasses__():
            if subclass not in classes:
                classes.append(subclass)
                collect(subclass)

    collect(AREnum)
    return classes


@pytest.fixture(scope="module")
def release_types():
    return {release: _release_enum_types(path) for release, path in RELEASE_XSDS.items()}


@pytest.fixture(scope="module")
def enum_classes():
    return [cls for cls in _enum_classes() if cls.__name__ not in NON_GATE_ENUMS]


def test_every_enum_class_has_an_r23_11_type(release_types, enum_classes):
    for cls in enum_classes:
        if cls.__name__ in R4_3_1_ONLY_ENUMS:
            continue
        assert _xsd_key(cls.__name__) in release_types["R23-11"], cls.__name__


def test_r23_11_only_allowlist_is_exact(release_types, enum_classes):
    absent = {cls.__name__ for cls in enum_classes if _xsd_key(cls.__name__) not in release_types["R4.3.1"]}
    assert absent == set(R23_11_ONLY_ENUMS)


def test_enum_literals_match_each_release(release_types, enum_classes):
    for cls in enum_classes:
        name = cls.__name__
        instance = cls()
        model = set(instance.getEnumValues())
        compatibility = {value for attr, value in vars(cls).items() if not attr.startswith("_") and isinstance(value, str) and instance.validateEnumValue(value)}
        representable = model | compatibility
        active_union: Set[str] = set()
        for release in RELEASE_XSDS:
            literals = release_types[release].get(_xsd_key(name))
            if literals is None:
                continue
            active = {value for value, removed in literals.items() if not removed}
            active_union |= active
            if release == "R26-11" and name in R26_11_DRIFT_ENUMS:
                continue  # R26-11 drift tracked in the allowlist — resolved at the class's re-sync
            missing = active - representable
            assert not missing, (release, name, "missing from the model", sorted(missing))
        not_active = model - active_union
        assert not not_active, (name, "not active in either release", sorted(not_active))
