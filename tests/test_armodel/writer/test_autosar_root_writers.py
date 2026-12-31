"""Version-static root writer/reader entry points for AUTOSAR (Table E.1).

The root XSD group evolves across four generations:
  - R2.0:                 TOP-LEVEL-PACKAGES
  - R2.1.18 - R3.2.3:     ADMIN-DATA, TOP-LEVEL-PACKAGES
  - R4.0.3 - R4.3.0:      ADMIN-DATA, INTRODUCTION, AR-PACKAGES
  - R4.3.1 - R26-11:      FILE-INFO-COMMENT, ADMIN-DATA, INTRODUCTION, AR-PACKAGES
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models import AUTOSAR
from armodel.models.M2.MSR.AsamHdo.AdminData import AdminData
from armodel.parser.arxml_parser import ARXMLParser

R2_0 = ["2.0"]
LEGACY = ["2.1.18", "2.1.20", "3.0.1", "3.0.2", "3.0.3", "3.0.4", "3.0.5", "3.0.6", "3.0.7", "3.1.1", "3.1.2", "3.1.3", "3.1.4", "3.1.5", "3.2.1", "3.2.2", "3.2.3"]
R4_EARLY = ["4.0.3", "4.1.1", "4.1.2", "4.1.3", "4.2.1", "4.2.2", "4.3.0"]
R4_LATE = ["4.3.1", "4.4.0", "R19-03", "R19-11", "R20-11", "R21-11", "R22-11", "R23-11", "R24-11", "R25-11", "R26-11"]
ALL_RELEASES = R2_0 + LEGACY + R4_EARLY + R4_LATE


@pytest.fixture(autouse=True)
def reset_autosar():
    document = AUTOSAR.getInstance()
    document.new()
    document.checksum = None
    document.timestamp = None
    yield
    document.new()
    document.checksum = None
    document.timestamp = None


def _document_with_all_members():
    from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import FileInfoComment
    from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock

    document = AUTOSAR.getInstance()
    document.createARPackage("Pkg1")
    document.setAdminData(AdminData())
    document.setFileInfoComment(FileInfoComment())
    document.setIntroduction(DocumentationBlock())
    return document


@pytest.mark.parametrize("release", ALL_RELEASES)
def test_write_autosar_defined_for_every_release(release):
    writer = ARXMLWriterFactory.create(release)
    assert callable(getattr(writer, "writeAUTOSAR", None))


@pytest.mark.parametrize("release", R2_0)
def test_write_autosar_r2_0_emits_only_top_level_packages(release):
    document = _document_with_all_members()
    writer = ARXMLWriterFactory.create(release)
    root = ET.Element("AUTOSAR")
    writer.writeAUTOSAR(root, document)
    assert [child.tag for child in root] == ["TOP-LEVEL-PACKAGES"]


@pytest.mark.parametrize("release", LEGACY)
def test_write_autosar_legacy_emits_admin_data_then_top_level_packages(release):
    document = _document_with_all_members()
    writer = ARXMLWriterFactory.create(release)
    root = ET.Element("AUTOSAR")
    writer.writeAUTOSAR(root, document)
    assert [child.tag for child in root] == ["ADMIN-DATA", "TOP-LEVEL-PACKAGES"]


@pytest.mark.parametrize("release", R4_EARLY)
def test_write_autosar_r4_early_emits_active_group_members(release):
    document = _document_with_all_members()
    writer = ARXMLWriterFactory.create(release)
    root = ET.Element("AUTOSAR")
    writer.writeAUTOSAR(root, document)
    assert [child.tag for child in root] == ["ADMIN-DATA", "INTRODUCTION", "AR-PACKAGES"]


@pytest.mark.parametrize("release", R4_LATE)
def test_write_autosar_r4_late_emits_xsd_group_order(release):
    document = _document_with_all_members()
    writer = ARXMLWriterFactory.create(release)
    root = ET.Element("AUTOSAR")
    writer.writeAUTOSAR(root, document)
    assert [child.tag for child in root] == ["FILE-INFO-COMMENT", "ADMIN-DATA", "INTRODUCTION", "AR-PACKAGES"]


def test_read_autosar_reads_all_four_members_and_ar_object_attributes():
    root = ET.fromstring(
        '<AUTOSAR xmlns="http://autosar.org/schema/r4.0" S="abcd" T="2026-01-01T00:00:00Z">'
        '<FILE-INFO-COMMENT><SDGS><SDG GID="g1"/></SDGS></FILE-INFO-COMMENT>'
        "<ADMIN-DATA><LANGUAGE>EN</LANGUAGE></ADMIN-DATA>"
        '<INTRODUCTION><P xml:lang="EN">intro text</P></INTRODUCTION>'
        "<AR-PACKAGES><AR-PACKAGE><SHORT-NAME>Pkg1</SHORT-NAME></AR-PACKAGE></AR-PACKAGES>"
        "</AUTOSAR>"
    )
    document = AUTOSAR.getInstance()
    parser = ARXMLParser(options={"warning": True})
    parser.readAUTOSAR(root, document)

    assert document.getChecksum().getValue() == "abcd"
    assert document.getTimestamp().getValue() == "2026-01-01T00:00:00Z"
    assert document.getFileInfoComment() is not None
    assert len(document.getFileInfoComment().getSdgs()) == 1
    assert document.getAdminData() is not None
    assert document.getIntroduction() is not None
    assert [pkg.getShortName() for pkg in document.getARPackages()] == ["Pkg1"]
