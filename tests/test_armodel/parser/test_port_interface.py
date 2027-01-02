"""Tests for PortInterface reader (readPortInterface): honest enum reads per Rule 0012 scope."""

import pytest

from armodel.models import AUTOSAR, SenderReceiverInterface
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import ServiceProviderEnum
from tests.test_armodel.parser._helpers import _autosar_root, _snip


class TestReadPortInterface:
    def test_read_service_kind_builds_a_real_enum_instance(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        sr = SenderReceiverInterface(parent=_autosar_root(), short_name="Sr")
        element = _snip("<IS-SERVICE>true</IS-SERVICE><SERVICE-KIND>COM-MANAGER</SERVICE-KIND>")
        parser.readPortInterface(element, sr)
        service_kind = sr.getServiceKind()
        assert isinstance(service_kind, ServiceProviderEnum)
        assert service_kind.getValue() == "COM-MANAGER"

    def test_read_missing_optionals_leaves_none(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        sr = SenderReceiverInterface(parent=_autosar_root(), short_name="Sr")
        element = _snip("<IS-SERVICE>false</IS-SERVICE>")
        parser.readPortInterface(element, sr)
        assert sr.getIsService().getValue() is False
        assert sr.getServiceKind() is None
        assert sr.getNamespaces() == []

    def test_read_unsupported_service_kind_raises_in_strict_mode(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        sr = SenderReceiverInterface(parent=_autosar_root(), short_name="Sr")
        element = _snip("<SERVICE-KIND>NOT-A-SERVICE-PROVIDER</SERVICE-KIND>")
        with pytest.raises(NotImplementedError):
            parser.readPortInterface(element, sr)
        assert sr.getServiceKind() is None

    def test_read_unsupported_service_kind_warns_and_leaves_none(self, warning_parser):
        sr = SenderReceiverInterface(parent=_autosar_root(), short_name="Sr")
        element = _snip("<SERVICE-KIND>NOT-A-SERVICE-PROVIDER</SERVICE-KIND>")
        warning_parser.readPortInterface(element, sr)
        assert sr.getServiceKind() is None
