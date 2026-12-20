"""Static and runtime validation of the generated version-writer overrides."""

import ast
import logging
import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticEventInfoNeeds, DiagnosticEventNeeds, DtcKindEnum
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucAffectionEnum, EcucConfigurationClassAffection, EcucParamConfContainerDef
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwPin
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, HandleTerminationAndRestartEnum, PositiveInteger, RefType, String
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import RPortPrototype
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior import SwcInternalBehavior
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Lin.LinCommunication import LinErrorResponse
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.NetworkManagement import UdpNmEcu
from armodel.models.M2.MSR.AsamHdo.ComputationMethod import CompuScale
from armodel.models.M2.MSR.AsamHdo.SpecialData import Sdg, SdgContents
from armodel.writer.r4x.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11
from scripts import generate_version_writer_overrides as generator

RELEASES = {"R4.3.1": ARXMLWriterR4_3_1, "R23-11": ARXMLWriterR23_11}
PATHS = {"R4.3.1": generator.VERSION_WRITERS["R4.3.1"], "R23-11": generator.VERSION_WRITERS["R23-11"]}


def _class_node(path):
    tree = ast.parse(path.read_text())
    return next(node for node in tree.body if isinstance(node, ast.ClassDef))


@pytest.mark.parametrize("release", ["R4.3.1", "R23-11"])
def test_generated_overrides_only_emit_release_legal_tags(release):
    groups = generator.load_group_definitions(generator.RELEASE_XSDS[release])
    class_node = _class_node(PATHS[release])
    functions = {node.name: node for node in class_node.body if isinstance(node, ast.FunctionDef)}
    for class_name, group, method, drops in generator.compute_overrides()[release]:
        if class_name in generator.MANUAL_OVERRIDES[release]:
            continue
        function = functions[method]
        container, creation_statement = generator._class_element_source(function, group)
        emitted = generator._ast_tags(function, class_name, container, creation_statement)
        illegal = sorted(emitted - set(groups[group]))
        assert not illegal, (release, class_name, illegal)
        assert not sorted(emitted & set(drops)), (release, class_name, drops)


def _package():
    document = AUTOSAR.getInstance()
    document.clear()
    return document.createARPackage("Pkg")


def _children(parent, tag):
    child = parent.find(tag)
    assert child is not None, tag
    return [element.tag for element in child if element.tag != "SHORT-NAME"]


def _needs():
    needs = DiagnosticEventNeeds(_package(), "Needs")
    needs.setConsiderPtoStatus(Boolean().setValue(True))
    needs.setDtcKind(DtcKindEnum().setValue(DtcKindEnum.EMISSION_RELATED_DTC))
    needs.setPrestoredFreezeframeStoredInNvm(Boolean().setValue(True))
    needs.setUdsDtcNumber(PositiveInteger().setValue(1))
    needs.setUsesMonitorData(Boolean().setValue(False))
    return needs


def test_r4_3_1_drops_r23_only_members():
    writer = ARXMLWriterR4_3_1(options={"validate": False})
    parent = ET.Element("PARENT")

    writer.writeEcucContainerDef(parent, EcucParamConfContainerDef(_package(), "Container").setOrigin(String().setValue("STANDARDIZED")))
    assert "ORIGIN" not in [element.tag for element in parent]

    ports = ET.Element("PORTS")
    writer.writeRPortPrototype(ports, RPortPrototype(_package(), "Port").setMayBeUnconnected(Boolean().setValue(True)))
    assert "MAY-BE-UNCONNECTED" not in _children(ports, "R-PORT-PROTOTYPE")
    assert "SHORT-NAME" in [element.tag for element in ports.find("R-PORT-PROTOTYPE")]

    sdg = Sdg()
    contents = SdgContents()
    contents.addSdxRef(RefType().setValue("/A/B"))
    contents.addSdxfRef(RefType().setValue("/A/B/F"))
    sdg.setSdgContentsType(contents)
    sdg.createSdgCaption("Caption")
    writer.writeSdg(parent, sdg)
    assert _children(parent, "SDG") == ["SDG-CAPTION", "SDX-REF", "SDXF"]

    writer.writeCompuScale(parent, "COMPU-SCALE", CompuScale().setA2lDisplayText(String().setValue("A2L")).setShortLabel(String().setValue("Label")))
    assert _children(parent, "COMPU-SCALE") == ["SHORT-LABEL"]

    writer.writeDiagnosticEventNeeds(parent, _needs())
    assert _children(parent, "DIAGNOSTIC-EVENT-NEEDS") == ["CONSIDER-PTO-STATUS", "DTC-KIND", "UDS-DTC-NUMBER"]

    pin = HwPin(_package(), "Pin").addFunctionName(String().setValue("CLK")).setPackagingPinName(String().setValue("A03")).setPinNumber(PositiveInteger().setValue(7))
    writer.writeHwPin(parent, pin)
    assert _children(parent, "HW-PIN") == ["PIN-NUMBER"]

    writer.setLinErrorResponse(parent, "LIN-ERROR-RESPONSE", LinErrorResponse().setResponseErrorRef(RefType().setValue("/A/B")))
    assert _children(parent, "LIN-ERROR-RESPONSE") == []


def test_r23_11_drops_r4_3_1_only_members():
    writer = ARXMLWriterR23_11(options={"validate": False})
    parent = ET.Element("PARENT")

    writer.writeDiagnosticEventNeeds(parent, _needs())
    assert _children(parent, "DIAGNOSTIC-EVENT-NEEDS") == ["PRESTORED-FREEZEFRAME-STORED-IN-NVM", "USES-MONITOR-DATA"]

    writer.writeUdpNmEcu(parent, UdpNmEcu().setNmSynchronizationPointEnabled(Boolean().setValue(True)))
    assert _children(parent, "UDP-NM-ECU") == []

    behavior = SwcInternalBehavior(_package(), "Behavior").setHandleTerminationAndRestart(HandleTerminationAndRestartEnum().setValue(HandleTerminationAndRestartEnum.CAN_BE_TERMINATED_AND_RESTARTED))
    writer.writeSwcInternalBehavior(parent, behavior)
    assert "HANDLE-TERMINATION-AND-RESTART" not in _children(parent, "SWC-INTERNAL-BEHAVIOR")

    needs = DiagnosticEventInfoNeeds(_package(), "InfoNeeds").setDtcKind(DtcKindEnum().setValue(DtcKindEnum.EMISSION_RELATED_DTC))
    writer.writeDiagnosticEventInfoNeeds(parent, needs)
    assert "DTC-KIND" not in _children(parent, "DIAGNOSTIC-EVENT-INFO-NEEDS")


def test_r23_11_drops_removed_ecuc_configuration_class_affection():
    writer = ARXMLWriterR23_11(options={"validate": False})
    parent = ET.Element("PARENT")
    affection = EcucConfigurationClassAffection()
    affected_ref = RefType()
    affected_ref.setValue("/Pkg/Cfg/Param1")
    affected_ref.setDest("ECUC-INTEGER-PARAM-DEF")
    affection.addAffectedRef(affected_ref)
    affection.setAffectionKind(EcucAffectionEnum().setValue(EcucAffectionEnum.PC_AFFECTS_PB))

    writer.writeEcucConfigurationClassAffection(parent, affection)
    assert _children(parent, "CONFIGURATION-CLASS-AFFECTION") == ["AFFECTED-REFS"]
    assert parent.find("CONFIGURATION-CLASS-AFFECTION/AFFECTED-REFS/AFFECTED-REF").text == "/Pkg/Cfg/Param1"


def test_r23_11_warns_when_a_removed_member_is_populated(caplog):
    writer = ARXMLWriterR23_11(options={"validate": False})
    parent = ET.Element("PARENT")

    with caplog.at_level(logging.WARNING):
        writer.writeDiagnosticEventNeeds(parent, _needs())

    assert "UDS-DTC-NUMBER is marked removed in R23-11" in caplog.text


def test_r23_11_does_not_warn_for_an_unpopulated_removed_member(caplog):
    writer = ARXMLWriterR23_11(options={"validate": False})
    parent = ET.Element("PARENT")

    with caplog.at_level(logging.WARNING):
        writer.writeDiagnosticEventNeeds(parent, DiagnosticEventNeeds(_package(), "Needs"))

    assert "UDS-DTC-NUMBER is marked removed" not in caplog.text


def test_r4_3_1_keeps_r4_only_members_from_the_base_writer():
    writer = ARXMLWriterR4_3_1(options={"validate": False})
    parent = ET.Element("PARENT")
    writer.writeUdpNmEcu(parent, UdpNmEcu().setNmSynchronizationPointEnabled(Boolean().setValue(True)))
    assert _children(parent, "UDP-NM-ECU") == ["NM-SYNCHRONIZATION-POINT-ENABLED"]

    info_needs = DiagnosticEventInfoNeeds(_package(), "InfoNeeds").setDtcKind(DtcKindEnum().setValue(DtcKindEnum.EMISSION_RELATED_DTC))
    writer.writeDiagnosticEventInfoNeeds(parent, info_needs)
    assert _children(parent, "DIAGNOSTIC-EVENT-INFO-NEEDS") == ["DTC-KIND"]


def test_generated_overrides_cover_expected_directions():
    overrides = generator.compute_overrides()
    r4 = {class_name for class_name, _group, _method, _drops in overrides["R4.3.1"]}
    r23 = {class_name for class_name, _group, _method, _drops in overrides["R23-11"]}
    assert {"EcucContainerDef", "RPortPrototype", "CompuScale", "DiagnosticEventNeeds"} <= r4
    assert {"DiagnosticEventNeeds", "UdpNmEcu", "SwcInternalBehavior", "DiagnosticEventInfoNeeds"} <= r23
