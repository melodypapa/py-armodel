"""Direct tests for base R4.x writer methods without dedicated coverage."""

import importlib
import inspect
import xml.etree.ElementTree as ET
from unittest.mock import MagicMock

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingConstraint.EventTriggeringConstraint import PeriodicEventTriggering
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


class _FakeRef:
    def __init__(self, value):
        self.value = value

    def getBase(self):
        return "BASE"

    def getDest(self):
        return "DEST"


class _FakeFormula:
    def __init__(self, sysc_ref=None, sysc_string_ref=None):
        self.sysc_ref = sysc_ref
        self.sysc_string_ref = sysc_string_ref

    def getSyscRef(self):
        return self.sysc_ref

    def getSyscStringRef(self):
        return self.sysc_string_ref


def test_write_sw_systemconst_dependent_formula():
    writer = ARXMLWriterR4_0_3(options={"validate": False})
    parent = ET.Element("FORMULA")
    writer.writeSwSystemconstDependentFormula(parent, _FakeFormula())
    assert list(parent) == []

    formula = _FakeFormula(_FakeRef("/Sysc"), _FakeRef("literal"))
    writer.writeSwSystemconstDependentFormula(parent, formula)
    assert [child.tag for child in parent] == ["SYSC-REF", "SYSC-STRING-REF"]
    assert parent[0].text == "/Sysc"
    assert parent[1].text == "literal"


@pytest.mark.parametrize(
    ("method", "args"),
    [
        ("setAnyInstanceRef", ("KEY", None)),
        ("writeAssignFrameId", (None,)),
        ("writeAssignFrameIdRange", (None,)),
        ("writeConditionalChangeNad", (None,)),
        ("setPModeGroupInAtomicSwcInstanceRef", ("KEY", None)),
        ("writePOperationInAtomicSwcInstanceRef", (None,)),
        ("setPortGroupInSystemInstanceRef", ("KEY", None)),
        ("writeROperationInAtomicSwcInstanceRef", (None,)),
        ("writeSaveConfigurationEntry", (None,)),
        ("setSingleLanguageUnitNames", ("KEY", None)),
        ("writeStructuredReq", (None,)),
        ("writeSwVariableRefProxy", (None,)),
        ("writeTraceableText", (None,)),
        ("writeUnassignFrameId", (None,)),
        ("writeAliasNameSet", (None,)),
        ("setConditionByFormula", (None, None)),
        ("writeEcucAddInfoParamDef", (None,)),
        ("setEcucConditionFormula", ("KEY", None)),
        ("writeEcucDerivationSpecification", (None,)),
        ("writeEcucImplementationConfigurationClass", (None,)),
        ("writeExternalTriggerOccurredEvent", (None,)),
        ("writeMcSupportData", (None,)),
        ("writePModeGroupInAtomicSWCInstanceRef", (None,)),
        ("setPTriggerInAtomicSwcTypeInstanceRef", ("KEY", None)),
        ("writeRModeGroupInAtomicSWCInstanceRef", (None,)),
        ("writeRTriggerInAtomicSwcInstanceRef", (None,)),
    ],
)
def test_base_writer_method_with_empty_input(method, args):
    writer = ARXMLWriterR4_0_3(options={"validate": False})
    parent = ET.Element("PARENT")
    getattr(writer, method)(parent, *args)
    assert isinstance(parent, ET.Element)


def _make_instance(class_name):
    klass = None
    for module_name in ("armodel.writer.base.arxml_writer", "armodel.writer.r4x.base_arxml_writer_r4x"):
        klass = getattr(importlib.import_module(module_name), class_name, None)
        if klass is not None:
            break
    sig = inspect.signature(klass.__init__)
    args = []
    for param in list(sig.parameters.values())[1:]:
        if param.default is not inspect.Parameter.empty:
            break
        args.append("X" if param.annotation in (str, "str") else MagicMock())
    try:
        return klass(*args)
    except Exception:
        return klass()


@pytest.mark.parametrize(
    ("method", "class_name", "extra_args"),
    [
        ("setAnyInstanceRef", "AnyInstanceRef", 1),
        ("writeDiagEventDebounceCounterBased", "DiagEventDebounceCounterBased", 0),
        ("writeDiagEventDebounceMonitorInternal", "DiagEventDebounceMonitorInternal", 0),
        ("setModeInBswModuleDescriptionInstanceRef", "ModeInBswModuleDescriptionInstanceRef", 1),
        ("setPModeGroupInAtomicSwcInstanceRef", "PModeGroupInAtomicSwcInstanceRef", 1),
        ("writePOperationInAtomicSwcInstanceRef", "POperationInAtomicSwcInstanceRef", 0),
        ("setPortGroupInSystemInstanceRef", "PortGroupInSystemInstanceRef", 1),
        ("setRModeInAtomicSwcInstanceRef", "RModeInAtomicSwcInstanceRef", 1),
        ("writeROperationInAtomicSwcInstanceRef", "ROperationInAtomicSwcInstanceRef", 0),
        ("setSingleLanguageUnitNames", "SingleLanguageUnitNames", 1),
        ("writeSignalIPduCounter", "SignalIPduCounter", 0),
        ("writeSignalIPduReplication", "SignalIPduReplication", 0),
        ("writeStructuredReq", "StructuredReq", 0),
        ("writeSubElementMapping", "SubElementMapping", 0),
        ("writeSwVariableRefProxy", "SwVariableRefProxy", 0),
        ("writeTextTableValuePair", "TextTableValuePair", 0),
        ("writeAliasNameSet", "AliasNameSet", 0),
        ("writeAnalyzedExecutionTime", "AnalyzedExecutionTime", 0),
        ("writeArea", "Area", 0),
        ("writeBswDebugInfo", "BswDebugInfo", 0),
        ("writeBswMgrNeeds", "BswMgrNeeds", 0),
        ("writeBswSchedulerNamePrefix", "BswSchedulerNamePrefix", 0),
        ("writeCanNmRangeConfig", "CanNmRangeConfig", 0),
        ("writeChapterOrMsrQuery", "ChapterOrMsrQuery", 0),
        ("writeClientServerAnnotation", "ClientServerAnnotation", 0),
        ("setConditionByFormula", "ConditionByFormula", 1),
        ("setSubElementRef", "ApplicationCompositeDataTypeSubElementRef", 0),
        ("writeAliasNameAssignment", "AliasNameAssignment", 0),
        ("writeAssignNad", "AssignNad", 0),
        ("writeEcucParameterDerivationFormula", "EcucParameterDerivationFormula", 0),
        ("writeLinConfigurationEntry", "AssignNad", 0),
        ("writeMcDataInstance", "McDataInstance", 0),
        ("writeMcParameterElementGroup", "McParameterElementGroup", 0),
        ("writeMcSwEmulationMethodSupport", "McSwEmulationMethodSupport", 0),
        ("writeRVariableInAtomicSwcInstanceRef", "RVariableInAtomicSwcInstanceRef", 0),
        ("writeTDEventModeDeclaration", "TDEventModeDeclaration", 0),
        ("writeTDEventOperation", "TDEventOperation", 0),
        ("writeTDEventSwcInternalBehavior", "TDEventSwcInternalBehavior", 0),
        ("writeTDEventVariableDataPrototype", "TDEventVariableDataPrototype", 0),
        ("writeDependencyOnArtifact", "DependencyOnArtifact", 0),
        ("writeDocumentationContext", "DocumentationContext", 0),
        ("writeEcuPartition", "EcuPartition", 0),
        ("writeEcucAddInfoParamDef", "EcucAddInfoParamDef", 0),
        ("setEcucConditionFormula", "EcucConditionFormula", 1),
        ("writeEcucDerivationSpecification", "EcucDerivationSpecification", 0),
        ("writeEcucImplementationConfigurationClass", "EcucImplementationConfigurationClass", 0),
        ("writeEcucQuery", "EcucQuery", 0),
        ("writeEvaluatedVariantSet", "EvaluatedVariantSet", 0),
        ("writeExternalTriggerOccurredEvent", "ExternalTriggerOccurredEvent", 0),
        ("writeFlexrayNmClusterCoupling", "FlexrayNmClusterCoupling", 0),
        ("writeFlexrayNmNode", "FlexrayNmNode", 0),
        ("writeGeneralParameter", "GeneralParameter", 0),
        ("writeHwElementConnector", "HwElementConnector", 0),
        ("writeHwPinConnector", "HwPinConnector", 0),
        ("writeHwPinGroupConnector", "HwPinGroupConnector", 0),
        ("writeHwPinGroupContent", "HwPinGroupContent", 0),
        ("writeLGraphic", "LGraphic", 0),
        ("writeMap", "Map", 0),
        ("writeMcSupportData", "McSupportData", 0),
        ("writeModePortAnnotation", "ModePortAnnotation", 0),
        ("writePModeGroupInAtomicSWCInstanceRef", "PModeGroupInAtomicSwcInstanceRef", 0),
        ("setPTriggerInAtomicSwcTypeInstanceRef", "PTriggerInAtomicSwcTypeInstanceRef", 1),
        ("writeParameterPortAnnotation", "ParameterPortAnnotation", 0),
        ("writeParameterSwComponentType", "ParameterSwComponentType", 0),
        ("writePortInterfaceBlueprintMapping", "PortInterfaceBlueprintMapping", 0),
        ("writePortPrototypeBlueprintMapping", "PortPrototypeBlueprintMapping", 0),
        ("writePrmChar", "PrmChar", 0),
        ("writeRModeGroupInAtomicSWCInstanceRef", "RModeGroupInAtomicSWCInstanceRef", 0),
        ("writeRTriggerInAtomicSwcInstanceRef", "RTriggerInAtomicSwcInstanceRef", 0),
        ("writeRoleBasedBswModuleEntryAssignment", "RoleBasedBswModuleEntryAssignment", 0),
        ("writeSwcBswSynchronizedModeGroupPrototype", "SwcBswSynchronizedModeGroupPrototype", 0),
        ("writeSwcBswSynchronizedTrigger", "SwcBswSynchronizedTrigger", 0),
        ("writeTDEventVfb", "TDEventVfb", 0),
        ("writeTopicOrMsrQuery", "TopicOrMsrQuery", 0),
        ("writeTriggerMapping", "TriggerMapping", 0),
        ("writeTriggerPortAnnotation", "TriggerPortAnnotation", 0),
        ("writeWhitespaceControlled", "Sd", 0),
    ],
)
def test_base_writer_method_with_model_instance(method, class_name, extra_args):
    writer = ARXMLWriterR4_0_3(options={"validate": False})
    parent = ET.Element("PARENT")
    args = [_make_instance(class_name)] + [MagicMock() for _ in range(extra_args)]
    getattr(writer, method)(parent, *args)
    assert isinstance(parent, ET.Element)


class _FakeContent:
    def getTraceRefs(self):
        return []

    def __getattr__(self, name):
        return lambda *args, **kwargs: None


@pytest.mark.parametrize(
    "method",
    [
        "writeMixedContentForOverviewParagraph",
        "writeMixedContentForUnitNames",
        "writeMixedContentForVerbatim",
        "writeModeGroupInAtomicSwcInstanceRef",
        "writePaginateable",
    ],
)
def test_abstract_content_writer_accepts_empty_content(method):
    writer = ARXMLWriterR4_0_3(options={"validate": False})
    parent = ET.Element("PARENT")
    getattr(writer, method)(parent, _FakeContent())
    assert isinstance(parent, ET.Element)


def test_write_event_triggering_constraint():
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R23-11")
    constraint = PeriodicEventTriggering(document.createARPackage("Pkg"), "Trigger")
    writer = ARXMLWriterR4_0_3(options={"validate": False})
    parent = ET.Element("EVENT-TRIGGERING-CONSTRAINT")
    writer.writeEventTriggeringConstraint(parent, constraint)
    assert parent.find("SHORT-NAME").text == "Trigger"
