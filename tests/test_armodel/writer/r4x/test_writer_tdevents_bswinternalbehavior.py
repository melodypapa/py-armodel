"""Writer tests for TDEventBswInternalBehavior (Table 3.42)."""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Timing.TimingDescription.TimingDescriptionEvents.TDEventBswInternalBehavior import (
    TDEventBswInternalBehavior,
    TDEventBswInternalBehaviorTypeEnum,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    RefType,
)
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"


class TestWriteTDEventBswInternalBehavior:
    def _parent(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        return document.createARPackage("AUTOSAR")

    def test_write_bsw_module_entity_ref(self):
        parent = self._parent()
        event = TDEventBswInternalBehavior(parent, "Bsw1")
        event.setBswModuleEntityRef(RefType().setValue("/AUTOSAR/BswModuleEntity1").setDest("BSW-MODULE-ENTITY"))
        parent_2 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventBswInternalBehavior(parent_2, event)
        element = parent_2.find("TD-EVENT-BSW-INTERNAL-BEHAVIOR")
        assert element is not None
        ref = element.find("BSW-MODULE-ENTITY-REF")
        assert ref is not None
        assert ref.text == "/AUTOSAR/BswModuleEntity1"
        assert ref.attrib["DEST"] == "BSW-MODULE-ENTITY"

    def test_write_td_event_type(self):
        parent = self._parent()
        event = TDEventBswInternalBehavior(parent, "Bsw1")
        enum = TDEventBswInternalBehaviorTypeEnum()
        enum.setValue(TDEventBswInternalBehaviorTypeEnum.BSW_MODULE_ENTITY_TERMINATED)
        event.setTdEventBswInternalBehaviorType(enum)
        parent_3 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventBswInternalBehavior(parent_3, event)
        element = parent_3.find("TD-EVENT-BSW-INTERNAL-BEHAVIOR")
        assert element is not None
        type_el = element.find("TD-EVENT-BSW-INTERNAL-BEHAVIOR-TYPE")
        assert type_el is not None
        assert type_el.text == "BSW-MODULE-ENTITY-TERMINATED"

    def test_write_roundtrip(self):
        parent = self._parent()
        event = TDEventBswInternalBehavior(parent, "Bsw1")
        event.setBswModuleEntityRef(RefType().setValue("/AUTOSAR/BswModuleEntity1").setDest("BSW-MODULE-ENTITY"))
        enum = TDEventBswInternalBehaviorTypeEnum()
        enum.setValue(TDEventBswInternalBehaviorTypeEnum.BSW_MODULE_ENTITY_STARTED)
        event.setTdEventBswInternalBehaviorType(enum)
        parent_4 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventBswInternalBehavior(parent_4, event)
        element = parent_4.find("TD-EVENT-BSW-INTERNAL-BEHAVIOR")
        assert element is not None
        element.set("xmlns", NS)
        reparsed_el = ET.fromstring(ET.tostring(element))
        reparsed = TDEventBswInternalBehavior(parent, "Bsw1")
        ARXMLParser().readTDEventBswInternalBehavior(reparsed_el, reparsed)
        assert reparsed.getBswModuleEntityRef().getValue() == "/AUTOSAR/BswModuleEntity1"
        assert reparsed.getBswModuleEntityRef().getDest() == "BSW-MODULE-ENTITY"
        assert reparsed.getTdEventBswInternalBehaviorType().getValue() == TDEventBswInternalBehaviorTypeEnum.BSW_MODULE_ENTITY_STARTED

    def test_write_empty(self):
        parent = self._parent()
        event = TDEventBswInternalBehavior(parent, "Bsw1")
        parent_5 = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeTDEventBswInternalBehavior(parent_5, event)
        element = parent_5.find("TD-EVENT-BSW-INTERNAL-BEHAVIOR")
        assert element is not None
        assert element.find("BSW-MODULE-ENTITY-REF") is None
        assert element.find("TD-EVENT-BSW-INTERNAL-BEHAVIOR-TYPE") is None
