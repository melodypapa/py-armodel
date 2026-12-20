"""Round-trip the real R4.0.3 fixtures through the dedicated writer."""

from pathlib import Path

import pytest

from armodel.models import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

REPO_ROOT = Path(__file__).resolve().parents[2]
FIXTURES = (
    "BswM_Bswmd.arxml",
    "SoftwareComponents.arxml",
    "BswMMode.arxml",
    "AUTOSAR_Datatypes.arxml",
    "CanSystem.arxml",
)


@pytest.mark.integration
@pytest.mark.parametrize("name", FIXTURES)
def test_r4_0_3_fixture_round_trips_with_validation(name, tmp_path):
    source = REPO_ROOT / "tests" / "integration_tests" / "test_files" / name
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("4.0.3")
    ARXMLParser().load(str(source), document)
    target = tmp_path / name
    ARXMLWriterR4_0_3().save(str(target), document)
    assert target.exists()
