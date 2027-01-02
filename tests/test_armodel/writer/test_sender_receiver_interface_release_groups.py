"""Release-group writer activation and round-trip tests for SenderReceiverInterface (R26-11 Table 4.4, p.94)."""

import inspect
import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Communication import HandleInvalidEnum
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import InvalidationPolicy, MetaDataItemSet, SenderReceiverInterface
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r19_11 import ARXMLWriterR19_11

LEGACY_RELEASES = ["2.0", "2.1.20", "3.0.7", "3.2.3"]
R4X_NO_METADATA_RELEASES = ["4.0.3", "4.2.2", "4.3.1", "R19-03"]
R4X_WITH_METADATA_RELEASES = ["R19-11", "R22-11", "R23-11", "R26-11"]


def test_write_sender_receiver_interface_release_docstrings():
    """Rule 0030.6: every definition documents the releases whose XSD activates it."""
    assert inspect.cleandoc(ARXMLWriterFactory.create("2.0").writeSenderReceiverInterface.__doc__ or "") == "Writer for AUTOSAR versions:\n  - R2.0 - R3.2.3"
    assert inspect.cleandoc(ARXMLWriterR4_0_3.writeSenderReceiverInterface.__doc__ or "") == "Writer for AUTOSAR versions:\n  - R4.0.3 - R19-03"
    assert inspect.cleandoc(ARXMLWriterR19_11.writeSenderReceiverInterface.__doc__ or "") == "Writer for AUTOSAR versions:\n  - R19-11 - R26-11"


@pytest.mark.parametrize("release", LEGACY_RELEASES + R4X_NO_METADATA_RELEASES + R4X_WITH_METADATA_RELEASES)
def test_sender_receiver_interface_emits_only_active_group_members(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    sr = document.createARPackage("AUTOSAR").createSenderReceiverInterface("SR")
    ref = RefType()
    ref.setDest("VARIABLE-DATA-PROTOTYPE")
    ref.setValue("/AUTOSAR/SR/de1")
    if release not in LEGACY_RELEASES:
        sr.createDataElement("de1")
        policy = sr.createInvalidationPolicy()
        policy.setDataElementRef(ref)
        policy.setHandleInvalid(HandleInvalidEnum().setValue(HandleInvalidEnum.DONT_INVALIDATE))
    meta_set = MetaDataItemSet()
    meta_set.addDataElementRef(ref)
    sr.addMetaDataItemSet(meta_set)

    parent = ET.Element("INTERFACES")
    ARXMLWriterFactory.create(release).writeSenderReceiverInterface(parent, sr)
    tag = parent.find("SENDER-RECEIVER-INTERFACE")
    assert tag is not None
    assert (tag.find("DATA-ELEMENTS") is not None) == (release not in LEGACY_RELEASES)
    if release in LEGACY_RELEASES:
        assert tag.find("INVALIDATION-POLICYS") is None
        assert tag.find("META-DATA-ITEM-SETS") is None
    elif release in R4X_NO_METADATA_RELEASES:
        assert tag.find("INVALIDATION-POLICYS") is not None
        assert tag.find("META-DATA-ITEM-SETS") is None
    else:
        assert tag.find("INVALIDATION-POLICYS") is not None
        assert tag.find("META-DATA-ITEM-SETS") is not None


@pytest.mark.parametrize("release", ["3.2.3", "4.0.3", "R19-03", "R19-11", "R26-11"])
def test_sender_receiver_interface_round_trip(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    sr = document.createARPackage("AUTOSAR").createSenderReceiverInterface("SR")
    if release not in LEGACY_RELEASES:
        sr.createDataElement("de1")
    if release not in LEGACY_RELEASES:
        policy = sr.createInvalidationPolicy()
        ref = RefType()
        ref.setDest("VARIABLE-DATA-PROTOTYPE")
        ref.setValue("/AUTOSAR/SR/de1")
        policy.setDataElementRef(ref)
        policy.setHandleInvalid(HandleInvalidEnum().setValue(HandleInvalidEnum.DONT_INVALIDATE))
    if release in R4X_WITH_METADATA_RELEASES:
        meta_set = MetaDataItemSet()
        meta_ref = RefType()
        meta_ref.setDest("VARIABLE-DATA-PROTOTYPE")
        meta_ref.setValue("/AUTOSAR/SR/de1")
        meta_set.addDataElementRef(meta_ref)
        sr.addMetaDataItemSet(meta_set)

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)
        document_2 = AUTOSAR.getInstance()
        document_2.clear()
        document_2.setARRelease(release)
        ARXMLParser().load(file_path, document_2)
        sr_2 = document_2.getARPackages()[0].getReferrableElement("SR", SenderReceiverInterface)
        assert [e.getShortName() for e in sr_2.getDataElements()] == ([] if release in LEGACY_RELEASES else ["de1"])
        if release in LEGACY_RELEASES:
            assert sr_2.getInvalidationPolicies() == []
            assert sr_2.getMetaDataItemSets() == []
        else:
            policies = sr_2.getInvalidationPolicies()
            assert len(policies) == 1
            assert isinstance(policies[0], InvalidationPolicy)
            assert policies[0].getHandleInvalid().getValue() == HandleInvalidEnum.DONT_INVALIDATE
            if release in R4X_NO_METADATA_RELEASES:
                assert sr_2.getMetaDataItemSets() == []
            else:
                assert len(sr_2.getMetaDataItemSets()) == 1
                assert sr_2.getMetaDataItemSets()[0].getDataElementRefs()[0].getValue() == "/AUTOSAR/SR/de1"
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)
