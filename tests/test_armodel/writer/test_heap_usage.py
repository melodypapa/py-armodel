"""Writer tests for the HeapUsage family (writeHeapUsage dispatch) and the write→parse round-trip."""

import xml.etree.cElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ResourceConsumption import (
    HardwareConfiguration,
    ResourceConsumption,
    SoftwareContext,
)
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ResourceConsumption.HeapUsage import MeasuredHeapUsage
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Identifier, PositiveInteger, RefType, String
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def writer():
    return ARXMLWriterR4_0_3()


def _make_ref(dest, value):
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _make_positive_int(text):
    val = PositiveInteger()
    val.setValue(text)
    return val


def _make_vp(label):
    vp = VariationPoint()
    vp.setShortLabel(Identifier().setValue(label))
    return vp


def _fill_measured(usage):
    usage.setHardwareConfiguration(HardwareConfiguration().setProcessorMode(String().setValue("NORMAL")))
    usage.setHwElementRef(_make_ref("HW-ELEMENT", "/Pkg/Hw"))
    usage.setSoftwareContext(SoftwareContext().setState(String().setValue("RUN")))
    usage.setVariationPoint(_make_vp("VP1"))
    usage.setAverageMemoryConsumption(_make_positive_int("100"))
    usage.setMaximumMemoryConsumption(_make_positive_int("200"))
    usage.setMinimumMemoryConsumption(_make_positive_int("50"))
    usage.setTestPattern(String().setValue("patternA"))
    return usage


def _full_measured():
    return _fill_measured(MeasuredHeapUsage(AUTOSAR.getInstance().createARPackage("Pkg"), "MHU"))


def _qualify_namespaces(element):
    for el in element.iter():
        if not el.tag.startswith("{"):
            el.tag = "{%s}%s" % (NS, el.tag)
    return element


class TestWriteHeapUsages:
    def test_write_field_values(self, writer):
        consumption = ResourceConsumption(AUTOSAR.getInstance().createARPackage("Pkg"), "RC")
        _fill_measured(consumption.createMeasuredHeapUsage("MHU"))
        parent = ET.Element("PARENT")
        writer.writeHeapUsages(parent, consumption.getHeapUsages())
        assert len(parent) == 1
        wrapper = parent[0]
        assert wrapper.tag == "HEAP-USAGES"
        measured = wrapper[0]
        assert measured.find("SHORT-NAME").text == "MHU"
        assert measured.find("HARDWARE-CONFIGURATION/PROCESSOR-MODE").text == "NORMAL"
        assert measured.find("HW-ELEMENT-REF").get("DEST") == "HW-ELEMENT"
        assert measured.find("HW-ELEMENT-REF").text == "/Pkg/Hw"
        assert measured.find("SOFTWARE-CONTEXT/STATE").text == "RUN"
        assert measured.find("AVERAGE-MEMORY-CONSUMPTION").text == "100"
        assert measured.find("MAXIMUM-MEMORY-CONSUMPTION").text == "200"
        assert measured.find("MINIMUM-MEMORY-CONSUMPTION").text == "50"
        assert measured.find("TEST-PATTERN").text == "patternA"

    def test_write_xsd_element_order(self, writer):
        """XSD group HEAP-USAGE (AUTOSAR_00052.xsd L65474) declares HARDWARE-CONFIGURATION,
        HW-ELEMENT-REF, SOFTWARE-CONTEXT, then VARIATION-POINT (xml.sequenceOffset=10000). VARIATION-POINT
        must be emitted last, not at the Identifiable level — same remedy as writeStackUsage (L8009)."""
        parent = ET.Element("PARENT")
        writer.writeMeasuredHeapUsage(parent, _full_measured())
        usage = parent[0]
        assert [c.tag for c in usage] == [
            "SHORT-NAME",
            "HARDWARE-CONFIGURATION",
            "HW-ELEMENT-REF",
            "SOFTWARE-CONTEXT",
            "VARIATION-POINT",
            "AVERAGE-MEMORY-CONSUMPTION",
            "MAXIMUM-MEMORY-CONSUMPTION",
            "MINIMUM-MEMORY-CONSUMPTION",
            "TEST-PATTERN",
        ]

    def test_write_variation_point(self, writer):
        parent = ET.Element("PARENT")
        writer.writeMeasuredHeapUsage(parent, _full_measured())
        vp = parent[0].find("VARIATION-POINT")
        assert vp is not None
        assert vp.find("SHORT-LABEL").text == "VP1"

    def test_round_trip(self, writer):
        consumption_src = ResourceConsumption(AUTOSAR.getInstance().createARPackage("Pkg"), "RC1")
        _fill_measured(consumption_src.createMeasuredHeapUsage("MHU"))
        parent = ET.Element("PARENT")
        writer.writeHeapUsages(parent, consumption_src.getHeapUsages())
        parsed_root = ET.fromstring(ET.tostring(_qualify_namespaces(parent)))
        consumption = ResourceConsumption(AUTOSAR.getInstance().createARPackage("Pkg"), "RC2")
        ARXMLParser().readHeapUsages(parsed_root, consumption)
        usages = consumption.getHeapUsages()
        assert len(usages) == 1
        written = usages[0]
        assert isinstance(written, MeasuredHeapUsage)
        assert written.getShortName() == "MHU"
        assert written.getHardwareConfiguration().getProcessorMode().getValue() == "NORMAL"
        assert written.getHwElementRef().getValue() == "/Pkg/Hw"
        assert written.getSoftwareContext().getState().getValue() == "RUN"
        assert written.getVariationPoint().getShortLabel().getValue() == "VP1"
        assert written.getAverageMemoryConsumption().getValue() == 100
        assert written.getTestPattern().getValue() == "patternA"

    def test_incoming_variation_point_is_read(self, writer):
        parent = ET.Element("PARENT")
        writer.writeMeasuredHeapUsage(parent, _full_measured())
        parsed_root = ET.fromstring(ET.tostring(_qualify_namespaces(parent)))
        usage = MeasuredHeapUsage(AUTOSAR.getInstance().createARPackage("Pkg"), "MHU2")
        ARXMLParser().readMeasuredHeapUsage(parsed_root[0], usage)
        assert usage.getVariationPoint().getShortLabel().getValue() == "VP1"
