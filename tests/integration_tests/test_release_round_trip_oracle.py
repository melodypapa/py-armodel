"""Per-release round-trip oracle.

For every registered release the oracle parses each integration fixture,
re-targets the document at the release, saves it and validates the generated
file against the release's bundled XSD. Two tiers:

- releases with a dedicated writer run the whole fixture set, with model
  equality asserted when the target release equals the fixture's own (sniffed)
  release — cross-release saves legitimately drop content the target release
  forbids, so equality is only claimed on the home release;
- releases without a writer run one small fixture as a soft xfail: simple
  content may already round-trip through the fallback writer. When Phase 3
  adds a writer the release moves to the strict tier and the full fixture set
  applies.

Fixtures without an explicit sniffed home release (legacy-namespace corpus)
stay out of the oracle until their release line gains writer support.
"""

import copy
import os
from pathlib import Path
from typing import Dict, List, Tuple

import pytest

from armodel.arxml_io import _WRITERS, ARXMLParserFactory, ARXMLWriterFactory, sniff_release
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.release import RELEASES
from armodel.validation.validator import _RELEASE_SCHEMA_PATHS, ARXMLValidator
from tests.integration_tests.test_roundtrip import assert_models_equal

FIXTURE_DIR = Path(__file__).parent / "test_files"

#: Fixture -> explicitly sniffed home release; legacy-namespace fixtures have
#: none and stay out of the oracle.
HOMES: Dict[str, str] = {path.name: sniff_release(str(path)) for path in sorted(FIXTURE_DIR.glob("*.arxml")) if sniff_release(str(path)) is not None}
FIXTURES: List[str] = sorted(HOMES)

#: Releases that already have a dedicated writer class.
SUPPORTED_RELEASES = frozenset(_WRITERS)

#: One fixture drives the soft-xfail signal of releases without a writer;
#: releases with a writer run the whole fixture set.
SMALLEST_FIXTURE = min(FIXTURES, key=lambda name: os.path.getsize(FIXTURE_DIR / name))


def _fixtures_for(release: str) -> List[str]:
    if release in SUPPORTED_RELEASES:
        return FIXTURES
    return [SMALLEST_FIXTURE]


def _cases():
    cases: List[Tuple[str, str]] = []
    for release in RELEASES:
        for fixture in _fixtures_for(release):
            marks = ()
            if release not in SUPPORTED_RELEASES:
                marks = (pytest.mark.xfail(reason="no dedicated ARXML writer for <%s> (Phase 3)" % release),)
            cases.append(pytest.param(release, fixture, id="%s:%s" % (release, fixture[:-6]), marks=marks))
    return cases


@pytest.mark.integration
@pytest.mark.slow
@pytest.mark.parametrize("release,fixture_name", _cases())
def test_release_round_trip_oracle(release, fixture_name, tmp_path):
    source = str(FIXTURE_DIR / fixture_name)
    options = {"warning": False}

    document = AUTOSAR.getInstance()
    document.clear()
    ARXMLParserFactory.create_from_file(source, options=options).load(source, document)
    document.setARRelease(release)
    original_packages = copy.deepcopy(document.getARPackages())

    target = str(tmp_path / fixture_name)
    ARXMLWriterFactory.create_for_document(document, options=options).save(target, document)

    errors = ARXMLValidator(_RELEASE_SCHEMA_PATHS[release]).validate_bytes(Path(target).read_bytes())
    assert errors == []

    if release != HOMES[fixture_name]:
        return

    AUTOSAR.getInstance().new()
    reparsed = AUTOSAR.getInstance()
    reparsed.clear()
    ARXMLParserFactory.create_from_file(target, options=options).load(target, reparsed)
    assert_models_equal(original_packages, reparsed.getARPackages(), path="Oracle(%s:%s)" % (release, fixture_name))
