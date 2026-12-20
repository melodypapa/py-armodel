"""Writer round-trip tests for DataPrototype.swDataDefProps (SWCT Table 5.28).

Builds a concrete VariableDataPrototype (a DataPrototype subclass) carrying
SwDataDefProps, writes it, re-parses, and asserts the aggregation survives the
round-trip -- confirming writeDataPrototype / readDataPrototype coverage.
"""

import os
import tempfile

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps
from armodel.parser.arxml_parser import ARXMLParser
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
