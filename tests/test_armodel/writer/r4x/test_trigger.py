"""
Tests for writing TRIGGER elements (Trigger, Table 4.13).

Round-trip counterpart: tests/test_armodel/parser/test_trigger.py
"""

import inspect
import logging
import os
import tempfile
import xml.etree.ElementTree as ET

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.TriggerDeclaration import Trigger
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.MultidimensionalTime import MultidimensionalTime
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ARLiteral
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import TriggerInterface
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwImplPolicyEnum
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.base.arxml_writer import ARXMLWriter
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def _make_writer() -> ARXMLWriter:
    writer = ARXMLWriterR4_0_3.__new__(ARXMLWriterR4_0_3)
    writer.logger = logging.getLogger("test.writer")
    return writer


class TestWriteTrigger:
    """
    Test writeTrigger (Trigger.swImplPolicy / triggerPeriod, Table 4.13).
    """

    def test_write_sw_impl_policy_and_trigger_period(self):
        """Test that swImplPolicy and triggerPeriod are written in XSD order (SW-IMPL-POLICY < TRIGGER-PERIOD)."""
        AUTOSAR.getInstance().new()
        ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        trigger = Trigger(ar_root, "MyTrigger")
        trigger.setSwImplPolicy(SwImplPolicyEnum().setValue(SwImplPolicyEnum.QUEUED))
        period = MultidimensionalTime()
        period.setCseCode(ARLiteral().setValue("1.0"))
        trigger.setTriggerPeriod(period)

        writer = _make_writer()
        element = ET.Element("AR-PACKAGE")
        writer.writeTrigger(element, trigger)

        trigger_tag = element.find("TRIGGER")
        assert trigger_tag is not None
        own_tags = [tag for tag in (child.tag for child in trigger_tag) if tag in ("SW-IMPL-POLICY", "TRIGGER-PERIOD")]
        assert own_tags == ["SW-IMPL-POLICY", "TRIGGER-PERIOD"]
        assert trigger_tag.find("SW-IMPL-POLICY").text == "QUEUED"
        assert trigger_tag.find("TRIGGER-PERIOD").find("CSE-CODE").text == "1.0"

    def test_write_absent_attributes(self):
        """Test that a Trigger with no own attributes writes no own elements."""
        AUTOSAR.getInstance().new()
        ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        trigger = Trigger(ar_root, "MyTrigger")

        writer = _make_writer()
        element = ET.Element("AR-PACKAGE")
        writer.writeTrigger(element, trigger)

        trigger_tag = element.find("TRIGGER")
        assert trigger_tag is not None
        own_tags = [tag for tag in (child.tag for child in trigger_tag) if tag in ("SW-IMPL-POLICY", "TRIGGER-PERIOD")]
        assert own_tags == []


def test_write_trigger_release_docstring():
    """Rule 0030.6: the single writeTrigger body lists every release whose XSD declares TRIGGER."""
    writer = ARXMLWriterFactory.create("R26-11")
    assert inspect.cleandoc(writer.writeTrigger.__doc__ or "") == "Writer for AUTOSAR versions:\n  - R4.0.3 - R26-11"


def test_trigger_r26_11_round_trip():
    document = AUTOSAR.getInstance()
    document.new()
    document.setARRelease("R26-11")
    pkg = document.createARPackage("AUTOSAR")
    trigger = pkg.createTriggerInterface("TI").createTrigger("MyTrigger")
    trigger.setSwImplPolicy(SwImplPolicyEnum().setValue(SwImplPolicyEnum.QUEUED))
    period = MultidimensionalTime()
    period.setCseCode(ARLiteral().setValue("10"))
    trigger.setTriggerPeriod(period)

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)
        document_2 = AUTOSAR.getInstance()
        document_2.new()
        document_2.setARRelease("R26-11")
        ARXMLParser().load(file_path, document_2)
        trigger_2 = document_2.getARPackages()[0].getReferrableElement("TI", TriggerInterface).getTriggers()[0]
        assert trigger_2.getShortName() == "MyTrigger"
        assert trigger_2.getSwImplPolicy().getValue() == SwImplPolicyEnum.QUEUED
        assert trigger_2.getTriggerPeriod().getCseCode().getValue() == "10"
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)
