"""Tests for version-specific writer subclasses."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticEventNeeds, DtcKindEnum
from armodel.models.M2.AUTOSARTemplates.CommonStructure.SignalServiceTranslation import SignalServiceTranslationPropsSet
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, PositiveInteger
from armodel.writer.arxml_writer_r431 import ARXMLWriterR431
from armodel.writer.arxml_writer_r2311 import ARXMLWriterR2311


def _needs():
    document = AUTOSAR.getInstance()
    document.clear()
    needs = DiagnosticEventNeeds(document.createARPackage("Pkg"), "Needs")
    needs.setConsiderPtoStatus(Boolean().setValue(True))
    needs.setDtcKind(DtcKindEnum().setValue(DtcKindEnum.EMISSION_RELATED_DTC))
    needs.setPrestoredFreezeframeStoredInNvm(Boolean().setValue(True))
    needs.setUdsDtcNumber(PositiveInteger().setValue(1))
    needs.setUsesMonitorData(Boolean().setValue(False))
    return needs


def _document_package():
    document = AUTOSAR.getInstance()
    document.clear()
    return document.createARPackage("Pkg")


def test_r431_writer_emits_legacy_members_in_r431_order():
    writer = ARXMLWriterR431(options={"validate": False})
    parent = ET.Element("PARENT")
    writer.writeDiagnosticEventNeeds(parent, _needs())
    child = parent.find("DIAGNOSTIC-EVENT-NEEDS")
    assert [element.tag for element in child if element.tag != "SHORT-NAME"] == ["CONSIDER-PTO-STATUS", "DTC-KIND", "UDS-DTC-NUMBER"]


def test_r2311_writer_emits_new_members_in_r2311_order():
    writer = ARXMLWriterR2311(options={"validate": False})
    parent = ET.Element("PARENT")
    writer.writeDiagnosticEventNeeds(parent, _needs())
    child = parent.find("DIAGNOSTIC-EVENT-NEEDS")
    assert [element.tag for element in child if element.tag != "SHORT-NAME"] == [
        "PRESTORED-FREEZEFRAME-STORED-IN-NVM",
        "UDS-DTC-NUMBER",
        "USES-MONITOR-DATA",
    ]


def test_r431_writer_skips_signal_service_translation_props_set():
    writer = ARXMLWriterR431(options={"validate": False})
    parent = ET.Element("PARENT")
    props_set = SignalServiceTranslationPropsSet(_document_package(), "PropsSet")
    writer.writeSignalServiceTranslationPropsSet(parent, props_set)
    assert parent.find("SIGNAL-SERVICE-TRANSLATION-PROPS-SET") is None
