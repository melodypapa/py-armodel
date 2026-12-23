"""Gate: the release table, the writer's schema location and the validator registry agree."""

from typing import Set

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSARDoc
from armodel.parser.arxml_parser import ARXMLParser
from armodel.release import AUTOSARRelease
from armodel.validation.validator import ARXMLValidator

#: Releases whose schema is not bundled at all.
RELEASES_WITHOUT_BUNDLED_SCHEMA = frozenset({"4.1.0"})

#: Releases whose written documents have no bundled validator.
KNOWN_UNVALIDATED_RELEASES = frozenset({"4.1.0"})


def _releases_without_validator(tmp_path) -> Set[str]:
    unvalidated = set()
    for release in AUTOSARRelease.RELEASES:
        document = AUTOSARDoc()
        document.setARRelease(release)
        target = tmp_path / ("%s.arxml" % release)
        ARXMLWriterFactory.create_for_document(document, options={"warning": True}).save(str(target), document)
        if ARXMLValidator.for_document(target.read_bytes()) is None:
            unvalidated.add(release)
    return unvalidated


def test_every_release_schema_is_registered():
    unregistered = {release for release, xsd in AUTOSARRelease.RELEASE_XSD_MAPPINGS.items() if xsd.lower() not in ARXMLValidator._SCHEMA_PATHS}
    assert unregistered == set(RELEASES_WITHOUT_BUNDLED_SCHEMA)


def test_written_documents_of_every_release_are_validated(tmp_path):
    assert _releases_without_validator(tmp_path) == set(KNOWN_UNVALIDATED_RELEASES)


def test_every_release_document_round_trips_through_parser(tmp_path):
    for release in AUTOSARRelease.RELEASES:
        document = AUTOSARDoc()
        document.setARRelease(release)
        target = tmp_path / ("%s-roundtrip.arxml" % release)
        ARXMLWriterFactory.create_for_document(document, options={"warning": True}).save(str(target), document)
        reloaded = AUTOSARDoc()
        ARXMLParser(options={"warning": True}).load(str(target), reloaded)
        assert reloaded.getARPackages() == []
