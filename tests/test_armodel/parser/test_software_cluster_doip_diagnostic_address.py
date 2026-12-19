"""Parser tests for SoftwareClusterDoipDiagnosticAddress (XSD-only legacy; R22-11
last live release, removed in R23-11). DIAGNOSTIC-ADDRESS is the own element.
"""

from tests.test_armodel.parser._helpers import _snip


def _address():
    from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.SoftwareDistribution import SoftwareClusterDoipDiagnosticAddress

    return SoftwareClusterDoipDiagnosticAddress()


class TestReadSoftwareClusterDoipDiagnosticAddress:
    def test_reads_field_values(self, parser):
        address = _address()
        parser.readSoftwareClusterDoipDiagnosticAddress(
            _snip("<DIAGNOSTIC-ADDRESS>1234</DIAGNOSTIC-ADDRESS>", root_tag="SOFTWARE-CLUSTER-DOIP-DIAGNOSTIC-ADDRESS"),
            address,
        )
        assert address.getDiagnosticAddress() is not None
        assert address.getDiagnosticAddress().getValue() == 1234

    def test_empty_leaves_field_unset(self, parser):
        address = _address()
        parser.readSoftwareClusterDoipDiagnosticAddress(_snip("", root_tag="SOFTWARE-CLUSTER-DOIP-DIAGNOSTIC-ADDRESS"), address)
        assert address.getDiagnosticAddress() is None
