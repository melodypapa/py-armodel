"""Reader/writer round-trip tests for PortPrototype annotation classes."""

import tempfile
import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, RefType
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ApplicationAttributes import (
    ClientServerAnnotation,
    DataLimitKindEnum,
    DelegatedPortAnnotation,
    FilterDebouncingEnum,
    IoHwAbstractionServerAnnotation,
    ModePortAnnotation,
    NvDataPortAnnotation,
    ParameterPortAnnotation,
    ProcessingKindEnum,
    PulseTestEnum,
    SenderAnnotation,
    SignalFanEnum,
    TriggerPortAnnotation,
)
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def _ref(value, dest):
    ref = RefType()
    ref.setValue(value)
    ref.setDest(dest)
    return ref


def _bool(value):
    b = Boolean()
    b.setValue("true" if value else "false")
    return b


class TestPortPrototypeAnnotationsRoundTrip:
    def _build(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        pkg = document.createARPackage("AUTOSAR")
        swc = pkg.createApplicationSwComponentType("App")
        port = swc.createPRPortPrototype("Port")

        cs = ClientServerAnnotation()
        cs.setOperationRef(_ref("/If/Op", "CLIENT-SERVER-OPERATION"))
        port.addClientServerAnnotation(cs)

        delegated = DelegatedPortAnnotation()
        delegated.setSignalFan(SignalFanEnum().setValue(SignalFanEnum.NFOLD))
        port.setDelegatedPortAnnotation(delegated)

        io = IoHwAbstractionServerAnnotation()
        io.setFilteringDebouncing(FilterDebouncingEnum().setValue(FilterDebouncingEnum.DEBOUNCE_DATA))
        io.setPulseTest(PulseTestEnum().setValue(PulseTestEnum.ENABLE))
        io.setTriggerRef(_ref("/Trig", "TRIGGER"))
        port.addIoHwAbstractionServerAnnotation(io)

        mode = ModePortAnnotation()
        mode.setModeGroupRef(_ref("/Mode", "MODE-DECLARATION-GROUP-PROTOTYPE"))
        port.addModePortAnnotation(mode)

        nv = NvDataPortAnnotation()
        nv.setVariableRef(_ref("/Nv", "VARIABLE-DATA-PROTOTYPE"))
        port.addNvDataPortAnnotation(nv)

        param = ParameterPortAnnotation()
        param.setParameterRef(_ref("/Param", "PARAMETER-DATA-PROTOTYPE"))
        port.addParameterPortAnnotation(param)

        sr = SenderAnnotation()
        sr.setComputed(_bool(True))
        sr.setDataElementRef(_ref("/Data", "VARIABLE-DATA-PROTOTYPE"))
        sr.setLimitKind(DataLimitKindEnum().setValue(DataLimitKindEnum.MAX))
        sr.setProcessingKind(ProcessingKindEnum().setValue(ProcessingKindEnum.FILTERED))
        port.addSenderReceiverAnnotation(sr)

        trig = TriggerPortAnnotation()
        trig.setTriggerRef(_ref("/Trig2", "TRIGGER"))
        port.addTriggerPortAnnotation(trig)

        return document

    def test_round_trip(self):
        document = self._build()
        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            port_2 = document_2.getARPackages()[0].getAtomicSwComponentTypes()[0].getPRPortPrototypes()[0]

            cs_list = port_2.getClientServerAnnotations()
            assert len(cs_list) == 1
            assert cs_list[0].getOperationRef().getValue() == "/If/Op"
            assert cs_list[0].getOperationRef().getDest() == "CLIENT-SERVER-OPERATION"

            delegated = port_2.getDelegatedPortAnnotation()
            assert delegated is not None
            assert isinstance(delegated.getSignalFan(), SignalFanEnum)
            assert delegated.getSignalFan().getValue() == SignalFanEnum.NFOLD

            io_list = port_2.getIoHwAbstractionServerAnnotations()
            assert len(io_list) == 1
            assert isinstance(io_list[0].getFilteringDebouncing(), FilterDebouncingEnum)
            assert io_list[0].getFilteringDebouncing().getValue() == FilterDebouncingEnum.DEBOUNCE_DATA
            assert isinstance(io_list[0].getPulseTest(), PulseTestEnum)
            assert io_list[0].getPulseTest().getValue() == PulseTestEnum.ENABLE
            assert io_list[0].getTriggerRef() is None

            mode_list = port_2.getModePortAnnotations()
            assert len(mode_list) == 1
            assert mode_list[0].getModeGroupRef().getValue() == "/Mode"

            nv_list = port_2.getNvDataPortAnnotations()
            assert len(nv_list) == 1
            assert nv_list[0].getVariableRef().getValue() == "/Nv"

            param_list = port_2.getParameterPortAnnotations()
            assert len(param_list) == 1
            assert param_list[0].getParameterRef().getValue() == "/Param"

            sr_list = port_2.getSenderReceiverAnnotations()
            assert len(sr_list) == 1
            assert sr_list[0].getComputed().getValue() is True
            assert sr_list[0].getDataElementRef().getValue() == "/Data"
            assert isinstance(sr_list[0].getLimitKind(), DataLimitKindEnum)
            assert sr_list[0].getLimitKind().getValue() == DataLimitKindEnum.MAX
            assert isinstance(sr_list[0].getProcessingKind(), ProcessingKindEnum)
            assert sr_list[0].getProcessingKind().getValue() == ProcessingKindEnum.FILTERED
            assert isinstance(sr_list[0], SenderAnnotation)

            trig_list = port_2.getTriggerPortAnnotations()
            assert len(trig_list) == 1
            assert trig_list[0].getTriggerRef().getValue() == "/Trig2"
        finally:
            import os

            if os.path.exists(file_path):
                os.remove(file_path)


class TestReadIoHwAbstractionServerAnnotation:
    NS = "http://autosar.org/schema/r4.0"

    def _element(self):
        return ET.fromstring(
            "<IO-HW-ABSTRACTION-SERVER-ANNOTATION xmlns='%s'>"
            "<FILTERING-DEBOUNCING>%s</FILTERING-DEBOUNCING>"
            "<PULSE-TEST>%s</PULSE-TEST>"
            "<TRIGGER-REF DEST='TRIGGER'>/Trig</TRIGGER-REF>"
            "<ARGUMENT-REF DEST='ARGUMENT-DATA-PROTOTYPE'>/Arg</ARGUMENT-REF>"
            "<BSW-RESOLUTION>1.5</BSW-RESOLUTION>"
            "<DATA-ELEMENT-REF DEST='VARIABLE-DATA-PROTOTYPE'>/Data</DATA-ELEMENT-REF>"
            "<FAILURE-MONITORING-REF DEST='IDENTIFIABLE'>/Fm</FAILURE-MONITORING-REF>"
            "</IO-HW-ABSTRACTION-SERVER-ANNOTATION>" % (self.NS, FilterDebouncingEnum.DEBOUNCE_DATA, PulseTestEnum.ENABLE)
        )

    def test_named_reader_fills_passed_instance(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        annotation = IoHwAbstractionServerAnnotation()
        ARXMLParser().readIoHwAbstractionServerAnnotation(self._element(), annotation)

        assert annotation.getFilteringDebouncing().getValue() == FilterDebouncingEnum.DEBOUNCE_DATA
        assert annotation.getPulseTest().getValue() == PulseTestEnum.ENABLE
        assert annotation.getTriggerRef().getValue() == "/Trig"
        assert annotation.getTriggerRef().getDest() == "TRIGGER"
        assert annotation.getArgumentRef().getValue() == "/Arg"
        assert float(annotation.getBswResolution().getValue()) == 1.5
        assert annotation.getDataElementRef().getValue() == "/Data"
        assert annotation.getFailureMonitoringRef().getValue() == "/Fm"

    def test_named_reader_absent_members_stay_none(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = ET.fromstring("<IO-HW-ABSTRACTION-SERVER-ANNOTATION xmlns='%s'/>" % self.NS)
        annotation = IoHwAbstractionServerAnnotation()
        ARXMLParser().readIoHwAbstractionServerAnnotation(element, annotation)

        assert annotation.getFilteringDebouncing() is None
        assert annotation.getPulseTest() is None
        assert annotation.getTriggerRef() is None
        assert annotation.getArgumentRef() is None
        assert annotation.getBswResolution() is None
        assert annotation.getDataElementRef() is None
        assert annotation.getFailureMonitoringRef() is None


class TestReadClientServerAnnotation:
    NS = "http://autosar.org/schema/r4.0"

    def test_named_reader_fills_passed_instance(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = ET.fromstring("<CLIENT-SERVER-ANNOTATION xmlns='%s'>" "<OPERATION-REF DEST='CLIENT-SERVER-OPERATION'>/Swc/Op</OPERATION-REF>" "</CLIENT-SERVER-ANNOTATION>" % self.NS)
        annotation = ClientServerAnnotation()
        ARXMLParser().readClientServerAnnotation(element, annotation)

        assert annotation.getOperationRef().getValue() == "/Swc/Op"
        assert annotation.getOperationRef().getDest() == "CLIENT-SERVER-OPERATION"

    def test_named_reader_absent_member_stays_none(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = ET.fromstring("<CLIENT-SERVER-ANNOTATION xmlns='%s'/>" % self.NS)
        annotation = ClientServerAnnotation()
        ARXMLParser().readClientServerAnnotation(element, annotation)

        assert annotation.getOperationRef() is None


class TestReadModePortAnnotation:
    NS = "http://autosar.org/schema/r4.0"

    def test_named_reader_fills_passed_instance(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = ET.fromstring("<MODE-PORT-ANNOTATION xmlns='%s'>" "<MODE-GROUP-REF DEST='MODE-GROUP'>/Swc/Mg</MODE-GROUP-REF>" "</MODE-PORT-ANNOTATION>" % self.NS)
        annotation = ModePortAnnotation()
        ARXMLParser().readModePortAnnotation(element, annotation)

        assert annotation.getModeGroupRef().getValue() == "/Swc/Mg"
        assert annotation.getModeGroupRef().getDest() == "MODE-GROUP"

    def test_named_reader_absent_member_stays_none(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = ET.fromstring("<MODE-PORT-ANNOTATION xmlns='%s'/>" % self.NS)
        annotation = ModePortAnnotation()
        ARXMLParser().readModePortAnnotation(element, annotation)

        assert annotation.getModeGroupRef() is None


class TestReadNvDataPortAnnotation:
    NS = "http://autosar.org/schema/r4.0"

    def test_named_reader_fills_passed_instance(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = ET.fromstring("<NV-DATA-PORT-ANNOTATION xmlns='%s'>" "<VARIABLE-REF DEST='VARIABLE-DATA-PROTOTYPE'>/Swc/Var</VARIABLE-REF>" "</NV-DATA-PORT-ANNOTATION>" % self.NS)
        annotation = NvDataPortAnnotation()
        ARXMLParser().readNvDataPortAnnotation(element, annotation)

        assert annotation.getVariableRef().getValue() == "/Swc/Var"
        assert annotation.getVariableRef().getDest() == "VARIABLE-DATA-PROTOTYPE"

    def test_named_reader_absent_member_stays_none(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = ET.fromstring("<NV-DATA-PORT-ANNOTATION xmlns='%s'/>" % self.NS)
        annotation = NvDataPortAnnotation()
        ARXMLParser().readNvDataPortAnnotation(element, annotation)

        assert annotation.getVariableRef() is None


class TestReadParameterPortAnnotation:
    NS = "http://autosar.org/schema/r4.0"

    def test_named_reader_fills_passed_instance(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = ET.fromstring("<PARAMETER-PORT-ANNOTATION xmlns='%s'>" "<PARAMETER-REF DEST='PARAMETER-DATA-PROTOTYPE'>/Swc/Param</PARAMETER-REF>" "</PARAMETER-PORT-ANNOTATION>" % self.NS)
        annotation = ParameterPortAnnotation()
        ARXMLParser().readParameterPortAnnotation(element, annotation)

        assert annotation.getParameterRef().getValue() == "/Swc/Param"
        assert annotation.getParameterRef().getDest() == "PARAMETER-DATA-PROTOTYPE"

    def test_named_reader_absent_member_stays_none(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = ET.fromstring("<PARAMETER-PORT-ANNOTATION xmlns='%s'/>" % self.NS)
        annotation = ParameterPortAnnotation()
        ARXMLParser().readParameterPortAnnotation(element, annotation)

        assert annotation.getParameterRef() is None


class TestReadTriggerPortAnnotation:
    NS = "http://autosar.org/schema/r4.0"

    def test_named_reader_fills_passed_instance(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = ET.fromstring("<TRIGGER-PORT-ANNOTATION xmlns='%s'>" "<TRIGGER-REF DEST='IDENTIFIABLE'>/Swc/Trig</TRIGGER-REF>" "</TRIGGER-PORT-ANNOTATION>" % self.NS)
        annotation = TriggerPortAnnotation()
        ARXMLParser().readTriggerPortAnnotation(element, annotation)

        assert annotation.getTriggerRef().getValue() == "/Swc/Trig"
        assert annotation.getTriggerRef().getDest() == "IDENTIFIABLE"

    def test_named_reader_absent_member_stays_none(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = ET.fromstring("<TRIGGER-PORT-ANNOTATION xmlns='%s'/>" % self.NS)
        annotation = TriggerPortAnnotation()
        ARXMLParser().readTriggerPortAnnotation(element, annotation)

        assert annotation.getTriggerRef() is None


class TestReadDelegatedPortAnnotation:
    NS = "http://autosar.org/schema/r4.0"

    def test_named_reader_fills_passed_instance(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = ET.fromstring("<DELEGATED-PORT-ANNOTATION xmlns='%s'>" "<SIGNAL-FAN>%s</SIGNAL-FAN>" "</DELEGATED-PORT-ANNOTATION>" % (self.NS, SignalFanEnum.NFOLD))
        annotation = DelegatedPortAnnotation()
        ARXMLParser().readDelegatedPortAnnotation(element, annotation)

        assert annotation.getSignalFan().getValue() == SignalFanEnum.NFOLD

    def test_named_reader_absent_member_stays_none(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = ET.fromstring("<DELEGATED-PORT-ANNOTATION xmlns='%s'/>" % self.NS)
        annotation = DelegatedPortAnnotation()
        ARXMLParser().readDelegatedPortAnnotation(element, annotation)

        assert annotation.getSignalFan() is None
