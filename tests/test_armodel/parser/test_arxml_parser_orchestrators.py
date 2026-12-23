"""Phase H: comprehensive tests for complex orchestrator methods in ARXMLParser.

Each test directly invokes orchestrator methods on ARXMLParser with minimal XML snippets,
lifting coverage on complex orchestrators for SWC internal behavior, runnable entities,
RTE events, data types, value specifications, system mappings, and ECUC values.

This file tests orchestrator methods that coordinate multiple sub-handlers.
"""

import logging
import xml.etree.ElementTree as ET
from unittest.mock import MagicMock

import pytest

from armodel.models import (
    AUTOSAR,
    ApplicationSwComponentType,
    ApplicationValueSpecification,
    ArrayValueSpecification,
    CompositionSwComponentType,
    ConstantReference,
    NumericalRuleBasedValueSpecification,
    NumericalValueSpecification,
    ParameterInAtomicSWCTypeInstanceRef,
    RecordValueSpecification,
    ReferenceValueSpecification,
    RoleBasedDataTypeAssignment,
    SwPointerTargetProps,
    SwRecordLayoutV,
    TextValueSpecification,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Identifier, Integer, NameToken, NameTokens
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import ApplicationCompositeDataTypeSubElementRef
from armodel.models.M2.MSR.DataDictionary.Axis import SwGenericAxisParamType
from armodel.models.M2.MSR.DataDictionary.RecordLayout import AsamRecordLayoutSemantics, AxisIndexType
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def parser():
    AUTOSAR.getInstance().new()
    return ARXMLParser()


@pytest.fixture
def warning_parser():
    AUTOSAR.getInstance().new()
    return ARXMLParser(options={"warning": True})


def _snip(inner: str, root_tag: str = "ROOT") -> ET.Element:
    return ET.fromstring(f"<{root_tag} xmlns='{NS}'>{inner}</{root_tag}>")


def _autosar_root():
    return AUTOSAR.getInstance()


# ==================== SwcInternalBehavior Orchestrator ====================


class TestSwcInternalBehaviorOrchestrator:
    """Exercise readSwcInternalBehavior full orchestrator and sub-handlers."""

    def test_readSwcInternalBehavior_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip("<SHORT-NAME>bh</SHORT-NAME>", root_tag="SWC-INTERNAL-BEHAVIOR")
        parser.readSwcInternalBehavior(element, behavior)
        assert behavior.getShortName() == "bh"

    def test_readSwcInternalBehavior_with_events(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>" "<EVENTS>" "<TIMING-EVENT><SHORT-NAME>te</SHORT-NAME><PERIOD>0.1</PERIOD></TIMING-EVENT>" "</EVENTS>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        assert len(behavior.getTimingEvents()) == 1

    def test_readSwcInternalBehavior_with_runnables(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>" "<RUNNABLES>" "<RUNNABLE-ENTITY><SHORT-NAME>run1</SHORT-NAME><SYMBOL>Run1</SYMBOL></RUNNABLE-ENTITY>" "</RUNNABLES>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        assert len(behavior.getRunnableEntities()) == 1

    def test_readSwcInternalBehavior_with_per_instance_memories(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>"
            "<PER-INSTANCE-MEMORYS>"
            "<PER-INSTANCE-MEMORY><SHORT-NAME>mem1</SHORT-NAME><INIT-VALUE>0</INIT-VALUE>"
            "<SW-DATA-DEF-PROPS/><TYPE>uint8</TYPE><TYPE-DEFINITION>typedef uint8_t uint8;</TYPE-DEFINITION>"
            "</PER-INSTANCE-MEMORY>"
            "</PER-INSTANCE-MEMORYS>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        memory = behavior.getPerInstanceMemories()[0]
        assert memory.getShortName() == "mem1"
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import CIdentifier, String

        assert isinstance(memory.getInitValue(), String)
        assert memory.getInitValue().getValue() == "0"
        assert memory.getSwDataDefProps() is not None
        assert isinstance(memory.getType(), CIdentifier)
        assert memory.getType().getValue() == "uint8"
        assert isinstance(memory.getTypeDefinition(), String)
        assert memory.getTypeDefinition().getValue() == "typedef uint8_t uint8;"

    def test_readSwcInternalBehavior_with_empty_per_instance_memories(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        parser.readSwcInternalBehavior(_snip("<SHORT-NAME>BH</SHORT-NAME><PER-INSTANCE-MEMORYS/>", root_tag="SWC-INTERNAL-BEHAVIOR"), behavior)
        assert behavior.getPerInstanceMemories() == []

    def test_readSwcInternalBehavior_with_port_api_options(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>"
            "<PORT-API-OPTIONS>"
            "<PORT-API-OPTION>"
            "<ENABLE-TAKE-ADDRESS>true</ENABLE-TAKE-ADDRESS>"
            "<PORT-REF DEST='P-PORT-PROTOTYPE'>/port</PORT-REF>"
            "</PORT-API-OPTION>"
            "</PORT-API-OPTIONS>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        assert len(behavior.getPortAPIOptions()) == 1

    def test_readSwcInternalBehavior_with_full_port_api_options(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.PortAPIOptions import (
            CommunicationBufferLocking,
            DataTransformationErrorHandlingEnum,
            DataTransformationStatusForwardingEnum,
        )

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>"
            "<PORT-API-OPTIONS>"
            "<PORT-API-OPTION>"
            "<ENABLE-TAKE-ADDRESS>true</ENABLE-TAKE-ADDRESS>"
            "<ERROR-HANDLING>TRANSFORMER-ERROR-HANDLING</ERROR-HANDLING>"
            "<INDIRECT-API>false</INDIRECT-API>"
            "<PORT-REF DEST='P-PORT-PROTOTYPE'>/port</PORT-REF>"
            "<SUPPORTED-FEATURES>"
            "<COMMUNICATION-BUFFER-LOCKING>"
            "<SHORT-NAME>cbl</SHORT-NAME>"
            "<SUPPORT-BUFFER-LOCKING>SUPPORTS-BUFFER-LOCKING</SUPPORT-BUFFER-LOCKING>"
            "</COMMUNICATION-BUFFER-LOCKING>"
            "</SUPPORTED-FEATURES>"
            "<TRANSFORMER-STATUS-FORWARDING>TRANSFORMER-STATUS-FORWARDING</TRANSFORMER-STATUS-FORWARDING>"
            "</PORT-API-OPTION>"
            "</PORT-API-OPTIONS>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        options = behavior.getPortAPIOptions()
        assert len(options) == 1
        opt = options[0]
        assert opt.getEnableTakeAddress().getValue() is True
        eh = opt.getErrorHandling()
        assert isinstance(eh, DataTransformationErrorHandlingEnum)
        assert eh.getValue() == DataTransformationErrorHandlingEnum.TRANSFORMER_ERROR_HANDLING
        assert opt.getIndirectAPI().getValue() is False
        assert opt.getPortRef().getValue() == "/port"
        assert opt.getPortArgValues() == []
        features = opt.getSupportedFeatures()
        assert len(features) == 1
        assert isinstance(features[0], CommunicationBufferLocking)
        assert features[0].getSupportBufferLocking().getValue() == "SUPPORTS-BUFFER-LOCKING"
        tsf = opt.getTransformerStatusForwarding()
        assert isinstance(tsf, DataTransformationStatusForwardingEnum)
        assert tsf.getValue() == DataTransformationStatusForwardingEnum.TRANSFORMER_STATUS_FORWARDING

    def test_readSwcInternalBehavior_with_port_api_options_empty_features(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>" "<PORT-API-OPTIONS>" "<PORT-API-OPTION>" "<ENABLE-TAKE-ADDRESS>true</ENABLE-TAKE-ADDRESS>" "</PORT-API-OPTION>" "</PORT-API-OPTIONS>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        opt = behavior.getPortAPIOptions()[0]
        assert opt.getSupportedFeatures() == []
        assert opt.getTransformerStatusForwarding() is None
        assert opt.getErrorHandling() is None

    def test_readSwcInternalBehavior_with_implicit_inter_runnable_variables(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>"
            "<IMPLICIT-INTER-RUNNABLE-VARIABLES>"
            "<VARIABLE-DATA-PROTOTYPE><SHORT-NAME>irv</SHORT-NAME></VARIABLE-DATA-PROTOTYPE>"
            "</IMPLICIT-INTER-RUNNABLE-VARIABLES>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        variables = behavior.getImplicitInterRunnableVariables()
        assert len(variables) == 1
        assert variables[0].getShortName() == "irv"

    def test_readSwcInternalBehavior_with_instantiation_data_def_props(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>"
            "<INSTANTIATION-DATA-DEF-PROPSS>"
            "<INSTANTIATION-DATA-DEF-PROPS>"
            "<VARIABLE-INSTANCE>"
            "<LOCAL-VARIABLE-REF DEST='VARIABLE-DATA-PROTOTYPE'>/var</LOCAL-VARIABLE-REF>"
            "</VARIABLE-INSTANCE>"
            "</INSTANTIATION-DATA-DEF-PROPS>"
            "</INSTANTIATION-DATA-DEF-PROPSS>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        props = behavior.getInstantiationDataDefProps()
        assert len(props) == 1
        assert props[0].getVariableInstance() is not None
        assert props[0].getVariableInstance().getLocalVariableRef().getValue() == "/var"

    def test_readSwcInternalBehavior_instantiation_data_def_props_empty(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip("<SHORT-NAME>bh</SHORT-NAME>", root_tag="SWC-INTERNAL-BEHAVIOR")
        parser.readSwcInternalBehavior(element, behavior)
        assert behavior.getInstantiationDataDefProps() == []

    def test_readSwcInternalBehavior_with_explicit_inter_runnable_variables(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>"
            "<EXPLICIT-INTER-RUNNABLE-VARIABLES>"
            "<VARIABLE-DATA-PROTOTYPE><SHORT-NAME>var1</SHORT-NAME></VARIABLE-DATA-PROTOTYPE>"
            "</EXPLICIT-INTER-RUNNABLE-VARIABLES>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        assert len(behavior.getExplicitInterRunnableVariables()) == 1

    def test_readSwcInternalBehavior_with_service_dependencies(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>" "<SERVICE-DEPENDENCYS>" "<SWC-SERVICE-DEPENDENCY><SHORT-NAME>dep1</SHORT-NAME></SWC-SERVICE-DEPENDENCY>" "</SERVICE-DEPENDENCYS>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        assert len(behavior.getSwcServiceDependencies()) == 1

    def test_readSwcInternalBehavior_with_shared_parameters(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>" "<SHARED-PARAMETERS>" "<PARAMETER-DATA-PROTOTYPE><SHORT-NAME>param1</SHORT-NAME></PARAMETER-DATA-PROTOTYPE>" "</SHARED-PARAMETERS>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        assert len(behavior.getSharedParameters()) == 1

    def test_readSwcInternalBehavior_with_included_mode_declaration_group_sets(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Identifier

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>"
            "<INCLUDED-MODE-DECLARATION-GROUP-SETS>"
            "<INCLUDED-MODE-DECLARATION-GROUP-SET>"
            "<PREFIX>prefix</PREFIX>"
            "<MODE-DECLARATION-GROUP-REFS>"
            "<MODE-DECLARATION-GROUP-REF DEST='MODE-DECLARATION-GROUP'>/mg</MODE-DECLARATION-GROUP-REF>"
            "</MODE-DECLARATION-GROUP-REFS>"
            "</INCLUDED-MODE-DECLARATION-GROUP-SET>"
            "</INCLUDED-MODE-DECLARATION-GROUP-SETS>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        included_set = behavior.getIncludedModeDeclarationGroupSets()[0]
        assert included_set.getPrefix().getValue() == "prefix"
        assert isinstance(included_set.getPrefix(), Identifier)
        assert included_set.getModeDeclarationGroupRefs()[0].getValue() == "/mg"

    def test_readSwcInternalBehavior_with_empty_included_mode_declaration_group_set(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>" "<INCLUDED-MODE-DECLARATION-GROUP-SETS><INCLUDED-MODE-DECLARATION-GROUP-SET/></INCLUDED-MODE-DECLARATION-GROUP-SETS>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        included_set = behavior.getIncludedModeDeclarationGroupSets()[0]
        assert included_set.getModeDeclarationGroupRefs() == []
        assert included_set.getPrefix() is None

    def test_readSwcInternalBehaviorArTypedPerInstanceMemories_creates(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<AR-TYPED-PER-INSTANCE-MEMORYS>" "<VARIABLE-DATA-PROTOTYPE><SHORT-NAME>mem</SHORT-NAME></VARIABLE-DATA-PROTOTYPE>" "</AR-TYPED-PER-INSTANCE-MEMORYS>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehaviorArTypedPerInstanceMemories(element, behavior)
        assert len(behavior.getArTypedPerInstanceMemories()) == 1

    def test_readSwcInternalBehavior_with_handleTerminationAndRestart(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>" "<HANDLE-TERMINATION-AND-RESTART>NO-SUPPORT</HANDLE-TERMINATION-AND-RESTART>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        assert behavior.getHandleTerminationAndRestart() is not None

    def test_readSwcInternalBehavior_with_supportsMultipleInstantiation(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>" "<SUPPORTS-MULTIPLE-INSTANTIATION>true</SUPPORTS-MULTIPLE-INSTANTIATION>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        assert behavior.getSupportsMultipleInstantiation().getValue() is True

    def test_readSwcInternalBehavior_full_orchestration(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<SHORT-NAME>BH</SHORT-NAME>"
            "<EVENTS>"
            "<TIMING-EVENT><SHORT-NAME>te</SHORT-NAME><PERIOD>0.1</PERIOD></TIMING-EVENT>"
            "</EVENTS>"
            "<RUNNABLES>"
            "<RUNNABLE-ENTITY><SHORT-NAME>run</SHORT-NAME><SYMBOL>Run</SYMBOL></RUNNABLE-ENTITY>"
            "</RUNNABLES>"
            "<PER-INSTANCE-MEMORYS>"
            "<PER-INSTANCE-MEMORY><SHORT-NAME>mem</SHORT-NAME><TYPE>uint8</TYPE></PER-INSTANCE-MEMORY>"
            "</PER-INSTANCE-MEMORYS>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        parser.readSwcInternalBehavior(element, behavior)
        assert len(behavior.getTimingEvents()) == 1
        assert len(behavior.getRunnableEntities()) == 1
        assert len(behavior.getPerInstanceMemories()) == 1


# ==================== Service Needs Handlers ====================


class TestServiceNeedsHandlers:
    """Exercise all service needs types."""

    def test_readNvBlockNeeds_full(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip(
            "<SHORT-NAME>nvNeeds</SHORT-NAME>"
            "<CALC-RAM-BLOCK-CRC>true</CALC-RAM-BLOCK-CRC>"
            "<CHECK-STATIC-BLOCK-ID>true</CHECK-STATIC-BLOCK-ID>"
            "<N-DATA-SETS>3</N-DATA-SETS>"
            "<N-ROM-BLOCKS>2</N-ROM-BLOCKS>",
            root_tag="NV-BLOCK-NEEDS",
        )
        needs = dependency.createNvBlockNeeds("nvNeeds")
        parser.readNvBlockNeeds(element, needs)
        assert needs.getCalcRamBlockCrc().getValue() is True
        assert needs.getNDataSets().getValue() == 3

    def test_readDiagnosticCommunicationManagerNeeds_sets_callbackType(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip(
            "<SHORT-NAME>diagNeeds</SHORT-NAME>" "<SERVICE-REQUEST-CALLBACK-TYPE>REQUEST-CALLBACK-TYPE-MANUFACTURER</SERVICE-REQUEST-CALLBACK-TYPE>",
            root_tag="DIAGNOSTIC-COMMUNICATION-MANAGER-NEEDS",
        )
        needs = dependency.createDiagnosticCommunicationManagerNeeds("diagNeeds")
        parser.readDiagnosticCommunicationManagerNeeds(element, needs)
        assert needs.getServiceRequestCallbackType().getValue() == "REQUEST-CALLBACK-TYPE-MANUFACTURER"

    def test_readDiagnosticRoutineNeeds_sets_ridNumber(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip(
            "<SHORT-NAME>routineNeeds</SHORT-NAME>" "<DIAG-ROUTINE-TYPE>ASYNCHRONOUS</DIAG-ROUTINE-TYPE>" "<RID-NUMBER>0x0100</RID-NUMBER>",
            root_tag="DIAGNOSTIC-ROUTINE-NEEDS",
        )
        needs = dependency.createDiagnosticRoutineNeeds("routineNeeds")
        parser.readDiagnosticRoutineNeeds(element, needs)
        assert needs.getRidNumber().getValue() == 0x0100

    def test_readDiagnosticValueNeeds_sets_didNumber(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip(
            "<SHORT-NAME>valueNeeds</SHORT-NAME>" "<DATA-LENGTH>8</DATA-LENGTH>" "<DIAGNOSTIC-VALUE-ACCESS>READ-WRITE</DIAGNOSTIC-VALUE-ACCESS>" "<DID-NUMBER>0xF190</DID-NUMBER>",
            root_tag="DIAGNOSTIC-VALUE-NEEDS",
        )
        needs = dependency.createDiagnosticValueNeeds("valueNeeds")
        parser.readDiagnosticValueNeeds(element, needs)
        assert needs.getDidNumber().getValue() == 0xF190

    def test_readDiagnosticEventNeeds_sets_attributes(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip(
            "<SHORT-NAME>eventNeeds</SHORT-NAME>"
            "<DEFERRING-FID-REFS><DEFERRING-FID-REF DEST='FUNCTION-INHIBITION-NEEDS'>/Fim/Defer</DEFERRING-FID-REF></DEFERRING-FID-REFS>"
            "<INHIBITING-FID-REF DEST='FUNCTION-INHIBITION-NEEDS'>/Fim/Inhibit</INHIBITING-FID-REF>"
            "<INHIBITING-SECONDARY-FID-REFS><INHIBITING-SECONDARY-FID-REF DEST='FUNCTION-INHIBITION-NEEDS'>/Fim/Secondary</INHIBITING-SECONDARY-FID-REF></INHIBITING-SECONDARY-FID-REFS>"
            "<PRESTORED-FREEZEFRAME-STORED-IN-NVM>true</PRESTORED-FREEZEFRAME-STORED-IN-NVM>"
            "<USES-MONITOR-DATA>true</USES-MONITOR-DATA>",
            root_tag="DIAGNOSTIC-EVENT-NEEDS",
        )
        needs = dependency.createDiagnosticEventNeeds("eventNeeds")
        parser.readDiagnosticEventNeeds(element, needs)
        assert len(needs.getDeferringFidRefs()) == 1
        assert needs.getDeferringFidRefs()[0].getValue() == "/Fim/Defer"
        assert needs.getInhibitingFidRef().getValue() == "/Fim/Inhibit"
        assert len(needs.getInhibitingSecondaryFidRefs()) == 1
        assert needs.getInhibitingSecondaryFidRefs()[0].getValue() == "/Fim/Secondary"
        assert needs.getPrestoredFreezeframeStoredInNvm().getValue() is True
        assert needs.getUsesMonitorData().getValue() is True

    def test_readDiagnosticEventInfoNeeds_sets_dtcKind(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip(
            "<SHORT-NAME>eventInfoNeeds</SHORT-NAME>" "<DTC-KIND>EMISSION-RELATED-DTC</DTC-KIND>" "<UDS-DTC-NUMBER>0x5678</UDS-DTC-NUMBER>",
            root_tag="DIAGNOSTIC-EVENT-INFO-NEEDS",
        )
        needs = dependency.createDiagnosticEventInfoNeeds("eventInfoNeeds")
        parser.readDiagnosticEventInfoNeeds(element, needs)
        assert needs.getDtcKind().getValue() == "EMISSION-RELATED-DTC"

    def test_readDiagnosticIoControlNeeds_sets_currentValueRef(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip(
            "<SHORT-NAME>ioNeeds</SHORT-NAME>"
            '<CURRENT-VALUE-REF DEST="DIAGNOSTIC-VALUE-NEEDS">/Needs/Value</CURRENT-VALUE-REF>'
            "<FREEZE-CURRENT-STATE-SUPPORTED>true</FREEZE-CURRENT-STATE-SUPPORTED>",
            root_tag="DIAGNOSTIC-IO-CONTROL-NEEDS",
        )
        needs = dependency.createDiagnosticIoControlNeeds("ioNeeds")
        parser.readDiagnosticIoControlNeeds(element, needs)
        assert needs.getCurrentValueRef().getValue() == "/Needs/Value"
        assert needs.getFreezeCurrentStateSupported().getValue() is True

    def test_readCryptoServiceNeeds_sets_maxKeyLength(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip(
            "<SHORT-NAME>cryptoNeeds</SHORT-NAME>" "<MAXIMUM-KEY-LENGTH>256</MAXIMUM-KEY-LENGTH>",
            root_tag="CRYPTO-SERVICE-NEEDS",
        )
        needs = dependency.createCryptoServiceNeeds("cryptoNeeds")
        parser.readCryptoServiceNeeds(element, needs)
        assert needs.getMaximumKeyLength().getValue() == 256

    def test_readEcuStateMgrUserNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>ecuStateNeeds</SHORT-NAME>", root_tag="ECU-STATE-MGR-USER-NEEDS")
        needs = dependency.createEcuStateMgrUserNeeds("ecuStateNeeds")
        parser.readEcuStateMgrUserNeeds(element, needs)
        assert needs.getShortName() == "ecuStateNeeds"

    def test_readDtcStatusChangeNotificationNeeds_sets_dtcFormatType(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip(
            "<SHORT-NAME>dtcNeeds</SHORT-NAME>" "<DTC-FORMAT-TYPE>OBD</DTC-FORMAT-TYPE>",
            root_tag="DTC-STATUS-CHANGE-NOTIFICATION-NEEDS",
        )
        needs = dependency.createDtcStatusChangeNotificationNeeds("dtcNeeds")
        parser.readDtcStatusChangeNotificationNeeds(element, needs)
        assert needs.getDtcFormatType().getValue() == "OBD"

    def test_readDiagnosticComponentNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticComponentNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>componentNeeds</SHORT-NAME>", root_tag="DIAGNOSTIC-COMPONENT-NEEDS")
        needs = dependency.createDiagnosticComponentNeeds("componentNeeds")
        assert isinstance(needs, DiagnosticComponentNeeds)
        parser.readDiagnosticComponentNeeds(element, needs)
        assert needs.getShortName() == "componentNeeds"

    def test_readDiagnosticUploadDownloadNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticUploadDownloadNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>uploadDownloadNeeds</SHORT-NAME>", root_tag="DIAGNOSTIC-UPLOAD-DOWNLOAD-NEEDS")
        needs = dependency.createDiagnosticUploadDownloadNeeds("uploadDownloadNeeds")
        assert isinstance(needs, DiagnosticUploadDownloadNeeds)
        parser.readDiagnosticUploadDownloadNeeds(element, needs)
        assert needs.getShortName() == "uploadDownloadNeeds"

    def test_readDiagnosticsCommunicationSecurityNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticsCommunicationSecurityNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>commSecNeeds</SHORT-NAME>", root_tag="DIAGNOSTICS-COMMUNICATION-SECURITY-NEEDS")
        needs = dependency.createDiagnosticsCommunicationSecurityNeeds("commSecNeeds")
        assert isinstance(needs, DiagnosticsCommunicationSecurityNeeds)
        parser.readDiagnosticsCommunicationSecurityNeeds(element, needs)
        assert needs.getShortName() == "commSecNeeds"

    def test_readFunctionInhibitionNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import FunctionInhibitionNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>fidNeeds</SHORT-NAME>", root_tag="FUNCTION-INHIBITION-NEEDS")
        needs = dependency.createFunctionInhibitionNeeds("fidNeeds")
        assert isinstance(needs, FunctionInhibitionNeeds)
        parser.readFunctionInhibitionNeeds(element, needs)
        assert needs.getShortName() == "fidNeeds"

    def test_readGlobalSupervisionNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import GlobalSupervisionNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>gsnNeeds</SHORT-NAME>", root_tag="GLOBAL-SUPERVISION-NEEDS")
        needs = dependency.createGlobalSupervisionNeeds("gsnNeeds")
        assert isinstance(needs, GlobalSupervisionNeeds)
        parser.readGlobalSupervisionNeeds(element, needs)
        assert needs.getShortName() == "gsnNeeds"

    def test_readHardwareTestNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import HardwareTestNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>htnNeeds</SHORT-NAME>", root_tag="HARDWARE-TEST-NEEDS")
        needs = dependency.createHardwareTestNeeds("htnNeeds")
        assert isinstance(needs, HardwareTestNeeds)
        parser.readHardwareTestNeeds(element, needs)
        assert needs.getShortName() == "htnNeeds"

    def test_readSupervisedEntityCheckpointNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import SupervisedEntityCheckpointNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>secnNeeds</SHORT-NAME>", root_tag="SUPERVISED-ENTITY-CHECKPOINT-NEEDS")
        needs = dependency.createSupervisedEntityCheckpointNeeds("secnNeeds")
        assert isinstance(needs, SupervisedEntityCheckpointNeeds)
        parser.readSupervisedEntityCheckpointNeeds(element, needs)
        assert needs.getShortName() == "secnNeeds"

    def test_readSyncTimeBaseMgrUserNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import SyncTimeBaseMgrUserNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>stbnNeeds</SHORT-NAME>", root_tag="SYNC-TIME-BASE-MGR-USER-NEEDS")
        needs = dependency.createSyncTimeBaseMgrUserNeeds("stbnNeeds")
        assert isinstance(needs, SyncTimeBaseMgrUserNeeds)
        parser.readSyncTimeBaseMgrUserNeeds(element, needs)
        assert needs.getShortName() == "stbnNeeds"

    def test_readCryptoKeyManagementNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import CryptoKeyManagementNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>ckmnNeeds</SHORT-NAME>", root_tag="CRYPTO-KEY-MANAGEMENT-NEEDS")
        needs = dependency.createCryptoKeyManagementNeeds("ckmnNeeds")
        assert isinstance(needs, CryptoKeyManagementNeeds)
        parser.readCryptoKeyManagementNeeds(element, needs)
        assert needs.getShortName() == "ckmnNeeds"

    def test_readCryptoServiceJobNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import CryptoServiceJobNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>csjnNeeds</SHORT-NAME>", root_tag="CRYPTO-SERVICE-JOB-NEEDS")
        needs = dependency.createCryptoServiceJobNeeds("csjnNeeds")
        assert isinstance(needs, CryptoServiceJobNeeds)
        parser.readCryptoServiceJobNeeds(element, needs)
        assert needs.getShortName() == "csjnNeeds"

    def test_readDiagnosticControlNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticControlNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>dcnNeeds</SHORT-NAME>", root_tag="DIAGNOSTIC-CONTROL-NEEDS")
        needs = dependency.createDiagnosticControlNeeds("dcnNeeds")
        assert isinstance(needs, DiagnosticControlNeeds)
        parser.readDiagnosticControlNeeds(element, needs)
        assert needs.getShortName() == "dcnNeeds"

    def test_readDiagnosticEventManagerNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticEventManagerNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>demnNeeds</SHORT-NAME>", root_tag="DIAGNOSTIC-EVENT-MANAGER-NEEDS")
        needs = dependency.createDiagnosticEventManagerNeeds("demnNeeds")
        assert isinstance(needs, DiagnosticEventManagerNeeds)
        parser.readDiagnosticEventManagerNeeds(element, needs)
        assert needs.getShortName() == "demnNeeds"

    def test_readDiagnosticRequestFileTransferNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DiagnosticRequestFileTransferNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>drfnNeeds</SHORT-NAME>", root_tag="DIAGNOSTIC-REQUEST-FILE-TRANSFER-NEEDS")
        needs = dependency.createDiagnosticRequestFileTransferNeeds("drfnNeeds")
        assert isinstance(needs, DiagnosticRequestFileTransferNeeds)
        parser.readDiagnosticRequestFileTransferNeeds(element, needs)
        assert needs.getShortName() == "drfnNeeds"

    def test_readDoIpActivationLineNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DoIpActivationLineNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>dalnNeeds</SHORT-NAME>", root_tag="DO-IP-ACTIVATION-LINE-NEEDS")
        needs = dependency.createDoIpActivationLineNeeds("dalnNeeds")
        assert isinstance(needs, DoIpActivationLineNeeds)
        parser.readDoIpActivationLineNeeds(element, needs)
        assert needs.getShortName() == "dalnNeeds"

    def test_readDoIpGidNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DoIpGidNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>dgnNeeds</SHORT-NAME>", root_tag="DO-IP-GID-NEEDS")
        needs = dependency.createDoIpGidNeeds("dgnNeeds")
        assert isinstance(needs, DoIpGidNeeds)
        parser.readDoIpGidNeeds(element, needs)
        assert needs.getShortName() == "dgnNeeds"

    def test_readDoIpGidSynchronizationNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DoIpGidSynchronizationNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>dgsnNeeds</SHORT-NAME>", root_tag="DO-IP-GID-SYNCHRONIZATION-NEEDS")
        needs = dependency.createDoIpGidSynchronizationNeeds("dgsnNeeds")
        assert isinstance(needs, DoIpGidSynchronizationNeeds)
        parser.readDoIpGidSynchronizationNeeds(element, needs)
        assert needs.getShortName() == "dgsnNeeds"

    def test_readDoIpPowerModeStatusNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import DoIpPowerModeStatusNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>dpmnNeeds</SHORT-NAME>", root_tag="DO-IP-POWER-MODE-STATUS-NEEDS")
        needs = dependency.createDoIpPowerModeStatusNeeds("dpmnNeeds")
        assert isinstance(needs, DoIpPowerModeStatusNeeds)
        parser.readDoIpPowerModeStatusNeeds(element, needs)
        assert needs.getShortName() == "dpmnNeeds"

    def test_readFurtherActionByteNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import FurtherActionByteNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>fbnNeeds</SHORT-NAME>", root_tag="FURTHER-ACTION-BYTE-NEEDS")
        needs = dependency.createFurtherActionByteNeeds("fbnNeeds")
        assert isinstance(needs, FurtherActionByteNeeds)
        parser.readFurtherActionByteNeeds(element, needs)
        assert needs.getShortName() == "fbnNeeds"

    def test_readIdsMgrCustomTimestampNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import IdsMgrCustomTimestampNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>imctnNeeds</SHORT-NAME>", root_tag="IDS-MGR-CUSTOM-TIMESTAMP-NEEDS")
        needs = dependency.createIdsMgrCustomTimestampNeeds("imctnNeeds")
        assert isinstance(needs, IdsMgrCustomTimestampNeeds)
        parser.readIdsMgrCustomTimestampNeeds(element, needs)
        assert needs.getShortName() == "imctnNeeds"

    def test_readJ1939DcmDm19Support_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import J1939DcmDm19Support

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>jdcm19Needs</SHORT-NAME>", root_tag="J-1939-DCM-DM-19-SUPPORT")
        needs = dependency.createJ1939DcmDm19Support("jdcm19Needs")
        assert isinstance(needs, J1939DcmDm19Support)
        parser.readJ1939DcmDm19Support(element, needs)
        assert needs.getShortName() == "jdcm19Needs"

    def test_readJ1939RmIncomingRequestServiceNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import J1939RmIncomingRequestServiceNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>jrmInNeeds</SHORT-NAME>", root_tag="J-1939-RM-INCOMING-REQUEST-SERVICE-NEEDS")
        needs = dependency.createJ1939RmIncomingRequestServiceNeeds("jrmInNeeds")
        assert isinstance(needs, J1939RmIncomingRequestServiceNeeds)
        parser.readJ1939RmIncomingRequestServiceNeeds(element, needs)
        assert needs.getShortName() == "jrmInNeeds"

    def test_readJ1939RmOutgoingRequestServiceNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import J1939RmOutgoingRequestServiceNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>jrmOutNeeds</SHORT-NAME>", root_tag="J-1939-RM-OUTGOING-REQUEST-SERVICE-NEEDS")
        needs = dependency.createJ1939RmOutgoingRequestServiceNeeds("jrmOutNeeds")
        assert isinstance(needs, J1939RmOutgoingRequestServiceNeeds)
        parser.readJ1939RmOutgoingRequestServiceNeeds(element, needs)
        assert needs.getShortName() == "jrmOutNeeds"

    def test_readV2xDataManagerNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import V2xDataManagerNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>v2xdmNeeds</SHORT-NAME>", root_tag="V-2-X-DATA-MANAGER-NEEDS")
        needs = dependency.createV2xDataManagerNeeds("v2xdmNeeds")
        assert isinstance(needs, V2xDataManagerNeeds)
        parser.readV2xDataManagerNeeds(element, needs)
        assert needs.getShortName() == "v2xdmNeeds"

    def test_readV2xFacUserNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import V2xFacUserNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>v2xfacNeeds</SHORT-NAME>", root_tag="V-2-X-FAC-USER-NEEDS")
        needs = dependency.createV2xFacUserNeeds("v2xfacNeeds")
        assert isinstance(needs, V2xFacUserNeeds)
        parser.readV2xFacUserNeeds(element, needs)
        assert needs.getShortName() == "v2xfacNeeds"

    def test_readV2xMUserNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import V2xMUserNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>v2xmNeeds</SHORT-NAME>", root_tag="V-2-X-M-USER-NEEDS")
        needs = dependency.createV2xMUserNeeds("v2xmNeeds")
        assert isinstance(needs, V2xMUserNeeds)
        parser.readV2xMUserNeeds(element, needs)
        assert needs.getShortName() == "v2xmNeeds"

    def test_readVendorSpecificServiceNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import VendorSpecificServiceNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>vendorNeeds</SHORT-NAME>", root_tag="VENDOR-SPECIFIC-SERVICE-NEEDS")
        needs = dependency.createVendorSpecificServiceNeeds("vendorNeeds")
        assert isinstance(needs, VendorSpecificServiceNeeds)
        parser.readVendorSpecificServiceNeeds(element, needs)
        assert needs.getShortName() == "vendorNeeds"

    def test_readWarningIndicatorRequestedBitNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import WarningIndicatorRequestedBitNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>warningNeeds</SHORT-NAME>", root_tag="WARNING-INDICATOR-REQUESTED-BIT-NEEDS")
        needs = dependency.createWarningIndicatorRequestedBitNeeds("warningNeeds")
        assert isinstance(needs, WarningIndicatorRequestedBitNeeds)
        parser.readWarningIndicatorRequestedBitNeeds(element, needs)
        assert needs.getShortName() == "warningNeeds"

    def test_readWarningIndicatorRequestedBitNeeds_diagnostic_capability_level(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip(
            "<SHORT-NAME>warningNeeds</SHORT-NAME>"
            "<AUDIENCES><AUDIENCE>DEVELOPMENT</AUDIENCE></AUDIENCES>"
            "<DIAG-REQUIREMENT>REQ-42</DIAG-REQUIREMENT>"
            "<SECURITY-ACCESS-LEVEL>2</SECURITY-ACCESS-LEVEL>",
            root_tag="WARNING-INDICATOR-REQUESTED-BIT-NEEDS",
        )
        needs = dependency.createWarningIndicatorRequestedBitNeeds("warningNeeds")
        parser.readWarningIndicatorRequestedBitNeeds(element, needs)
        assert [audience.getValue() for audience in needs.getAudiences()] == ["DEVELOPMENT"]
        assert needs.getDiagRequirement().getValue() == "REQ-42"
        assert needs.getSecurityAccessLevel().getValue() == 2

    def test_readDltUserNeeds_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SHORT-NAME>dltNeeds</SHORT-NAME>", root_tag="DLT-USER-NEEDS")
        needs = dependency.createDltUserNeeds("dltNeeds")
        parser.readDltUserNeeds(element, needs)
        assert needs.getShortName() == "dltNeeds"

    def test_readComMgrUserNeeds_sets_maxCommMode(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip(
            "<SHORT-NAME>comNeeds</SHORT-NAME>" "<MAX-COMM-MODE>FULL</MAX-COMM-MODE>",
            root_tag="COM-MGR-USER-NEEDS",
        )
        needs = dependency.createComMgrUserNeeds("comNeeds")
        parser.readComMgrUserNeeds(element, needs)
        assert needs.getMaxCommMode().getValue() == "FULL"

    def test_readDiagEventDebounceMonitorInternal_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        event_needs = dependency.createDiagnosticEventNeeds("eventNeeds")
        element = _snip("<SHORT-NAME>debounce</SHORT-NAME>", root_tag="DIAG-EVENT-DEBOUNCE-MONITOR-INTERNAL")
        monitor = event_needs.createDiagEventDebounceMonitorInternal("debounce")
        parser.readDiagEventDebounceMonitorInternal(element, monitor)
        assert monitor.getShortName() == "debounce"


# ==================== Runnable Entity Orchestrator ====================


class TestRunnableEntityOrchestrator:
    """Exercise readRunnableEntity full orchestrator and all variable access types."""

    def test_readRunnableEntity_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip("<SHORT-NAME>run</SHORT-NAME><SYMBOL>Run</SYMBOL>", root_tag="RUNNABLE-ENTITY")
        parser.readRunnableEntity(element, runnable)
        assert runnable.getSymbol().getValue() == "Run"

    def test_readRunnableEntity_with_dataReceivePointByArguments(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>" "<DATA-RECEIVE-POINT-BY-ARGUMENTS>" "<VARIABLE-ACCESS><SHORT-NAME>rp</SHORT-NAME></VARIABLE-ACCESS>" "</DATA-RECEIVE-POINT-BY-ARGUMENTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(runnable.getDataReceivePointByArguments()) == 1

    def test_readRunnableEntity_with_dataReceivePointByValues(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>" "<DATA-RECEIVE-POINT-BY-VALUES>" "<VARIABLE-ACCESS><SHORT-NAME>rpv</SHORT-NAME></VARIABLE-ACCESS>" "</DATA-RECEIVE-POINT-BY-VALUES>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(runnable.getDataReceivePointByValues()) == 1

    def test_readRunnableEntity_with_dataReadAccesses(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>" "<DATA-READ-ACCESSS>" "<VARIABLE-ACCESS><SHORT-NAME>ra</SHORT-NAME></VARIABLE-ACCESS>" "</DATA-READ-ACCESSS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(runnable.getDataReadAccesses()) == 1

    def test_readRunnableEntity_with_dataWriteAccesses(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>" "<DATA-WRITE-ACCESSS>" "<VARIABLE-ACCESS><SHORT-NAME>wa</SHORT-NAME></VARIABLE-ACCESS>" "</DATA-WRITE-ACCESSS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(runnable.getDataWriteAccesses()) == 1

    def test_readRunnableEntity_with_dataSendPoints(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>" "<DATA-SEND-POINTS>" "<VARIABLE-ACCESS><SHORT-NAME>sp</SHORT-NAME></VARIABLE-ACCESS>" "</DATA-SEND-POINTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(runnable.getDataSendPoints()) == 1

    def test_readRunnableEntity_with_writtenLocalVariables(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>" "<WRITTEN-LOCAL-VARIABLES>" "<VARIABLE-ACCESS><SHORT-NAME>wlv</SHORT-NAME></VARIABLE-ACCESS>" "</WRITTEN-LOCAL-VARIABLES>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(runnable.getWrittenLocalVariables()) == 1

    def test_readRunnableEntity_with_wait_points(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>"
            "<WAIT-POINTS>"
            "<WAIT-POINT>"
            "<SHORT-NAME>wp1</SHORT-NAME>"
            "<TIMEOUT>5.0</TIMEOUT>"
            "<TRIGGER-REF DEST='DATA-RECEIVED-EVENT'>/pkg/Event</TRIGGER-REF>"
            "</WAIT-POINT>"
            "</WAIT-POINTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        points = runnable.getWaitPoints()
        assert len(points) == 1
        assert points[0].getShortName() == "wp1"
        assert points[0].getTimeout() is not None
        assert points[0].getTimeout().getValue() == 5.0
        assert points[0].getTriggerRef().getValue() == "/pkg/Event"

    def test_readRunnableEntity_with_readLocalVariables(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>" "<READ-LOCAL-VARIABLES>" "<VARIABLE-ACCESS><SHORT-NAME>rlv</SHORT-NAME></VARIABLE-ACCESS>" "</READ-LOCAL-VARIABLES>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(runnable.getReadLocalVariables()) == 1

    def test_readRunnableEntity_with_synchronousServerCallPoint(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>"
            "<SERVER-CALL-POINTS>"
            "<SYNCHRONOUS-SERVER-CALL-POINT>"
            "<SHORT-NAME>scp</SHORT-NAME>"
            "<TIMEOUT>1.0</TIMEOUT>"
            "</SYNCHRONOUS-SERVER-CALL-POINT>"
            "</SERVER-CALL-POINTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(runnable.getSynchronousServerCallPoint()) == 1

    def test_readRunnableEntity_with_asynchronousServerCallPoint(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>"
            "<SERVER-CALL-POINTS>"
            "<ASYNCHRONOUS-SERVER-CALL-POINT>"
            "<SHORT-NAME>acp</SHORT-NAME>"
            "<TIMEOUT>1.0</TIMEOUT>"
            "</ASYNCHRONOUS-SERVER-CALL-POINT>"
            "</SERVER-CALL-POINTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(runnable.getAsynchronousServerCallPoint()) == 1

    def test_readRunnableEntity_with_internalTriggeringPoints(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>" "<INTERNAL-TRIGGERING-POINTS>" "<INTERNAL-TRIGGERING-POINT><SHORT-NAME>itp</SHORT-NAME></INTERNAL-TRIGGERING-POINT>" "</INTERNAL-TRIGGERING-POINTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(list(runnable.getInternalTriggeringPoints())) == 1

    def test_readRunnableEntity_with_internalTriggeringPoint_swImplPolicy(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwImplPolicyEnum

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>"
            "<INTERNAL-TRIGGERING-POINTS>"
            "<INTERNAL-TRIGGERING-POINT><SHORT-NAME>itp</SHORT-NAME><SW-IMPL-POLICY>QUEUED</SW-IMPL-POLICY></INTERNAL-TRIGGERING-POINT>"
            "</INTERNAL-TRIGGERING-POINTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        points = list(runnable.getInternalTriggeringPoints())
        assert len(points) == 1
        policy = points[0].getSwImplPolicy()
        assert isinstance(policy, SwImplPolicyEnum)
        assert policy.getValue() == "QUEUED"

    def test_readRunnableEntity_with_modeAccessPoints(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>" "<MODE-ACCESS-POINTS>" "<MODE-ACCESS-POINT></MODE-ACCESS-POINT>" "</MODE-ACCESS-POINTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(runnable.getModeAccessPoints()) == 1

    def test_readRunnableEntityModeAccessPoints_with_ident(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.RPTScenario import ModeAccessPointIdent

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>"
            "<MODE-ACCESS-POINTS>"
            "<MODE-ACCESS-POINT>"
            "<IDENT><SHORT-NAME>map_ident</SHORT-NAME></IDENT>"
            "<MODE-GROUP-IREF></MODE-GROUP-IREF>"
            "</MODE-ACCESS-POINT>"
            "</MODE-ACCESS-POINTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        points = runnable.getModeAccessPoints()
        assert len(points) == 1
        ident = points[0].getIdent()
        assert ident is not None
        assert isinstance(ident, ModeAccessPointIdent)
        assert ident.getShortName() == "map_ident"

    def test_readRunnableEntityModeAccessPoints_round_trip(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.RPTScenario import ModeAccessPointIdent
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ModeDeclarationGroup import ModeAccessPoint
        from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        point = ModeAccessPoint()
        point.createIdent("map_ident")
        runnable.addModeAccessPoint(point)

        namespace = "http://autosar.org/schema/r4.0"
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeRunnableEntityModeAccessPoints(parent, runnable)
        inner = ET.tostring(parent).decode("utf-8")
        container = ET.fromstring(f"<RUNNABLE-ENTITY xmlns='{namespace}'>{inner}</RUNNABLE-ENTITY>")
        element = container[0]

        recovered = behavior.createRunnableEntity("recovered")
        parser.readRunnableEntityModeAccessPoints(element, recovered)
        points = recovered.getModeAccessPoints()
        assert len(points) == 1
        ident = points[0].getIdent()
        assert ident is not None
        assert isinstance(ident, ModeAccessPointIdent)
        assert ident.getShortName() == "map_ident"

    def test_readRunnableEntityModeAccessPoints_with_mode_group_iref(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import PModeGroupInAtomicSwcInstanceRef, RModeGroupInAtomicSWCInstanceRef

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>"
            "<MODE-ACCESS-POINTS>"
            "<MODE-ACCESS-POINT>"
            "<MODE-GROUP-IREF>"
            "<R-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF>"
            '<CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/swc/rp</CONTEXT-R-PORT-REF>'
            '<TARGET-MODE-GROUP-REF DEST="MODE-DECLARATION-GROUP-PROTOTYPE">/mg/entry</TARGET-MODE-GROUP-REF>'
            "</R-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF>"
            "</MODE-GROUP-IREF>"
            "</MODE-ACCESS-POINT>"
            "<MODE-ACCESS-POINT>"
            "<MODE-GROUP-IREF>"
            "<P-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF>"
            '<CONTEXT-P-PORT-REF DEST="P-PORT-PROTOTYPE">/swc/pp</CONTEXT-P-PORT-REF>'
            '<TARGET-MODE-GROUP-REF DEST="MODE-DECLARATION-GROUP-PROTOTYPE">/mg/exit</TARGET-MODE-GROUP-REF>'
            "</P-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF>"
            "</MODE-GROUP-IREF>"
            "</MODE-ACCESS-POINT>"
            "</MODE-ACCESS-POINTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        points = runnable.getModeAccessPoints()
        assert len(points) == 2

        r_iref = points[0].getModeGroupIRef()
        assert isinstance(r_iref, RModeGroupInAtomicSWCInstanceRef)
        assert r_iref.getContextRPortRef().getValue() == "/swc/rp"
        assert r_iref.getContextRPortRef().getDest() == "R-PORT-PROTOTYPE"
        assert r_iref.getTargetModeGroupRef().getValue() == "/mg/entry"

        p_iref = points[1].getModeGroupIRef()
        assert isinstance(p_iref, PModeGroupInAtomicSwcInstanceRef)
        assert p_iref.getContextPPortRef().getValue() == "/swc/pp"
        assert p_iref.getTargetModeGroupRef().getValue() == "/mg/exit"

    def test_readRunnableEntityModeAccessPoints_round_trip_populated(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import RModeGroupInAtomicSWCInstanceRef
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ModeDeclarationGroup import ModeAccessPoint
        from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        point = ModeAccessPoint()
        point.createIdent("map_ident")
        iref = RModeGroupInAtomicSWCInstanceRef()
        context_ref = RefType()
        context_ref.setValue("/swc/rp")
        context_ref.setDest("R-PORT-PROTOTYPE")
        iref.setContextRPortRef(context_ref)
        target_ref = RefType()
        target_ref.setValue("/mg/entry")
        target_ref.setDest("MODE-DECLARATION-GROUP-PROTOTYPE")
        iref.setTargetModeGroupRef(target_ref)
        point.setModeGroupIRef(iref)
        runnable.addModeAccessPoint(point)

        namespace = "http://autosar.org/schema/r4.0"
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeRunnableEntityModeAccessPoints(parent, runnable)
        inner = ET.tostring(parent).decode("utf-8")
        container = ET.fromstring(f"<RUNNABLE-ENTITY xmlns='{namespace}'>{inner}</RUNNABLE-ENTITY>")
        element = container[0]

        recovered = behavior.createRunnableEntity("recovered")
        parser.readRunnableEntityModeAccessPoints(element, recovered)
        points = recovered.getModeAccessPoints()
        assert len(points) == 1
        recovered_point = points[0]
        assert recovered_point.getIdent() is not None
        assert recovered_point.getIdent().getShortName() == "map_ident"
        recovered_iref = recovered_point.getModeGroupIRef()
        assert isinstance(recovered_iref, RModeGroupInAtomicSWCInstanceRef)
        assert recovered_iref.getContextRPortRef().getValue() == "/swc/rp"
        assert recovered_iref.getContextRPortRef().getDest() == "R-PORT-PROTOTYPE"
        assert recovered_iref.getTargetModeGroupRef().getValue() == "/mg/entry"
        assert recovered_iref.getTargetModeGroupRef().getDest() == "MODE-DECLARATION-GROUP-PROTOTYPE"

    def test_readRunnableEntity_with_modeSwitchPoints(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>" "<MODE-SWITCH-POINTS>" "<MODE-SWITCH-POINT><SHORT-NAME>msp</SHORT-NAME></MODE-SWITCH-POINT>" "</MODE-SWITCH-POINTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(runnable.getModeSwitchPoints()) == 1

    def test_readRunnableEntityModeSwitchPoints_with_mode_group_iref(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import PModeGroupInAtomicSwcInstanceRef

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>"
            "<MODE-SWITCH-POINTS>"
            "<MODE-SWITCH-POINT>"
            "<SHORT-NAME>msp</SHORT-NAME>"
            "<MODE-GROUP-IREF>"
            '<CONTEXT-P-PORT-REF DEST="P-PORT-PROTOTYPE">/swc/pp</CONTEXT-P-PORT-REF>'
            '<TARGET-MODE-GROUP-REF DEST="MODE-DECLARATION-GROUP-PROTOTYPE">/mg/exit</TARGET-MODE-GROUP-REF>'
            "</MODE-GROUP-IREF>"
            "</MODE-SWITCH-POINT>"
            "</MODE-SWITCH-POINTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        points = runnable.getModeSwitchPoints()
        assert len(points) == 1

        iref = points[0].getModeGroupIRef()
        assert isinstance(iref, PModeGroupInAtomicSwcInstanceRef)
        assert iref.getContextPPortRef().getValue() == "/swc/pp"
        assert iref.getContextPPortRef().getDest() == "P-PORT-PROTOTYPE"
        assert iref.getTargetModeGroupRef().getValue() == "/mg/exit"
        assert iref.getTargetModeGroupRef().getDest() == "MODE-DECLARATION-GROUP-PROTOTYPE"

    def test_readRunnableEntityModeSwitchPoints_round_trip_populated(self, parser):
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType, String
        from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components.InstanceRefs import PModeGroupInAtomicSwcInstanceRef
        from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        point = runnable.createModeSwitchPoint("msp")
        uuid = String()
        uuid.setValue("DCE:0123-4567")
        point.setUuid(uuid)
        point.setCategory("MSP")
        iref = PModeGroupInAtomicSwcInstanceRef()
        context_ref = RefType()
        context_ref.setValue("/swc/pp")
        context_ref.setDest("P-PORT-PROTOTYPE")
        iref.setContextPPortRef(context_ref)
        target_ref = RefType()
        target_ref.setValue("/mg/exit")
        target_ref.setDest("MODE-DECLARATION-GROUP-PROTOTYPE")
        iref.setTargetModeGroupRef(target_ref)
        point.setModeGroupIRef(iref)

        namespace = "http://autosar.org/schema/r4.0"
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeRunnableEntityModeSwitchPoints(parent, runnable)
        inner = ET.tostring(parent).decode("utf-8")
        container = ET.fromstring(f"<RUNNABLE-ENTITY xmlns='{namespace}'>{inner}</RUNNABLE-ENTITY>")
        element = container[0]

        recovered = behavior.createRunnableEntity("recovered")
        parser.readRunnableEntityModeSwitchPoints(element, recovered)
        points = recovered.getModeSwitchPoints()
        assert len(points) == 1
        recovered_point = points[0]
        assert recovered_point.getShortName() == "msp"
        assert recovered_point.getUuid().getValue() == "DCE:0123-4567"
        assert recovered_point.getCategory().getValue() == "MSP"
        recovered_iref = recovered_point.getModeGroupIRef()
        assert isinstance(recovered_iref, PModeGroupInAtomicSwcInstanceRef)
        assert recovered_iref.getContextPPortRef().getValue() == "/swc/pp"
        assert recovered_iref.getContextPPortRef().getDest() == "P-PORT-PROTOTYPE"
        assert recovered_iref.getTargetModeGroupRef().getValue() == "/mg/exit"
        assert recovered_iref.getTargetModeGroupRef().getDest() == "MODE-DECLARATION-GROUP-PROTOTYPE"

    def test_readRunnableEntity_with_parameterAccesses(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>" "<PARAMETER-ACCESSS>" "<PARAMETER-ACCESS><SHORT-NAME>pa</SHORT-NAME></PARAMETER-ACCESS>" "</PARAMETER-ACCESSS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(runnable.getParameterAccesses()) == 1

    def test_readRunnableEntity_with_arguments(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>" "<ARGUMENTS>" "<RUNNABLE-ENTITY-ARGUMENT><SYMBOL>arg1</SYMBOL></RUNNABLE-ENTITY-ARGUMENT>" "</ARGUMENTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(runnable.getArguments()) == 1

    def test_readRunnableEntity_with_parameterAccess_full(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>"
            "<PARAMETER-ACCESSS>"
            "<PARAMETER-ACCESS><SHORT-NAME>pa</SHORT-NAME>"
            "<ACCESSED-PARAMETER><LOCAL-PARAMETER-REF DEST='PARAMETER-DATA-PROTOTYPE'>/Prm</LOCAL-PARAMETER-REF></ACCESSED-PARAMETER>"
            "<SW-DATA-DEF-PROPS><SW-DATA-DEF-PROPS-VARIANTS><SW-DATA-DEF-PROPS-CONDITIONAL>"
            "<SW-CALIBRATION-ACCESS>NOT-ACCESSIBLE</SW-CALIBRATION-ACCESS>"
            "</SW-DATA-DEF-PROPS-CONDITIONAL></SW-DATA-DEF-PROPS-VARIANTS></SW-DATA-DEF-PROPS>"
            "</PARAMETER-ACCESS>"
            "</PARAMETER-ACCESSS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        accesses = runnable.getParameterAccesses()
        assert len(accesses) == 1
        access = accesses[0]
        assert access.getShortName() == "pa"
        assert access.getAccessedParameter() is not None
        assert access.getAccessedParameter().getLocalParameterRef().getValue() == "/Prm"
        assert access.getAccessedParameter().getLocalParameterRef().getDest() == "PARAMETER-DATA-PROTOTYPE"
        assert access.getSwDataDefProps() is not None
        assert access.getSwDataDefProps().getSwCalibrationAccess().getValue() == "NOT-ACCESSIBLE"

    def test_readRunnableEntity_with_dataReadAccess_full(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>"
            "<DATA-READ-ACCESSS>"
            "<VARIABLE-ACCESS><SHORT-NAME>ra</SHORT-NAME>"
            "<ACCESSED-VARIABLE>"
            "<AUTOSAR-VARIABLE-IREF>"
            "<PORT-PROTOTYPE-REF DEST='R-PORT-PROTOTYPE'>/pp</PORT-PROTOTYPE-REF>"
            "<TARGET-DATA-PROTOTYPE-REF DEST='VARIABLE-DATA-PROTOTYPE'>/Var</TARGET-DATA-PROTOTYPE-REF>"
            "</AUTOSAR-VARIABLE-IREF>"
            "</ACCESSED-VARIABLE>"
            "<SCOPE>COMMUNICATION-INTRA-PARTITION</SCOPE>"
            "</VARIABLE-ACCESS>"
            "</DATA-READ-ACCESSS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        accesses = runnable.getDataReadAccesses()
        assert len(accesses) == 1
        access = accesses[0]
        assert access.getShortName() == "ra"
        assert access.getAccessedVariable() is not None
        iref = access.getAccessedVariable().getAutosarVariableIRef()
        assert iref.getPortPrototypeRef().getValue() == "/pp"
        assert iref.getTargetDataPrototypeRef().getValue() == "/Var"
        assert access.getScope() is not None
        assert access.getScope().getValue() == "COMMUNICATION-INTRA-PARTITION"

    def test_readRunnableEntity_with_asynchronousServerCallResultPoints(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>"
            "<ASYNCHRONOUS-SERVER-CALL-RESULT-POINTS>"
            "<ASYNCHRONOUS-SERVER-CALL-RESULT-POINT>"
            "<SHORT-NAME>asrp</SHORT-NAME>"
            "<ASYNCHRONOUS-SERVER-CALL-POINT-REF DEST='ASYNCHRONOUS-SERVER-CALL-POINT'>/points/acp</ASYNCHRONOUS-SERVER-CALL-POINT-REF>"
            "</ASYNCHRONOUS-SERVER-CALL-RESULT-POINT>"
            "</ASYNCHRONOUS-SERVER-CALL-RESULT-POINTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert len(runnable.getAsynchronousServerCallResultPoints()) == 1
        result_point = runnable.getAsynchronousServerCallResultPoints()[0]
        assert result_point.getAsynchronousServerCallPointRef().getValue() == "/points/acp"
        assert result_point.getAsynchronousServerCallPointRef().getDest() == "ASYNCHRONOUS-SERVER-CALL-POINT"

    def test_readRunnableEntity_with_canBeInvokedConcurrently(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SHORT-NAME>run</SHORT-NAME>" "<CAN-BE-INVOKED-CONCURRENTLY>true</CAN-BE-INVOKED-CONCURRENTLY>",
            root_tag="RUNNABLE-ENTITY",
        )
        parser.readRunnableEntity(element, runnable)
        assert runnable.getCanBeInvokedConcurrently().getValue() is True


# ==================== RTE Event Handlers ====================


class TestRteEventHandlers:
    """Exercise all RTE event types."""

    def test_readTimingEvent_full(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createTimingEvent("te")
        element = _snip(
            "<SHORT-NAME>te</SHORT-NAME>" "<PERIOD>0.1</PERIOD>" "<OFFSET>0.05</OFFSET>",
            root_tag="TIMING-EVENT",
        )
        parser.readTimingEvent(element, event)
        assert event.getPeriod().getValue() == 0.1
        assert event.getOffset().getValue() == 0.05

    def test_readTimingEvent_activation_reason_representation(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createTimingEvent("te")
        element = _snip(
            "<SHORT-NAME>te</SHORT-NAME>" "<ACTIVATION-REASON-REPRESENTATION-REF DEST='EXECUTABLE-ENTITY-ACTIVATION-REASON'>/ar</ACTIVATION-REASON-REPRESENTATION-REF>",
            root_tag="TIMING-EVENT",
        )
        parser.readTimingEvent(element, event)
        assert event.activationReasonRepresentationRef is not None
        assert event.activationReasonRepresentationRef.getValue() == "/ar"

    def test_readOperationInvokedEvent_full(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createOperationInvokedEvent("oe")
        element = _snip(
            "<SHORT-NAME>oe</SHORT-NAME>"
            "<OPERATION-IREF>"
            "<CONTEXT-P-PORT-REF DEST='P-PORT-PROTOTYPE'>/port</CONTEXT-P-PORT-REF>"
            "<TARGET-PROVIDED-OPERATION-REF DEST='CLIENT-SERVER-OPERATION'>/op</TARGET-PROVIDED-OPERATION-REF>"
            "</OPERATION-IREF>",
            root_tag="OPERATION-INVOKED-EVENT",
        )
        parser.readOperationInvokedEvent(element, event)
        assert event.getOperationIRef() is not None

    def test_readDataReceivedEvent_full(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createDataReceivedEvent("dre")
        element = _snip(
            "<SHORT-NAME>dre</SHORT-NAME>"
            "<DATA-IREF>"
            "<CONTEXT-R-PORT-REF DEST='R-PORT-PROTOTYPE'>/rport</CONTEXT-R-PORT-REF>"
            "<TARGET-DATA-ELEMENT-REF DEST='VARIABLE-DATA-PROTOTYPE'>/data</TARGET-DATA-ELEMENT-REF>"
            "</DATA-IREF>",
            root_tag="DATA-RECEIVED-EVENT",
        )
        parser.readDataReceivedEvent(element, event)
        assert event.getDataIRef() is not None
        assert event.getDataIRef().getContextRPortRef().getValue() == "/rport"
        assert event.getDataIRef().getContextRPortRef().getDest() == "R-PORT-PROTOTYPE"
        assert event.getDataIRef().getTargetDataElementRef().getValue() == "/data"
        assert event.getDataIRef().getTargetDataElementRef().getDest() == "VARIABLE-DATA-PROTOTYPE"

    def test_readDataReceiveErrorEvent_full(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createDataReceiveErrorEvent("dree")
        element = _snip(
            "<SHORT-NAME>dree</SHORT-NAME>"
            "<DATA-IREF>"
            "<CONTEXT-R-PORT-REF DEST='R-PORT-PROTOTYPE'>/rport</CONTEXT-R-PORT-REF>"
            "<TARGET-DATA-ELEMENT-REF DEST='VARIABLE-DATA-PROTOTYPE'>/data</TARGET-DATA-ELEMENT-REF>"
            "</DATA-IREF>",
            root_tag="DATA-RECEIVE-ERROR-EVENT",
        )
        parser.readDataReceiveErrorEvent(element, event)
        assert event.getDataIRef() is not None
        assert event.getDataIRef().getContextRPortRef().getValue() == "/rport"
        assert event.getDataIRef().getContextRPortRef().getDest() == "R-PORT-PROTOTYPE"
        assert event.getDataIRef().getTargetDataElementRef().getValue() == "/data"
        assert event.getDataIRef().getTargetDataElementRef().getDest() == "VARIABLE-DATA-PROTOTYPE"

    def test_readSwcModeSwitchEvent_full(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createSwcModeSwitchEvent("mse")
        element = _snip(
            "<SHORT-NAME>mse</SHORT-NAME>"
            "<ACTIVATION>ON-ENTRY</ACTIVATION>"
            "<MODE-IREFS>"
            "<MODE-IREF>"
            "<CONTEXT-PORT-REF DEST='R-PORT-PROTOTYPE'>/port</CONTEXT-PORT-REF>"
            "</MODE-IREF>"
            "</MODE-IREFS>",
            root_tag="SWC-MODE-SWITCH-EVENT",
        )
        parser.readSwcModeSwitchEvent(element, event)
        assert event.getActivation().getValue() == "ON-ENTRY"
        assert len(event.getModeIRefs()) == 1
        mode_iref = event.getModeIRefs()[0]
        assert mode_iref.getContextPortRef().getValue() == "/port"

    def test_readSwcModeSwitchEvent_empty_irefs(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createSwcModeSwitchEvent("mse")
        element = _snip(
            "<SHORT-NAME>mse</SHORT-NAME>" "<ACTIVATION>ON-EXIT</ACTIVATION>",
            root_tag="SWC-MODE-SWITCH-EVENT",
        )
        parser.readSwcModeSwitchEvent(element, event)
        assert event.getActivation().getValue() == "ON-EXIT"
        assert event.getModeIRefs() == []

    def test_readInternalTriggerOccurredEvent_full(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createInternalTriggerOccurredEvent("ito")
        element = _snip(
            "<SHORT-NAME>ito</SHORT-NAME>" "<EVENT-SOURCE-REF DEST='INTERNAL-TRIGGERING-POINT'>/itp</EVENT-SOURCE-REF>",
            root_tag="INTERNAL-TRIGGER-OCCURRED-EVENT",
        )
        parser.readInternalTriggerOccurredEvent(element, event)
        assert event.getEventSourceRef().getValue() == "/itp"

    def test_readInitEvent_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createInitEvent("ie")
        element = _snip("<SHORT-NAME>ie</SHORT-NAME>", root_tag="INIT-EVENT")
        parser.readInitEvent(element, event)
        assert event.getShortName() == "ie"

    def test_readAsynchronousServerCallReturnsEvent_full(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createAsynchronousServerCallReturnsEvent("ascr")
        element = _snip(
            "<SHORT-NAME>ascr</SHORT-NAME>" "<EVENT-SOURCE-REF DEST='ASYNCHRONOUS-SERVER-CALL-RESULT-POINT'>/acp</EVENT-SOURCE-REF>",
            root_tag="ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT",
        )
        parser.readAsynchronousServerCallReturnsEvent(element, event)
        assert event.getEventSourceRef().getValue() == "/acp"
        assert event.getEventSourceRef().getDest() == "ASYNCHRONOUS-SERVER-CALL-RESULT-POINT"

    def test_readModeSwitchedAckEvent_full(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createModeSwitchedAckEvent("msa")
        element = _snip(
            "<SHORT-NAME>msa</SHORT-NAME>" "<EVENT-SOURCE-REF DEST='MODE-SWITCH-POINT'>/msp</EVENT-SOURCE-REF>",
            root_tag="MODE-SWITCHED-ACK-EVENT",
        )
        parser.readModeSwitchedAckEvent(element, event)
        assert event.getEventSourceRef().getValue() == "/msp"

    def test_readBackgroundEvent_minimal(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createBackgroundEvent("be")
        element = _snip("<SHORT-NAME>BE</SHORT-NAME>", root_tag="BACKGROUND-EVENT")
        parser.readBackgroundEvent(element, event)
        assert event.getShortName() == "be"
        assert event.getDisabledModeIRefs() == []
        assert event.getStartOnEventRef() is None

    def test_readBackgroundEvent_inherited_rte_fields(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createBackgroundEvent("be")
        element = _snip(
            "<SHORT-NAME>BE</SHORT-NAME><START-ON-EVENT-REF DEST='RUNNABLE-ENTITY'>/runnable</START-ON-EVENT-REF>",
            root_tag="BACKGROUND-EVENT",
        )
        parser.readBackgroundEvent(element, event)
        assert event.getStartOnEventRef().getValue() == "/runnable"
        assert event.getStartOnEventRef().getDest() == "RUNNABLE-ENTITY"

    def test_readDataSendCompletedEvent_full(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createDataSendCompletedEvent("dsc")
        element = _snip(
            "<SHORT-NAME>dsc</SHORT-NAME>" "<EVENT-SOURCE-REF DEST='VARIABLE-ACCESS'>/va</EVENT-SOURCE-REF>",
            root_tag="DATA-SEND-COMPLETED-EVENT",
        )
        parser.readDataSendCompletedEvent(element, event)
        assert event.getEventSourceRef().getValue() == "/va"
        assert event.getEventSourceRef().getDest() == "VARIABLE-ACCESS"

    def test_readDataWriteCompletedEvent_full(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        event = behavior.createDataWriteCompletedEvent("dwc")
        element = _snip(
            "<SHORT-NAME>dwc</SHORT-NAME>" "<EVENT-SOURCE-REF DEST='VARIABLE-ACCESS'>/va</EVENT-SOURCE-REF>",
            root_tag="DATA-WRITE-COMPLETED-EVENT",
        )
        parser.readDataWriteCompletedEvent(element, event)
        assert event.getEventSourceRef().getValue() == "/va"
        assert event.getEventSourceRef().getDest() == "VARIABLE-ACCESS"

    def test_readSwcInternalBehaviorEvents_data_write_completed_dispatch(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            """
            <EVENTS>
                <DATA-WRITE-COMPLETED-EVENT>
                    <SHORT-NAME>dwc</SHORT-NAME>
                    <EVENT-SOURCE-REF DEST='VARIABLE-ACCESS'>/va</EVENT-SOURCE-REF>
                </DATA-WRITE-COMPLETED-EVENT>
            </EVENTS>
            """,
        )
        parser.readSwcInternalBehaviorEvents(element, behavior)
        events = behavior.getRteEvents()
        assert len(events) == 1
        assert events[0].getShortName() == "dwc"
        assert events[0].getEventSourceRef().getValue() == "/va"


# ==================== SwComponentType Deep Handlers ====================


class TestSwComponentTypeDeepHandlers:
    """Exercise port groups, com specs, composition orchestrators."""

    def test_readSwComponentTypePortGroups_creates_group(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        element = _snip(
            "<PORT-GROUPS>" "<PORT-GROUP><SHORT-NAME>pg</SHORT-NAME></PORT-GROUP>" "</PORT-GROUPS>",
            root_tag="APPLICATION-SW-COMPONENT-TYPE",
        )
        parser.readSwComponentTypePortGroups(element, swc)
        assert len(swc.getPortGroups()) == 1

    def test_readPortGroupInnerGroupIRefs_adds_ref(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        port_group = swc.createPortGroup("pg")
        element = _snip(
            "<INNER-GROUP-IREFS>" "<INNER-GROUP-IREF>" "<TARGET-REF DEST='PORT-GROUP'>/pg2</TARGET-REF>" "</INNER-GROUP-IREF>" "</INNER-GROUP-IREFS>",
            root_tag="PORT-GROUP",
        )
        parser.readPortGroupInnerGroupIRefs(element, port_group)
        assert len(port_group.getInnerGroupIRefs()) == 1

    def test_readPortGroupOuterPortRefs_adds_ref(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        port_group = swc.createPortGroup("pg")
        element = _snip(
            "<OUTER-PORTS>" "<PORT-PROTOTYPE-REF-CONDITIONAL>" "<PORT-PROTOTYPE-REF DEST='P-PORT-PROTOTYPE'>/port</PORT-PROTOTYPE-REF>" "</PORT-PROTOTYPE-REF-CONDITIONAL>" "</OUTER-PORTS>",
            root_tag="PORT-GROUP",
        )
        parser.readPortGroupOuterPortRefs(element, port_group)
        assert len(port_group.getOuterPortRefs()) == 1

    def test_readPPortPrototype_with_providedComSpecs(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        port = swc.createPPortPrototype("pport")
        element = _snip(
            "<SHORT-NAME>pport</SHORT-NAME>"
            "<PROVIDED-COM-SPECS>"
            "<NONQUEUED-SENDER-COM-SPEC>"
            "<DATA-ELEMENT-REF DEST='VARIABLE-DATA-PROTOTYPE'>/data</DATA-ELEMENT-REF>"
            "</NONQUEUED-SENDER-COM-SPEC>"
            "</PROVIDED-COM-SPECS>",
            root_tag="P-PORT-PROTOTYPE",
        )
        parser.readPPortPrototype(element, port)
        assert len(port.getProvidedComSpecs()) == 1

    def test_readRPortPrototype_with_requiredComSpecs(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        port = swc.createRPortPrototype("rport")
        element = _snip(
            "<SHORT-NAME>rport</SHORT-NAME>"
            "<REQUIRED-COM-SPECS>"
            "<NONQUEUED-RECEIVER-COM-SPEC>"
            "<DATA-ELEMENT-REF DEST='VARIABLE-DATA-PROTOTYPE'>/data</DATA-ELEMENT-REF>"
            "</NONQUEUED-RECEIVER-COM-SPEC>"
            "</REQUIRED-COM-SPECS>",
            root_tag="R-PORT-PROTOTYPE",
        )
        parser.readRPortPrototype(element, port)
        assert len(port.getRequiredComSpecs()) == 1

    def test_readCompositionSwComponentTypeComponents_creates(self, parser):

        comp = CompositionSwComponentType(parent=_autosar_root(), short_name="comp")
        element = _snip(
            "<COMPONENTS>" "<SW-COMPONENT-PROTOTYPE><SHORT-NAME>proto</SHORT-NAME></SW-COMPONENT-PROTOTYPE>" "</COMPONENTS>",
            root_tag="COMPOSITION-SW-COMPONENT-TYPE",
        )
        parser.readCompositionSwComponentTypeComponents(element, comp)
        assert len(comp.getComponents()) == 1

    def test_readCompositionSwComponentType_physical_dimension_mapping_ref(self, parser):
        comp = CompositionSwComponentType(parent=_autosar_root(), short_name="comp")
        element = _snip(
            "<PHYSICAL-DIMENSION-MAPPING-REF DEST='PHYSICAL-DIMENSION-MAPPING-SET'>/mapping</PHYSICAL-DIMENSION-MAPPING-REF>",
            root_tag="COMPOSITION-SW-COMPONENT-TYPE",
        )
        parser.readCompositionSwComponentType(element, comp)
        assert comp.getPhysicalDimensionMappingRef().getValue() == "/mapping"

    def test_readCompositionSwComponentTypeSwConnectors_assembly(self, parser):

        comp = CompositionSwComponentType(parent=_autosar_root(), short_name="comp")
        element = _snip(
            "<CONNECTORS>" "<ASSEMBLY-SW-CONNECTOR><SHORT-NAME>conn</SHORT-NAME></ASSEMBLY-SW-CONNECTOR>" "</CONNECTORS>",
            root_tag="COMPOSITION-SW-COMPONENT-TYPE",
        )
        parser.readCompositionSwComponentTypeSwConnectors(element, comp)
        assert len(comp.getAssemblySwConnectors()) == 1

    def test_readCompositionSwComponentTypeSwConnectors_delegation(self, parser):

        comp = CompositionSwComponentType(parent=_autosar_root(), short_name="comp")
        element = _snip(
            "<CONNECTORS>"
            "<DELEGATION-SW-CONNECTOR>"
            "<SHORT-NAME>conn</SHORT-NAME>"
            "<INNER-PORT-IREF>"
            "<R-PORT-IN-COMPOSITION-INSTANCE-REF>"
            "<CONTEXT-COMPONENT-REF DEST='SW-COMPONENT-PROTOTYPE'>/comp</CONTEXT-COMPONENT-REF>"
            "<TARGET-R-PORT-REF DEST='R-PORT-PROTOTYPE'>/rport</TARGET-R-PORT-REF>"
            "</R-PORT-IN-COMPOSITION-INSTANCE-REF>"
            "</INNER-PORT-IREF>"
            "</DELEGATION-SW-CONNECTOR>"
            "</CONNECTORS>",
            root_tag="COMPOSITION-SW-COMPONENT-TYPE",
        )
        parser.readCompositionSwComponentTypeSwConnectors(element, comp)
        assert len(comp.getDelegationSwConnectors()) == 1

    def test_readAssemblySwConnector_full(self, parser):

        comp = CompositionSwComponentType(parent=_autosar_root(), short_name="comp")
        connector = comp.createAssemblySwConnector("conn")
        element = _snip(
            "<SHORT-NAME>conn</SHORT-NAME>"
            "<PROVIDER-IREF>"
            "<CONTEXT-COMPONENT-REF DEST='SW-COMPONENT-PROTOTYPE'>/proto1</CONTEXT-COMPONENT-REF>"
            "<TARGET-P-PORT-REF DEST='P-PORT-PROTOTYPE'>/pport</TARGET-P-PORT-REF>"
            "</PROVIDER-IREF>"
            "<REQUESTER-IREF>"
            "<CONTEXT-COMPONENT-REF DEST='SW-COMPONENT-PROTOTYPE'>/proto2</CONTEXT-COMPONENT-REF>"
            "<TARGET-R-PORT-REF DEST='R-PORT-PROTOTYPE'>/rport</TARGET-R-PORT-REF>"
            "</REQUESTER-IREF>",
            root_tag="ASSEMBLY-SW-CONNECTOR",
        )
        parser.readAssemblySwConnector(element, connector)
        assert connector.getProviderIRef() is not None
        assert connector.getRequesterIRef() is not None

    def test_readSwComponentPrototype_sets_typeTRef(self, parser):

        comp = CompositionSwComponentType(parent=_autosar_root(), short_name="comp")
        proto = comp.createSwComponentPrototype("proto")
        element = _snip(
            "<SHORT-NAME>proto</SHORT-NAME>" "<TYPE-TREF DEST='APPLICATION-SW-COMPONENT-TYPE'>/swc</TYPE-TREF>",
            root_tag="SW-COMPONENT-PROTOTYPE",
        )
        parser.readSwComponentPrototype(element, proto)
        assert proto.getTypeTRef().getValue() == "/swc"


# ==================== Port Interface Handlers ====================


class TestPortInterfaceHandlers:
    """Exercise sender/receiver, client/server, and other port interfaces."""

    def test_readSenderReceiverInterface_full(self, parser):
        from armodel.models import SenderReceiverInterface

        sr_if = SenderReceiverInterface(parent=_autosar_root(), short_name="sr_if")
        element = _snip(
            "<SHORT-NAME>sr_if</SHORT-NAME>" "<IS-SERVICE>true</IS-SERVICE>" "<DATA-ELEMENTS>" "<VARIABLE-DATA-PROTOTYPE><SHORT-NAME>data</SHORT-NAME></VARIABLE-DATA-PROTOTYPE>" "</DATA-ELEMENTS>",
            root_tag="SENDER-RECEIVER-INTERFACE",
        )
        parser.readSenderReceiverInterface(element, sr_if)
        assert sr_if.getIsService().getValue() is True
        assert len(sr_if.getDataElements()) == 1

    def test_readClientServerInterface_full(self, parser):
        from armodel.models import ClientServerInterface

        cs_if = ClientServerInterface(parent=_autosar_root(), short_name="cs_if")
        element = _snip(
            "<SHORT-NAME>cs_if</SHORT-NAME>"
            "<OPERATIONS>"
            "<CLIENT-SERVER-OPERATION><SHORT-NAME>op</SHORT-NAME></CLIENT-SERVER-OPERATION>"
            "</OPERATIONS>"
            "<POSSIBLE-ERRORS>"
            "<APPLICATION-ERROR><SHORT-NAME>err</SHORT-NAME><ERROR-CODE>42</ERROR-CODE></APPLICATION-ERROR>"
            "</POSSIBLE-ERRORS>",
            root_tag="CLIENT-SERVER-INTERFACE",
        )
        parser.readClientServerInterface(element, cs_if)
        assert len(cs_if.getOperations()) == 1
        assert len(cs_if.getPossibleErrors()) == 1
        assert cs_if.getPossibleErrors()[0].getErrorCode().getValue() == 42

    def test_readParameterInterface_full(self, parser):
        from armodel.models import ParameterInterface

        param_if = ParameterInterface(parent=_autosar_root(), short_name="param_if")
        element = _snip(
            "<SHORT-NAME>param_if</SHORT-NAME>" "<PARAMETERS>" "<PARAMETER-DATA-PROTOTYPE><SHORT-NAME>param</SHORT-NAME></PARAMETER-DATA-PROTOTYPE>" "</PARAMETERS>",
            root_tag="PARAMETER-INTERFACE",
        )
        parser.readParameterInterface(element, param_if)
        assert len(param_if.getParameters()) == 1
        assert param_if.getParameters()[0].getShortName() == "param"

    def test_readNvDataInterface_full(self, parser):
        from armodel.models import NvDataInterface

        nv_if = NvDataInterface(parent=_autosar_root(), short_name="nv_if")
        element = _snip(
            "<SHORT-NAME>nv_if</SHORT-NAME>" "<NV-DATAS>" "<VARIABLE-DATA-PROTOTYPE><SHORT-NAME>nvdata</SHORT-NAME></VARIABLE-DATA-PROTOTYPE>" "</NV-DATAS>",
            root_tag="NV-DATA-INTERFACE",
        )
        parser.readNvDataInterface(element, nv_if)
        assert len(nv_if.getNvDatas()) == 1
        assert nv_if.getNvDatas()[0].getShortName() == "nvdata"
        assert nv_if.getNvData("nvdata") is nv_if.getNvDatas()[0]

    def test_readModeSwitchInterface_full(self, parser):
        from armodel.models import ModeSwitchInterface

        mode_if = ModeSwitchInterface(parent=_autosar_root(), short_name="mode_if")
        element = _snip(
            "<SHORT-NAME>mode_if</SHORT-NAME>"
            "<MODE-GROUP>"
            "<SHORT-NAME>mg</SHORT-NAME>"
            "<TYPE-TREF DEST='MODE-DECLARATION-GROUP'>/mg</TYPE-TREF>"
            "<SW-CALIBRATION-ACCESS>READ-ONLY</SW-CALIBRATION-ACCESS>"
            "</MODE-GROUP>",
            root_tag="MODE-SWITCH-INTERFACE",
        )
        parser.readModeSwitchInterface(element, mode_if)
        mode_group = mode_if.getModeGroup()
        assert mode_group is not None
        assert mode_group.getShortName() == "mg"
        assert mode_group.getTypeTRef().getValue() == "/mg"
        assert mode_group.getSwCalibrationAccess().getValue() == "READ-ONLY"

    def test_readClientServerOperation_with_arguments(self, parser):
        from armodel.models import ClientServerInterface

        cs_if = ClientServerInterface(parent=_autosar_root(), short_name="cs_if")
        op = cs_if.createOperation("op")
        element = _snip(
            "<SHORT-NAME>op</SHORT-NAME>" "<ARGUMENTS>" "<ARGUMENT-DATA-PROTOTYPE><SHORT-NAME>arg</SHORT-NAME><DIRECTION>IN</DIRECTION></ARGUMENT-DATA-PROTOTYPE>" "</ARGUMENTS>",
            root_tag="CLIENT-SERVER-OPERATION",
        )
        parser.readClientServerOperation(element, op)
        assert len(op.getArguments()) == 1

    def test_readClientServerOperation_diagArgIntegrity(self, parser):
        from armodel.models import ClientServerInterface

        cs_if = ClientServerInterface(parent=_autosar_root(), short_name="cs_if")
        op = cs_if.createOperation("op")
        element = _snip(
            "<SHORT-NAME>op</SHORT-NAME>" "<DIAG-ARG-INTEGRITY>true</DIAG-ARG-INTEGRITY>",
            root_tag="CLIENT-SERVER-OPERATION",
        )
        parser.readClientServerOperation(element, op)
        assert op.getDiagArgIntegrity() is not None
        assert op.getDiagArgIntegrity().value is True

    def test_readArgumentDataPrototype_sets_direction(self, parser):
        from armodel.models import ClientServerInterface

        cs_if = ClientServerInterface(parent=_autosar_root(), short_name="cs_if")
        op = cs_if.createOperation("op")
        arg = op.createArgumentDataPrototype("arg")
        element = _snip(
            "<SHORT-NAME>arg</SHORT-NAME>" "<DIRECTION>IN</DIRECTION>" "<SERVER-ARGUMENT-IMPL-POLICY>use</SERVER-ARGUMENT-IMPL-POLICY>",
            root_tag="ARGUMENT-DATA-PROTOTYPE",
        )
        parser.readArgumentDataPrototype(element, arg)
        assert arg.getDirection().getValue() == "IN"


# ==================== DataType and Compu Handlers ====================


class TestDataTypeAndCompuHandlers:
    """Exercise data types, CompuMethod, DataConstr, Unit, SwBaseType."""

    def test_readCompuMethod_full(self, parser):
        from armodel.models import CompuMethod

        method = CompuMethod(parent=_autosar_root(), short_name="cm")
        element = _snip(
            "<SHORT-NAME>cm</SHORT-NAME>"
            "<UNIT-REF DEST='UNIT'>/unit</UNIT-REF>"
            "<DISPLAY-FORMAT>%1.2</DISPLAY-FORMAT>"
            "<COMPU-INTERNAL-TO-PHYS>"
            "<COMPU-SCALES>"
            "<COMPU-SCALE>"
            "<SHORT-LABEL>scale1</SHORT-LABEL>"
            "<LOWER-LIMIT>0</LOWER-LIMIT>"
            "<UPPER-LIMIT>10</UPPER-LIMIT>"
            "<COMPU-CONST><VT>value1</VT></COMPU-CONST>"
            "</COMPU-SCALE>"
            "<COMPU-SCALE><SHORT-LABEL>scale2</SHORT-LABEL></COMPU-SCALE>"
            "</COMPU-SCALES>"
            "</COMPU-INTERNAL-TO-PHYS>",
            root_tag="COMPU-METHOD",
        )
        parser.readCompuMethod(element, method)
        assert method.getUnitRef().getValue() == "/unit"
        assert method.getDisplayFormat().getValue() == "%1.2"
        compu = method.getCompuInternalToPhys()
        scales = compu.getCompuContent().getCompuScales()
        assert [scale.getShortLabel().getValue() for scale in scales] == ["scale1", "scale2"]
        assert compu.getCompuDefaultValue() is None

    def test_readDataConstr_full(self, parser):
        from armodel.models import DataConstr

        constr = DataConstr(parent=_autosar_root(), short_name="dc")
        element = _snip(
            "<SHORT-NAME>dc</SHORT-NAME>"
            "<DATA-CONSTR-RULES>"
            "<DATA-CONSTR-RULE>"
            "<CONSTR-LEVEL>1</CONSTR-LEVEL>"
            "<INTERNAL-CONSTRS>"
            "<LOWER-LIMIT>0</LOWER-LIMIT>"
            "<UPPER-LIMIT>100</UPPER-LIMIT>"
            "<SCALE-CONSTRS>"
            '<SCALE-CONSTR VALIDITY="VALID">'
            "<SHORT-LABEL>s1</SHORT-LABEL>"
            "<LOWER-LIMIT>5.0</LOWER-LIMIT>"
            "<UPPER-LIMIT>50.0</UPPER-LIMIT>"
            "</SCALE-CONSTR>"
            "</SCALE-CONSTRS>"
            "<MAX-GRADIENT>1.5</MAX-GRADIENT>"
            "<MAX-DIFF>0.5</MAX-DIFF>"
            "<MONOTONY>INCREASING</MONOTONY>"
            "</INTERNAL-CONSTRS>"
            "</DATA-CONSTR-RULE>"
            "</DATA-CONSTR-RULES>",
            root_tag="DATA-CONSTR",
        )
        parser.readDataConstr(element, constr)
        assert len(constr.getDataConstrRules()) == 1
        rule = constr.getDataConstrRules()[0]
        internal = rule.internalConstrs
        assert internal is not None
        assert rule.getConstrLevel().getValue() == 1
        assert internal.getLowerLimit().value == "0"
        assert internal.getUpperLimit().value == "100"
        assert internal.getMaxGradient().getValue() == 1.5
        assert internal.getMaxDiff().getValue() == 0.5
        assert internal.getMonotony().value == "INCREASING"
        assert len(internal.getScaleConstrs()) == 1
        scale = internal.getScaleConstrs()[0]
        assert scale.getShortLabel().value == "s1"
        assert scale.getLowerLimit().value == "5.0"
        assert scale.getUpperLimit().value == "50.0"
        assert scale.getValidity().value == "VALID"

    def test_readDataConstr_with_phys_constrs(self, parser):
        from armodel.models import DataConstr

        constr = DataConstr(parent=_autosar_root(), short_name="dc")
        element = _snip(
            "<SHORT-NAME>dc</SHORT-NAME>"
            "<DATA-CONSTR-RULES>"
            "<DATA-CONSTR-RULE>"
            "<PHYS-CONSTRS>"
            '<LOWER-LIMIT INTERVAL-TYPE="CLOSED">-50.0</LOWER-LIMIT>'
            '<UPPER-LIMIT INTERVAL-TYPE="CLOSED">150.0</UPPER-LIMIT>'
            "<MAX-DIFF>0.5</MAX-DIFF>"
            "<MAX-GRADIENT>1.0</MAX-GRADIENT>"
            "<MONOTONY>INCREASING</MONOTONY>"
            "<SCALE-CONSTRS>"
            '<SCALE-CONSTR VALIDITY="VALID">'
            "<SHORT-LABEL>s1</SHORT-LABEL>"
            '<DESC><L-2 L="EN">scale desc</L-2></DESC>'
            '<LOWER-LIMIT INTERVAL-TYPE="CLOSED">5.0</LOWER-LIMIT>'
            '<UPPER-LIMIT INTERVAL-TYPE="CLOSED">10.0</UPPER-LIMIT>'
            "</SCALE-CONSTR>"
            "</SCALE-CONSTRS>"
            '<UNIT-REF DEST="UNIT">/units/c</UNIT-REF>'
            "</PHYS-CONSTRS>"
            "</DATA-CONSTR-RULE>"
            "</DATA-CONSTR-RULES>",
            root_tag="DATA-CONSTR",
        )
        parser.readDataConstr(element, constr)
        rule = constr.getDataConstrRules()[0]
        phys = rule.physConstrs
        assert phys is not None
        assert phys.getLowerLimit().value == "-50.0"
        assert phys.getUpperLimit().value == "150.0"
        assert phys.getMaxDiff().getValue() == 0.5
        assert phys.getMaxGradient().getValue() == 1.0
        assert phys.getMonotony().value == "INCREASING"
        assert len(phys.getScaleConstrs()) == 1
        scale = phys.getScaleConstrs()[0]
        assert scale.getShortLabel().value == "s1"
        assert scale.getDesc().getL2s()[0].getValue() == "scale desc"
        assert scale.getLowerLimit().value == "5.0"
        assert scale.getUpperLimit().value == "10.0"
        assert scale.getValidity().value == "VALID"
        assert phys.getUnitRef().getValue() == "/units/c"

    def test_readUnit_full(self, parser):
        from armodel.models import Unit

        unit = Unit(parent=_autosar_root(), short_name="unit")
        element = _snip(
            "<SHORT-NAME>unit</SHORT-NAME>" "<DISPLAY-NAME>m/s</DISPLAY-NAME>" "<FACTOR-SI-TO-UNIT>1.0</FACTOR-SI-TO-UNIT>" "<OFFSET-SI-TO-UNIT>0.0</OFFSET-SI-TO-UNIT>",
            root_tag="UNIT",
        )
        parser.readUnit(element, unit)
        assert unit.getDisplayName().getMixedString() == "m/s"

    def test_readSwBaseType_full(self, parser):
        from armodel.models import SwBaseType

        base_type = SwBaseType(parent=_autosar_root(), short_name="bt")
        element = _snip(
            "<SHORT-NAME>bt</SHORT-NAME>" "<BASE-TYPE-SIZE>32</BASE-TYPE-SIZE>" "<BASE-TYPE-ENCODING>UNSIGNED</BASE-TYPE-ENCODING>" "<BYTE-ORDER>MOST-SIGNIFICANT-BYTE-FIRST</BYTE-ORDER>",
            root_tag="SW-BASE-TYPE",
        )
        parser.readSwBaseType(element, base_type)
        assert base_type.getBaseTypeDefinition().getBaseTypeSize().getValue() == 32

    def test_readApplicationPrimitiveDataType_full(self, parser):
        from armodel.models import ApplicationPrimitiveDataType

        data_type = ApplicationPrimitiveDataType(parent=_autosar_root(), short_name="apdt")
        element = _snip(
            "<SHORT-NAME>apdt</SHORT-NAME>"
            "<SW-DATA-DEF-PROPS>"
            "<SW-DATA-DEF-PROPS-VARIANTS>"
            "<SW-DATA-DEF-PROPS-CONDITIONAL>"
            "<BASE-TYPE-REF DEST='SW-BASE-TYPE'>/bt</BASE-TYPE-REF>"
            "</SW-DATA-DEF-PROPS-CONDITIONAL>"
            "</SW-DATA-DEF-PROPS-VARIANTS>"
            "</SW-DATA-DEF-PROPS>",
            root_tag="APPLICATION-PRIMITIVE-DATA-TYPE",
        )
        parser.readApplicationPrimitiveDataType(element, data_type)
        assert data_type.getSwDataDefProps() is not None
        assert data_type.getSwDataDefProps().getBaseTypeRef().getValue() == "/bt"

    def test_readApplicationDataType_is_inherited_only(self, parser):
        from armodel.models import ApplicationPrimitiveDataType

        data_type = ApplicationPrimitiveDataType(parent=_autosar_root(), short_name="apdt")
        element = _snip("<SHORT-NAME>apdt</SHORT-NAME>", root_tag="APPLICATION-PRIMITIVE-DATA-TYPE")
        parser.readApplicationDataType(element, data_type)
        assert data_type.getShortName() == "apdt"
        assert data_type.getSwDataDefProps() is None

    def test_readApplicationRecordDataType_full(self, parser):
        from armodel.models import ApplicationRecordDataType

        data_type = ApplicationRecordDataType(parent=_autosar_root(), short_name="ardt")
        element = _snip(
            "<SHORT-NAME>ardt</SHORT-NAME>" "<ELEMENTS>" "<APPLICATION-RECORD-ELEMENT><SHORT-NAME>elem</SHORT-NAME></APPLICATION-RECORD-ELEMENT>" "</ELEMENTS>",
            root_tag="APPLICATION-RECORD-DATA-TYPE",
        )
        parser.readApplicationRecordDataType(element, data_type)
        assert len(data_type.getElements()) == 1

    def test_readApplicationRecordDataType_element_field_values(self, parser):
        from armodel.models import ApplicationRecordDataType

        data_type = ApplicationRecordDataType(parent=_autosar_root(), short_name="ardt")
        element = _snip(
            "<SHORT-NAME>ardt</SHORT-NAME>"
            "<ELEMENTS>"
            "<APPLICATION-RECORD-ELEMENT>"
            "<SHORT-NAME>X</SHORT-NAME>"
            "<TYPE-TREF DEST='APPLICATION-PRIMITIVE-DATA-TYPE'>/apt</TYPE-TREF>"
            "<IS-OPTIONAL>true</IS-OPTIONAL>"
            "</APPLICATION-RECORD-ELEMENT>"
            "<APPLICATION-RECORD-ELEMENT><SHORT-NAME>Y</SHORT-NAME></APPLICATION-RECORD-ELEMENT>"
            "</ELEMENTS>",
            root_tag="APPLICATION-RECORD-DATA-TYPE",
        )
        parser.readApplicationRecordDataType(element, data_type)

        elements = data_type.getElements()
        assert [e.getShortName() for e in elements] == ["X", "Y"]
        assert elements[0].getTypeTRef().getValue() == "/apt"
        assert elements[0].getTypeTRef().getDest() == "APPLICATION-PRIMITIVE-DATA-TYPE"
        assert elements[0].getIsOptional().getValue() is True
        assert elements[1].getTypeTRef() is None
        assert elements[1].getIsOptional() is None

    def test_readApplicationRecordDataType_without_elements(self, parser):
        from armodel.models import ApplicationRecordDataType

        data_type = ApplicationRecordDataType(parent=_autosar_root(), short_name="ardt")
        element = _snip("<SHORT-NAME>ardt</SHORT-NAME>", root_tag="APPLICATION-RECORD-DATA-TYPE")
        parser.readApplicationRecordDataType(element, data_type)
        assert data_type.getElements() == []

    def test_readApplicationRecordElement_is_optional(self, parser):
        from armodel.models import ApplicationRecordElement

        record_element = ApplicationRecordElement(parent=_autosar_root(), short_name="elem")
        element = _snip(
            "<SHORT-NAME>elem</SHORT-NAME><IS-OPTIONAL>true</IS-OPTIONAL>",
            root_tag="APPLICATION-RECORD-ELEMENT",
        )
        parser.readApplicationRecordElement(element, record_element)
        assert record_element.getIsOptional().getValue() is True

    def test_readApplicationCompositeElementDataPrototype_type_tref(self, parser):
        from armodel.models import ApplicationArrayElement

        element = ApplicationArrayElement(parent=_autosar_root(), short_name="elem")
        xml = _snip(
            "<SHORT-NAME>elem</SHORT-NAME><TYPE-TREF DEST='APPLICATION-DATA-TYPE'>/types/app</TYPE-TREF>",
            root_tag="APPLICATION-ARRAY-ELEMENT",
        )
        parser.readApplicationCompositeElementDataPrototype(xml, element)
        assert element.getTypeTRef().getValue() == "/types/app"
        assert element.getTypeTRef().getDest() == "APPLICATION-DATA-TYPE"

    def test_readApplicationCompositeElementDataPrototype_without_type(self, parser):
        from armodel.models import ApplicationArrayElement

        element = ApplicationArrayElement(parent=_autosar_root(), short_name="elem")
        parser.readApplicationCompositeElementDataPrototype(_snip("<SHORT-NAME>elem</SHORT-NAME>", root_tag="APPLICATION-ARRAY-ELEMENT"), element)
        assert element.getTypeTRef() is None

    def test_readImplementationDataType_full(self, parser):
        from armodel.models import ImplementationDataType

        data_type = ImplementationDataType(parent=_autosar_root(), short_name="idt")
        element = _snip(
            "<SHORT-NAME>idt</SHORT-NAME>"
            "<SUB-ELEMENTS>"
            "<IMPLEMENTATION-DATA-TYPE-ELEMENT><SHORT-NAME>se</SHORT-NAME></IMPLEMENTATION-DATA-TYPE-ELEMENT>"
            "</SUB-ELEMENTS>"
            "<TYPE-EMITTER>emitter</TYPE-EMITTER>",
            root_tag="IMPLEMENTATION-DATA-TYPE",
        )
        parser.readImplementationDataType(element, data_type)
        assert len(data_type.getSubElements()) == 1

    def test_readSwRecordLayout_full(self, parser):
        from armodel.models import SwRecordLayout

        layout = SwRecordLayout(parent=_autosar_root(), short_name="srl")
        element = _snip(
            "<SHORT-NAME>srl</SHORT-NAME>" "<SW-RECORD-LAYOUT-GROUP>" "<SHORT-LABEL>group</SHORT-LABEL>" "<CATEGORY>cat</CATEGORY>" "</SW-RECORD-LAYOUT-GROUP>",
            root_tag="SW-RECORD-LAYOUT",
        )
        parser.readSwRecordLayout(element, layout)
        assert layout.getSwRecordLayoutGroup() is not None

    def test_readSwRecordLayout_reads_group_values(self, parser):
        from armodel.models import SwRecordLayout

        layout = SwRecordLayout(parent=_autosar_root(), short_name="srl")
        element = _snip(
            "<SHORT-NAME>srl</SHORT-NAME><SW-RECORD-LAYOUT-GROUP><SHORT-LABEL>group</SHORT-LABEL><CATEGORY>cat</CATEGORY></SW-RECORD-LAYOUT-GROUP>",
            root_tag="SW-RECORD-LAYOUT",
        )

        parser.readSwRecordLayout(element, layout)

        assert layout.getSwRecordLayoutGroup().getShortLabel().getValue() == "group"
        assert layout.getSwRecordLayoutGroup().getCategory().getValue() == "cat"

    def test_readSwRecordLayoutGroup_reads_all_spec_attributes(self, parser):
        from armodel.models import SwRecordLayout

        layout = SwRecordLayout(parent=_autosar_root(), short_name="srl")
        element = _snip(
            "<SHORT-NAME>srl</SHORT-NAME><SW-RECORD-LAYOUT-GROUP>"
            "<SHORT-LABEL>group</SHORT-LABEL><CATEGORY>cat</CATEGORY>"
            "<DESC><L-2 L='EN'>description</L-2></DESC>"
            "<SW-RECORD-LAYOUT-GROUP-AXIS>1</SW-RECORD-LAYOUT-GROUP-AXIS>"
            "<SW-RECORD-LAYOUT-GROUP-INDEX>idx</SW-RECORD-LAYOUT-GROUP-INDEX>"
            "<SW-GENERIC-AXIS-PARAM-TYPE-REF DEST='SW-GENERIC-AXIS-PARAM-TYPE'>/axis</SW-GENERIC-AXIS-PARAM-TYPE-REF>"
            "<SW-RECORD-LAYOUT-GROUP-FROM>from</SW-RECORD-LAYOUT-GROUP-FROM>"
            "<SW-RECORD-LAYOUT-GROUP-TO>to</SW-RECORD-LAYOUT-GROUP-TO>"
            "<SW-RECORD-LAYOUT-GROUP-STEP>2</SW-RECORD-LAYOUT-GROUP-STEP>"
            "<SW-RECORD-LAYOUT-COMPONENT>component</SW-RECORD-LAYOUT-COMPONENT>"
            "</SW-RECORD-LAYOUT-GROUP>",
            root_tag="SW-RECORD-LAYOUT",
        )

        parser.readSwRecordLayout(element, layout)
        group = layout.getSwRecordLayoutGroup()
        assert group.getDesc().getL2s()[0].getValue() == "description"
        assert group.getSwGenericAxisParamTypeRef().getValue() == "/axis"
        assert group.getSwRecordLayoutComponent().getValue() == "component"

    def test_readSwRecordLayoutGroupContentType_reads_record_layout_ref(self, parser):
        from armodel.models import SwRecordLayoutGroup

        group = SwRecordLayoutGroup()
        element = _snip(
            "<SW-RECORD-LAYOUT-REF DEST='SW-RECORD-LAYOUT'>/layouts/base</SW-RECORD-LAYOUT-REF>",
            root_tag="SW-RECORD-LAYOUT-GROUP",
        )

        parser.readSwRecordLayoutGroupSwRecordLayoutGroupContentType(element, group)

        assert group.getSwRecordLayoutGroupContentType().getSwRecordLayoutRef().getValue() == "/layouts/base"

    def test_getSwRecordLayoutV_reads_all_spec_attributes(self, parser):
        element = _snip(
            "<SW-RECORD-LAYOUT-V>"
            "<SHORT-LABEL>value</SHORT-LABEL>"
            "<CATEGORY>INDEX_INCR</CATEGORY>"
            "<BASE-TYPE-REF DEST='SW-BASE-TYPE'>/base</BASE-TYPE-REF>"
            "<DESC><L-2 L='EN'>description</L-2></DESC>"
            "<SW-GENERIC-AXIS-PARAM-TYPE-REF DEST='SW-GENERIC-AXIS-PARAM-TYPE'>/axis</SW-GENERIC-AXIS-PARAM-TYPE-REF>"
            "<SW-RECORD-LAYOUT-V-AXIS>1</SW-RECORD-LAYOUT-V-AXIS>"
            "<SW-RECORD-LAYOUT-V-FIX-VALUE>255</SW-RECORD-LAYOUT-V-FIX-VALUE>"
            "<SW-RECORD-LAYOUT-V-INDEX>idx</SW-RECORD-LAYOUT-V-INDEX>"
            "<SW-RECORD-LAYOUT-V-PROP>VALUE</SW-RECORD-LAYOUT-V-PROP>"
            "</SW-RECORD-LAYOUT-V>",
            root_tag="ROOT",
        )
        record_layout_v_element = element[0]
        record_layout_v_element.attrib["S"] = "checksum"
        record_layout_v_element.attrib["T"] = "2026-12-13T00:00:00Z"

        layout_v = parser.readSwRecordLayoutV(element, SwRecordLayoutV())

        assert str(layout_v.getChecksum()) == "checksum"
        assert str(layout_v.getTimestamp()) == "2026-12-13T00:00:00Z"
        assert isinstance(layout_v.getShortLabel(), Identifier)
        assert layout_v.getShortLabel().getValue() == "value"
        assert isinstance(layout_v.getCategory(), AsamRecordLayoutSemantics)
        assert layout_v.getCategory().getValue() == "INDEX_INCR"
        assert layout_v.getBaseTypeRef().getValue() == "/base"
        assert layout_v.getDesc().getL2s()[0].getValue() == "description"
        assert layout_v.getSwGenericAxisParamTypeRef().getValue() == "/axis"
        assert isinstance(layout_v.getSwRecordLayoutVAxis(), AxisIndexType)
        assert layout_v.getSwRecordLayoutVAxis().getValue() == "1"
        assert isinstance(layout_v.getSwRecordLayoutVFixValue(), Integer)
        assert layout_v.getSwRecordLayoutVFixValue().getValue() == 255
        assert isinstance(layout_v.getSwRecordLayoutVIndex(), NameTokens)
        assert layout_v.getSwRecordLayoutVIndex().getValue() == "idx"
        assert isinstance(layout_v.getSwRecordLayoutVProp(), NameToken)
        assert layout_v.getSwRecordLayoutVProp().getValue() == "VALUE"

    def test_getChildElementOptionalAsamRecordLayoutSemantics_reads_typed_value(self, parser):
        element = _snip("<CATEGORY>INDEX_INCR</CATEGORY>", root_tag="SW-RECORD-LAYOUT-V")

        category = parser.getChildElementOptionalAsamRecordLayoutSemantics(element, "CATEGORY")

        assert isinstance(category, AsamRecordLayoutSemantics)
        assert category.getValue() == "INDEX_INCR"

    def test_getChildElementOptionalAsamRecordLayoutSemantics_absent(self, parser):
        element = _snip("<SHORT-LABEL>value</SHORT-LABEL>", root_tag="SW-RECORD-LAYOUT-V")

        assert parser.getChildElementOptionalAsamRecordLayoutSemantics(element, "CATEGORY") is None

    def test_getSwGenericAxisParamType_reads_data_constraint(self, parser):
        element = _snip(
            "<DATA-CONSTR-REF DEST='DATA-CONSTR'>/constraints/axis</DATA-CONSTR-REF>",
            root_tag="SW-GENERIC-AXIS-PARAM-TYPE",
        )

        param_type = SwGenericAxisParamType(_autosar_root(), "param")
        parser.readSwGenericAxisParamType(element, param_type)

        assert param_type.getShortName() == "param"
        assert param_type.getDataConstrRef().getValue() == "/constraints/axis"

    def test_readSwAddrMethod_full(self, parser):
        from armodel.models import SwAddrMethod

        method = SwAddrMethod(parent=_autosar_root(), short_name="sam")
        element = _snip(
            "<SHORT-NAME>sam</SHORT-NAME>"
            "<MEMORY-ALLOCATION-KEYWORD-POLICY>ADDR-METHOD-SHORT-NAME</MEMORY-ALLOCATION-KEYWORD-POLICY>"
            "<OPTIONS>"
            "<OPTION>opt1</OPTION>"
            "</OPTIONS>"
            "<SECTION-INITIALIZATION-POLICY>init</SECTION-INITIALIZATION-POLICY>"
            "<SECTION-TYPE>CODE</SECTION-TYPE>",
            root_tag="SW-ADDR-METHOD",
        )
        parser.readSwAddrMethod(element, method)
        assert method.getMemoryAllocationKeywordPolicy().getValue() == "ADDR-METHOD-SHORT-NAME"


# ==================== Value Specification Handlers ====================


class TestValueSpecificationHandlers:
    """Exercise all value specification types."""

    def test_getApplicationValueSpecification_full(self, parser):
        element = _snip(
            "<SHORT-LABEL>avs</SHORT-LABEL>"
            "<CATEGORY>cat</CATEGORY>"
            "<SW-VALUE-CONT>"
            "<UNIT-REF DEST='UNIT'>/unit</UNIT-REF>"
            "<SW-VALUES-PHYS>"
            "<V>1.0</V>"
            "</SW-VALUES-PHYS>"
            "</SW-VALUE-CONT>",
            root_tag="APPLICATION-VALUE-SPECIFICATION",
        )
        application_value_specification_obj = ApplicationValueSpecification()
        parser.readApplicationValueSpecification(element, application_value_specification_obj)
        spec = application_value_specification_obj
        assert spec.getCategory().getValue() == "cat"

    def test_getNumericalValueSpecification_full(self, parser):
        element = _snip(
            "<SHORT-LABEL>nvs</SHORT-LABEL>" "<VALUE>42</VALUE>",
            root_tag="NUMERICAL-VALUE-SPECIFICATION",
        )
        numerical_value_specification_obj = NumericalValueSpecification()
        parser.readNumericalValueSpecification(element, numerical_value_specification_obj)
        spec = numerical_value_specification_obj
        assert spec.getValue().getValue() == 42

    def test_getTextValueSpecification_full(self, parser):
        element = _snip(
            "<SHORT-LABEL>tvs</SHORT-LABEL>" "<VALUE>text</VALUE>",
            root_tag="TEXT-VALUE-SPECIFICATION",
        )
        text_value_specification_obj = TextValueSpecification()
        parser.readTextValueSpecification(element, text_value_specification_obj)
        spec = text_value_specification_obj
        assert spec.getValue().getValue() == "text"

    def test_getArrayValueSpecification_full(self, parser):
        element = _snip(
            "<SHORT-LABEL>avs</SHORT-LABEL>"
            "<ELEMENTS>"
            "<NUMERICAL-VALUE-SPECIFICATION><VALUE>1</VALUE></NUMERICAL-VALUE-SPECIFICATION>"
            "<NUMERICAL-VALUE-SPECIFICATION><VALUE>2</VALUE></NUMERICAL-VALUE-SPECIFICATION>"
            "</ELEMENTS>"
            "<INTENDED-PARTIAL-INITIALIZATION-COUNT>3</INTENDED-PARTIAL-INITIALIZATION-COUNT>",
            root_tag="ARRAY-VALUE-SPECIFICATION",
        )
        array_value_specification_obj = ArrayValueSpecification()
        parser.readArrayValueSpecification(element, array_value_specification_obj)
        spec = array_value_specification_obj
        assert len(spec.getElements()) == 2
        assert spec.getIntendedPartialInitializationCount().getValue() == 3

    def test_getConstantReference_full(self, parser):
        element = _snip(
            "<SHORT-LABEL>cr</SHORT-LABEL>" "<CONSTANT-REF DEST='CONSTANT-SPECIFICATION'>/const</CONSTANT-REF>",
            root_tag="CONSTANT-REFERENCE",
        )
        constant_reference_obj = ConstantReference()
        parser.readConstantReference(element, constant_reference_obj)
        spec = constant_reference_obj
        assert spec.getConstantRef().getValue() == "/const"

    def test_getReferenceValueSpecification_full(self, parser):
        element = _snip(
            "<SHORT-LABEL>rvs</SHORT-LABEL>" "<REFERENCE-VALUE-REF DEST='DATA-PROTOTYPE'>/dp</REFERENCE-VALUE-REF>",
            root_tag="REFERENCE-VALUE-SPECIFICATION",
        )
        reference_value_specification_obj = ReferenceValueSpecification()
        parser.readReferenceValueSpecification(element, reference_value_specification_obj)
        spec = reference_value_specification_obj
        assert spec.getReferenceValueRef().getValue() == "/dp"

    def test_getRecordValueSpecification_full(self, parser):
        element = _snip(
            "<SHORT-LABEL>rvs</SHORT-LABEL>" "<FIELDS>" "<NUMERICAL-VALUE-SPECIFICATION><SHORT-LABEL>f1</SHORT-LABEL><VALUE>1</VALUE></NUMERICAL-VALUE-SPECIFICATION>" "</FIELDS>",
            root_tag="RECORD-VALUE-SPECIFICATION",
        )
        record_value_specification_obj = RecordValueSpecification()
        parser.readRecordValueSpecification(element, record_value_specification_obj)
        spec = record_value_specification_obj
        assert spec.getShortLabel().getValue() == "rvs"
        assert len(spec.getFields()) == 1
        assert spec.getFields()[0].getShortLabel().getValue() == "f1"
        assert spec.getFields()[0].getValue().getValue() == 1

    def test_getRecordValueSpecification_empty_fields(self, parser):
        element = _snip("<SHORT-LABEL>empty</SHORT-LABEL>", root_tag="RECORD-VALUE-SPECIFICATION")
        record_value_specification_obj_2 = RecordValueSpecification()
        parser.readRecordValueSpecification(element, record_value_specification_obj_2)
        spec = record_value_specification_obj_2
        assert spec.getShortLabel().getValue() == "empty"
        assert spec.getFields() == []

    def test_getNumericalRuleBasedValueSpecification_full(self, parser):
        element = _snip(
            "<SHORT-LABEL>rb</SHORT-LABEL>"
            "<RULE-BASED-VALUES>"
            "<RULE>FILL_UNTIL_END</RULE>"
            "<ARGUMENTSS><RULE-ARGUMENTS><V>1</V></RULE-ARGUMENTS></ARGUMENTSS>"
            "<MAX-SIZE-TO-FILL>10</MAX-SIZE-TO-FILL>"
            "</RULE-BASED-VALUES>",
            root_tag="NUMERICAL-RULE-BASED-VALUE-SPECIFICATION",
        )
        numerical_rule_based_value_specification_obj = NumericalRuleBasedValueSpecification()
        parser.readNumericalRuleBasedValueSpecification(element, numerical_rule_based_value_specification_obj)
        spec = numerical_rule_based_value_specification_obj
        assert spec.getShortLabel().getValue() == "rb"
        rule_based = spec.getRuleBasedValues()
        assert rule_based is not None
        assert rule_based.getRule().getValue() == "FILL_UNTIL_END"
        assert len(rule_based.getArguments()) == 1
        assert rule_based.getArguments()[0].getV().getValue() == 1
        assert rule_based.getMaxSizeToFill().getValue() == 10

    def test_getNumericalRuleBasedValueSpecification_empty(self, parser):
        element = _snip("", root_tag="NUMERICAL-RULE-BASED-VALUE-SPECIFICATION")
        numerical_rule_based_value_specification_obj_2 = NumericalRuleBasedValueSpecification()
        parser.readNumericalRuleBasedValueSpecification(element, numerical_rule_based_value_specification_obj_2)
        spec = numerical_rule_based_value_specification_obj_2
        assert spec.getRuleBasedValues() is None


# ==================== System and Mapping Handlers ====================


class TestSystemAndMappingHandlers:
    """Exercise system orchestrator, mappings, and fibex refs."""

    def test_readSystem_full(self, parser):
        from armodel.models import System

        system = System(parent=_autosar_root(), short_name="sys")
        element = _snip(
            "<SHORT-NAME>sys</SHORT-NAME>"
            "<ECU-EXTRACT-VERSION>1.0.0</ECU-EXTRACT-VERSION>"
            "<FIBEX-ELEMENTS>"
            "<FIBEX-ELEMENT-REF-CONDITIONAL>"
            "<FIBEX-ELEMENT-REF DEST='CAN-CLUSTER'>/can</FIBEX-ELEMENT-REF>"
            "</FIBEX-ELEMENT-REF-CONDITIONAL>"
            "</FIBEX-ELEMENTS>"
            "<MAPPINGS>"
            "<SYSTEM-MAPPING><SHORT-NAME>sm</SHORT-NAME></SYSTEM-MAPPING>"
            "</MAPPINGS>",
            root_tag="SYSTEM",
        )
        parser.readSystem(element, system)
        assert system.getEcuExtractVersion().getValue() == "1.0.0"
        assert len(system.getFibexElementRefs()) == 1
        assert len(system.getMappings()) == 1

    def test_readSystemMapping_full(self, parser):
        from armodel.models import System

        system = System(parent=_autosar_root(), short_name="sys")
        mapping = system.createSystemMapping("sm")
        element = _snip(
            "<SHORT-NAME>sm</SHORT-NAME>"
            "<DATA-MAPPINGS>"
            "<SENDER-RECEIVER-TO-SIGNAL-MAPPING>"
            "<COMMUNICATION-DIRECTION>IN</COMMUNICATION-DIRECTION>"
            "<SYSTEM-SIGNAL-REF DEST='SYSTEM-SIGNAL'>/sig</SYSTEM-SIGNAL-REF>"
            "</SENDER-RECEIVER-TO-SIGNAL-MAPPING>"
            "</DATA-MAPPINGS>"
            "<SW-MAPPINGS>"
            "<SWC-TO-ECU-MAPPING><SHORT-NAME>swcEcu</SHORT-NAME></SWC-TO-ECU-MAPPING>"
            "</SW-MAPPINGS>"
            "<ECU-RESOURCE-MAPPINGS>"
            "<ECU-MAPPING><SHORT-NAME>ecuMap</SHORT-NAME></ECU-MAPPING>"
            "</ECU-RESOURCE-MAPPINGS>"
            "<SW-IMPL-MAPPINGS>"
            "<SWC-TO-IMPL-MAPPING><SHORT-NAME>swcImpl</SHORT-NAME></SWC-TO-IMPL-MAPPING>"
            "</SW-IMPL-MAPPINGS>",
            root_tag="SYSTEM-MAPPING",
        )
        parser.readSystemMapping(element, mapping)
        assert len(mapping.getDataMappings()) == 1
        assert len(mapping.getSwMappings()) == 1
        assert len(mapping.getEcuResourceMappings()) == 1
        assert len(mapping.getSwImplMappings()) == 1

    def test_readSwcToEcuMapping_full(self, parser):
        from armodel.models import System

        system = System(parent=_autosar_root(), short_name="sys")
        mapping = system.createSystemMapping("sm")
        swc_mapping = mapping.createSwcToEcuMapping("swcEcu")
        element = _snip(
            "<SHORT-NAME>swcEcu</SHORT-NAME>"
            "<COMPONENT-IREFS>"
            "<COMPONENT-IREF>"
            "<TARGET-REF DEST='SW-COMPONENT-PROTOTYPE'>/proto</TARGET-REF>"
            "</COMPONENT-IREF>"
            "</COMPONENT-IREFS>"
            "<ECU-INSTANCE-REF DEST='ECU-INSTANCE'>/ecu</ECU-INSTANCE-REF>",
            root_tag="SWC-TO-ECU-MAPPING",
        )
        parser.readSwcToEcuMapping(element, swc_mapping)
        assert swc_mapping.getEcuInstanceRef().getValue() == "/ecu"

    def test_readEcuMapping_full(self, parser):
        from armodel.models import System

        system = System(parent=_autosar_root(), short_name="sys")
        mapping = system.createSystemMapping("sm")
        ecu_mapping = mapping.createECUMapping("ecuMap")
        element = _snip(
            "<SHORT-NAME>ecuMap</SHORT-NAME>" "<ECU-INSTANCE-REF DEST='ECU-INSTANCE'>/ecuInst</ECU-INSTANCE-REF>" "<ECU-REF DEST='ECU'>/ecu</ECU-REF>",
            root_tag="ECU-MAPPING",
        )
        parser.readEcuMapping(element, ecu_mapping)
        assert ecu_mapping.getEcuInstanceRef().getValue() == "/ecuInst"

    def test_readSwcToImplMapping_full(self, parser):
        from armodel.models import System

        system = System(parent=_autosar_root(), short_name="sys")
        mapping = system.createSystemMapping("sm")
        impl_mapping = mapping.createSwcToImplMapping("swcImpl")
        element = _snip(
            "<SHORT-NAME>swcImpl</SHORT-NAME>"
            "<COMPONENT-IMPLEMENTATION-REF DEST='SWC-IMPLEMENTATION'>/impl</COMPONENT-IMPLEMENTATION-REF>"
            "<COMPONENT-IREFS>"
            "<COMPONENT-IREF>"
            "<TARGET-REF DEST='SW-COMPONENT-PROTOTYPE'>/proto</TARGET-REF>"
            "</COMPONENT-IREF>"
            "</COMPONENT-IREFS>",
            root_tag="SWC-TO-IMPL-MAPPING",
        )
        parser.readSwcToImplMapping(element, impl_mapping)
        assert impl_mapping.getComponentImplementationRef().getValue() == "/impl"

    def test_readGateway_full(self, parser):
        from armodel.models import Gateway

        gateway = Gateway(parent=_autosar_root(), short_name="gw")
        element = _snip(
            "<SHORT-NAME>gw</SHORT-NAME>"
            "<ECU-REF DEST='ECU-INSTANCE'>/ecu</ECU-REF>"
            "<I-PDU-MAPPINGS>"
            "<I-PDU-MAPPING>"
            "<SOURCE-I-PDU-REF DEST='I-PDU'>/ipdu1</SOURCE-I-PDU-REF>"
            "</I-PDU-MAPPING>"
            "</I-PDU-MAPPINGS>"
            "<SIGNAL-MAPPINGS>"
            "<I-SIGNAL-MAPPING>"
            "<SOURCE-SIGNAL-REF DEST='I-SIGNAL'>/sig1</SOURCE-SIGNAL-REF>"
            "</I-SIGNAL-MAPPING>"
            "</SIGNAL-MAPPINGS>",
            root_tag="GATEWAY",
        )
        parser.readGateway(element, gateway)
        assert gateway.getEcuRef().getValue() == "/ecu"
        assert len(gateway.getIPduMappings()) == 1
        assert len(gateway.getSignalMappings()) == 1


# ==================== ECUC Def and Value Handlers ====================


class TestEcucDefAndValueHandlers:
    """Exercise ECUC value collection, module configuration values, and container values."""

    def test_readEcucValueCollection_full(self, parser):
        from armodel.models import EcucValueCollection

        collection = EcucValueCollection(parent=_autosar_root(), short_name="evc")
        element = _snip(
            "<SHORT-NAME>evc</SHORT-NAME>"
            "<ECU-EXTRACT-REF DEST='SYSTEM'>/sys</ECU-EXTRACT-REF>"
            "<ECUC-VALUES>"
            "<ECUC-MODULE-CONFIGURATION-VALUES-REF-CONDITIONAL>"
            "<ECUC-MODULE-CONFIGURATION-VALUES-REF DEST='ECUC-MODULE-CONFIGURATION-VALUES'>/values</ECUC-MODULE-CONFIGURATION-VALUES-REF>"
            "</ECUC-MODULE-CONFIGURATION-VALUES-REF-CONDITIONAL>"
            "</ECUC-VALUES>",
            root_tag="ECUC-VALUE-COLLECTION",
        )
        parser.readEcucValueCollection(element, collection)
        assert collection.getEcuExtractRef().getValue() == "/sys"
        assert len(collection.getEcucValueRefs()) == 1
        assert collection.getEcucValueRefs()[0].getValue() == "/values"
        assert collection.getEcucValueRefs()[0].getDest() == "ECUC-MODULE-CONFIGURATION-VALUES"

    def test_readEcucModuleConfigurationValues_full(self, parser):
        from armodel.models import EcucModuleConfigurationValues

        values = EcucModuleConfigurationValues(parent=_autosar_root(), short_name="emcv")
        element = _snip(
            "<SHORT-NAME>emcv</SHORT-NAME>"
            "<DEFINITION-REF DEST='ECUC-MODULE-DEF'>/def</DEFINITION-REF>"
            "<MODULE-DESCRIPTION-REF DEST='BSW-MODULE-DESCRIPTION'>/desc</MODULE-DESCRIPTION-REF>"
            "<IMPLEMENTATION-CONFIG-VARIANT>variant</IMPLEMENTATION-CONFIG-VARIANT>"
            "<CONTAINERS>"
            "<ECUC-CONTAINER-VALUE><SHORT-NAME>container</SHORT-NAME></ECUC-CONTAINER-VALUE>"
            "</CONTAINERS>",
            root_tag="ECUC-MODULE-CONFIGURATION-VALUES",
        )
        parser.readEcucModuleConfigurationValues(element, values)
        assert values.getDefinitionRef().getValue() == "/def"
        assert len(values.getContainers()) == 1

    def test_readEcucContainerValue_full(self, parser):
        from armodel.models import EcucModuleConfigurationValues

        values = EcucModuleConfigurationValues(parent=_autosar_root(), short_name="emcv")
        container = values.createContainer("container")
        element = _snip(
            "<SHORT-NAME>container</SHORT-NAME>"
            "<DEFINITION-REF DEST='ECUC-PARAM-CONF-CONTAINER-DEF'>/def</DEFINITION-REF>"
            "<PARAMETER-VALUES>"
            "<ECUC-NUMERICAL-PARAM-VALUE>"
            "<DEFINITION-REF DEST='ECUC-INTEGER-PARAM-DEF'>/paramDef</DEFINITION-REF>"
            "<VALUE>42</VALUE>"
            "</ECUC-NUMERICAL-PARAM-VALUE>"
            "</PARAMETER-VALUES>"
            "<REFERENCE-VALUES>"
            "<ECUC-REFERENCE-VALUE>"
            "<DEFINITION-REF DEST='ECUC-REFERENCE-DEF'>/refDef</DEFINITION-REF>"
            "<VALUE-REF DEST='ECUC-CONTAINER-VALUE'>/ref</VALUE-REF>"
            "</ECUC-REFERENCE-VALUE>"
            "</REFERENCE-VALUES>"
            "<SUB-CONTAINERS>"
            "<ECUC-CONTAINER-VALUE><SHORT-NAME>sub</SHORT-NAME></ECUC-CONTAINER-VALUE>"
            "</SUB-CONTAINERS>",
            root_tag="ECUC-CONTAINER-VALUE",
        )
        parser.readEcucContainerValue(element, container)
        assert container.getDefinitionRef().getValue() == "/def"
        assert len(container.getParameterValues()) == 1
        assert len(container.getReferenceValues()) == 1
        assert len(container.getSubContainers()) == 1

    def test_readEcucNumericalParamValue_full(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import EcucNumericalParamValue

        element = _snip(
            "<DEFINITION-REF DEST='ECUC-INTEGER-PARAM-DEF'>/def</DEFINITION-REF>" "<VALUE>100</VALUE>",
            root_tag="ECUC-NUMERICAL-PARAM-VALUE",
        )
        param = EcucNumericalParamValue()
        parser.readEcucNumericalParamValue(element, param)
        assert param.getValue().getValue() == 100.0

    def test_readEcucTextualParamValue_full(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import EcucTextualParamValue

        element = _snip(
            "<DEFINITION-REF DEST='ECUC-STRING-PARAM-DEF'>/def</DEFINITION-REF>" "<VALUE>text</VALUE>",
            root_tag="ECUC-TEXTUAL-PARAM-VALUE",
        )
        param = EcucTextualParamValue()
        parser.readEcucTextualParamValue(element, param)
        assert param.getValue().getValue() == "text"

    def test_readEcucReferenceValue_full(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import EcucReferenceValue

        element = _snip(
            "<DEFINITION-REF DEST='ECUC-REFERENCE-DEF'>/def</DEFINITION-REF>" "<VALUE-REF DEST='ECUC-CONTAINER-VALUE'>/ref</VALUE-REF>",
            root_tag="ECUC-REFERENCE-VALUE",
        )
        ref = EcucReferenceValue()
        parser.readEcucReferenceValue(element, ref)
        assert ref.getValueRef().getValue() == "/ref"


# ==================== Life Cycle and Variant Handlers ====================


class TestLifeCycleAndVariantHandlers:
    """Exercise life cycle info set, predefined variant, flat map, flat instance descriptor."""

    def test_readLifeCycleInfoSet_full(self, parser):
        from armodel.models import LifeCycleInfoSet

        info_set = LifeCycleInfoSet(parent=_autosar_root(), short_name="lcis")
        element = _snip(
            "<SHORT-NAME>lcis</SHORT-NAME>"
            "<DEFAULT-LC-STATE-REF DEST='LIFE-CYCLE-STATE'>/state</DEFAULT-LC-STATE-REF>"
            "<LIFE-CYCLE-INFOS>"
            "<LIFE-CYCLE-INFO>"
            "<LC-OBJECT-REF DEST='SWC-IMPLEMENTATION'>/obj</LC-OBJECT-REF>"
            "<LC-STATE-REF DEST='LIFE-CYCLE-STATE'>/lcs</LC-STATE-REF>"
            "</LIFE-CYCLE-INFO>"
            "</LIFE-CYCLE-INFOS>",
            root_tag="LIFE-CYCLE-INFO-SET",
        )
        parser.readLifeCycleInfoSet(element, info_set)
        assert info_set.getDefaultLcStateRef().getValue() == "/state"
        assert len(info_set.getLifeCycleInfos()) == 1

    def test_readLifeCycleInfo_full(self, parser):
        from armodel.models import LifeCycleInfo

        info = LifeCycleInfo()
        element = _snip(
            "<LC-OBJECT-REF DEST='SWC-IMPLEMENTATION'>/obj</LC-OBJECT-REF>"
            "<LC-STATE-REF DEST='LIFE-CYCLE-STATE'>/state</LC-STATE-REF>"
            "<USE-INSTEAD-REFS>"
            "<USE-INSTEAD-REF DEST='SWC-IMPLEMENTATION'>/other</USE-INSTEAD-REF>"
            "</USE-INSTEAD-REFS>",
            root_tag="LIFE-CYCLE-INFO",
        )
        parser.readLifeCycleInfo(element, info)
        assert info.getLcObjectRef().getValue() == "/obj"
        assert len(info.getUseInsteadRefs()) == 1

    def test_readFlatMap_full(self, parser):
        from armodel.models import FlatMap

        flat_map = FlatMap(parent=_autosar_root(), short_name="fm")
        element = _snip(
            "<SHORT-NAME>fm</SHORT-NAME>"
            "<INSTANCES>"
            "<FLAT-INSTANCE-DESCRIPTOR><SHORT-NAME>fid</SHORT-NAME><ROLE>current</ROLE></FLAT-INSTANCE-DESCRIPTOR>"
            "<FLAT-INSTANCE-DESCRIPTOR><SHORT-NAME>fid2</SHORT-NAME><ROLE>next</ROLE></FLAT-INSTANCE-DESCRIPTOR>"
            "</INSTANCES>",
            root_tag="FLAT-MAP",
        )
        parser.readFlatMap(element, flat_map)
        instances = flat_map.getInstances()
        assert len(instances) == 2
        assert [i.getShortName() for i in instances] == ["fid", "fid2"]
        assert instances[0].getRole().getValue() == "current"
        assert instances[1].getRole().getValue() == "next"

    def test_readFlatMap_variation_point(self, parser):
        from armodel.models import FlatMap

        flat_map = FlatMap(parent=_autosar_root(), short_name="fm")
        element = _snip(
            "<SHORT-NAME>fm</SHORT-NAME>"
            "<VARIATION-POINT><SHORT-LABEL>VP_FM</SHORT-LABEL></VARIATION-POINT>"
            "<INSTANCES>"
            "<FLAT-INSTANCE-DESCRIPTOR><SHORT-NAME>fid</SHORT-NAME></FLAT-INSTANCE-DESCRIPTOR>"
            "</INSTANCES>",
            root_tag="FLAT-MAP",
        )
        parser.readFlatMap(element, flat_map)
        assert flat_map.getVariationPoint() is not None
        assert flat_map.getVariationPoint().getShortLabel().getValue() == "VP_FM"
        assert len(flat_map.getInstances()) == 1

    def test_readFlatInstanceDescriptor_full(self, parser):
        from armodel.models import FlatMap
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.FlatMap import RtePluginProps
        from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps

        flat_map = FlatMap(parent=_autosar_root(), short_name="fm")
        desc = flat_map.createFlatInstanceDescriptor("fid")
        element = _snip(
            "<SHORT-NAME>fid</SHORT-NAME>"
            "<ROLE>current</ROLE>"
            "<RTE-PLUGIN-PROPS />"
            "<SW-DATA-DEF-PROPS>"
            "<SW-DATA-DEF-PROPS-VARIANTS>"
            "<SW-DATA-DEF-PROPS-CONDITIONAL>"
            "<BASE-TYPE-REF DEST='SW-BASE-TYPE'>/BaseType</BASE-TYPE-REF>"
            "</SW-DATA-DEF-PROPS-CONDITIONAL>"
            "</SW-DATA-DEF-PROPS-VARIANTS>"
            "</SW-DATA-DEF-PROPS>"
            "<UPSTREAM-REFERENCE-IREF>"
            "<BASE-REF DEST='SW-COMPONENT-PROTOTYPE'>/base</BASE-REF>"
            "<TARGET-REF DEST='RUNNABLE-ENTITY'>/target</TARGET-REF>"
            "</UPSTREAM-REFERENCE-IREF>"
            "<ECU-EXTRACT-REFERENCE-IREF>"
            "<TARGET-REF DEST='VARIABLE-DATA-PROTOTYPE'>/ecu_target</TARGET-REF>"
            "</ECU-EXTRACT-REFERENCE-IREF>",
            root_tag="FLAT-INSTANCE-DESCRIPTOR",
        )
        parser.readFlatInstanceDescriptor(element, desc)
        assert desc.getRole() is not None
        assert desc.getRole().getValue() == "current"
        assert isinstance(desc.getRtePluginProps(), RtePluginProps)
        assert isinstance(desc.getSwDataDefProps(), SwDataDefProps)
        assert desc.getSwDataDefProps().getBaseTypeRef().getValue() == "/BaseType"
        assert desc.getUpstreamReferenceIRef().getBaseRef().getValue() == "/base"
        assert desc.getUpstreamReferenceIRef().getTargetRef().getValue() == "/target"
        assert desc.getEcuExtractReferenceIRef().getTargetRef().getValue() == "/ecu_target"

    def test_readRtePluginProps_refs(self, parser):
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.FlatMap import RtePluginProps

        props = RtePluginProps()
        element = _snip(
            "<ASSOCIATED-CROSS-SW-CLUSTER-COM-RTE-PLUGIN-REF DEST='ECUC-CONTAINER-VALUE'>/cross</ASSOCIATED-CROSS-SW-CLUSTER-COM-RTE-PLUGIN-REF>"
            "<ASSOCIATED-RTE-PLUGIN-REF DEST='ECUC-CONTAINER-VALUE'>/local</ASSOCIATED-RTE-PLUGIN-REF>",
            root_tag="RTE-PLUGIN-PROPS",
        )
        parser.readRtePluginProps(element, props)

        assert isinstance(props, RtePluginProps)
        assert props.getAssociatedCrossSwClusterComRtePluginRef().getValue() == "/cross"
        assert props.getAssociatedRtePluginRef().getValue() == "/local"


# ==================== Implementations Handlers ====================


class TestImplementationsHandlers:
    """Exercise code/artifact descriptors, resource consumption, implementations."""

    def test_readCodeDescriptor_full(self, parser):
        from armodel.models import SwcImplementation

        impl = SwcImplementation(parent=_autosar_root(), short_name="impl")
        element = _snip(
            "<CODE-DESCRIPTORS>"
            "<CODE>"
            "<SHORT-NAME>CODE</SHORT-NAME>"
            "<ARTIFACT-DESCRIPTORS>"
            "<AUTOSAR-ENGINEERING-OBJECT>"
            "<SHORT-LABEL>obj</SHORT-LABEL>"
            "<CATEGORY>cat</CATEGORY>"
            "</AUTOSAR-ENGINEERING-OBJECT>"
            "</ARTIFACT-DESCRIPTORS>"
            "</CODE>"
            "</CODE-DESCRIPTORS>",
            root_tag="SWC-IMPLEMENTATION",
        )
        parser.readCodeDescriptors(element, impl)
        assert len(impl.getCodeDescriptors()) == 1

    def test_readSwcImplementation_full(self, parser):
        from armodel.models import SwcImplementation

        impl = SwcImplementation(parent=_autosar_root(), short_name="impl")
        element = _snip(
            "<SHORT-NAME>impl</SHORT-NAME>"
            "<BEHAVIOR-REF DEST='SWC-INTERNAL-BEHAVIOR'>/bh</BEHAVIOR-REF>"
            "<PROGRAMMING-LANGUAGE>C</PROGRAMMING-LANGUAGE>"
            "<SW-VERSION>1.0</SW-VERSION>"
            "<VENDOR-ID>1</VENDOR-ID>",
            root_tag="SWC-IMPLEMENTATION",
        )
        parser.readSwcImplementation(element, impl)
        assert impl.getBehaviorRef().getValue() == "/bh"
        assert impl.getProgrammingLanguage().getValue() == "C"

    def test_readBswImplementation_full(self, parser):
        from armodel.models import BswImplementation

        impl = BswImplementation(parent=_autosar_root(), short_name="bswImpl")
        element = _snip(
            "<SHORT-NAME>bswImpl</SHORT-NAME>"
            "<BEHAVIOR-REF DEST='BSW-INTERNAL-BEHAVIOR'>/bh</BEHAVIOR-REF>"
            "<AR-RELEASE-VERSION>4.0</AR-RELEASE-VERSION>"
            "<VENDOR-API-INFIX>API</VENDOR-API-INFIX>"
            "<VENDOR-SPECIFIC-MODULE-DEF-REFS>"
            "<VENDOR-SPECIFIC-MODULE-DEF-REF DEST='BSW-MODULE-DESCRIPTION'>/mod</VENDOR-SPECIFIC-MODULE-DEF-REF>"
            "</VENDOR-SPECIFIC-MODULE-DEF-REFS>",
            root_tag="BSW-IMPLEMENTATION",
        )
        parser.readBswImplementation(element, impl)
        assert impl.getBehaviorRef().getValue() == "/bh"
        assert impl.getArReleaseVersion().getValue() == "4.0"

    def test_readResourceConsumption_full(self, parser):
        from armodel.models import SwcImplementation

        impl = SwcImplementation(parent=_autosar_root(), short_name="impl")
        element = _snip(
            "<RESOURCE-CONSUMPTION>"
            "<SHORT-NAME>rc</SHORT-NAME>"
            "<MEMORY-SECTIONS>"
            "<MEMORY-SECTION>"
            "<SHORT-NAME>ms</SHORT-NAME>"
            "<ALIGNMENT>8</ALIGNMENT>"
            "<SIZE>1024</SIZE>"
            "</MEMORY-SECTION>"
            "</MEMORY-SECTIONS>"
            "<STACK-USAGES>"
            "<ROUGH-ESTIMATE-STACK-USAGE>"
            "<SHORT-NAME>stack</SHORT-NAME>"
            "<MEMORY-CONSUMPTION>512</MEMORY-CONSUMPTION>"
            "</ROUGH-ESTIMATE-STACK-USAGE>"
            "</STACK-USAGES>"
            "</RESOURCE-CONSUMPTION>",
            root_tag="SWC-IMPLEMENTATION",
        )
        parser.readResourceConsumption(element, impl)
        assert impl.getResourceConsumption() is not None

    def test_readSwcBswMapping_full(self, parser):
        from armodel.models import SwcBswMapping

        mapping = SwcBswMapping(parent=_autosar_root(), short_name="mapping")
        element = _snip(
            "<SHORT-NAME>mapping</SHORT-NAME>"
            "<BSW-BEHAVIOR-REF DEST='BSW-INTERNAL-BEHAVIOR'>/bswBh</BSW-BEHAVIOR-REF>"
            "<SWC-BEHAVIOR-REF DEST='SWC-INTERNAL-BEHAVIOR'>/swcBh</SWC-BEHAVIOR-REF>"
            "<RUNNABLE-MAPPINGS>"
            "<SWC-BSW-RUNNABLE-MAPPING>"
            "<BSW-ENTITY-REF DEST='BSW-SCHEDULABLE-ENTITY'>/bswEnt</BSW-ENTITY-REF>"
            "<SWC-RUNNABLE-REF DEST='RUNNABLE-ENTITY'>/swcRun</SWC-RUNNABLE-REF>"
            "</SWC-BSW-RUNNABLE-MAPPING>"
            "</RUNNABLE-MAPPINGS>"
            "<SYNCHRONIZED-MODE-GROUPS>"
            "<SWC-BSW-SYNCHRONIZED-MODE-GROUP-PROTOTYPE>"
            "<BSW-MODE-GROUP-REF DEST='MODE-DECLARATION-GROUP-PROTOTYPE'>/bswMg</BSW-MODE-GROUP-REF>"
            "<SWC-MODE-GROUP-IREF>"
            "<CONTEXT-P-PORT-REF DEST='P-PORT-PROTOTYPE'>/ctxPPort</CONTEXT-P-PORT-REF>"
            "<TARGET-MODE-GROUP-REF DEST='MODE-DECLARATION-GROUP-PROTOTYPE'>/tgtMg</TARGET-MODE-GROUP-REF>"
            "</SWC-MODE-GROUP-IREF>"
            "</SWC-BSW-SYNCHRONIZED-MODE-GROUP-PROTOTYPE>"
            "</SYNCHRONIZED-MODE-GROUPS>"
            "<SYNCHRONIZED-TRIGGERS>"
            "<SWC-BSW-SYNCHRONIZED-TRIGGER>"
            "<BSW-TRIGGER-REF DEST='TRIGGER'>/bswTrg</BSW-TRIGGER-REF>"
            "<SWC-TRIGGER-IREF>"
            "<CONTEXT-P-PORT-REF DEST='P-PORT-PROTOTYPE'>/ctxTPort</CONTEXT-P-PORT-REF>"
            "<TARGET-TRIGGER-REF DEST='TRIGGER'>/tgtTrg</TARGET-TRIGGER-REF>"
            "</SWC-TRIGGER-IREF>"
            "</SWC-BSW-SYNCHRONIZED-TRIGGER>"
            "</SYNCHRONIZED-TRIGGERS>",
            root_tag="SWC-BSW-MAPPING",
        )
        parser.readSwcBswMapping(element, mapping)
        assert mapping.getBswBehaviorRef().getValue() == "/bswBh"
        assert mapping.getSwcBehaviorRef().getValue() == "/swcBh"
        assert len(mapping.getSynchronizedModeGroups()) == 1
        mode_group = mapping.getSynchronizedModeGroups()[0]
        assert mode_group.getBswModeGroupRef().getValue() == "/bswMg"
        assert mode_group.getSwcModeGroupIRef() is not None
        assert mode_group.getSwcModeGroupIRef().getContextPPortRef().getValue() == "/ctxPPort"
        assert mode_group.getSwcModeGroupIRef().getTargetModeGroupRef().getValue() == "/tgtMg"
        assert len(mapping.getSynchronizedTriggers()) == 1
        trigger = mapping.getSynchronizedTriggers()[0]
        assert trigger.getBswTriggerRef().getValue() == "/bswTrg"
        assert trigger.getSwcTriggerIRef() is not None
        assert trigger.getSwcTriggerIRef().getContextPPortRef().getValue() == "/ctxTPort"
        assert trigger.getSwcTriggerIRef().getTargetTriggerRef().getValue() == "/tgtTrg"


# ==================== Timing and Execution Order Handlers ====================


class TestTimingAndExecutionOrderHandlers:
    """Exercise SwcTiming, TimingExtension, ExecutionOrderConstraint."""

    def test_readSwcTiming_full(self, parser):
        from armodel.models import SwcTiming

        timing = SwcTiming(parent=_autosar_root(), short_name="timing")
        element = _snip(
            "<SHORT-NAME>timing</SHORT-NAME>"
            "<TIMING-REQUIREMENTS>"
            "<EXECUTION-ORDER-CONSTRAINT>"
            "<SHORT-NAME>eoc</SHORT-NAME>"
            "<ORDERED-ELEMENTS>"
            "<EOC-EXECUTABLE-ENTITY-REF>"
            "<SHORT-NAME>entity</SHORT-NAME>"
            "</EOC-EXECUTABLE-ENTITY-REF>"
            "</ORDERED-ELEMENTS>"
            "</EXECUTION-ORDER-CONSTRAINT>"
            "</TIMING-REQUIREMENTS>",
            root_tag="SWC-TIMING",
        )
        parser.readSwcTiming(element, timing)
        assert len(timing.getTimingRequirements()) == 1

    def test_readExecutionOrderConstraint_full(self, parser):
        from armodel.models import ExecutionOrderConstraint, SwcTiming

        timing = SwcTiming(parent=_autosar_root(), short_name="timing")
        constraint = ExecutionOrderConstraint(timing, "eoc")
        element = _snip(
            "<SHORT-NAME>eoc</SHORT-NAME>"
            "<ORDERED-ELEMENTS>"
            "<EOC-EXECUTABLE-ENTITY-REF>"
            "<SHORT-NAME>entity</SHORT-NAME>"
            "<SUCCESSOR-REFS>"
            "<SUCCESSOR-REF DEST='EOC-EXECUTABLE-ENTITY-REF'>/succ</SUCCESSOR-REF>"
            "</SUCCESSOR-REFS>"
            "</EOC-EXECUTABLE-ENTITY-REF>"
            "</ORDERED-ELEMENTS>",
            root_tag="EXECUTION-ORDER-CONSTRAINT",
        )
        parser.readExecutionOrderConstraint(element, constraint)
        assert len(constraint.getOrderedElements()) == 1


# ==================== Port Interface Mapping Handlers ====================


class TestPortInterfaceMappingHandlers:
    """Exercise PortInterfaceMappingSet, variable/parameter mapping, client/server operation mapping."""

    def test_readPortInterfaceMappingSet_full(self, parser):
        from armodel.models import PortInterfaceMappingSet

        mapping_set = PortInterfaceMappingSet(parent=_autosar_root(), short_name="pims")
        element = _snip(
            "<SHORT-NAME>pims</SHORT-NAME>"
            "<PORT-INTERFACE-MAPPINGS>"
            "<VARIABLE-AND-PARAMETER-INTERFACE-MAPPING>"
            "<SHORT-NAME>vpm</SHORT-NAME>"
            "</VARIABLE-AND-PARAMETER-INTERFACE-MAPPING>"
            "<CLIENT-SERVER-INTERFACE-MAPPING>"
            "<SHORT-NAME>csim</SHORT-NAME>"
            "</CLIENT-SERVER-INTERFACE-MAPPING>"
            "<MODE-INTERFACE-MAPPING>"
            "<SHORT-NAME>mim</SHORT-NAME>"
            "</MODE-INTERFACE-MAPPING>"
            "</PORT-INTERFACE-MAPPINGS>",
            root_tag="PORT-INTERFACE-MAPPING-SET",
        )
        parser.readPortInterfaceMappingSet(element, mapping_set)
        assert len(mapping_set.getPortInterfaceMappings()) == 3

    def test_readVariableAndParameterInterfaceMapping_full(self, parser):
        from armodel.models import PortInterfaceMappingSet

        mapping_set = PortInterfaceMappingSet(parent=_autosar_root(), short_name="pims")
        mapping = mapping_set.createVariableAndParameterInterfaceMapping("vpm")
        element = _snip(
            "<SHORT-NAME>vpm</SHORT-NAME>"
            "<DATA-MAPPINGS>"
            "<DATA-PROTOTYPE-MAPPING>"
            "<FIRST-DATA-PROTOTYPE-REF DEST='VARIABLE-DATA-PROTOTYPE'>/first</FIRST-DATA-PROTOTYPE-REF>"
            "<SECOND-DATA-PROTOTYPE-REF DEST='VARIABLE-DATA-PROTOTYPE'>/second</SECOND-DATA-PROTOTYPE-REF>"
            "</DATA-PROTOTYPE-MAPPING>"
            "</DATA-MAPPINGS>",
            root_tag="VARIABLE-AND-PARAMETER-INTERFACE-MAPPING",
        )
        parser.readVariableAndParameterInterfaceMapping(element, mapping)
        assert len(mapping.getDataMappings()) == 1

    def test_readDataPrototypeMapping_full(self, parser):
        element = _snip(
            "<DATA-MAPPINGS>"
            "<DATA-PROTOTYPE-MAPPING>"
            "<FIRST-DATA-PROTOTYPE-REF DEST='VARIABLE-DATA-PROTOTYPE'>/first</FIRST-DATA-PROTOTYPE-REF>"
            "<FIRST-TO-SECOND-DATA-TRANSFORMATION-REF DEST='DATA-TRANSFORMATION'>/t1</FIRST-TO-SECOND-DATA-TRANSFORMATION-REF>"
            "<SECOND-DATA-PROTOTYPE-REF DEST='VARIABLE-DATA-PROTOTYPE'>/second</SECOND-DATA-PROTOTYPE-REF>"
            "<SECOND-TO-FIRST-DATA-TRANSFORMATION-REF DEST='DATA-TRANSFORMATION'>/t2</SECOND-TO-FIRST-DATA-TRANSFORMATION-REF>"
            "<SUB-ELEMENT-MAPPINGS>"
            "<SUB-ELEMENT-MAPPING>"
            "<FIRST-ELEMENTS>"
            "<APPLICATION-COMPOSITE-DATA-TYPE-SUB-ELEMENT-REF>"
            "<APPLICATION-COMPOSITE-ELEMENT-IREF>"
            "<ROOT-DATA-PROTOTYPE-REF DEST='VARIABLE-DATA-PROTOTYPE'>/root</ROOT-DATA-PROTOTYPE-REF>"
            "<TARGET-DATA-PROTOTYPE-REF DEST='VARIABLE-DATA-PROTOTYPE'>/target</TARGET-DATA-PROTOTYPE-REF>"
            "</APPLICATION-COMPOSITE-ELEMENT-IREF>"
            "</APPLICATION-COMPOSITE-DATA-TYPE-SUB-ELEMENT-REF>"
            "</FIRST-ELEMENTS>"
            "</SUB-ELEMENT-MAPPING>"
            "</SUB-ELEMENT-MAPPINGS>"
            "<TEXT-TABLE-MAPPINGS>"
            "<TEXT-TABLE-MAPPING>"
            "<BITFIELD-TEXT-TABLE-MASK-FIRST>1</BITFIELD-TEXT-TABLE-MASK-FIRST>"
            "<BITFIELD-TEXT-TABLE-MASK-SECOND>2</BITFIELD-TEXT-TABLE-MASK-SECOND>"
            "<IDENTICAL-MAPPING>true</IDENTICAL-MAPPING>"
            "<MAPPING-DIRECTION>BIDIRECTIONAL</MAPPING-DIRECTION>"
            "</TEXT-TABLE-MAPPING>"
            "</TEXT-TABLE-MAPPINGS>"
            "</DATA-PROTOTYPE-MAPPING>"
            "</DATA-MAPPINGS>",
            root_tag="PARENT",
        )
        mappings = parser.getDataPrototypeMappings(element, "DATA-MAPPINGS")
        assert len(mappings) == 1
        parsed = mappings[0]
        assert parsed.getFirstDataPrototypeRef().getValue() == "/first"
        assert parsed.getFirstToSecondDataTransformationRef().getValue() == "/t1"
        assert parsed.getSecondDataPrototypeRef().getValue() == "/second"
        assert parsed.getSecondToFirstDataTransformationRef().getValue() == "/t2"
        assert len(parsed.getSubElementMappings()) == 1
        sub = parsed.getSubElementMappings()[0]
        first = sub.getFirstElement()
        assert isinstance(first, ApplicationCompositeDataTypeSubElementRef)
        assert first.getApplicationCompositeElementIRef().getRootDataPrototypeRef().getValue() == "/root"
        assert len(parsed.getTextTableMappings()) == 1
        text = parsed.getTextTableMappings()[0]
        assert text.getBitfieldTextTableMaskFirst().getValue() == 1
        assert text.getBitfieldTextTableMaskSecond().getValue() == 2
        assert text.getIdenticalMapping().getValue() is True
        assert text.getMappingDirection().getValue() == "BIDIRECTIONAL"

    def test_readDataPrototypeMapping_minimal(self, parser):
        element = _snip("<DATA-MAPPINGS></DATA-MAPPINGS>", root_tag="PARENT")
        mappings = parser.getDataPrototypeMappings(element, "DATA-MAPPINGS")
        assert len(mappings) == 0

    def test_readClientServerInterfaceMapping_full(self, parser):
        from armodel.models import PortInterfaceMappingSet

        mapping_set = PortInterfaceMappingSet(parent=_autosar_root(), short_name="pims")
        mapping = mapping_set.createClientServerInterfaceMapping("csim")
        element = _snip(
            "<SHORT-NAME>csim</SHORT-NAME>"
            "<OPERATION-MAPPINGS>"
            "<CLIENT-SERVER-OPERATION-MAPPING>"
            "<FIRST-OPERATION-REF DEST='CLIENT-SERVER-OPERATION'>/first</FIRST-OPERATION-REF>"
            "<SECOND-OPERATION-REF DEST='CLIENT-SERVER-OPERATION'>/second</SECOND-OPERATION-REF>"
            "</CLIENT-SERVER-OPERATION-MAPPING>"
            "</OPERATION-MAPPINGS>",
            root_tag="CLIENT-SERVER-INTERFACE-MAPPING",
        )
        parser.readClientServerInterfaceMapping(element, mapping)
        assert len(mapping.getOperationMappings()) == 1

    def test_readModeInterfaceMapping_full(self, parser):
        from armodel.models import PortInterfaceMappingSet

        mapping_set = PortInterfaceMappingSet(parent=_autosar_root(), short_name="pims")
        mapping = mapping_set.createModeInterfaceMapping("mim")
        element = _snip(
            "<SHORT-NAME>mim</SHORT-NAME>"
            "<MODE-MAPPING>"
            "<FIRST-MODE-GROUP-REF DEST='MODE-GROUP'>/first</FIRST-MODE-GROUP-REF>"
            "<SECOND-MODE-GROUP-REF DEST='MODE-GROUP'>/second</SECOND-MODE-GROUP-REF>"
            "</MODE-MAPPING>",
            root_tag="MODE-INTERFACE-MAPPING",
        )
        parser.readModeInterfaceMapping(element, mapping)
        assert mapping.getModeMapping() is not None


# ==================== Additional Coverage Tests ====================


class TestAdditionalOrchestratorCoverage:
    """Additional tests for edge cases and warning scenarios."""

    def test_readSwcInternalBehaviorEvents_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        element = _snip(
            "<EVENTS><UNSUPPORTED-EVENT><SHORT-NAME>ue</SHORT-NAME></UNSUPPORTED-EVENT></EVENTS>",
            root_tag="SWC-INTERNAL-BEHAVIOR",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readSwcInternalBehaviorEvents(element, behavior)
        assert any("Unsupported" in r.getMessage() for r in caplog.records)

    def test_readSwcServiceDependencyServiceNeeds_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip(
            "<SERVICE-NEEDS><UNSUPPORTED-NEEDS><SHORT-NAME>un</SHORT-NAME></UNSUPPORTED-NEEDS></SERVICE-NEEDS>",
            root_tag="SWC-SERVICE-DEPENDENCY",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readSwcServiceDependencyServiceNeeds(element, dependency)
        assert any("Unsupported" in r.getMessage() for r in caplog.records)

    def test_readSwcServiceDependencyServiceNeeds_BswMgrNeeds(self, parser):
        """BSW-MGR-NEEDS is in the SWC-SERVICE-DEPENDENCY choice (XSD line 117521); the Swc-side dispatch must build it."""
        from armodel.models import ApplicationSwComponentType
        from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import BswMgrNeeds

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip("<SERVICE-NEEDS><BSW-MGR-NEEDS><SHORT-NAME>bmn</SHORT-NAME></BSW-MGR-NEEDS></SERVICE-NEEDS>", root_tag="SWC-SERVICE-DEPENDENCY")
        parser.readSwcServiceDependencyServiceNeeds(element, dependency)
        needs = dependency.getBswMgrNeeds()
        assert len(needs) == 1
        assert isinstance(needs[0], BswMgrNeeds)
        assert needs[0].getShortName() == "bmn"

    def test_readErrorTracerNeeds_dispatch(self, parser):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        dependency = behavior.createSwcServiceDependency("dep")
        element = _snip(
            "<SERVICE-NEEDS>"
            "<ERROR-TRACER-NEEDS><SHORT-NAME>etn</SHORT-NAME>"
            "<TRACED-FAILURES>"
            "<DEVELOPMENT-ERROR><SHORT-NAME>dev1</SHORT-NAME><ID>10</ID></DEVELOPMENT-ERROR>"
            "<RUNTIME-ERROR><SHORT-NAME>rt1</SHORT-NAME></RUNTIME-ERROR>"
            "<TRANSIENT-FAULT><SHORT-NAME>tf1</SHORT-NAME>"
            "<POSSIBLE-ERROR-REACTIONS><POSSIBLE-ERROR-REACTION><SHORT-NAME>reac1</SHORT-NAME><REACTION-CODE>99</REACTION-CODE></POSSIBLE-ERROR-REACTION></POSSIBLE-ERROR-REACTIONS>"
            "</TRANSIENT-FAULT>"
            "</TRACED-FAILURES>"
            "</ERROR-TRACER-NEEDS>"
            "</SERVICE-NEEDS>",
            root_tag="SWC-SERVICE-DEPENDENCY",
        )
        parser.readSwcServiceDependencyServiceNeeds(element, dependency)
        needs = dependency.getErrorTracerNeeds()
        assert len(needs) == 1
        failures = needs[0].getTracedFailures()
        assert len(failures) == 3
        by_name = {f.getShortName(): f for f in failures}
        assert by_name["dev1"].getId().getValue() == 10
        assert by_name["rt1"].getId() is None
        assert len(by_name["tf1"].getPossibleErrorReactions()) == 1
        assert by_name["tf1"].getPossibleErrorReactions()[0].getReactionCode().getValue() == 99

    def test_readRunnableEntityServerCallPoints_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import ApplicationSwComponentType

        swc = ApplicationSwComponentType(parent=_autosar_root(), short_name="swc")
        behavior = swc.createSwcInternalBehavior("bh")
        runnable = behavior.createRunnableEntity("run")
        element = _snip(
            "<SERVER-CALL-POINTS><UNSUPPORTED-POINT><SHORT-NAME>up</SHORT-NAME></UNSUPPORTED-POINT></SERVER-CALL-POINTS>",
            root_tag="RUNNABLE-ENTITY",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readRunnableEntityServerCallPoints(element, runnable)
        assert "Unsupported" in caplog.text

    def test_readSystemMappingDataMappings_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import System

        system = System(parent=_autosar_root(), short_name="sys")
        mapping = system.createSystemMapping("sm")
        element = _snip(
            "<DATA-MAPPINGS><UNSUPPORTED-MAPPING><SHORT-NAME>um</SHORT-NAME></UNSUPPORTED-MAPPING></DATA-MAPPINGS>",
            root_tag="SYSTEM-MAPPING",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readSystemMappingDataMappings(element, mapping)
        assert any("Unsupported" in r.getMessage() for r in caplog.records)

    def test_readPortInterfaceMappings_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import PortInterfaceMappingSet

        mapping_set = PortInterfaceMappingSet(parent=_autosar_root(), short_name="pims")
        element = _snip(
            "<PORT-INTERFACE-MAPPINGS><UNSUPPORTED-MAPPING><SHORT-NAME>um</SHORT-NAME></UNSUPPORTED-MAPPING></PORT-INTERFACE-MAPPINGS>",
            root_tag="PORT-INTERFACE-MAPPING-SET",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readPortInterfaceMappings(element, mapping_set)
        assert any("Unsupported" in r.getMessage() for r in caplog.records)

    def test_readEcucModuleConfigurationValuesContainers_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import EcucModuleConfigurationValues

        values = EcucModuleConfigurationValues(parent=_autosar_root(), short_name="emcv")
        element = _snip(
            "<CONTAINERS><UNSUPPORTED-CONTAINER><SHORT-NAME>uc</SHORT-NAME></UNSUPPORTED-CONTAINER></CONTAINERS>",
            root_tag="ECUC-MODULE-CONFIGURATION-VALUES",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readEcucModuleConfigurationValuesContainers(element, values)
        assert any("Unsupported" in r.getMessage() for r in caplog.records)

    def test_readCompositionSwComponentTypeSwConnectors_unsupported_warns(self, warning_parser, caplog):

        comp = CompositionSwComponentType(parent=_autosar_root(), short_name="comp")
        element = _snip(
            "<CONNECTORS><UNSUPPORTED-CONNECTOR><SHORT-NAME>uc</SHORT-NAME></UNSUPPORTED-CONNECTOR></CONNECTORS>",
            root_tag="COMPOSITION-SW-COMPONENT-TYPE",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readCompositionSwComponentTypeSwConnectors(element, comp)
        assert any("Unsupported" in r.getMessage() for r in caplog.records)

    def test_readImplementationDataTypeSubElements_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import ImplementationDataType

        data_type = ImplementationDataType(parent=_autosar_root(), short_name="idt")
        element = _snip(
            "<SUB-ELEMENTS><UNSUPPORTED-ELEMENT><SHORT-NAME>ue</SHORT-NAME></UNSUPPORTED-ELEMENT></SUB-ELEMENTS>",
            root_tag="IMPLEMENTATION-DATA-TYPE",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readImplementationDataTypeSubElements(element, data_type)
        assert any("Unsupported" in r.getMessage() for r in caplog.records)

    def test_readClientServerInterfaceOperations_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import ClientServerInterface

        cs_if = ClientServerInterface(parent=_autosar_root(), short_name="cs_if")
        element = _snip(
            "<OPERATIONS><UNSUPPORTED-OP><SHORT-NAME>uo</SHORT-NAME></UNSUPPORTED-OP></OPERATIONS>",
            root_tag="CLIENT-SERVER-INTERFACE",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readClientServerInterfaceOperations(element, cs_if)
        assert any("Unsupported" in r.getMessage() for r in caplog.records)

    def test_readSenderReceiverInterfaceDataElements_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import SenderReceiverInterface

        sr_if = SenderReceiverInterface(parent=_autosar_root(), short_name="sr_if")
        element = _snip(
            "<DATA-ELEMENTS><UNSUPPORTED-ELEM><SHORT-NAME>ue</SHORT-NAME></UNSUPPORTED-ELEM></DATA-ELEMENTS>",
            root_tag="SENDER-RECEIVER-INTERFACE",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readSenderReceiverInterfaceDataElements(element, sr_if)
        assert any("Unsupported" in r.getMessage() for r in caplog.records)


# ===========================================================================
# Merged from test_arxml_parser_swc_behavior_gaps.py
# Tests for SwcInternalBehavior ServiceNeeds, Events, and related handlers.
# ===========================================================================


def _make_service_dependency():
    """Create a SwcServiceDependency for service-needs tests."""
    from armodel.models import ApplicationSwComponentType

    app = ApplicationSwComponentType(parent=_autosar_root(), short_name="App")
    behavior = app.createSwcInternalBehavior("Behavior")
    return behavior.createSwcServiceDependency("Dep")


def _make_swc_behavior():
    """Create a minimal SwcInternalBehavior for event tests."""
    from armodel.models import ApplicationSwComponentType

    app = ApplicationSwComponentType(parent=_autosar_root(), short_name="App")
    return app.createSwcInternalBehavior("Behavior")


class TestSwcServiceDependencyServiceNeeds:
    """Tests for readSwcServiceDependencyServiceNeeds branches."""

    @pytest.mark.parametrize(
        "tag",
        [
            "DIAGNOSTIC-COMMUNICATION-MANAGER-NEEDS",
            "DIAGNOSTIC-COMPONENT-NEEDS",
            "DIAGNOSTIC-UPLOAD-DOWNLOAD-NEEDS",
            "DIAGNOSTICS-COMMUNICATION-SECURITY-NEEDS",
            "DIAGNOSTIC-ROUTINE-NEEDS",
            "DIAGNOSTIC-VALUE-NEEDS",
            "DIAGNOSTIC-EVENT-NEEDS",
            "DIAGNOSTIC-EVENT-INFO-NEEDS",
            "DIAGNOSTIC-IO-CONTROL-NEEDS",
            "DIAGNOSTIC-ENABLE-CONDITION-NEEDS",
            "DIAGNOSTIC-OPERATION-CYCLE-NEEDS",
            "DIAGNOSTIC-STORAGE-CONDITION-NEEDS",
            "INDICATOR-STATUS-NEEDS",
            "FUNCTION-INHIBITION-AVAILABILITY-NEEDS",
            "FUNCTION-INHIBITION-NEEDS",
            "GLOBAL-SUPERVISION-NEEDS",
            "CRYPTO-SERVICE-NEEDS",
            "ECU-STATE-MGR-USER-NEEDS",
            "DTC-STATUS-CHANGE-NOTIFICATION-NEEDS",
            "DLT-USER-NEEDS",
            "COM-MGR-USER-NEEDS",
            "ERROR-TRACER-NEEDS",
        ],
    )
    def test_service_needs_branches(self, parser, tag):
        AUTOSAR.getInstance().setARRelease("R23-11")
        dep = _make_service_dependency()
        element = _snip(
            f"""
            <SERVICE-NEEDS>
                <{tag}>
                    <SHORT-NAME>Need</SHORT-NAME>
                </{tag}>
            </SERVICE-NEEDS>
            """,
        )
        parser.readSwcServiceDependencyServiceNeeds(element, dep)
        needs = dep.getServiceNeeds()
        assert needs is not None
        assert needs.getShortName() == "Need"

    def test_nv_block_needs_branch(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        dep = _make_service_dependency()
        element = _snip(
            """
            <SERVICE-NEEDS>
                <NV-BLOCK-NEEDS>
                    <SHORT-NAME>NvNeed</SHORT-NAME>
                </NV-BLOCK-NEEDS>
            </SERVICE-NEEDS>
            """,
        )
        parser.readSwcServiceDependencyServiceNeeds(element, dep)
        needs = dep.getServiceNeeds()
        assert needs is not None
        assert needs.getShortName() == "NvNeed"

    def test_diagnostic_enable_condition_needs_member(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        dep = _make_service_dependency()
        element = _snip(
            """
            <SERVICE-NEEDS>
                <DIAGNOSTIC-ENABLE-CONDITION-NEEDS>
                    <SHORT-NAME>Need</SHORT-NAME>
                    <INITIAL-STATUS>EVENT-ACCEPTANCE-ENABLED</INITIAL-STATUS>
                </DIAGNOSTIC-ENABLE-CONDITION-NEEDS>
            </SERVICE-NEEDS>
            """,
        )
        parser.readSwcServiceDependencyServiceNeeds(element, dep)
        needs = dep.getServiceNeeds()
        assert needs is not None
        assert needs.getShortName() == "Need"
        assert needs.getInitialStatus().getValue() == "EVENT-ACCEPTANCE-ENABLED"

    def test_diagnostic_operation_cycle_needs_member(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        dep = _make_service_dependency()
        element = _snip(
            """
            <SERVICE-NEEDS>
                <DIAGNOSTIC-OPERATION-CYCLE-NEEDS>
                    <SHORT-NAME>Need</SHORT-NAME>
                    <OPERATION-CYCLE>POWER</OPERATION-CYCLE>
                </DIAGNOSTIC-OPERATION-CYCLE-NEEDS>
            </SERVICE-NEEDS>
            """,
        )
        parser.readSwcServiceDependencyServiceNeeds(element, dep)
        needs = dep.getServiceNeeds()
        assert needs is not None
        assert needs.getShortName() == "Need"
        assert needs.getOperationCycle().getValue() == "POWER"

    def test_diagnostic_storage_condition_needs_member(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        dep = _make_service_dependency()
        element = _snip(
            """
            <SERVICE-NEEDS>
                <DIAGNOSTIC-STORAGE-CONDITION-NEEDS>
                    <SHORT-NAME>Need</SHORT-NAME>
                    <INITIAL-STATUS>EVENT-STORAGE-DISABLED</INITIAL-STATUS>
                </DIAGNOSTIC-STORAGE-CONDITION-NEEDS>
            </SERVICE-NEEDS>
            """,
        )
        parser.readSwcServiceDependencyServiceNeeds(element, dep)
        needs = dep.getServiceNeeds()
        assert needs is not None
        assert needs.getShortName() == "Need"
        assert needs.getInitialStatus().getValue() == "EVENT-STORAGE-DISABLED"

    def test_indicator_status_needs_member(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        dep = _make_service_dependency()
        element = _snip(
            """
            <SERVICE-NEEDS>
                <INDICATOR-STATUS-NEEDS>
                    <SHORT-NAME>Need</SHORT-NAME>
                    <TYPE>AMBER-WARNING</TYPE>
                </INDICATOR-STATUS-NEEDS>
            </SERVICE-NEEDS>
            """,
        )
        parser.readSwcServiceDependencyServiceNeeds(element, dep)
        needs = dep.getServiceNeeds()
        assert needs is not None
        assert needs.getShortName() == "Need"
        assert needs.getType().getValue() == "AMBER-WARNING"

    def test_function_inhibition_availability_needs_member(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        dep = _make_service_dependency()
        element = _snip(
            """
            <SERVICE-NEEDS>
                <FUNCTION-INHIBITION-AVAILABILITY-NEEDS>
                    <SHORT-NAME>Need</SHORT-NAME>
                    <CONTROLLED-FID-REF DEST='FUNCTION-INHIBITION-NEEDS'>/Fim/Controlled</CONTROLLED-FID-REF>
                </FUNCTION-INHIBITION-AVAILABILITY-NEEDS>
            </SERVICE-NEEDS>
            """,
        )
        parser.readSwcServiceDependencyServiceNeeds(element, dep)
        needs = dep.getServiceNeeds()
        assert needs is not None
        assert needs.getShortName() == "Need"
        assert needs.getControlledFidRef().getValue() == "/Fim/Controlled"

    def test_unknown_service_needs_warning(self, warning_parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        dep = _make_service_dependency()
        element = _snip(
            """
            <SERVICE-NEEDS>
                <UNKNOWN-NEEDS>
                    <SHORT-NAME>Unknown</SHORT-NAME>
                </UNKNOWN-NEEDS>
            </SERVICE-NEEDS>
            """,
        )
        warning_parser.readSwcServiceDependencyServiceNeeds(element, dep)
        assert dep.getServiceNeeds() is None


class TestIncludedDataTypeSets:
    """Tests for getIncludedDataTypeSets (L778-786)."""

    def test_with_data_type_refs(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <INCLUDED-DATA-TYPE-SETS>
                <INCLUDED-DATA-TYPE-SET>
                    <LITERAL-PREFIX>CalVal_</LITERAL-PREFIX>
                    <DATA-TYPE-REFS>
                        <DATA-TYPE-REF DEST="APPLICATION-PRIMITIVE-DATA-TYPE">/dt/Type1</DATA-TYPE-REF>
                    </DATA-TYPE-REFS>
                </INCLUDED-DATA-TYPE-SET>
            </INCLUDED-DATA-TYPE-SETS>
            """,
        )
        result = parser.getIncludedDataTypeSets(element)
        assert len(result) == 1
        assert result[0].getLiteralPrefix().getValue() == "CalVal_"
        assert len(result[0].getDataTypeRefs()) == 1

    def test_empty_returns_empty_list(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip("")
        result = parser.getIncludedDataTypeSets(element)
        assert result == []


class TestSwcInternalBehaviorEvents:
    """Tests for readSwcInternalBehaviorEvents branches."""

    @pytest.mark.parametrize(
        "tag",
        [
            "INTERNAL-TRIGGER-OCCURRED-EVENT",
            "INIT-EVENT",
            "ASYNCHRONOUS-SERVER-CALL-RETURNS-EVENT",
            "OPERATION-INVOKED-EVENT",
            "MODE-SWITCHED-ACK-EVENT",
            "BACKGROUND-EVENT",
            "DATA-RECEIVED-EVENT",
            "DATA-RECEIVE-ERROR-EVENT",
            "DATA-SEND-COMPLETED-EVENT",
            "DATA-WRITE-COMPLETED-EVENT",
            "SWC-MODE-SWITCH-EVENT",
        ],
    )
    def test_event_branches(self, parser, tag):
        AUTOSAR.getInstance().setARRelease("R23-11")
        behavior = _make_swc_behavior()
        element = _snip(
            f"""
            <EVENTS>
                <{tag}>
                    <SHORT-NAME>Event</SHORT-NAME>
                </{tag}>
            </EVENTS>
            """,
        )
        parser.readSwcInternalBehaviorEvents(element, behavior)
        event = behavior.getEvent("Event")
        assert event is not None
        assert event.getShortName() == "Event"

    def test_unknown_event_warning(self, warning_parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        behavior = _make_swc_behavior()
        element = _snip(
            """
            <EVENTS>
                <UNKNOWN-EVENT>
                    <SHORT-NAME>Unknown</SHORT-NAME>
                </UNKNOWN-EVENT>
            </EVENTS>
            """,
        )
        warning_parser.readSwcInternalBehaviorEvents(element, behavior)


class TestSwPointerTargetProps:
    """Tests for getSwPointerTargetProps and readSwPointerTargetProps."""

    def test_get_sw_pointer_target_props_with_data(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <SW-POINTER-TARGET-PROPS>
                <TARGET-CATEGORY>VALUE</TARGET-CATEGORY>
            </SW-POINTER-TARGET-PROPS>
            """,
        )
        result = parser.readSwPointerTargetProps(element, SwPointerTargetProps())
        assert result is not None
        assert result.getTargetCategory() is not None

    def test_get_sw_pointer_target_props_empty(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip("")
        result = parser.readSwPointerTargetProps(element, SwPointerTargetProps())
        assert result is None

    def test_read_sw_pointer_target_props(self, parser):
        from armodel.models.M2.MSR.DataDictionary.DataDefProperties import (
            SwDataDefProps,
        )

        AUTOSAR.getInstance().setARRelease("R23-11")
        parent = SwDataDefProps()
        element = _snip(
            """
            <SW-POINTER-TARGET-PROPS>
                <TARGET-CATEGORY>VALUE</TARGET-CATEGORY>
            </SW-POINTER-TARGET-PROPS>
            """,
        )
        parser.readSwPointerTargetPropsGroup(element, parent)
        assert parent.swPointerTargetProps is not None
        assert parent.swPointerTargetProps.getTargetCategory() is not None

    def test_read_sw_pointer_target_props_empty(self, parser):
        from armodel.models.M2.MSR.DataDictionary.DataDefProperties import (
            SwDataDefProps,
        )

        AUTOSAR.getInstance().setARRelease("R23-11")
        parent = SwDataDefProps()
        element = _snip("")
        parser.readSwPointerTargetPropsGroup(element, parent)
        assert parent.swPointerTargetProps is None


class TestParameterInAtomicSWCTypeInstanceRef:
    """Tests for getParameterInAtomicSWCTypeInstanceRef (L1278-1283)."""

    def test_with_parameter_ref(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <AUTOSAR-PARAMETER-IREF>
                <PORT-PROTOTYPE-REF DEST="P-PORT-PROTOTYPE">/pp/Port</PORT-PROTOTYPE-REF>
                <ROOT-PARAMETER-DATA-PROTOTYPE-REF DEST="PARAMETER-DATA-PROTOTYPE">/pdp/Param</ROOT-PARAMETER-DATA-PROTOTYPE-REF>
            </AUTOSAR-PARAMETER-IREF>
            """,
        )
        result = parser.readParameterInAtomicSWCTypeInstanceRef(element, ParameterInAtomicSWCTypeInstanceRef())
        assert result is not None
        assert result.getPortPrototypeRef() is not None

    def test_context_data_prototype_list_ordered(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <AUTOSAR-PARAMETER-IREF>
                <CONTEXT-DATA-PROTOTYPE-REF DEST="APPLICATION-COMPOSITE-ELEMENT-DATA-PROTOTYPE">/c1</CONTEXT-DATA-PROTOTYPE-REF>
                <CONTEXT-DATA-PROTOTYPE-REF DEST="APPLICATION-COMPOSITE-ELEMENT-DATA-PROTOTYPE">/c2</CONTEXT-DATA-PROTOTYPE-REF>
            </AUTOSAR-PARAMETER-IREF>
            """,
        )
        result = parser.readParameterInAtomicSWCTypeInstanceRef(element, ParameterInAtomicSWCTypeInstanceRef())
        assert result is not None
        refs = result.getContextDataPrototypeRefs()
        assert len(refs) == 2
        assert refs[0].getValue() == "/c1"
        assert refs[1].getValue() == "/c2"

    def test_without_element(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip("")
        result = parser.readParameterInAtomicSWCTypeInstanceRef(element, ParameterInAtomicSWCTypeInstanceRef())
        assert result is None


class TestModeGroupIRef:
    """Tests for getModeGroupIRef (L1386-1392)."""

    def test_p_mode_group_iref(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <MODE-GROUP-IREF>
                <P-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF>
                    <CONTEXT-P-PORT-REF DEST="P-PORT-PROTOTYPE">/pp/Port</CONTEXT-P-PORT-REF>
                    <TARGET-MODE-GROUP-REF DEST="MODE-DECLARATION-GROUP-PROTOTYPE">/mdg/Group</TARGET-MODE-GROUP-REF>
                </P-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF>
            </MODE-GROUP-IREF>
            """,
        )
        result = parser.getModeGroupIRef(element, "MODE-GROUP-IREF")
        assert result is not None

    def test_r_mode_group_iref(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <MODE-GROUP-IREF>
                <R-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF>
                    <CONTEXT-R-PORT-REF DEST="R-PORT-PROTOTYPE">/rp/Port</CONTEXT-R-PORT-REF>
                    <TARGET-MODE-GROUP-REF DEST="MODE-DECLARATION-GROUP-PROTOTYPE">/mdg/Group</TARGET-MODE-GROUP-REF>
                </R-MODE-GROUP-IN-ATOMIC-SWC-INSTANCE-REF>
            </MODE-GROUP-IREF>
            """,
        )
        result = parser.getModeGroupIRef(element, "MODE-GROUP-IREF")
        assert result is not None

    def test_unknown_mode_group_warning(self, warning_parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <MODE-GROUP-IREF>
                <UNKNOWN-MODE-GROUP-REF>
                    <SHORT-NAME>Unknown</SHORT-NAME>
                </UNKNOWN-MODE-GROUP-REF>
            </MODE-GROUP-IREF>
            """,
        )
        result = warning_parser.getModeGroupIRef(element, "MODE-GROUP-IREF")
        assert result is None


# ===========================================================================
# Merged from test_arxml_parser_system_mapping_gaps.py
# Tests for SystemMapping and Type Mapping handlers (L5373-5421).
# ===========================================================================


def _make_system_mapping():
    """Create a SystemMapping with a MagicMock parent for data-mapping tests."""
    from unittest.mock import MagicMock

    from armodel.models.M2.AUTOSARTemplates.SystemTemplate import SystemMapping

    return SystemMapping(parent=MagicMock(), short_name="TestSystemMapping")


# ==================== readSenderRecRecordElementMapping (L5373-5377) ====================


class TestReadSenderRecRecordElementMapping:
    """Cover readSenderRecRecordElementMapping optional ref handling."""

    def test_sets_all_optional_refs_when_present(self, parser):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
            SenderRecRecordElementMapping,
        )

        mapping = SenderRecRecordElementMapping()
        element = _snip(
            """
            <APPLICATION-RECORD-ELEMENT-REF DEST="RECORD-ELEMENT">/App/Rec1</APPLICATION-RECORD-ELEMENT-REF>
            <IMPLEMENTATION-RECORD-ELEMENT-REF DEST="RECORD-ELEMENT">/Impl/Rec1</IMPLEMENTATION-RECORD-ELEMENT-REF>
            <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Sig/S1</SYSTEM-SIGNAL-REF>
        """
        )
        parser.readSenderRecRecordElementMapping(element, mapping)
        assert mapping.getApplicationRecordElementRef() is not None
        assert mapping.getApplicationRecordElementRef().getValue() == "/App/Rec1"
        assert mapping.getImplementationRecordElementRef() is not None
        assert mapping.getImplementationRecordElementRef().getValue() == "/Impl/Rec1"
        assert mapping.getSystemSignalRef() is not None
        assert mapping.getSystemSignalRef().getValue() == "/Sig/S1"

    def test_keeps_refs_none_when_absent(self, parser):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
            SenderRecRecordElementMapping,
        )

        mapping = SenderRecRecordElementMapping()
        element = _snip("")
        parser.readSenderRecRecordElementMapping(element, mapping)
        assert mapping.getApplicationRecordElementRef() is None
        assert mapping.getImplementationRecordElementRef() is None
        assert mapping.getSystemSignalRef() is None


# ==================== readSenderRecArrayTypeMappingRecordElementMapping (L5379-5387) ====================


class TestReadSenderRecArrayTypeMappingRecordElementMapping:
    """Cover SENDER-REC-RECORD-ELEMENT-MAPPING branch and warning branch."""

    def test_reads_sender_rec_record_element_mapping(self, parser):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
            SenderRecRecordElementMapping,
            SenderRecRecordTypeMapping,
        )

        mapping = SenderRecRecordTypeMapping()
        element = _snip(
            """
            <RECORD-ELEMENT-MAPPINGS>
                <SENDER-REC-RECORD-ELEMENT-MAPPING>
                    <APPLICATION-RECORD-ELEMENT-REF DEST="RECORD-ELEMENT">/App/Rec1</APPLICATION-RECORD-ELEMENT-REF>
                    <IMPLEMENTATION-RECORD-ELEMENT-REF DEST="RECORD-ELEMENT">/Impl/Rec1</IMPLEMENTATION-RECORD-ELEMENT-REF>
                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Sig/S1</SYSTEM-SIGNAL-REF>
                </SENDER-REC-RECORD-ELEMENT-MAPPING>
            </RECORD-ELEMENT-MAPPINGS>
        """
        )
        parser.readSenderRecArrayTypeMappingRecordElementMapping(element, mapping)
        mappings = mapping.getRecordElementMappings()
        assert len(mappings) == 1
        assert isinstance(mappings[0], SenderRecRecordElementMapping)
        assert mappings[0].getSystemSignalRef().getValue() == "/Sig/S1"

    def test_unsupported_record_element_mapping_raises(self, parser):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
            SenderRecRecordTypeMapping,
        )

        mapping = SenderRecRecordTypeMapping()
        element = _snip(
            """
            <RECORD-ELEMENT-MAPPINGS>
                <UNKNOWN-MAPPING>
                    <SHORT-NAME>X</SHORT-NAME>
                </UNKNOWN-MAPPING>
            </RECORD-ELEMENT-MAPPINGS>
        """
        )
        with pytest.raises(NotImplementedError):
            parser.readSenderRecArrayTypeMappingRecordElementMapping(element, mapping)

    def test_unsupported_record_element_mapping_logs_warning(self, warning_parser, caplog):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
            SenderRecRecordTypeMapping,
        )

        mapping = SenderRecRecordTypeMapping()
        element = _snip(
            """
            <RECORD-ELEMENT-MAPPINGS>
                <UNKNOWN-MAPPING>
                    <SHORT-NAME>X</SHORT-NAME>
                </UNKNOWN-MAPPING>
            </RECORD-ELEMENT-MAPPINGS>
        """
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readSenderRecArrayTypeMappingRecordElementMapping(element, mapping)
        assert any("Unsupported RecordElementMapping" in rec.getMessage() for rec in caplog.records)
        assert mapping.getRecordElementMappings() == []

    def test_empty_record_element_mappings(self, parser):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
            SenderRecRecordTypeMapping,
        )

        mapping = SenderRecRecordTypeMapping()
        element = _snip("<RECORD-ELEMENT-MAPPINGS></RECORD-ELEMENT-MAPPINGS>")
        parser.readSenderRecArrayTypeMappingRecordElementMapping(element, mapping)
        assert mapping.getRecordElementMappings() == []


# ==================== readSenderRecRecordTypeMapping (L5389-5391) ====================


class TestReadSenderRecRecordTypeMapping:
    """Cover readSenderRecRecordTypeMapping delegation."""

    def test_delegates_to_composite_and_array_type_mapping(self, parser):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
            SenderRecRecordTypeMapping,
        )

        mapping = SenderRecRecordTypeMapping()
        element = _snip(
            """
            <RECORD-ELEMENT-MAPPINGS>
                <SENDER-REC-RECORD-ELEMENT-MAPPING>
                    <APPLICATION-RECORD-ELEMENT-REF DEST="RECORD-ELEMENT">/App/Rec1</APPLICATION-RECORD-ELEMENT-REF>
                    <IMPLEMENTATION-RECORD-ELEMENT-REF DEST="RECORD-ELEMENT">/Impl/Rec1</IMPLEMENTATION-RECORD-ELEMENT-REF>
                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Sig/S1</SYSTEM-SIGNAL-REF>
                </SENDER-REC-RECORD-ELEMENT-MAPPING>
                <SENDER-REC-RECORD-ELEMENT-MAPPING>
                    <APPLICATION-RECORD-ELEMENT-REF DEST="RECORD-ELEMENT">/App/Rec2</APPLICATION-RECORD-ELEMENT-REF>
                    <IMPLEMENTATION-RECORD-ELEMENT-REF DEST="RECORD-ELEMENT">/Impl/Rec2</IMPLEMENTATION-RECORD-ELEMENT-REF>
                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Sig/S2</SYSTEM-SIGNAL-REF>
                </SENDER-REC-RECORD-ELEMENT-MAPPING>
            </RECORD-ELEMENT-MAPPINGS>
        """
        )
        parser.readSenderRecRecordTypeMapping(element, mapping)
        mappings = mapping.getRecordElementMappings()
        assert len(mappings) == 2
        assert mappings[0].getSystemSignalRef().getValue() == "/Sig/S1"
        assert mappings[1].getSystemSignalRef().getValue() == "/Sig/S2"


# ==================== readSenderReceiverToSignalGroupMappingTypeMapping (L5393-5402) ====================


class TestReadSenderReceiverToSignalGroupMappingTypeMapping:
    """Cover SENDER-REC-RECORD-TYPE-MAPPING branch and warning branch."""

    def test_reads_sender_rec_record_type_mapping(self, parser):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
            SenderReceiverToSignalGroupMapping,
            SenderRecRecordTypeMapping,
        )

        mapping = SenderReceiverToSignalGroupMapping()
        element = _snip(
            """
            <TYPE-MAPPING>
                <SENDER-REC-RECORD-TYPE-MAPPING>
                    <RECORD-ELEMENT-MAPPINGS>
                        <SENDER-REC-RECORD-ELEMENT-MAPPING>
                            <APPLICATION-RECORD-ELEMENT-REF DEST="RECORD-ELEMENT">/App/Rec1</APPLICATION-RECORD-ELEMENT-REF>
                            <IMPLEMENTATION-RECORD-ELEMENT-REF DEST="RECORD-ELEMENT">/Impl/Rec1</IMPLEMENTATION-RECORD-ELEMENT-REF>
                            <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Sig/S1</SYSTEM-SIGNAL-REF>
                        </SENDER-REC-RECORD-ELEMENT-MAPPING>
                    </RECORD-ELEMENT-MAPPINGS>
                </SENDER-REC-RECORD-TYPE-MAPPING>
            </TYPE-MAPPING>
        """
        )
        parser.readSenderReceiverToSignalGroupMappingTypeMapping(element, mapping)
        type_mapping = mapping.getTypeMapping()
        assert type_mapping is not None
        assert isinstance(type_mapping, SenderRecRecordTypeMapping)
        assert len(type_mapping.getRecordElementMappings()) == 1
        assert type_mapping.getRecordElementMappings()[0].getSystemSignalRef().getValue() == "/Sig/S1"

    def test_unsupported_type_mapping_raises(self, parser):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
            SenderReceiverToSignalGroupMapping,
        )

        mapping = SenderReceiverToSignalGroupMapping()
        element = _snip(
            """
            <TYPE-MAPPING>
                <UNKNOWN-TYPE-MAPPING>
                    <SHORT-NAME>X</SHORT-NAME>
                </UNKNOWN-TYPE-MAPPING>
            </TYPE-MAPPING>
        """
        )
        with pytest.raises(NotImplementedError):
            parser.readSenderReceiverToSignalGroupMappingTypeMapping(element, mapping)

    def test_unsupported_type_mapping_logs_warning(self, warning_parser, caplog):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
            SenderReceiverToSignalGroupMapping,
        )

        mapping = SenderReceiverToSignalGroupMapping()
        element = _snip(
            """
            <TYPE-MAPPING>
                <UNKNOWN-TYPE-MAPPING>
                    <SHORT-NAME>X</SHORT-NAME>
                </UNKNOWN-TYPE-MAPPING>
            </TYPE-MAPPING>
        """
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readSenderReceiverToSignalGroupMappingTypeMapping(element, mapping)
        assert any("Unsupported Type Mapping" in rec.getMessage() for rec in caplog.records)
        assert mapping.getTypeMapping() is None

    def test_no_type_mapping_child_keeps_none(self, parser):
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
            SenderReceiverToSignalGroupMapping,
        )

        mapping = SenderReceiverToSignalGroupMapping()
        element = _snip("")
        parser.readSenderReceiverToSignalGroupMappingTypeMapping(element, mapping)
        assert mapping.getTypeMapping() is None


# ==================== readSystemMappingDataMappings (L5409-5421) ====================


class TestReadSystemMappingDataMappings:
    """Cover SENDER-RECEIVER-TO-SIGNAL-MAPPING and SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING branches + warning."""

    def test_reads_sender_receiver_to_signal_mapping(self, parser):
        mapping = _make_system_mapping()
        element = _snip(
            """
            <DATA-MAPPINGS>
                <SENDER-RECEIVER-TO-SIGNAL-MAPPING>
                    <DATA-ELEMENT-IREF>
                        <CONTEXT-COMPOSITION-REF DEST="COMPOSITION-SW-COMPONENT-TYPE">/Cmp/Comp</CONTEXT-COMPOSITION-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Cmp/Comp/sw1</CONTEXT-COMPONENT-REF>
                        <CONTEXT-PORT-REF DEST="P-PORT-PROTOTYPE">/Cmp/Comp/port1</CONTEXT-PORT-REF>
                        <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Iface/If/de1</TARGET-DATA-PROTOTYPE-REF>
                    </DATA-ELEMENT-IREF>
                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Sig/S1</SYSTEM-SIGNAL-REF>
                </SENDER-RECEIVER-TO-SIGNAL-MAPPING>
            </DATA-MAPPINGS>
        """
        )
        parser.readSystemMappingDataMappings(element, mapping)
        data_mappings = mapping.getDataMappings()
        assert len(data_mappings) == 1
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
            SenderReceiverToSignalMapping,
        )

        assert isinstance(data_mappings[0], SenderReceiverToSignalMapping)
        assert data_mappings[0].getSystemSignalRef().getValue() == "/Sig/S1"
        assert data_mappings[0].getDataElementIRef() is not None

    def test_reads_sender_receiver_to_signal_group_mapping(self, parser):
        mapping = _make_system_mapping()
        element = _snip(
            """
            <DATA-MAPPINGS>
                <SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING>
                    <DATA-ELEMENT-IREF>
                        <CONTEXT-COMPOSITION-REF DEST="COMPOSITION-SW-COMPONENT-TYPE">/Cmp/Comp</CONTEXT-COMPOSITION-REF>
                        <CONTEXT-COMPONENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Cmp/Comp/sw1</CONTEXT-COMPONENT-REF>
                        <CONTEXT-PORT-REF DEST="P-PORT-PROTOTYPE">/Cmp/Comp/port1</CONTEXT-PORT-REF>
                        <TARGET-DATA-PROTOTYPE-REF DEST="VARIABLE-DATA-PROTOTYPE">/Iface/If/de1</TARGET-DATA-PROTOTYPE-REF>
                    </DATA-ELEMENT-IREF>
                    <SIGNAL-GROUP-REF DEST="SIGNAL-GROUP">/Sig/Group1</SIGNAL-GROUP-REF>
                    <TYPE-MAPPING>
                        <SENDER-REC-RECORD-TYPE-MAPPING>
                            <RECORD-ELEMENT-MAPPINGS>
                                <SENDER-REC-RECORD-ELEMENT-MAPPING>
                                    <APPLICATION-RECORD-ELEMENT-REF DEST="RECORD-ELEMENT">/App/Rec1</APPLICATION-RECORD-ELEMENT-REF>
                                    <IMPLEMENTATION-RECORD-ELEMENT-REF DEST="RECORD-ELEMENT">/Impl/Rec1</IMPLEMENTATION-RECORD-ELEMENT-REF>
                                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Sig/S1</SYSTEM-SIGNAL-REF>
                                </SENDER-REC-RECORD-ELEMENT-MAPPING>
                            </RECORD-ELEMENT-MAPPINGS>
                        </SENDER-REC-RECORD-TYPE-MAPPING>
                    </TYPE-MAPPING>
                </SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING>
            </DATA-MAPPINGS>
        """
        )
        parser.readSystemMappingDataMappings(element, mapping)
        data_mappings = mapping.getDataMappings()
        assert len(data_mappings) == 1
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import (
            SenderReceiverToSignalGroupMapping,
            SenderRecRecordTypeMapping,
        )

        assert isinstance(data_mappings[0], SenderReceiverToSignalGroupMapping)
        assert data_mappings[0].getSignalGroupRef().getValue() == "/Sig/Group1"
        assert data_mappings[0].getDataElementIRef() is not None
        type_mapping = data_mappings[0].getTypeMapping()
        assert type_mapping is not None
        assert isinstance(type_mapping, SenderRecRecordTypeMapping)
        assert len(type_mapping.getRecordElementMappings()) == 1

    def test_reads_both_signal_and_signal_group_mappings(self, parser):
        mapping = _make_system_mapping()
        element = _snip(
            """
            <DATA-MAPPINGS>
                <SENDER-RECEIVER-TO-SIGNAL-MAPPING>
                    <DATA-ELEMENT-IREF>
                        <CONTEXT-COMPOSITION-REF DEST="COMPOSITION-SW-COMPONENT-TYPE">/Cmp/Comp</CONTEXT-COMPOSITION-REF>
                    </DATA-ELEMENT-IREF>
                    <SYSTEM-SIGNAL-REF DEST="SYSTEM-SIGNAL">/Sig/S1</SYSTEM-SIGNAL-REF>
                </SENDER-RECEIVER-TO-SIGNAL-MAPPING>
                <SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING>
                    <DATA-ELEMENT-IREF>
                        <CONTEXT-COMPOSITION-REF DEST="COMPOSITION-SW-COMPONENT-TYPE">/Cmp/Comp</CONTEXT-COMPOSITION-REF>
                    </DATA-ELEMENT-IREF>
                    <SIGNAL-GROUP-REF DEST="SIGNAL-GROUP">/Sig/Group1</SIGNAL-GROUP-REF>
                </SENDER-RECEIVER-TO-SIGNAL-GROUP-MAPPING>
            </DATA-MAPPINGS>
        """
        )
        parser.readSystemMappingDataMappings(element, mapping)
        data_mappings = mapping.getDataMappings()
        assert len(data_mappings) == 2

    def test_unsupported_data_mapping_raises(self, parser):
        mapping = _make_system_mapping()
        element = _snip(
            """
            <DATA-MAPPINGS>
                <UNKNOWN-MAPPING>
                    <SHORT-NAME>X</SHORT-NAME>
                </UNKNOWN-MAPPING>
            </DATA-MAPPINGS>
        """
        )
        with pytest.raises(NotImplementedError):
            parser.readSystemMappingDataMappings(element, mapping)

    def test_unsupported_data_mapping_logs_warning(self, warning_parser, caplog):
        mapping = _make_system_mapping()
        element = _snip(
            """
            <DATA-MAPPINGS>
                <UNKNOWN-MAPPING>
                    <SHORT-NAME>X</SHORT-NAME>
                </UNKNOWN-MAPPING>
            </DATA-MAPPINGS>
        """
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readSystemMappingDataMappings(element, mapping)
        assert any("Unsupported Data Mapping" in rec.getMessage() for rec in caplog.records)
        assert mapping.getDataMappings() == []

    def test_empty_data_mappings(self, parser):
        mapping = _make_system_mapping()
        element = _snip("<DATA-MAPPINGS></DATA-MAPPINGS>")
        parser.readSystemMappingDataMappings(element, mapping)
        assert mapping.getDataMappings() == []


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestRoleBasedDataTypeAssignment:
    def test_getRoleBasedDataTypeAssignment_with_role(self, parser):
        element = _snip(
            "<ROLE>MyRole</ROLE>" "<USED-IMPLEMENTATION-DATA-TYPE-REF " 'DEST="IMPLEMENTATION-DATA-TYPE">/dt/Impl</USED-IMPLEMENTATION-DATA-TYPE-REF>',
            root_tag="ROLE-BASED-DATA-TYPE-ASSIGNMENT",
        )
        role_based_data_type_assignment_obj = RoleBasedDataTypeAssignment()
        parser.readRoleBasedDataTypeAssignment(element, role_based_data_type_assignment_obj)
        result = role_based_data_type_assignment_obj
        assert result.getRole() is not None
        assert result.getRole().getValue() == "MyRole"
        assert result.getUsedImplementationDataTypeRef() is not None
        assert result.getUsedImplementationDataTypeRef().getValue() == "/dt/Impl"

    def test_getRoleBasedDataTypeAssignment_empty(self, parser):
        element = _snip("", root_tag="ROLE-BASED-DATA-TYPE-ASSIGNMENT")
        role_based_data_type_assignment_obj_2 = RoleBasedDataTypeAssignment()
        parser.readRoleBasedDataTypeAssignment(element, role_based_data_type_assignment_obj_2)
        result = role_based_data_type_assignment_obj_2
        assert result.getRole() is None
        assert result.getUsedImplementationDataTypeRef() is None

    def test_readServiceDependency_with_role_based_data_type_assignment(self, parser):
        from armodel.models import SwcServiceDependency

        dep = SwcServiceDependency(parent=_autosar_root(), short_name="Dep")
        element = _snip(
            "<ASSIGNED-DATA-TYPES>"
            "<ROLE-BASED-DATA-TYPE-ASSIGNMENT>"
            "<ROLE>r</ROLE>"
            "<USED-IMPLEMENTATION-DATA-TYPE-REF DEST='IMPLEMENTATION-DATA-TYPE'>/dt/Impl</USED-IMPLEMENTATION-DATA-TYPE-REF>"
            "</ROLE-BASED-DATA-TYPE-ASSIGNMENT>"
            "</ASSIGNED-DATA-TYPES>",
            root_tag="SERVICE-DEPENDENCY",
        )
        parser.readServiceDependency(element, dep)
        assigned = dep.getAssignedDataType()
        assert assigned is not None
        assert assigned.getRole().getValue() == "r"
        assert assigned.getUsedImplementationDataTypeRef().getValue() == "/dt/Impl"
        assert assigned.getUsedImplementationDataTypeRef().getDest() == "IMPLEMENTATION-DATA-TYPE"

    def test_readServiceDependency_with_diagnostic_relevance(self, parser):
        from armodel.models import SwcServiceDependency

        dep = SwcServiceDependency(parent=_autosar_root(), short_name="Dep")
        element = _snip(
            "<DIAGNOSTIC-RELEVANCE>IS-RELEVANT</DIAGNOSTIC-RELEVANCE>",
            root_tag="SERVICE-DEPENDENCY",
        )
        parser.readServiceDependency(element, dep)
        assert dep.getDiagnosticRelevance() is not None
        assert dep.getDiagnosticRelevance().getValue() == "IS-RELEVANT"

    def test_readServiceDependency_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import SwcServiceDependency

        dep = SwcServiceDependency(parent=_autosar_root(), short_name="Dep")
        element = _snip(
            "<ASSIGNED-DATA-TYPES><BAD/></ASSIGNED-DATA-TYPES>",
            root_tag="SERVICE-DEPENDENCY",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readServiceDependency(element, dep)
        assert any("Unsupported assigned data type" in r.getMessage() for r in caplog.records)


# ==================== SwcServiceDependency assigned ports/data (L623, L631, L776) ====================


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestSwcServiceDependencyAssigned:
    def test_readAssignedData_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import SwcServiceDependency

        dep = SwcServiceDependency(parent=_autosar_root(), short_name="Swsd")
        element = _snip(
            "<ASSIGNED-DATAS><BAD/></ASSIGNED-DATAS>",
            root_tag="SWC-SERVICE-DEPENDENCY",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readSwcServiceDependencyAssignedData(element, dep)
        assert any("Unsupported assigned data" in r.getMessage() for r in caplog.records)

    def test_readAssignedPorts_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import SwcServiceDependency

        dep = SwcServiceDependency(parent=_autosar_root(), short_name="Swsd")
        element = _snip(
            "<ASSIGNED-PORTS><BAD/></ASSIGNED-PORTS>",
            root_tag="SWC-SERVICE-DEPENDENCY",
        )
        with caplog.at_level(logging.ERROR):
            warning_parser.readSwcServiceDependencyAssignedPorts(element, dep)
        assert any("Unsupported assigned ports" in r.getMessage() for r in caplog.records)

    def test_readSwcInternalBehaviorServiceDependencies_unsupported_warns(self, warning_parser, caplog):
        app = ApplicationSwComponentType(parent=_autosar_root(), short_name="App")
        behavior = app.createSwcInternalBehavior("Beh")
        element = _snip("<SERVICE-DEPENDENCYS><BAD/></SERVICE-DEPENDENCYS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readSwcInternalBehaviorServiceDependencies(element, behavior)
        assert any("Unsupported Service Dependencies" in r.getMessage() for r in caplog.records)


class TestSwcServiceDependencyRepresentedPortGroup:
    def test_readRepresentedPortGroup(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        dep = _make_service_dependency()
        element = _snip('<REPRESENTED-PORT-GROUP-REF DEST="PORT-GROUP">/PortGroup/Ref</REPRESENTED-PORT-GROUP-REF>')
        parser.readSwcServiceDependencyRepresentedPortGroup(element, dep)
        ref = dep.getRepresentedPortGroupRef()
        assert ref is not None
        assert ref.getValue() == "/PortGroup/Ref"

    def test_readRepresentedPortGroup_absent_is_none(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        dep = _make_service_dependency()
        element = _snip("<SWC-SERVICE-DEPENDENCY/>")
        parser.readSwcServiceDependencyRepresentedPortGroup(element, dep)
        assert dep.getRepresentedPortGroupRef() is None


# ==================== SwcInternalBehavior IncludedModeDeclarationGroupSet (L813, L840, L845-848) ====================


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestSwcInternalBehaviorIncludedModeDeclaration:
    def test_readIncludedModeDeclarationGroupSets_unsupported_warns(self, warning_parser, caplog):
        app = ApplicationSwComponentType(parent=_autosar_root(), short_name="App")
        behavior = app.createSwcInternalBehavior("Beh")
        element = _snip("<INCLUDED-MODE-DECLARATION-GROUP-SETS><BAD/></INCLUDED-MODE-DECLARATION-GROUP-SETS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readSwcInternalBehaviorIncludedModeDeclarationGroupSets(element, behavior)
        assert any("Unsupported IncludedModeDeclarationGroupSet" in r.getMessage() for r in caplog.records)

    def test_readAtomicSwComponentTypeSwcInternalBehavior_unsupported_warns(self, warning_parser, caplog):
        app = ApplicationSwComponentType(parent=_autosar_root(), short_name="App")
        element = _snip("<INTERNAL-BEHAVIORS><BAD/></INTERNAL-BEHAVIORS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readAtomicSwComponentTypeInternalBehaviors(element, app)
        assert any("Unsupported Internal Behaviors" in r.getMessage() for r in caplog.records)

    def test_getIncludedModeDeclarationGroupSets_returns_groups(self, parser):
        element = _snip(
            "<INCLUDED-MODE-DECLARATION-GROUP-SETS>"
            "<INCLUDED-MODE-DECLARATION-GROUP-SET>"
            "<MODE-DECLARATION-GROUP-REFS>"
            '<MODE-DECLARATION-GROUP-REF DEST="MODE-DECLARATION-GROUP">/mdg</MODE-DECLARATION-GROUP-REF>'
            "</MODE-DECLARATION-GROUP-REFS>"
            "</INCLUDED-MODE-DECLARATION-GROUP-SET>"
            "</INCLUDED-MODE-DECLARATION-GROUP-SETS>"
        )
        result = parser.getIncludedModeDeclarationGroupSets(element)
        assert len(result) == 1


# ==================== BswInternalBehavior addIncludedModeDeclarationGroupSet (L1025) ====================


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestRunnableEntityGaps:
    def test_readModeSwitchPointModeGroupIRef_sets_ref(self, parser):
        from armodel.models import ModeSwitchPoint

        point = ModeSwitchPoint(parent=MagicMock(), short_name="Msp")
        element = _snip(
            "<MODE-GROUP-IREF>"
            "<CONTEXT-IREF>"
            '<CONTEXT-PORT-REF DEST="P-PORT-PROTOTYPE">/pp</CONTEXT-PORT-REF>'
            "<TARGET-REF DEST='MODE-DECLARATION-GROUP-PROTOTYPE'>/t</TARGET-REF>"
            "</CONTEXT-IREF>"
            "<TARGET-REF DEST='MODE-DECLARATION-GROUP-PROTOTYPE'>/t</TARGET-REF>"
            "</MODE-GROUP-IREF>"
        )
        parser.readModeSwitchPointModeGroupIRef(element, point)
        assert point.getModeGroupIRef() is not None

    def test_readRunnableEntityModeSwitchPoints_unsupported_warns(self, warning_parser, caplog):
        app = ApplicationSwComponentType(parent=_autosar_root(), short_name="App")
        behavior = app.createSwcInternalBehavior("Beh")
        entity = behavior.createRunnableEntity("R")
        element = _snip("<MODE-SWITCH-POINTS><BAD/></MODE-SWITCH-POINTS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readRunnableEntityModeSwitchPoints(element, entity)
        assert any("Unsupported Mode Switch Point" in r.getMessage() for r in caplog.records)

    def test_readRunnableEntityArguments_unsupported_warns(self, warning_parser, caplog):
        app = ApplicationSwComponentType(parent=_autosar_root(), short_name="App")
        behavior = app.createSwcInternalBehavior("Beh")
        entity = behavior.createRunnableEntity("R")
        element = _snip("<ARGUMENTS><BAD/></ARGUMENTS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readRunnableEntityArguments(element, entity)
        assert any("Unsupported Arguments of runnable entity" in r.getMessage() for r in caplog.records)

    def test_readRunnableEntityModeAccessPoints_unsupported_warns(self, warning_parser, caplog):
        app = ApplicationSwComponentType(parent=_autosar_root(), short_name="App")
        behavior = app.createSwcInternalBehavior("Beh")
        entity = behavior.createRunnableEntity("R")
        element = _snip("<MODE-ACCESS-POINTS><BAD/></MODE-ACCESS-POINTS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readRunnableEntityModeAccessPoints(element, entity)
        assert any("Unsupported Mode Access Point" in r.getMessage() for r in caplog.records)


# ==================== SwDataDefPros InvalidValue (L1827) ====================


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestGetValueSpecification:
    def test_application_value_specification(self, parser):
        element = _snip("<APPLICATION-VALUE-SPECIFICATION>" "<SHORT-LABEL>lbl</SHORT-LABEL>" "</APPLICATION-VALUE-SPECIFICATION>")
        result = parser.getValueSpecification(element, "APPLICATION-VALUE-SPECIFICATION")
        assert result is not None

    def test_record_value_specification(self, parser):
        element = _snip("<RECORD-VALUE-SPECIFICATION>" "<FIELDS/>" "</RECORD-VALUE-SPECIFICATION>")
        result = parser.getValueSpecification(element, "RECORD-VALUE-SPECIFICATION")
        assert result is not None

    def test_array_value_specification(self, parser):
        element = _snip("<ARRAY-VALUE-SPECIFICATION>" "<ELEMENTS/>" "</ARRAY-VALUE-SPECIFICATION>")
        result = parser.getValueSpecification(element, "ARRAY-VALUE-SPECIFICATION")
        assert result is not None

    def test_text_value_specification(self, parser):
        element = _snip("<TEXT-VALUE-SPECIFICATION>" "<VALUE>txt</VALUE>" "</TEXT-VALUE-SPECIFICATION>")
        result = parser.getValueSpecification(element, "TEXT-VALUE-SPECIFICATION")
        assert result is not None

    def test_constant_reference(self, parser):
        element = _snip("<CONSTANT-REFERENCE>" '<CONSTANT-REF DEST="CONSTANT-SPECIFICATION">/c</CONSTANT-REF>' "</CONSTANT-REFERENCE>")
        result = parser.getValueSpecification(element, "CONSTANT-REFERENCE")
        assert result is not None

    def test_reference_value_specification(self, parser):
        element = _snip('<REFERENCE-VALUE-REF DEST="DATA-PROTOTYPE">/dp</REFERENCE-VALUE-REF>', root_tag="REFERENCE-VALUE-SPECIFICATION")
        result = parser.getValueSpecification(element, "REFERENCE-VALUE-SPECIFICATION")
        assert result is not None
        assert result.getReferenceValueRef().getValue() == "/dp"

    def test_numerical_rule_based_value_specification(self, parser):
        element = _snip("<RULE-BASED-VALUES><RULE>FILL_UNTIL_MAX_SIZE</RULE></RULE-BASED-VALUES>", root_tag="NUMERICAL-RULE-BASED-VALUE-SPECIFICATION")
        result = parser.getValueSpecification(element, "NUMERICAL-RULE-BASED-VALUE-SPECIFICATION")
        assert result is not None
        assert result.getRuleBasedValues().getRule().getValue() == "FILL_UNTIL_MAX_SIZE"

    def test_unsupported_warns(self, warning_parser, caplog):
        # L2697: notImplemented logs in warning mode; an unsupported tag
        # returns None (the historical UnboundLocalError was fixed when the
        # chain's value_spec got an explicit Optional[ValueSpecification] init).
        element = _snip("<UNKNOWN/>")
        with caplog.at_level(logging.ERROR):
            assert warning_parser.getValueSpecification(element, "UNKNOWN") is None
        assert any("Unsupported RecordValueSpecificationField" in r.getMessage() for r in caplog.records)


# ==================== EndToEndProtections (L2835-2839) ====================


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestSystemMappingGaps:
    def _make_system(self):
        pkg = _autosar_root().createARPackage("Pkg")
        return pkg.createSystem("Sys")

    def test_readSystemMappingSwMappings_unsupported_warns(self, warning_parser, caplog):
        system = self._make_system()
        mapping = system.createSystemMapping("Sm")
        element = _snip("<SW-MAPPINGS><BAD/></SW-MAPPINGS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readSystemMappingSwMappings(element, mapping)
        assert any("Unsupported Sw Mapping" in r.getMessage() for r in caplog.records)

    def test_readSystemMappingEcuResourceMappings_unsupported_warns(self, warning_parser, caplog):
        system = self._make_system()
        mapping = system.createSystemMapping("Sm")
        element = _snip("<ECU-RESOURCE-MAPPINGS><BAD/></ECU-RESOURCE-MAPPINGS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readSystemMappingEcuResourceMappings(element, mapping)
        assert any("Unsupported EcuResourceMapping" in r.getMessage() for r in caplog.records)

    def test_readSystemMappingSwImplMappings_unsupported_warns(self, warning_parser, caplog):
        system = self._make_system()
        mapping = system.createSystemMapping("Sm")
        element = _snip("<SW-IMPL-MAPPINGS><BAD/></SW-IMPL-MAPPINGS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readSystemMappingSwImplMappings(element, mapping)
        assert any("Unsupported SwImplMapping" in r.getMessage() for r in caplog.records)

    def test_readSystemMappings_unsupported_warns(self, warning_parser, caplog):
        system = self._make_system()
        element = _snip("<MAPPINGS><BAD/></MAPPINGS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readSystemMappings(element, system)
        assert any("Unsupported Mapping" in r.getMessage() for r in caplog.records)


# ==================== RootSwCompositionPrototype (L5496-5497) ====================


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestRootSwCompositionPrototype:
    def test_readRootSwCompositionPrototype_full(self, parser):
        from armodel.models import System

        system = System(parent=_autosar_root(), short_name="sys")
        element = _snip(
            "<ROOT-SOFTWARE-COMPOSITIONS>"
            "<ROOT-SW-COMPOSITION-PROTOTYPE>"
            "<SHORT-NAME>root</SHORT-NAME>"
            "<CALIBRATION-PARAMETER-VALUE-SET-REFS>"
            "<CALIBRATION-PARAMETER-VALUE-SET-REF DEST='CALIBRATION-PARAMETER-VALUE-SET'>/a</CALIBRATION-PARAMETER-VALUE-SET-REF>"
            "<CALIBRATION-PARAMETER-VALUE-SET-REF DEST='CALIBRATION-PARAMETER-VALUE-SET'>/b</CALIBRATION-PARAMETER-VALUE-SET-REF>"
            "</CALIBRATION-PARAMETER-VALUE-SET-REFS>"
            "<FLAT-MAP-REF DEST='FLAT-MAP'>/fm</FLAT-MAP-REF>"
            "<SOFTWARE-COMPOSITION-TREF DEST='COMPOSITION-SW-COMPONENT-TYPE'>/sc</SOFTWARE-COMPOSITION-TREF>"
            "</ROOT-SW-COMPOSITION-PROTOTYPE>"
            "</ROOT-SOFTWARE-COMPOSITIONS>",
            root_tag="SYSTEM",
        )
        parser.readRootSwCompositionPrototype(element, system)
        prototype = system.getRootSoftwareComposition()
        assert prototype is not None
        assert prototype.getShortName() == "root"
        assert [r.getValue() for r in prototype.getCalibrationParameterValueSetRefs()] == ["/a", "/b"]
        assert prototype.getFlatMapRef().getValue() == "/fm"
        assert prototype.getSoftwareCompositionTRef().getValue() == "/sc"

    def test_readRootSwCompositionPrototype_empty_list(self, parser):
        from armodel.models import System

        system = System(parent=_autosar_root(), short_name="sys")
        element = _snip(
            "<ROOT-SOFTWARE-COMPOSITIONS>" "<ROOT-SW-COMPOSITION-PROTOTYPE>" "<SHORT-NAME>root</SHORT-NAME>" "</ROOT-SW-COMPOSITION-PROTOTYPE>" "</ROOT-SOFTWARE-COMPOSITIONS>",
            root_tag="SYSTEM",
        )
        parser.readRootSwCompositionPrototype(element, system)
        prototype = system.getRootSoftwareComposition()
        assert prototype is not None
        assert prototype.getCalibrationParameterValueSetRefs() == []

    def test_readRootSwCompositionPrototype_duplicate_warns(self, warning_parser, caplog):
        system_pkg = _autosar_root().createARPackage("SysPkg")
        system = system_pkg.createSystem("Sys")
        proto = system.createRootSoftwareComposition("Root")
        AUTOSAR.getInstance().setRootSwCompositionPrototype(proto)
        element = _snip("<ROOT-SOFTWARE-COMPOSITIONS>" "<ROOT-SW-COMPOSITION-PROTOTYPE>" "<SHORT-NAME>Root2</SHORT-NAME>" "</ROOT-SW-COMPOSITION-PROTOTYPE>" "</ROOT-SOFTWARE-COMPOSITIONS>")
        with caplog.at_level(logging.WARNING):
            warning_parser.readRootSwCompositionPrototype(element, system)
        assert any("has already been set" in r.getMessage() or "RootSwComposition" in r.getMessage() for r in caplog.records)


# ==================== LifeCycleInfoSet (L5545) ====================


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestClientServerInterfaceMapping:
    def test_readOperationMappings_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import ClientServerInterfaceMapping

        mapping = ClientServerInterfaceMapping(parent=MagicMock(), short_name="Csim")
        element = _snip("<OPERATION-MAPPINGS><BAD/></OPERATION-MAPPINGS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readClientServerInterfaceMappingOperationMappings(element, mapping)
        assert any("Unsupported Operation Mapping" in r.getMessage() for r in caplog.records)


# ==================== DiagEventDebounceAlgorithm (L687-692) ====================
