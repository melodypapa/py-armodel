"""Unsupported model types in polymorphic writer dispatch must be reported, not silently dropped."""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription import TimingDescription
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingExtensions import SwcTiming
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.SpecialDataDef import SdgAttribute, SdgClass
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.ServiceInstances import ServiceInstanceCollectionSet
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


class _UnknownSdgAttribute(SdgAttribute):
    pass


class _UnknownTimingDescription(TimingDescription):
    pass


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


class TestUnsupportedDispatch:
    def test_sdg_attribute(self):
        sdg_class = SdgClass(AUTOSAR.getInstance().createARPackage("P"), "S")
        sdg_class.attributes.append(_UnknownSdgAttribute(sdg_class, "X"))
        with pytest.raises(NotImplementedError, match="Unsupported Sdg attribute <_UnknownSdgAttribute>"):
            ARXMLWriterR4_0_3().writeSdgClassAttributes(ET.Element("PARENT"), sdg_class)

    def test_condition(self):
        with pytest.raises(NotImplementedError, match="Unsupported Condition <object>"):
            ARXMLWriterR4_0_3().writeConditionByType(ET.Element("PARENT"), object())

    def test_class_tailoring(self):
        with pytest.raises(NotImplementedError, match="Unsupported ClassTailoring <object>"):
            ARXMLWriterR4_0_3().writeClassTailoringByType(ET.Element("PARENT"), object())

    def test_service_instance(self):
        collection = ServiceInstanceCollectionSet(AUTOSAR.getInstance().createARPackage("P"), "S")
        collection.serviceInstances.append(object())
        with pytest.raises(NotImplementedError, match="Unsupported ServiceInstance <object>"):
            ARXMLWriterR4_0_3().writeServiceInstanceCollectionSet(ET.Element("PARENT"), collection)

    def test_timing_description(self):
        timing = SwcTiming(AUTOSAR.getInstance().createARPackage("P"), "T")
        timing.addTimingDescription(_UnknownTimingDescription(timing, "X"))
        with pytest.raises(NotImplementedError, match="Unsupported TIMING-DESCRIPTIONS item <_UnknownTimingDescription>"):
            ARXMLWriterR4_0_3().writeTimingExtension(ET.Element("PARENT"), timing)

    def test_warning_mode_logs_instead_of_raising(self, caplog):
        writer = ARXMLWriterR4_0_3(options={"warning": True})
        writer.writeConditionByType(ET.Element("PARENT"), object())
        assert "Unsupported Condition <object>" in caplog.text
