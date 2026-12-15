"""Model tests for XcpPdu (legacy; R4.1.3 AUTOSAR_TPS_SystemTemplate.pdf Table 6.25, p.188;
R23-11 XSD XCP-PDU, atp.Status="removed"). Table 6.25 has no own Attribute rows,
so the class only carries its verbatim Note and the IPdu heritage.
"""

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import IPdu, XcpPdu

NOTE = (
    'This element is deprecated and will be removed in future. The GeneralPurposeIPdu with the category "Xcp" shall be used instead. '
    "Old description: AUTOSAR XCP Pdu. Tags: atp.Status=obsolete; "
    'atp.StatusComment=The GeneralPurposeIPdu with the category "Xcp" shall be used instead.; '
    "atp.StatusRevisionBegin=4.1.2; atp.recommendedPackage=Pdus"
)


class TestXcpPdu:
    def test_initialization(self):
        package = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        pdu = XcpPdu(package, "XcpPdu")
        assert isinstance(pdu, IPdu)
        assert pdu.getShortName() == "XcpPdu"
        assert pdu.getParent() is package

    def test_verbatim_class_docstring(self):
        assert XcpPdu.__doc__.strip() == NOTE
