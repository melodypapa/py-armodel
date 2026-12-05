"""Gate: enum literal values must only carry values the release XSDs enumerate.

AREnum.setValue validates against the class literals, so the literals are the
single source of acceptance. A literal missing from a release's XSD enumeration
means that enum cannot round-trip for documents of that release.
"""

import importlib
import pkgutil
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import List, Type

from armodel.models import M2
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum

XS = "{http://www.w3.org/2001/XMLSchema}"

REPO_ROOT = Path(__file__).resolve().parents[2]

RELEASE_XSDS = {
    "R4.3.1": REPO_ROOT / "autosar/R4.3.1/xsd/AUTOSAR_00044.xsd",
    "R23-11": REPO_ROOT / "autosar/R23-11/xsd/AUTOSAR_00052.xsd",
}

#: Enum classes that cannot be instantiated without arguments.
UNINSTANTIABLE_ENUMS = frozenset({"ConfigurationVariant"})

#: Enum classes whose literals exist only in the newer release; their values may
#: be absent from the R4.3.1 XSD but nowhere else.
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
        "DataTypePolicyEnum",
        "DdsDestinationOrderKindEnum",
        "DdsDurabilityKindEnum",
        "DdsDurabilityServiceHistoryKindEnum",
        "DdsHistoryKindEnum",
        "DdsLivenessKindEnum",
        "DdsOwnershipKindEnum",
        "DdsReliabilityKindEnum",
        "DiagnosticClearDtcNotificationEnum",
        "DiagnosticDenominatorConditionEnum",
        "DiagnosticEventCombinationBehaviorEnum",
        "DiagnosticEventCombinationReportingBehaviorEnum",
        "DiagnosticEventWindowTimeEnum",
        "DiagnosticIumprKindEnum",
        "DiagnosticRecordTriggerEnum",
        "DiagnosticResponseOnEventActionEnum",
        "DisplayPresentationEnum",
        "DltDefaultTraceStateEnum",
        "EthernetPhysicalLayerTypeEnum",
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
        "RteApiReturnValueProvisionEnum",
        "SecurityEventContextDataSourceEnum",
        "SecurityEventReportingModeEnum",
        "SendIndicationEnum",
        "ServiceDiagnosticRelevanceEnum",
        "ServiceProviderEnum",
        "ServiceVersionAcceptanceKindEnum",
        "SignalServiceTranslationControlEnum",
        "SwitchStreamFilterActionPortModificationEnum",
        "TcpRoleEnum",
        "TlsVersionEnum",
        "TransmissionModeDefinitionEnum",
        "VerificationStatusIndicationModeEnum",
    }
)


def _release_enumerations():
    enumerations = {}
    for release, path in RELEASE_XSDS.items():
        root = ET.parse(path).getroot()
        enumerations[release] = {element.get("value") for element in root.iter(XS + "enumeration") if element.get("value")}
    return enumerations


def _enum_classes() -> List[Type[AREnum]]:
    for module_info in pkgutil.walk_packages(M2.__path__, M2.__name__ + "."):
        if not module_info.ispkg:
            importlib.import_module(module_info.name)
    classes: List[Type[AREnum]] = []

    def collect(cls: type):
        for subclass in cls.__subclasses__():
            if subclass not in classes:
                classes.append(subclass)
                collect(subclass)

    collect(AREnum)
    return classes


def test_enum_literals_are_release_legal():
    enumerations = _release_enumerations()
    for cls in _enum_classes():
        if cls.__name__ in UNINSTANTIABLE_ENUMS:
            continue
        values = set(cls().getEnumValues())
        for release in RELEASE_XSDS:
            missing = values - enumerations[release]
            if cls.__name__ in R23_11_ONLY_ENUMS and release == "R4.3.1":
                continue
            assert not missing, (release, cls.__name__, sorted(missing))


def test_r23_11_only_allowlist_stays_complete():
    enumerations = _release_enumerations()
    classes = {cls.__name__: cls for cls in _enum_classes()}
    for name in R23_11_ONLY_ENUMS:
        assert name in classes, name
        assert set(classes[name]().getEnumValues()) - enumerations["R23-11"] == set(), name


def test_enum_set_value_rejects_unknown_values():
    enum_value = AREnum(["ALPHA", "BETA"])
    try:
        enum_value.setValue("GAMMA")
    except ValueError:
        pass
    else:
        raise AssertionError("setValue accepted a value outside the enumeration")
    assert enum_value.setValue("ALPHA").getValue() == "ALPHA"
    assert enum_value.setValue(None).getValue() == "ALPHA"
