"""
Tests for writing COLLECTION elements (Collection, Table 13.1).

Round-trip counterpart: tests/test_armodel/parser/test_collection.py
"""

import logging
import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ElementCollection import (
    AutoCollectEnum,
    Collection,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    Identifier,
    NameToken,
    RefType,
)
from armodel.writer.base.arxml_writer import ARXMLWriter
from armodel.writer.legacy.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_1_1 import ARXMLWriterR4_1_1
from armodel.writer.r4x.arxml_writer_r21_11 import ARXMLWriterR21_11
from armodel.writer.r4x.arxml_writer_r23_11 import ARXMLWriterR23_11


def _make_writer() -> ARXMLWriter:
    writer = ARXMLWriterR21_11.__new__(ARXMLWriterR21_11)
    writer.logger = logging.getLogger("test.writer")
    return writer


class TestWriteCollection:
    """
    Test writeCollection (Collection, Table 13.1).
    """

    def test_write_optional_attributes(self):
        """Test that autoCollect, collectionSemantics and elementRole are written in XSD order."""
        writer = _make_writer()
        element = ET.Element("AR-PACKAGE")

        collection = Collection(AUTOSAR.getInstance(), "MyCollection")
        collection.setAutoCollect(AutoCollectEnum().setValue(AutoCollectEnum.REF_ALL))
        collection.setCollectionSemantics(NameToken().setValue("DECLINATION_OF"))
        collection.setElementRole(Identifier().setValue("PART_OF_SUBSET"))

        writer.writeCollection(element, collection)

        collection_tag = element.find("COLLECTION")
        assert collection_tag is not None
        tags = [child.tag for child in collection_tag]
        # SHORT-NAME/CATEGORY come from writeIdentifiable; the own attributes follow in
        # XSD sequenceOffset order: AUTO-COLLECT(20) < COLLECTION-SEMANTICS(25) < ELEMENT-ROLE(30)
        own_tags = [tag for tag in tags if tag in ("AUTO-COLLECT", "COLLECTION-SEMANTICS", "ELEMENT-ROLE")]
        assert own_tags == ["AUTO-COLLECT", "COLLECTION-SEMANTICS", "ELEMENT-ROLE"]
        assert collection_tag.find("AUTO-COLLECT").text == "REF-ALL"
        assert collection_tag.find("COLLECTION-SEMANTICS").text == "DECLINATION_OF"
        assert collection_tag.find("ELEMENT-ROLE").text == "PART_OF_SUBSET"

    def test_write_empty_collection(self):
        """Test that a Collection with no own attributes writes no own elements."""
        writer = _make_writer()
        element = ET.Element("AR-PACKAGE")

        collection = Collection(AUTOSAR.getInstance(), "MyCollection")
        writer.writeCollection(element, collection)

        collection_tag = element.find("COLLECTION")
        assert collection_tag is not None
        assert collection_tag.find("AUTO-COLLECT") is None
        assert collection_tag.find("ELEMENT-REFS") is None
        assert collection_tag.find("SOURCE-ELEMENT-REFS") is None
        assert collection_tag.find("COLLECTED-INSTANCE-IREFS") is None
        assert collection_tag.find("SOURCE-INSTANCE-IREFS") is None

    def test_write_element_refs(self):
        """Test that elementRefs are written as an ELEMENT-REFS wrapper with DEST attributes."""
        writer = _make_writer()
        element = ET.Element("AR-PACKAGE")

        collection = Collection(AUTOSAR.getInstance(), "MyCollection")
        ref = RefType()
        ref.setDest("PORT-PROTOTYPE-BLUEPRINT")
        ref.setValue("/AUTOSAR/EngN")
        collection.addElementRef(ref)

        writer.writeCollection(element, collection)

        collection_tag = element.find("COLLECTION")
        refs_tag = collection_tag.find("ELEMENT-REFS")
        assert refs_tag is not None
        ref_tag = refs_tag.find("ELEMENT-REF")
        assert ref_tag is not None
        assert ref_tag.attrib["DEST"] == "PORT-PROTOTYPE-BLUEPRINT"
        assert ref_tag.text == "/AUTOSAR/EngN"

    def test_write_source_element_refs(self):
        """Test that sourceElementRefs are written as a SOURCE-ELEMENT-REFS wrapper."""
        writer = _make_writer()
        element = ET.Element("AR-PACKAGE")

        collection = Collection(AUTOSAR.getInstance(), "MyCollection")
        ref = RefType()
        ref.setDest("COLLECTION")
        ref.setValue("/AUTOSAR/DefinedView")
        collection.addSourceElementRef(ref)

        writer.writeCollection(element, collection)

        collection_tag = element.find("COLLECTION")
        refs_tag = collection_tag.find("SOURCE-ELEMENT-REFS")
        assert refs_tag is not None
        ref_tag = refs_tag.find("SOURCE-ELEMENT-REF")
        assert ref_tag is not None
        assert ref_tag.attrib["DEST"] == "COLLECTION"
        assert ref_tag.text == "/AUTOSAR/DefinedView"

    def test_write_collected_instance_irefs(self):
        """Test that collectedInstanceIRefs are written as a COLLECTED-INSTANCE-IREFS wrapper."""
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.AnyInstanceRef import (
            AnyInstanceRef,
        )

        writer = _make_writer()
        element = ET.Element("AR-PACKAGE")

        collection = Collection(AUTOSAR.getInstance(), "MyCollection")
        iref = AnyInstanceRef()
        target = RefType()
        target.setDest("IDENTIFIABLE")
        target.setValue("/AUTOSAR/Target")
        iref.setTargetRef(target)
        collection.addCollectedInstanceIRef(iref)

        writer.writeCollection(element, collection)

        collection_tag = element.find("COLLECTION")
        irefs_tag = collection_tag.find("COLLECTED-INSTANCE-IREFS")
        assert irefs_tag is not None
        iref_tag = irefs_tag.find("COLLECTED-INSTANCE-IREF")
        assert iref_tag is not None
        assert iref_tag.find("TARGET-REF").text == "/AUTOSAR/Target"

    def test_round_trip(self):
        """Build a model, write it, reparse, and assert every attribute survives."""
        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        ar_root = document.createARPackage("AUTOSAR")
        collection = ar_root.createCollection("MyCollection")
        collection.setAutoCollect(AutoCollectEnum().setValue(AutoCollectEnum.REF_NONE))
        collection.setElementRole(Identifier().setValue("PART_OF_SUBSET"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR23_11().save(file_path, document)

            from armodel.parser.arxml_parser import ARXMLParser

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)

            collection_2 = document_2.getARPackages()[0].getCollections()[0]
            assert collection_2.getShortName() == "MyCollection"
            assert collection_2.getAutoCollect().getValue() == AutoCollectEnum.REF_NONE
            assert collection_2.getElementRole().getValue() == "PART_OF_SUBSET"
        finally:
            os.remove(file_path)


def _make_full_collection() -> Collection:
    from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.AnyInstanceRef import AnyInstanceRef

    AUTOSAR.getInstance().new()
    collection = Collection(AUTOSAR.getInstance(), "MyCollection")
    collection.setAutoCollect(AutoCollectEnum().setValue(AutoCollectEnum.REF_ALL))
    collection.setCollectionSemantics(NameToken().setValue("DECLINATION_OF"))
    collection.setElementRole(Identifier().setValue("PART_OF_SUBSET"))
    ref = RefType().setDest("COLLECTION")
    ref.setValue("/AUTOSAR/Target")
    collection.addElementRef(ref)
    collection.addSourceElementRef(ref)
    collection.addCollectedInstanceIRef(AnyInstanceRef().setTargetRef(ref))
    collection.addSourceInstanceIRef(AnyInstanceRef().setTargetRef(ref))
    return collection


def _own_tags(writer_cls) -> list:
    writer = writer_cls.__new__(writer_cls)
    writer.logger = logging.getLogger("test.writer")
    element = ET.Element("AR-PACKAGE")
    writer.writeCollection(element, _make_full_collection())
    collection_tag = element.find("COLLECTION")
    assert collection_tag is not None
    own = ("AUTO-COLLECT", "COLLECTION-SEMANTICS", "ELEMENT-ROLE", "ELEMENT-REFS", "SOURCE-ELEMENT-REFS", "COLLECTED-INSTANCE-IREFS", "SOURCE-INSTANCE-IREFS")
    return [tag for tag in own if collection_tag.find(tag) is not None]


class TestCollectionWriterReleaseGroups:
    """
    Version-static writeCollection bodies follow the COLLECTION XSD group spans:
      - R4.0.3: ELEMENT-REFS only
      - R4.1.1 - R20-11: six elements (no COLLECTION-SEMANTICS)
      - R21-11 - R26-11: seven elements (with COLLECTION-SEMANTICS)
    """

    def test_legacy_release_refuses_collection(self):
        with pytest.raises(NotImplementedError, match="Unsupported Collection"):
            _make_writer_for(ARXMLWriterR3_2_3).writeCollection(ET.Element("AR-PACKAGE"), _make_full_collection())

    def test_r4_0_3_emits_only_element_refs(self):
        assert _own_tags(ARXMLWriterR4_0_3) == ["ELEMENT-REFS"]

    def test_r4_1_1_emits_six_tag_group(self):
        assert _own_tags(ARXMLWriterR4_1_1) == ["AUTO-COLLECT", "ELEMENT-ROLE", "ELEMENT-REFS", "SOURCE-ELEMENT-REFS", "COLLECTED-INSTANCE-IREFS", "SOURCE-INSTANCE-IREFS"]

    def test_r21_11_emits_seven_tag_group(self):
        assert _own_tags(ARXMLWriterR21_11) == ["AUTO-COLLECT", "COLLECTION-SEMANTICS", "ELEMENT-ROLE", "ELEMENT-REFS", "SOURCE-ELEMENT-REFS", "COLLECTED-INSTANCE-IREFS", "SOURCE-INSTANCE-IREFS"]


def _make_writer_for(writer_cls):
    writer = writer_cls.__new__(writer_cls)
    writer.logger = logging.getLogger("test.writer")
    writer.options = {"warning": False}
    return writer
