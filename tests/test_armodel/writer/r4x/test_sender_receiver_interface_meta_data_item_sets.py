"""
Tests for writing SenderReceiverInterface META-DATA-ITEM-SETS elements — Table 4.5 (metaDataItemSet aggr).

Round-trip counterpart: tests/test_armodel/parser/test_sender_receiver_interface_meta_data_item_sets.py
"""

import xml.etree.ElementTree as ET
from typing import cast

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.Constants import (
    TextValueSpecification,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    VerbatimString,
    DateTime,
    PositiveInteger,
    RefType,
    String,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import (
    MetaDataItem,
    MetaDataItemSet,
    SenderReceiverInterface,
)
from armodel.writer.base.arxml_writer import ARXMLWriter
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r19_11 import ARXMLWriterR19_11
from armodel.writer.r4x.arxml_writer_r20_11 import ARXMLWriterR20_11
from armodel.writer.r4x.arxml_writer_r21_11 import ARXMLWriterR21_11
from armodel.writer.r4x.arxml_writer_r22_11 import ARXMLWriterR22_11
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11
from armodel.writer.r4x.arxml_writer_r24_11 import ARXMLWriterR24_11
from armodel.writer.r4x.arxml_writer_r25_11 import ARXMLWriterR25_11
from armodel.writer.r4x.arxml_writer_r26_11 import ARXMLWriterR26_11

SUPPORTED_WRITER_CLASSES = (
    ARXMLWriterR19_11,
    ARXMLWriterR20_11,
    ARXMLWriterR21_11,
    ARXMLWriterR22_11,
    ARXMLWriterR23_11,
    ARXMLWriterR24_11,
    ARXMLWriterR25_11,
    ARXMLWriterR26_11,
)
SUPPORTED_RELEASE_IDS = ["R19-11", "R20-11", "R21-11", "R22-11", "R23-11", "R24-11", "R25-11", "R26-11"]


def _document() -> AUTOSAR:
    document = AUTOSAR.getInstance()
    assert document is not None
    return document


@pytest.fixture(autouse=True)
def reset_autosar():
    """Reset AUTOSAR singleton before each test."""
    _document().new()
    yield
    _document().new()


@pytest.fixture(params=SUPPORTED_WRITER_CLASSES, ids=SUPPORTED_RELEASE_IDS)
def writer(request):
    """Create ARXML writer instance for an XSD-active release."""
    _document().new()
    return request.param(options={"validate": False})


def _ref(value: str, dest: str = "VARIABLE-DATA-PROTOTYPE") -> RefType:
    ref = RefType()
    ref.setValue(value)
    ref.setDest(dest)
    return ref


def _sr_interface() -> SenderReceiverInterface:
    _document().new()
    ar_root = _document().createARPackage("AUTOSAR")
    return SenderReceiverInterface(ar_root, "sr_iface")


class TestWriteSenderReceiverInterfaceMetaDataItemSets:
    """
    Test writeSenderReceiverInterfaceMetaDataItemSets (SenderReceiverInterface.metaDataItemSet, Table 4.5).
    """

    def test_write_field_values(self, writer):
        """
        Test that a MetaDataItemSet is written with DATA-ELEMENT-REFS and the
        ordered META-DATA-ITEMS including LENGTH and META-DATA-ITEM-TYPE values.
        """
        sr_interface = _sr_interface()
        mapping_set = MetaDataItemSet()
        mapping_set.setChecksum(String().setValue("chk-set"))
        mapping_set.setTimestamp(DateTime().setValue("2023-11-01T10:00:00Z"))
        mapping_set.addDataElementRef(_ref("/AUTOSAR/sr_iface/de1"))
        mapping_set.addDataElementRef(_ref("/AUTOSAR/sr_iface/de2"))

        item1 = MetaDataItem()
        item1.setLength(PositiveInteger().setValue(8))
        value_spec = TextValueSpecification()
        value_spec.setValue(VerbatimString().setValue("uint8"))
        item1.setMetaDataItemType(value_spec)

        item2 = MetaDataItem()
        item2.setLength(PositiveInteger().setValue(4))

        mapping_set.addMetaDataItem(item1)
        mapping_set.addMetaDataItem(item2)
        sr_interface.addMetaDataItemSet(mapping_set)

        element = ET.Element("PARENT")
        writer.writeSenderReceiverInterfaceMetaDataItemSets(element, sr_interface)

        wrapper = element.find("META-DATA-ITEM-SETS")
        assert wrapper is not None

        set_tag = wrapper.find("META-DATA-ITEM-SET")
        assert set_tag is not None
        assert set_tag.attrib["S"] == "chk-set"
        assert set_tag.attrib["T"] == "2023-11-01T10:00:00Z"

        refs_tag = set_tag.find("DATA-ELEMENT-REFS")
        assert refs_tag is not None
        refs = refs_tag.findall("DATA-ELEMENT-REF")
        assert len(refs) == 2
        assert refs[0].text == "/AUTOSAR/sr_iface/de1"
        assert refs[0].attrib["DEST"] == "VARIABLE-DATA-PROTOTYPE"
        assert refs[1].text == "/AUTOSAR/sr_iface/de2"

        items_tag = set_tag.find("META-DATA-ITEMS")
        assert items_tag is not None
        items = items_tag.findall("META-DATA-ITEM")
        assert len(items) == 2
        first_length = items[0].find("LENGTH")
        assert first_length is not None
        assert first_length.text == "8"
        item_value = items[0].find("META-DATA-ITEM-TYPE/VALUE")
        assert item_value is not None
        assert item_value.text == "uint8"
        second_length = items[1].find("LENGTH")
        assert second_length is not None
        assert second_length.text == "4"
        assert items[1].find("META-DATA-ITEM-TYPE") is None

    def test_write_empty(self, writer):
        """
        Test that a SenderReceiverInterface without MetaDataItemSets writes
        no META-DATA-ITEM-SETS wrapper.
        """
        sr_interface = _sr_interface()

        element = ET.Element("PARENT")
        writer.writeSenderReceiverInterfaceMetaDataItemSets(element, sr_interface)

        assert element.find("META-DATA-ITEM-SETS") is None

    def test_inactive_releases_refuse_activation(self):
        item = MetaDataItem()
        writer = cast(ARXMLWriter, ARXMLWriterR4_0_3())
        with pytest.raises(NotImplementedError, match="Unsupported MetaDataItem in releases before R19-11"):
            writer.writeMetaDataItem(ET.Element("META-DATA-ITEMS"), item)
        mapping_set = MetaDataItemSet()
        with pytest.raises(NotImplementedError, match="Unsupported MetaDataItemSet in releases before R19-11"):
            writer.writeMetaDataItemSet(ET.Element("META-DATA-ITEM-SETS"), mapping_set)
