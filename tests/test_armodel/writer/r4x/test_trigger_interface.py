"""
Tests for writing TRIGGER-INTERFACE elements (TriggerInterface, Table 4.12).

Round-trip counterpart: tests/test_armodel/parser/test_trigger_interface.py
"""

import inspect
import logging
import os
import tempfile
import xml.etree.ElementTree as ET

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, DateTime, String
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import TriggerInterface
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwImplPolicyEnum
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.base.arxml_writer import ARXMLWriter
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def _make_writer() -> ARXMLWriter:
    writer = ARXMLWriterR4_0_3.__new__(ARXMLWriterR4_0_3)
    writer.logger = logging.getLogger("test.writer")
    return writer


class TestWriteTriggerInterface:
    """
    Test writeTriggerInterface (TriggerInterface.trigger, Table 4.12).
    """

    def test_write_triggers_wrapper(self):
        """Test that triggers are written as TRIGGER-INTERFACE > TRIGGERS > TRIGGER in order."""
        AUTOSAR.getInstance().new()
        ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        trigger_if = TriggerInterface(ar_root, "MyTriggerInterface")
        trigger1 = trigger_if.createTrigger("Trig1")
        trigger1.setSwImplPolicy(SwImplPolicyEnum().setValue(SwImplPolicyEnum.QUEUED))
        trigger_if.createTrigger("Trig2")

        writer = _make_writer()
        element = ET.Element("AR-PACKAGE")
        writer.writeTriggerInterface(element, trigger_if)

        trigger_if_tag = element.find("TRIGGER-INTERFACE")
        assert trigger_if_tag is not None
        triggers_tag = trigger_if_tag.find("TRIGGERS")
        assert triggers_tag is not None
        trigger_tags = triggers_tag.findall("TRIGGER")
        assert len(trigger_tags) == 2
        assert trigger_tags[0].find("SHORT-NAME").text == "Trig1"
        assert trigger_tags[0].find("SW-IMPL-POLICY").text == "QUEUED"
        assert trigger_tags[1].find("SHORT-NAME").text == "Trig2"

    def test_write_absent_triggers(self):
        """Test that a TriggerInterface with no triggers writes no TRIGGERS wrapper."""
        AUTOSAR.getInstance().new()
        ar_root = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        trigger_if = TriggerInterface(ar_root, "MyTriggerInterface")

        writer = _make_writer()
        element = ET.Element("AR-PACKAGE")
        writer.writeTriggerInterface(element, trigger_if)

        trigger_if_tag = element.find("TRIGGER-INTERFACE")
        assert trigger_if_tag is not None
        assert trigger_if_tag.find("TRIGGERS") is None


def test_write_trigger_interface_release_docstring():
    """Rule 0030.6: the single writeTriggerInterface body lists every release whose XSD declares TRIGGER-INTERFACE."""
    writer = ARXMLWriterFactory.create("R26-11")
    assert inspect.cleandoc(writer.writeTriggerInterface.__doc__ or "") == "Writer for AUTOSAR versions:\n  - R4.0.3 - R26-11"


def test_trigger_interface_r26_11_round_trip():
    document = AUTOSAR.getInstance()
    document.new()
    document.setARRelease("R26-11")
    pkg = document.createARPackage("AUTOSAR")
    trigger_if = pkg.createTriggerInterface("MyTriggerInterface")
    trigger_if.setUuid(String().setValue("11111111-2222-3333-4444-555555555555"))
    trigger_if.setChecksum(String().setValue("ABC"))
    trigger_if.setTimestamp(DateTime().setValue("2009-07-23T13:38:00Z"))
    trigger_if.setIsService(Boolean().setValue("true"))
    trigger_if.createTrigger("Trig1").setSwImplPolicy(SwImplPolicyEnum().setValue(SwImplPolicyEnum.QUEUED))

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)
        document_2 = AUTOSAR.getInstance()
        document_2.new()
        document_2.setARRelease("R26-11")
        ARXMLParser().load(file_path, document_2)
        trigger_if_2 = document_2.getARPackages()[0].getReferrableElement("MyTriggerInterface", TriggerInterface)
        assert trigger_if_2.getUuid().getValue() == "11111111-2222-3333-4444-555555555555"
        assert trigger_if_2.getChecksum().getValue() == "ABC"
        assert trigger_if_2.getTimestamp().getValue() == "2009-07-23T13:38:00Z"
        assert trigger_if_2.getIsService().getValue() is True
        triggers = trigger_if_2.getTriggers()
        assert [t.getShortName() for t in triggers] == ["Trig1"]
        assert triggers[0].getSwImplPolicy().getValue() == SwImplPolicyEnum.QUEUED
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)
