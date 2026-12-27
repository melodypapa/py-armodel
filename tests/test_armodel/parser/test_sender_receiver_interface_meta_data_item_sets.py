"""
Tests for parsing SenderReceiverInterface META-DATA-ITEM-SETS elements — Table 4.5 (metaDataItemSet aggr).

Round-trip counterpart: tests/test_armodel/writer/test_sender_receiver_interface_meta_data_item_sets.py
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import (
    MetaDataItemSet,
    SenderReceiverInterface,
)
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"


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


@pytest.fixture
def parser():
    """Create ARXML parser instance."""
    _document().new()
    return ARXMLParser()


def _sr_interface() -> SenderReceiverInterface:
    _document().new()
    ar_root = _document().createARPackage("AUTOSAR")
    return SenderReceiverInterface(ar_root, "sr_iface")


class TestReadSenderReceiverInterfaceMetaDataItemSets:
    """
    Test readSenderReceiverInterfaceMetaDataItemSets (SenderReceiverInterface.metaDataItemSet, Table 4.5).
    """

    def test_read_field_values(self, parser):
        """
        Test that a META-DATA-ITEM-SET populates dataElementRefs and the ordered
        metaDataItems with LENGTH and META-DATA-ITEM-TYPE values.
        """
        sr_interface = _sr_interface()
        element = ET.fromstring(
            f"""<SENDER-RECEIVER-INTERFACE xmlns='{NS}'>
                <META-DATA-ITEM-SETS>
                    <META-DATA-ITEM-SET>
                        <DATA-ELEMENT-REFS>
                            <DATA-ELEMENT-REF DEST='VARIABLE-DATA-PROTOTYPE'>/AUTOSAR/sr_iface/de1</DATA-ELEMENT-REF>
                            <DATA-ELEMENT-REF DEST='VARIABLE-DATA-PROTOTYPE'>/AUTOSAR/sr_iface/de2</DATA-ELEMENT-REF>
                        </DATA-ELEMENT-REFS>
                        <META-DATA-ITEMS>
                            <META-DATA-ITEM>
                                <LENGTH>8</LENGTH>
                                <META-DATA-ITEM-TYPE>
                                    <VALUE>uint8</VALUE>
                                </META-DATA-ITEM-TYPE>
                            </META-DATA-ITEM>
                            <META-DATA-ITEM>
                                <LENGTH>4</LENGTH>
                            </META-DATA-ITEM>
                        </META-DATA-ITEMS>
                    </META-DATA-ITEM-SET>
                </META-DATA-ITEM-SETS>
            </SENDER-RECEIVER-INTERFACE>"""
        )

        parser.readSenderReceiverInterfaceMetaDataItemSets(element, sr_interface)

        sets = sr_interface.getMetaDataItemSets()
        assert len(sets) == 1
        mapping_set = sets[0]
        assert isinstance(mapping_set, MetaDataItemSet)

        refs = mapping_set.getDataElementRefs()
        assert len(refs) == 2
        assert refs[0].getValue() == "/AUTOSAR/sr_iface/de1"
        assert refs[0].getDest() == "VARIABLE-DATA-PROTOTYPE"
        assert refs[1].getValue() == "/AUTOSAR/sr_iface/de2"

        items = mapping_set.getMetaDataItems()
        assert len(items) == 2
        first_length = items[0].getLength()
        assert first_length is not None
        assert first_length.getValue() == 8
        item_type = items[0].getMetaDataItemType()
        assert item_type is not None
        item_value = item_type.getValue()
        assert item_value is not None
        assert item_value.getValue() == "uint8"
        second_length = items[1].getLength()
        assert second_length is not None
        assert second_length.getValue() == 4
        assert items[1].getMetaDataItemType() is None

    def test_read_multiple_sets(self, parser):
        """
        Test that multiple META-DATA-ITEM-SET elements are all appended in order.
        """
        sr_interface = _sr_interface()
        element = ET.fromstring(
            f"""<SENDER-RECEIVER-INTERFACE xmlns='{NS}'>
                <META-DATA-ITEM-SETS>
                    <META-DATA-ITEM-SET>
                        <DATA-ELEMENT-REFS>
                            <DATA-ELEMENT-REF DEST='VARIABLE-DATA-PROTOTYPE'>/AUTOSAR/sr_iface/de1</DATA-ELEMENT-REF>
                        </DATA-ELEMENT-REFS>
                    </META-DATA-ITEM-SET>
                    <META-DATA-ITEM-SET/>
                </META-DATA-ITEM-SETS>
            </SENDER-RECEIVER-INTERFACE>"""
        )

        parser.readSenderReceiverInterfaceMetaDataItemSets(element, sr_interface)

        sets = sr_interface.getMetaDataItemSets()
        assert len(sets) == 2
        assert sets[0].getDataElementRefs()[0].getValue() == "/AUTOSAR/sr_iface/de1"
        assert sets[1].getDataElementRefs() == []
        assert sets[1].getMetaDataItems() == []

    def test_read_checksum_and_timestamp(self, parser):
        """
        Test that S/T attributes on META-DATA-ITEM-SET are read onto the set itself.
        """
        sr_interface = _sr_interface()
        element = ET.fromstring(
            f"""<SENDER-RECEIVER-INTERFACE xmlns='{NS}'>
                <META-DATA-ITEM-SETS>
                    <META-DATA-ITEM-SET S='chk-set' T='2023-11-01T10:00:00Z'>
                        <META-DATA-ITEMS>
                            <META-DATA-ITEM S='chk-item' T='2023-11-01T11:00:00Z'>
                                <LENGTH>8</LENGTH>
                            </META-DATA-ITEM>
                        </META-DATA-ITEMS>
                    </META-DATA-ITEM-SET>
                </META-DATA-ITEM-SETS>
            </SENDER-RECEIVER-INTERFACE>"""
        )

        parser.readSenderReceiverInterfaceMetaDataItemSets(element, sr_interface)

        mapping_set = sr_interface.getMetaDataItemSets()[0]
        checksum = mapping_set.getChecksum()
        assert checksum is not None
        assert checksum.getValue() == "chk-set"
        timestamp = mapping_set.getTimestamp()
        assert timestamp is not None
        assert timestamp.getValue() == "2023-11-01T10:00:00Z"
        item = mapping_set.getMetaDataItems()[0]
        item_checksum = item.getChecksum()
        assert item_checksum is not None
        assert item_checksum.getValue() == "chk-item"
        item_timestamp = item.getTimestamp()
        assert item_timestamp is not None
        assert item_timestamp.getValue() == "2023-11-01T11:00:00Z"

    def test_read_empty_wrapper_list(self, parser):
        """
        Test that a SENDER-RECEIVER-INTERFACE without META-DATA-ITEM-SETS
        leaves the list empty.
        """
        sr_interface = _sr_interface()
        element = ET.fromstring(f"<SENDER-RECEIVER-INTERFACE xmlns='{NS}'></SENDER-RECEIVER-INTERFACE>")

        parser.readSenderReceiverInterfaceMetaDataItemSets(element, sr_interface)

        assert sr_interface.getMetaDataItemSets() == []
