"""Model tests for SoftwareClusterDoipDiagnosticAddress (R22-11
AUTOSAR_TPS_ManifestSpecification.pdf Table 15.10, p.744; legacy removed in R23-11).
Own group declares one DIAGNOSTIC-ADDRESS element (PositiveInteger, 0..1).
"""

import typing

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.SoftwareDistribution import SoftwareClusterDoipDiagnosticAddress
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger


def _positive(value):
    positive = PositiveInteger()
    positive.setValue(value)
    return positive


class TestSoftwareClusterDoipDiagnosticAddress:
    def test_initialization(self):
        address = SoftwareClusterDoipDiagnosticAddress()
        assert address is not None
        assert address.getDiagnosticAddress() is None

    def test_get_set_diagnostic_address(self):
        address = SoftwareClusterDoipDiagnosticAddress()
        value = _positive("1234")
        assert address.setDiagnosticAddress(value) is address
        assert address.getDiagnosticAddress() is value
        assert address.getDiagnosticAddress().getValue() == 1234
        address.setDiagnosticAddress(None)
        assert address.getDiagnosticAddress() is value

    def test_annotations(self):
        assert typing.get_type_hints(SoftwareClusterDoipDiagnosticAddress.getDiagnosticAddress).get("return") == typing.Optional[PositiveInteger]
        assert typing.get_type_hints(SoftwareClusterDoipDiagnosticAddress.setDiagnosticAddress).get("return") is SoftwareClusterDoipDiagnosticAddress
