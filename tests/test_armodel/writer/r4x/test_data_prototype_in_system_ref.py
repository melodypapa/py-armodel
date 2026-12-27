"""Reader/writer helper tests for DataPrototypeInSystemRef (abstract legacy class;
R4.3.1 AUTOSAR_TPS_SystemTemplate.pdf Table 7.19, p.473; R23-11 XSD
DATA-PROTOTYPE-IN-SYSTEM-REF, atp.Status="removed").

The group's only element, TAG-ID, carries atp.Status="removed" in every release
declaring it, so it is skipped silently on both read and write (Rule 0044).
Writer activation is additive opt-in on R4.3.0 - R26-11 (Rule 0039.3).
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, String
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import DataPrototypeInSystemRef
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_2_2 import ARXMLWriterR4_2_2
from armodel.writer.r4x.arxml_writer_r4_3_0 import ARXMLWriterR4_3_0
from armodel.writer.r4x.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.r4x.arxml_writer_r4_4_0 import ARXMLWriterR4_4_0
from armodel.writer.r4x.arxml_writer_r19_03 import ARXMLWriterR19_03
from armodel.writer.r4x.arxml_writer_r19_11 import ARXMLWriterR19_11
from armodel.writer.r4x.arxml_writer_r20_11 import ARXMLWriterR20_11
from armodel.writer.r4x.arxml_writer_r21_11 import ARXMLWriterR21_11
from armodel.writer.r4x.arxml_writer_r22_11 import ARXMLWriterR22_11
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11
from armodel.writer.r4x.arxml_writer_r24_11 import ARXMLWriterR24_11
from armodel.writer.r4x.arxml_writer_r25_11 import ARXMLWriterR25_11
from armodel.writer.r4x.arxml_writer_r26_11 import ARXMLWriterR26_11

ACTIVE_WRITERS = (
    ARXMLWriterR4_3_0,
    ARXMLWriterR4_3_1,
    ARXMLWriterR4_4_0,
    ARXMLWriterR19_03,
    ARXMLWriterR19_11,
    ARXMLWriterR20_11,
    ARXMLWriterR21_11,
    ARXMLWriterR22_11,
    ARXMLWriterR23_11,
    ARXMLWriterR24_11,
    ARXMLWriterR25_11,
    ARXMLWriterR26_11,
)
INACTIVE_WRITERS = (ARXMLWriterR4_0_3, ARXMLWriterR4_2_2)


class ConcreteDataPrototypeInSystemRef(DataPrototypeInSystemRef):
    pass


def _populated_iref() -> ConcreteDataPrototypeInSystemRef:
    iref = ConcreteDataPrototypeInSystemRef()
    iref.setChecksum(String().setValue("12345"))
    iref.setTimestamp(DateTime().setValue("2026-12-27T12:00:00Z"))
    return iref


class TestDataPrototypeInSystemRefReaderWriter:
    def test_validation_is_on(self):
        assert ARXMLWriterR4_3_0().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    @pytest.mark.parametrize("writer_cls", ACTIVE_WRITERS)
    def test_write_then_read_preserves_ar_object_state_and_skips_tag_id(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeDataPrototypeInSystemRef(parent, _populated_iref())
        assert parent.attrib["S"] == "12345"
        assert parent.attrib["T"] == "2026-12-27T12:00:00Z"
        assert parent.find("TAG-ID") is None

        parent.attrib["S"] = "99999"
        ET.SubElement(parent, "TAG-ID").text = "7"
        iref = ConcreteDataPrototypeInSystemRef()
        ARXMLParser().readDataPrototypeInSystemRef(parent, iref)
        assert iref.getChecksum().getValue() == "99999"
        assert iref.getTimestamp().getValue() == "2026-12-27T12:00:00Z"

    @pytest.mark.parametrize("writer_cls", INACTIVE_WRITERS)
    def test_inactive_releases_refuse_activation(self, writer_cls):
        with pytest.raises(NotImplementedError, match="Unsupported DataPrototypeInSystemRef"):
            writer_cls().writeDataPrototypeInSystemRef(ET.Element("PARENT"), _populated_iref())
