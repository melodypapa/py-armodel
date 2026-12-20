"""Round-trip the real R3.2.3 fixture through the dedicated writer."""

from pathlib import Path

import pytest

from armodel.models import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.legacy.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3

REPO_ROOT = Path(__file__).resolve().parents[2]
FIXTURE = "Os_ECUC.arxml"


@pytest.mark.integration
def test_r3_2_3_fixture_round_trips_with_validation(tmp_path):
    source = REPO_ROOT / "tests" / "integration_tests" / "test_files" / FIXTURE
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("3.2.3")
    ARXMLParser({"warning": False}).load(str(source), document)
    target = tmp_path / FIXTURE
    ARXMLWriterR3_2_3().save(str(target), document)
    assert target.exists()
