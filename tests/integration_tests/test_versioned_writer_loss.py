"""Gate: a release-specific writer may drop an element only when its release marks it removed or lacks it."""

import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Dict, Set, Tuple, Type

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSARDoc
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.arxml_writer import ARXMLWriter
from armodel.writer.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.arxml_writer_r23_11 import ARXMLWriterR23_11

XS = "{http://www.w3.org/2001/XMLSchema}"
R4_NAMESPACE = "http://autosar.org/schema/r4.0"

REPO_ROOT = Path(__file__).resolve().parents[2]
TEST_FILES = REPO_ROOT / "tests" / "integration_tests" / "test_files"

RELEASES: Tuple[Tuple[str, Type[ARXMLWriter], Path, str], ...] = (
    ("R4.3.1", ARXMLWriterR4_3_1, REPO_ROOT / "autosar/R4.3.1/xsd/AUTOSAR_00044.xsd", "AUTOSAR_00044.xsd"),
    ("R23-11", ARXMLWriterR23_11, REPO_ROOT / "autosar/R23-11/xsd/AUTOSAR_00052.xsd", "AUTOSAR_00052.xsd"),
)


def _is_removed(element: ET.Element) -> bool:
    return any('atp.Status="removed"' in (appinfo.text or "") for appinfo in element.iter(XS + "appinfo"))


def _active_tags(xsd_path: Path) -> Set[str]:
    """Element names the release still declares as active somewhere."""
    return {element.get("name") for element in ET.parse(str(xsd_path)).getroot().iter(XS + "element") if element.get("name") and not _is_removed(element)}


def _r4_fixtures() -> Tuple[Path, ...]:
    fixtures = []
    for source in sorted(TEST_FILES.glob("*.arxml")):
        root = ET.parse(str(source)).getroot()
        if root.tag == "{%s}AUTOSAR" % R4_NAMESPACE:
            fixtures.append(source)
    return tuple(fixtures)


def _relabelled(source: Path, xsd_name: str) -> bytes:
    data, count = re.subn(rb'xsi:schemaLocation="[^"]+"', b'xsi:schemaLocation="%s %s"' % (R4_NAMESPACE.encode(), xsd_name.encode()), source.read_bytes(), count=1)
    assert count == 1, source
    return data


def _tags(path: Path) -> Dict[str, int]:
    counter: Dict[str, int] = Counter()
    for _, element in ET.iterparse(str(path), events=("start",)):
        counter[element.tag.rsplit("}", 1)[-1]] += 1
    return counter


def _load(path: Path) -> AUTOSARDoc:
    document = AUTOSARDoc()
    ARXMLParser().load(str(path), document)
    return document


@pytest.mark.integration
@pytest.mark.parametrize("release, writer_class, xsd_path, xsd_name", RELEASES, ids=[release[0] for release in RELEASES])
def test_release_writer_drops_only_inactive_elements(release, writer_class, xsd_path, xsd_name, tmp_path):
    active = _active_tags(xsd_path)
    # Version 1 uses the global active-tag set: it catches a drop of any tag the
    # schema declares somewhere. Task 0.5 upgrades this to per-class members.
    lost: Dict[str, int] = Counter()
    extra: Dict[str, int] = Counter()
    for source in _r4_fixtures():
        relabelled = tmp_path / source.name
        relabelled.write_bytes(_relabelled(source, xsd_name))

        reference = tmp_path / ("reference" + source.name)
        ARXMLWriter(options={"validate": False}).save(str(reference), _load(relabelled))

        output = tmp_path / ("release" + source.name)
        writer_class().save(str(output), _load(relabelled))

        reference_tags = _tags(reference)
        output_tags = _tags(output)
        lost += dict(reference_tags - output_tags)
        extra += dict(output_tags - reference_tags)
    illegal = {tag: lost[tag] for tag in sorted(lost) if tag in active}
    assert not illegal, (release, illegal)
    # The reference writer now targets R26-11, so a release writer may emit tags
    # that R26-11 dropped but this release still declares (e.g.
    # USES-END-TO-END-PROTECTION in R23-11). Such tags are not illegal.
    illegal_extra = {tag: extra[tag] for tag in sorted(extra) if tag not in active}
    assert not illegal_extra, (release, illegal_extra)
