"""
This module contains tests for the SignalServiceTranslationElementProps class in the
AUTOSAR CommonStructure.SignalServiceTranslation module.
"""

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Filter import DataFilter
from armodel.models.M2.AUTOSARTemplates.CommonStructure.SignalServiceTranslation import SignalServiceTranslationElementProps


class TestSignalServiceTranslationElementProps:
    """
    Test class for SignalServiceTranslationElementProps functionality.
    """

    def test_initialization(self):
        obj = SignalServiceTranslationElementProps(AUTOSAR.getInstance(), "Test")
        assert isinstance(obj, SignalServiceTranslationElementProps)
        assert obj.getElement() is None
        assert obj.getFilter() is None
        assert obj.getTransmissionTrigger() is None

    def test_set_element_placeholder(self):
        obj = SignalServiceTranslationElementProps(AUTOSAR.getInstance(), "Test")
        placeholder = object()
        assert obj.setElement(placeholder) is obj
        assert obj.getElement() is placeholder
        assert obj.setElement(None) is obj
        assert obj.getElement() is placeholder

    def test_element_accepts_any_data_prototype_reference(self):
        """element is typed DataPrototypeReference (Table 6.342) - both choice variants must be assignable."""
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import (
            DataPrototypeInPortInterfaceRef,
            ImplementationDataTypeElementInPortInterfaceRef,
        )

        obj = SignalServiceTranslationElementProps(AUTOSAR.getInstance(), "Test")
        port_ref = DataPrototypeInPortInterfaceRef()
        assert obj.setElement(port_ref) is obj
        assert obj.getElement() is port_ref
        impl_ref = ImplementationDataTypeElementInPortInterfaceRef()
        assert obj.setElement(impl_ref) is obj
        assert obj.getElement() is impl_ref

    def test_set_filter(self):
        obj = SignalServiceTranslationElementProps(AUTOSAR.getInstance(), "Test")
        data_filter = DataFilter()
        assert obj.setFilter(data_filter) is obj
        assert obj.getFilter() is data_filter
        assert obj.setFilter(None) is obj
        assert obj.getFilter() is data_filter

    def test_set_transmission_trigger(self):
        obj = SignalServiceTranslationElementProps(AUTOSAR.getInstance(), "Test")
        trigger = True
        assert obj.setTransmissionTrigger(trigger) is obj
        assert obj.getTransmissionTrigger() is trigger
        assert obj.setTransmissionTrigger(None) is obj
        assert obj.getTransmissionTrigger() is trigger
