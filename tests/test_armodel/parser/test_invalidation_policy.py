"""Tests for InvalidationPolicy reader (readSenderReceiverInterfaceInvalidationPolicies)."""

from armodel.models import AUTOSAR, SenderReceiverInterface
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Communication import HandleInvalidEnum
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import InvalidationPolicy
from tests.test_armodel.parser._helpers import _autosar_root, _snip


class TestReadInvalidationPolicy:
    def test_read_sets_data_element_ref_and_handle_invalid(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        sr = SenderReceiverInterface(parent=_autosar_root(), short_name="Sr")
        element = _snip(
            "<INVALIDATION-POLICYS>"
            "<INVALIDATION-POLICY>"
            '<DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/de</DATA-ELEMENT-REF>'
            "<HANDLE-INVALID>DISABLE</HANDLE-INVALID>"
            "</INVALIDATION-POLICY>"
            "</INVALIDATION-POLICYS>"
        )
        parser.readSenderReceiverInterfaceInvalidationPolicies(element, sr)
        policies = sr.getInvalidationPolicies()
        assert len(policies) == 1
        policy = policies[0]
        assert policy.getDataElementRef().getValue() == "/de"
        assert policy.getDataElementRef().getDest() == "VARIABLE-DATA-PROTOTYPE"
        assert policy.getHandleInvalid().getValue() == "DISABLE"

    def test_read_missing_optionals_leaves_none(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        sr = SenderReceiverInterface(parent=_autosar_root(), short_name="Sr")
        element = _snip("<INVALIDATION-POLICYS>" "<INVALIDATION-POLICY>" "</INVALIDATION-POLICY>" "</INVALIDATION-POLICYS>")
        parser.readSenderReceiverInterfaceInvalidationPolicies(element, sr)
        policy = sr.getInvalidationPolicies()[0]
        assert policy.getDataElementRef() is None
        assert policy.getHandleInvalid() is None

    def test_read_invalidation_policy_calls_ar_object_base_helper(self, parser):
        policy = InvalidationPolicy()
        element = _snip(
            '<DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/de</DATA-ELEMENT-REF>' "<HANDLE-INVALID>DONT-INVALIDATE</HANDLE-INVALID>",
            root_tag="INVALIDATION-POLICY",
            attrs=' S="ABCDEF" T="2009-07-23T13:38:00Z"',
        )
        parser.readInvalidationPolicy(element, policy)
        assert policy.getChecksum().getValue() == "ABCDEF"
        assert policy.getTimestamp().getValue() == "2009-07-23T13:38:00Z"
        assert policy.getDataElementRef().getValue() == "/de"
        assert policy.getHandleInvalid().getValue() == HandleInvalidEnum.DONT_INVALIDATE
