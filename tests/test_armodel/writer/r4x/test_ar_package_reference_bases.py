"""
Tests for writing ARPackage REFERENCE-BASES elements — Table 4.1 (referenceBase aggregation).

Round-trip counterpart: tests/test_armodel/parser/test_ar_package_reference_bases.py
"""

import logging
import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import (
    ReferenceBase,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    Boolean,
    Identifier,
    ReferrableSubtypesEnum,
    RefType,
)
from armodel.writer.base.abstract_arxml_writer import RemovedMemberError
from armodel.writer.base.arxml_writer import ARXMLWriter
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_1_1 import ARXMLWriterR4_1_1
from armodel.writer.r4x.arxml_writer_r22_11 import ARXMLWriterR22_11
from armodel.writer.r4x.arxml_writer_r25_11 import ARXMLWriterR25_11


def _make_writer(writer_cls=ARXMLWriterR4_0_3) -> ARXMLWriter:
    writer = writer_cls.__new__(writer_cls)
    writer.logger = logging.getLogger("test.writer")
    return writer


class TestWriteReferenceBases:
    """
    Test writeReferenceBases (ARPackage.referenceBase, Table 4.1).
    """

    def test_write_reference_base_fields(self):
        """
        Test that every ReferenceBase field value is written to its own element
        (IS-GLOBAL must come from getIsGlobal, IS-DEFAULT from getIsDefault).
        """
        writer = _make_writer()
        element = ET.Element("AR-PACKAGE")

        base = ReferenceBase()
        base.setShortLabel(Identifier().setValue("DefaultBase"))
        base.setIsDefault(Boolean().setValue(True))
        base.setIsGlobal(Boolean().setValue(False))
        base.setBaseIsThisPackage(Boolean().setValue(True))
        base.setPackageRef(RefType().setValue("/AUTOSAR/TestPackage"))

        writer.writeReferenceBases(element, [base])

        bases_tag = element.find("REFERENCE-BASES")
        assert bases_tag is not None
        base_tag = bases_tag.find("REFERENCE-BASE")
        assert base_tag is not None
        assert base_tag.find("SHORT-LABEL").text == "DefaultBase"
        assert base_tag.find("IS-DEFAULT").text == "true"
        assert base_tag.find("IS-GLOBAL").text == "false"
        assert base_tag.find("BASE-IS-THIS-PACKAGE").text == "true"
        assert base_tag.find("PACKAGE-REF").text == "/AUTOSAR/TestPackage"

    def test_write_empty_reference_bases(self):
        """
        Test that an empty reference base list writes no REFERENCE-BASES wrapper.
        """
        writer = _make_writer()
        element = ET.Element("AR-PACKAGE")

        writer.writeReferenceBases(element, [])

        assert element.find("REFERENCE-BASES") is None

    def test_write_global_elements_and_in_package_refs(self):
        """
        Test that GLOBAL-ELEMENTS and GLOBAL-IN-PACKAGE-REFS are written.

        Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.14, p.72
        XSD sequence: SHORT-LABEL, IS-DEFAULT, GLOBAL-IN-PACKAGE-REFS, GLOBAL-ELEMENTS, PACKAGE-REF
        """
        writer = _make_writer(ARXMLWriterR4_1_1)
        element = ET.Element("AR-PACKAGE")

        base = ReferenceBase()
        base.setShortLabel(Identifier().setValue("globals"))
        base.addGlobalInPackageRef(RefType().setValue("/AUTOSAR/TestPackage").setDest("AR-PACKAGE"))
        base.addGlobalElement(ReferrableSubtypesEnum().setValue("TRACEABLE"))
        base.addGlobalElement(ReferrableSubtypesEnum().setValue("CHAPTER"))

        writer.writeReferenceBases(element, [base])

        base_tag = element.find("REFERENCE-BASES").find("REFERENCE-BASE")

        in_package_refs_tag = base_tag.find("GLOBAL-IN-PACKAGE-REFS")
        assert in_package_refs_tag is not None
        refs = in_package_refs_tag.findall("GLOBAL-IN-PACKAGE-REF")
        assert len(refs) == 1
        assert refs[0].text == "/AUTOSAR/TestPackage"
        assert refs[0].attrib["DEST"] == "AR-PACKAGE"

        global_elements_tag = base_tag.find("GLOBAL-ELEMENTS")
        assert global_elements_tag is not None
        elements = global_elements_tag.findall("GLOBAL-ELEMENT")
        assert len(elements) == 2
        assert elements[0].text == "TRACEABLE"
        assert elements[1].text == "CHAPTER"

    def test_r4_0_3_omits_global_in_package_refs(self):
        writer = _make_writer()
        element = ET.Element("AR-PACKAGE")
        base = ReferenceBase()
        base.setShortLabel(Identifier().setValue("globals"))
        base.addGlobalInPackageRef(RefType().setValue("/AUTOSAR/TestPackage").setDest("AR-PACKAGE"))

        writer.writeReferenceBases(element, [base])

        base_tag = element.find("REFERENCE-BASES").find("REFERENCE-BASE")
        assert base_tag.find("GLOBAL-IN-PACKAGE-REFS") is None

    def test_r22_r24_obsolete_default_warns_once_and_writes(self, caplog):
        writer = _make_writer(ARXMLWriterR22_11)
        element = ET.Element("AR-PACKAGE")
        base = ReferenceBase()
        base.setShortLabel(Identifier().setValue("legacy"))
        base.setIsDefault(Boolean().setValue(True))
        with caplog.at_level(logging.WARNING):
            writer.writeReferenceBases(element, [base, base])

        base_tag = element.find("REFERENCE-BASES").find("REFERENCE-BASE")
        assert base_tag.find("IS-DEFAULT").text == "true"
        warnings = [record.getMessage() for record in caplog.records]
        assert len(warnings) == 1
        assert "R22-11" in warnings[0]
        assert 'atp.Status="obsolete"' in warnings[0]

    @pytest.mark.parametrize(
        "writer_cls,release,tag,setter",
        [
            (ARXMLWriterR22_11, "R22-11", "IS-GLOBAL", "setIsGlobal"),
            (ARXMLWriterR22_11, "R22-11", "BASE-IS-THIS-PACKAGE", "setBaseIsThisPackage"),
            (ARXMLWriterR25_11, "R25-11", "IS-DEFAULT", "setIsDefault"),
        ],
    )
    def test_removed_member_raises_with_release(self, writer_cls, release, tag, setter):
        writer = _make_writer(writer_cls)
        element = ET.Element("AR-PACKAGE")
        base = ReferenceBase()
        base.setShortLabel(Identifier().setValue("legacy"))
        getattr(base, setter)(Boolean().setValue(True))

        with pytest.raises(RemovedMemberError) as exc_info:
            writer.writeReferenceBases(element, [base])

        message = str(exc_info.value)
        assert release in message
        assert 'atp.Status="removed"' in message
        assert tag in message

    def test_removed_member_warning_mode_skips_write(self, caplog):
        writer = _make_writer(ARXMLWriterR22_11)
        writer.options = {"warning": True}
        element = ET.Element("AR-PACKAGE")
        base = ReferenceBase()
        base.setShortLabel(Identifier().setValue("legacy"))
        base.setIsGlobal(Boolean().setValue(True))

        with caplog.at_level(logging.WARNING):
            writer.writeReferenceBases(element, [base])

        base_tag = element.find("REFERENCE-BASES").find("REFERENCE-BASE")
        assert base_tag.find("IS-GLOBAL") is None
        assert any("R22-11" in record.getMessage() and 'atp.Status="removed"' in record.getMessage() for record in caplog.records)
