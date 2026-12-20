"""Writer tests for BusMirrorCanIdRangeMapping (SystemTemplate TPS Table 6.329, p.702).

The expected XML uses the XSD-valid element order from the group
BUS-MIRROR-CAN-ID-RANGE-MAPPING in ``src/armodel/validation/schemas/R23-11/AUTOSAR_00052.xsd``:
DESTINATION-BASE-ID, SOURCE-CAN-ID-CODE, SOURCE-CAN-ID-MASK.
"""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import BusMirrorCanIdRangeMapping
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


class TestBusMirrorCanIdRangeMappingWriter:
    def test_write_full_element_order_and_values(self):
        writer = ARXMLWriterR4_0_3()
        mapping = BusMirrorCanIdRangeMapping()
        mapping.setDestinationBaseId(PositiveInteger().setValue("16"))
        mapping.setSourceCanIdCode(PositiveInteger().setValue("40"))
        mapping.setSourceCanIdMask(PositiveInteger().setValue("7"))

        parent = ET.Element("PARENT")
        writer.writeBusMirrorCanIdRangeMapping(parent, mapping)

        child = parent[0]
        assert child.tag == "BUS-MIRROR-CAN-ID-RANGE-MAPPING"
        tags = [element.tag for element in child]
        assert tags == ["DESTINATION-BASE-ID", "SOURCE-CAN-ID-CODE", "SOURCE-CAN-ID-MASK"]
        assert child.find("DESTINATION-BASE-ID").text == "16"
        assert child.find("SOURCE-CAN-ID-CODE").text == "40"
        assert child.find("SOURCE-CAN-ID-MASK").text == "7"

    def test_write_empty_omits_all_elements(self):
        writer = ARXMLWriterR4_0_3()
        mapping = BusMirrorCanIdRangeMapping()

        parent = ET.Element("PARENT")
        writer.writeBusMirrorCanIdRangeMapping(parent, mapping)

        child = parent[0]
        assert child.find("DESTINATION-BASE-ID") is None
        assert child.find("SOURCE-CAN-ID-CODE") is None
        assert child.find("SOURCE-CAN-ID-MASK") is None
