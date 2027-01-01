"""Writer activation and round-trip tests for FileInfoComment (R26-11,
AUTOSAR_FO_TPS_GenericStructureTemplate, Table 2.1, p.32).

FILE-INFO-COMMENT is XSD-active from R4.3.1 through R26-11 (Rule 0042).
Writer activation is additive opt-in (Rule 0039.3): a raising contract stub
lives in ARXMLWriter for the inactive releases, and one real body with a
release docstring (Rule 0030.6) lives in ARXMLWriterR4_3_1, inherited by the
later active release leaves.
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import FileInfoComment
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, NameToken, String
from armodel.models.M2.MSR.AsamHdo.SpecialData import Sdg
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.legacy.arxml_writer_r2_0 import ARXMLWriterR2_0
from armodel.writer.legacy.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_3_0 import ARXMLWriterR4_3_0
from armodel.writer.r4x.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.r4x.arxml_writer_r26_11 import ARXMLWriterR26_11

ACTIVE_WRITERS = (ARXMLWriterR4_3_1, ARXMLWriterR26_11)
INACTIVE_WRITERS = (ARXMLWriterR2_0, ARXMLWriterR3_2_3, ARXMLWriterR4_0_3, ARXMLWriterR4_3_0)


def _populated_comment() -> FileInfoComment:
    comment = FileInfoComment()
    comment.setChecksum(String().setValue("12345"))
    comment.setTimestamp(DateTime().setValue("2026-12-28T12:00:00Z"))
    sdg1 = Sdg()
    sdg1.setGID(NameToken().setValue("g1"))
    sdg1.createSdgCaption("caption_one")
    sdg2 = Sdg()
    sdg2.setGID(NameToken().setValue("g2"))
    comment.addSdg(sdg1)
    comment.addSdg(sdg2)
    return comment


class TestFileInfoCommentWriter:
    def test_additive_placement_and_release_docstring(self):
        """Base holds a raising stub; the earliest active leaf holds the one real body."""
        assert ARXMLWriterR4_3_0.writeFileInfoComment is ARXMLWriterR4_0_3.writeFileInfoComment
        assert ARXMLWriterR4_3_1.writeFileInfoComment.__qualname__.startswith("ARXMLWriterR4_3_1.")
        assert "Writer for AUTOSAR versions:" in (ARXMLWriterR4_3_1.writeFileInfoComment.__doc__ or "")
        doc = ARXMLWriterR4_3_1.writeFileInfoComment.__doc__ or ""
        assert "R4.3.1 - R26-11" in doc
        assert ARXMLWriterR26_11.writeFileInfoComment is ARXMLWriterR4_3_1.writeFileInfoComment

    @pytest.mark.parametrize("writer_cls", INACTIVE_WRITERS)
    def test_inactive_releases_refuse_activation(self, writer_cls):
        parent = ET.Element("PARENT")
        with pytest.raises(NotImplementedError, match="Unsupported FileInfoComment"):
            writer_cls().writeFileInfoComment(parent, _populated_comment())

    @pytest.mark.parametrize("writer_cls", ACTIVE_WRITERS)
    def test_write_field_values_in_xsd_order(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeFileInfoComment(parent, _populated_comment())
        assert parent.tag == "PARENT"
        child = parent.find("FILE-INFO-COMMENT")
        assert child is not None
        assert child.attrib["S"] == "12345"
        assert child.attrib["T"] == "2026-12-28T12:00:00Z"
        assert [c.tag for c in child] == ["SDGS"]
        assert [c.tag for c in child.find("SDGS")] == ["SDG", "SDG"]

    @pytest.mark.parametrize("writer_cls", ACTIVE_WRITERS)
    def test_write_empty_sdgs_omits_wrapper(self, writer_cls):
        parent = ET.Element("PARENT")
        writer_cls().writeFileInfoComment(parent, FileInfoComment())
        child = parent.find("FILE-INFO-COMMENT")
        assert child is not None
        assert child.find("SDGS") is None

    @pytest.mark.parametrize("writer_cls", ACTIVE_WRITERS)
    def test_write_then_read_preserves_fields(self, writer_cls):
        parent = ET.Element("PARENT", {"xmlns": "http://autosar.org/schema/r4.0"})
        writer_cls().writeFileInfoComment(parent, _populated_comment())
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        comment = FileInfoComment()
        fic_element = reparsed.find("{http://autosar.org/schema/r4.0}FILE-INFO-COMMENT")
        ARXMLParser().readFileInfoComment(fic_element, comment)
        assert comment.getChecksum().getValue() == "12345"
        assert comment.getTimestamp().getValue() == "2026-12-28T12:00:00Z"
        sdgs = comment.getSdgs()
        assert len(sdgs) == 2
        assert sdgs[0].getGID().getValue() == "g1"
        assert sdgs[0].getSdgCaption().getShortName() == "caption_one"
        assert sdgs[1].getGID().getValue() == "g2"
