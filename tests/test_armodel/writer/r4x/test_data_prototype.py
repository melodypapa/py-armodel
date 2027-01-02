"""Writer round-trip tests for DataPrototype.swDataDefProps (SWCT Table 5.28).

Builds a concrete VariableDataPrototype (a DataPrototype subclass) carrying
SwDataDefProps, writes it, re-parses, and asserts the aggregation survives the
round-trip -- confirming writeDataPrototype / readDataPrototype coverage.
"""

import os
import tempfile
import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.legacy.arxml_writer_r2_0 import ARXMLWriterR2_0
from armodel.writer.legacy.arxml_writer_r2_1_18 import ARXMLWriterR2_1_18
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


class TestDataPrototypeWriter:
    def test_round_trip_sw_data_def_props(self):
        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()

        pkg = document.createARPackage("Pkg")
        sr_if = pkg.createSenderReceiverInterface("SR")
        prototype = sr_if.createDataElement("DE")

        props = SwDataDefProps()
        props.setSwAddrMethodRef(RefType().setValue("/AUTOSAR/SwAddrMethods/ram").setDest("SW-ADDR-METHOD"))
        prototype.setSwDataDefProps(props)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            prototype_2 = document_2.getARPackages()[0].getSenderReceiverInterfaces()[0].getDataElements()[0]
            props_2 = prototype_2.getSwDataDefProps()
            assert props_2 is not None
            assert props_2.getSwAddrMethodRef().getDest() == "SW-ADDR-METHOD"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_r2_0_omits_sw_data_def_props_while_r2_1_18_emits_it(self):
        document = AUTOSAR.getInstance()
        document.clear()

        pkg = document.createARPackage("Pkg")
        prototype = pkg.createSenderReceiverInterface("SR").createDataElement("DE")
        props = SwDataDefProps()
        props.setSwAddrMethodRef(RefType().setValue("/AUTOSAR/SwAddrMethods/ram").setDest("SW-ADDR-METHOD"))
        prototype.setSwDataDefProps(props)

        parent_r2_0 = ET.Element("DATA-ELEMENT")
        ARXMLWriterR2_0().writeDataPrototype(parent_r2_0, prototype)
        assert parent_r2_0.find("SW-DATA-DEF-PROPS") is None
        assert parent_r2_0.find("SHORT-NAME").text == "DE"

        parent_r2_1_18 = ET.Element("DATA-ELEMENT")
        writer_r2_1_18 = ARXMLWriterR2_1_18()
        writer_r2_1_18.writeSwPointerTargetProps = lambda element, props: None
        writer_r2_1_18.writeDataPrototype(parent_r2_1_18, prototype)
        assert parent_r2_1_18.find("SW-DATA-DEF-PROPS") is not None
