"""Writer tests for TDEventCom (abstract COM timing event base, Table 3.29)."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventCom import (
    TDEventCom,
    TDEventCycleStart,
    TDEventFrClusterCycleStart,
    TDEventTTCanCycleStart,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    Integer,
    RefType,
)
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


class ConcreteTDEventCom(TDEventCom):
    pass


class ConcreteTDEventCycleStart(TDEventCycleStart):
    pass


class TestWriteTDEventCom:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_write_with_ecu_instance_ref(self):
        parent = self._parent()
        event = ConcreteTDEventCom(parent, "Com1")
        event.setEcuInstanceRef(RefType().setValue("/AUTOSAR/Ecu1").setDest("ECU-INSTANCE"))
        element = ET.Element("TD-EVENT-COM")
        ARXMLWriterR4_0_3().writeTDEventCom(element, event)
        ref = element.find("ECU-INSTANCE-REF")
        assert ref is not None
        assert ref.text == "/AUTOSAR/Ecu1"
        assert ref.attrib["DEST"] == "ECU-INSTANCE"

    def test_write_roundtrip(self):
        parent = self._parent()
        event = ConcreteTDEventCom(parent, "Com1")
        event.setEcuInstanceRef(RefType().setValue("/AUTOSAR/Ecu1").setDest("ECU-INSTANCE"))
        element = ET.Element("TD-EVENT-COM", {"xmlns": NS})
        ARXMLWriterR4_0_3().writeTDEventCom(element, event)
        reparsed_el = ET.fromstring(ET.tostring(element))
        reparsed = ConcreteTDEventCom(parent, "Com1")
        ARXMLParser().readTDEventCom(reparsed_el, reparsed)
        assert reparsed.getEcuInstanceRef().getValue() == "/AUTOSAR/Ecu1"
        assert reparsed.getEcuInstanceRef().getDest() == "ECU-INSTANCE"

    def test_write_empty(self):
        parent = self._parent()
        event = ConcreteTDEventCom(parent, "Com1")
        element = ET.Element("TD-EVENT-COM")
        ARXMLWriterR4_0_3().writeTDEventCom(element, event)
        assert element.find("ECU-INSTANCE-REF") is None


class TestWriteTDEventCycleStart:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_write_cycle_repetition(self):
        parent = self._parent()
        event = ConcreteTDEventCycleStart(parent, "Cyc1")
        event.setCycleRepetition(Integer().setValue(4))
        element = ET.Element("TD-EVENT-CYCLE-START")
        ARXMLWriterR4_0_3().writeTDEventCycleStart(element, event)
        rep = element.find("CYCLE-REPETITION")
        assert rep is not None
        assert rep.text == "4"

    def test_write_roundtrip(self):
        parent = self._parent()
        event = ConcreteTDEventCycleStart(parent, "Cyc1")
        event.setCycleRepetition(Integer().setValue(4))
        element = ET.Element("TD-EVENT-CYCLE-START", {"xmlns": NS})
        ARXMLWriterR4_0_3().writeTDEventCycleStart(element, event)
        reparsed_el = ET.fromstring(ET.tostring(element))
        reparsed = ConcreteTDEventCycleStart(parent, "Cyc1")
        ARXMLParser().readTDEventCycleStart(reparsed_el, reparsed)
        assert reparsed.getCycleRepetition().getValue() == 4

    def test_write_empty(self):
        parent = self._parent()
        event = ConcreteTDEventCycleStart(parent, "Cyc1")
        element = ET.Element("TD-EVENT-CYCLE-START")
        ARXMLWriterR4_0_3().writeTDEventCycleStart(element, event)
        assert element.find("CYCLE-REPETITION") is None


class TestWriteTDEventFrClusterCycleStart:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_write_fr_cluster_ref(self):
        parent = self._parent()
        event = TDEventFrClusterCycleStart(parent, "FrCyc1")
        event.setFrClusterRef(RefType().setValue("/AUTOSAR/FrCluster1").setDest("FLEXRAY-CLUSTER"))
        parent_2 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventFrClusterCycleStart(parent_2, event)
        element = parent_2.find("TD-EVENT-FR-CLUSTER-CYCLE-START")
        assert element is not None
        ref = element.find("FR-CLUSTER-REF")
        assert ref is not None
        assert ref.text == "/AUTOSAR/FrCluster1"
        assert ref.attrib["DEST"] == "FLEXRAY-CLUSTER"

    def test_write_inherited_cycle_repetition(self):
        parent = self._parent()
        event = TDEventFrClusterCycleStart(parent, "FrCyc1")
        event.setCycleRepetition(Integer().setValue(4))
        parent_3 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventFrClusterCycleStart(parent_3, event)
        element = parent_3.find("TD-EVENT-FR-CLUSTER-CYCLE-START")
        assert element is not None
        assert element.find("CYCLE-REPETITION").text == "4"

    def test_write_roundtrip(self):
        parent = self._parent()
        event = TDEventFrClusterCycleStart(parent, "FrCyc1")
        event.setFrClusterRef(RefType().setValue("/AUTOSAR/FrCluster1").setDest("FLEXRAY-CLUSTER"))
        event.setCycleRepetition(Integer().setValue(4))
        parent_4 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventFrClusterCycleStart(parent_4, event)
        element = parent_4.find("TD-EVENT-FR-CLUSTER-CYCLE-START")
        assert element is not None
        element.set("xmlns", NS)
        reparsed_el = ET.fromstring(ET.tostring(element))
        reparsed = TDEventFrClusterCycleStart(parent, "FrCyc1")
        ARXMLParser().readTDEventFrClusterCycleStart(reparsed_el, reparsed)
        assert reparsed.getFrClusterRef().getValue() == "/AUTOSAR/FrCluster1"
        assert reparsed.getFrClusterRef().getDest() == "FLEXRAY-CLUSTER"
        assert reparsed.getCycleRepetition().getValue() == 4

    def test_write_empty(self):
        parent = self._parent()
        event = TDEventFrClusterCycleStart(parent, "FrCyc1")
        parent_5 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventFrClusterCycleStart(parent_5, event)
        element = parent_5.find("TD-EVENT-FR-CLUSTER-CYCLE-START")
        assert element is not None
        assert element.find("FR-CLUSTER-REF") is None


class TestWriteTDEventTTCanCycleStart:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_write_tt_can_cluster_ref(self):
        parent = self._parent()
        event = TDEventTTCanCycleStart(parent, "TtCyc1")
        event.setTtCanClusterRef(RefType().setValue("/AUTOSAR/TtCanCluster1").setDest("TTCAN-CLUSTER"))
        parent_6 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventTTCanCycleStart(parent_6, event)
        element = parent_6.find("TD-EVENT-TT-CAN-CYCLE-START")
        assert element is not None
        ref = element.find("TT-CAN-CLUSTER-REF")
        assert ref is not None
        assert ref.text == "/AUTOSAR/TtCanCluster1"
        assert ref.attrib["DEST"] == "TTCAN-CLUSTER"

    def test_write_inherited_cycle_repetition(self):
        parent = self._parent()
        event = TDEventTTCanCycleStart(parent, "TtCyc1")
        event.setCycleRepetition(Integer().setValue(4))
        parent_7 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventTTCanCycleStart(parent_7, event)
        element = parent_7.find("TD-EVENT-TT-CAN-CYCLE-START")
        assert element is not None
        assert element.find("CYCLE-REPETITION").text == "4"

    def test_write_roundtrip(self):
        parent = self._parent()
        event = TDEventTTCanCycleStart(parent, "TtCyc1")
        event.setTtCanClusterRef(RefType().setValue("/AUTOSAR/TtCanCluster1").setDest("TTCAN-CLUSTER"))
        event.setCycleRepetition(Integer().setValue(4))
        parent_8 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventTTCanCycleStart(parent_8, event)
        element = parent_8.find("TD-EVENT-TT-CAN-CYCLE-START")
        assert element is not None
        element.set("xmlns", NS)
        reparsed_el = ET.fromstring(ET.tostring(element))
        reparsed = TDEventTTCanCycleStart(parent, "TtCyc1")
        ARXMLParser().readTDEventTTCanCycleStart(reparsed_el, reparsed)
        assert reparsed.getTtCanClusterRef().getValue() == "/AUTOSAR/TtCanCluster1"
        assert reparsed.getTtCanClusterRef().getDest() == "TTCAN-CLUSTER"
        assert reparsed.getCycleRepetition().getValue() == 4

    def test_write_empty(self):
        parent = self._parent()
        event = TDEventTTCanCycleStart(parent, "TtCyc1")
        parent_9 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventTTCanCycleStart(parent_9, event)
        element = parent_9.find("TD-EVENT-TT-CAN-CYCLE-START")
        assert element is not None
        assert element.find("TT-CAN-CLUSTER-REF") is None
