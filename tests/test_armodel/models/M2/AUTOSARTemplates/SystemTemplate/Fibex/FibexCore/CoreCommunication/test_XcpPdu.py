import inspect

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    Boolean,
    UnlimitedInteger,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    ContainedIPduProps,
    IPdu,
    Pdu,
    XcpPdu,
)

CLASS_NOTE = 'This element is deprecated and will be removed in future. The GeneralPurposeIPdu with the category "Xcp" shall be used instead. Old description: AUTOSAR XCP Pdu. Tags: atp.Status=obsolete; atp.StatusComment=The GeneralPurposeIPdu with the category "Xcp" shall be used instead.; atp.StatusRevisionBegin=4.1.2; atp.recommendedPackage=Pdus'


class TestXcpPdu:
    """Test cases for XcpPdu (R4.1.3 Table 6.25, p.188)."""

    def test_inheritance(self):
        assert issubclass(XcpPdu, IPdu)
        assert issubclass(XcpPdu, Pdu)

    def test_concrete_instantiation(self):
        pdu = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")
        assert pdu.getShortName() == "XcpPdu1"

    def test_initialization_defaults(self):
        pdu = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")
        assert pdu.getHasDynamicLength() is None
        assert pdu.getLength() is None
        assert pdu.getContainedIPduProps() is None

    def test_inherited_get_set_has_dynamic_length(self):
        pdu = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")

        value = Boolean()
        value.setValue(True)
        assert pdu.setHasDynamicLength(value) is pdu
        assert pdu.getHasDynamicLength() is value
        assert pdu.getHasDynamicLength().getValue() is True
        pdu.setHasDynamicLength(None)
        assert pdu.getHasDynamicLength() is value

    def test_inherited_get_set_length(self):
        pdu = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")

        length = UnlimitedInteger()
        length.setValue("8")
        assert pdu.setLength(length) is pdu
        assert pdu.getLength() is length
        assert pdu.getLength().getValue() == 8
        pdu.setLength(None)
        assert pdu.getLength() is length

    def test_inherited_get_set_contained_ipdu_props(self):
        pdu = XcpPdu(AUTOSAR.getInstance(), "XcpPdu1")

        props = ContainedIPduProps()
        assert pdu.setContainedIPduProps(props) is pdu
        assert pdu.getContainedIPduProps() is props
        pdu.setContainedIPduProps(None)
        assert pdu.getContainedIPduProps() is props

    def test_class_docstring_note(self):
        assert inspect.cleandoc(XcpPdu.__doc__) == CLASS_NOTE

    def test_init_has_no_docstring(self):
        assert XcpPdu.__init__.__doc__ is None
