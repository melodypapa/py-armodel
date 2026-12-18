import hashlib
import os

import pytest

from armodel.validation.validator import SCHEMA_DIR, ARXMLValidator

REPO_ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "..")

BUNDLED_SCHEMAS = [
    ("R2.0", "autosar.xsd"),
    ("R2.1", "autosar.xsd"),
    ("R2.1.19", "autosar.xsd"),
    ("R2.1.20", "autosar.xsd"),
    ("R3.0.0", "AUTOSAR.xsd"),
    ("R3.0.1", "AUTOSAR.xsd"),
    ("R3.0.2", "AUTOSAR.xsd"),
    ("R3.0.3", "AUTOSAR.xsd"),
    ("R3.0.4", "AUTOSAR.xsd"),
    ("R3.0.5", "AUTOSAR.xsd"),
    ("R3.0.6", "AUTOSAR.xsd"),
    ("R3.0.7", "AUTOSAR.xsd"),
    ("R3.1", "AUTOSAR.xsd"),
    ("R3.1.1", "autosar.xsd"),
    ("R3.1.2", "autosar.xsd"),
    ("R3.1.3", "autosar.xsd"),
    ("R3.1.4", "autosar.xsd"),
    ("R3.1.5", "AUTOSAR.xsd"),
    ("R3.2", "AUTOSAR.xsd"),
    ("R3.2.1", "AUTOSAR.xsd"),
    ("R3.2.2", "AUTOSAR.xsd"),
    ("R3.2.3", "AUTOSAR.xsd"),
    ("R4.0.3", "AUTOSAR_4-0-3.xsd"),
    ("R4.0.3", "AUTOSAR_4-0-3_COMPACT.xsd"),
    ("R4.0.3", "AUTOSAR_4-0-3_STRICT.xsd"),
    ("R4.0.3", "AUTOSAR_4-0-3_STRICT_COMPACT.xsd"),
    ("R4.1", "AUTOSAR_4-1-3.xsd"),
    ("R4.1.1", "AUTOSAR_4-1-1.xsd"),
    ("R4.1.1", "AUTOSAR_4-1-1_COMPACT.xsd"),
    ("R4.1.1", "AUTOSAR_4-1-1_STRICT.xsd"),
    ("R4.1.1", "AUTOSAR_4-1-1_STRICT_COMPACT.xsd"),
    ("R4.1.2", "AUTOSAR_4-1-2.xsd"),
    ("R4.1.3", "AUTOSAR_4-1-3.xsd"),
    ("R4.2", "AUTOSAR_4-2-2.xsd"),
    ("R4.2.1", "AUTOSAR_4-2-1.xsd"),
    ("R4.2.2", "AUTOSAR_4-2-2.xsd"),
    ("R4.3", "AUTOSAR_4-3-0.xsd"),
    ("R4.3.1", "AUTOSAR_00044.xsd"),
    ("R4.4.0", "AUTOSAR_00046.xsd"),
    ("R19-03", "AUTOSAR_00047.xsd"),
    ("R19-11", "AUTOSAR_00048.xsd"),
    ("R20-11", "AUTOSAR_00049.xsd"),
    ("R21-11", "AUTOSAR_00050.xsd"),
    ("R22-11", "AUTOSAR_00051.xsd"),
    ("R23-11", "AUTOSAR_00052.xsd"),
    ("R24-11", "AUTOSAR_00053.xsd"),
    ("R25-11", "AUTOSAR_00054.xsd"),
    ("R25-11", "AUTOSAR_00054_COMPACT.xsd"),
    ("R25-11", "AUTOSAR_00054_PRIMITIVE_TEST.xsd"),
    ("R25-11", "AUTOSAR_00054_STRICT.xsd"),
    ("R25-11", "AUTOSAR_00054_STRICT_COMPACT.xsd"),
    ("R26-11", "AUTOSAR_00055.xsd"),
]


def _sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read().replace(b"\r\n", b"\n")).hexdigest()


@pytest.mark.parametrize("release,xsd_name", BUNDLED_SCHEMAS)
def test_bundled_schemas_match_repo_copies(release, xsd_name):
    bundled = os.path.join(SCHEMA_DIR, release, xsd_name)
    repo = os.path.join(REPO_ROOT, "autosar", release, "xsd", xsd_name)
    if not os.path.exists(repo):
        pytest.skip("autosar/%s/xsd/%s is not part of the checked-out corpus" % (release, xsd_name))
    assert _sha256(bundled) == _sha256(repo)


@pytest.mark.slow
@pytest.mark.parametrize("release,xsd_name", BUNDLED_SCHEMAS)
def test_bundled_schema_compiles(release, xsd_name):
    schema = ARXMLValidator.get_schema(os.path.join(SCHEMA_DIR, release, xsd_name))
    assert schema is not None


def test_every_registered_release_resolves_to_a_bundled_schema():
    from armodel.release import RELEASE_XSD_MAPPINGS
    from armodel.validation.validator import _RELEASE_SCHEMA_PATHS

    assert set(_RELEASE_SCHEMA_PATHS) == set(RELEASE_XSD_MAPPINGS)
    for release, xsd_path in _RELEASE_SCHEMA_PATHS.items():
        assert os.path.exists(xsd_path), release


def test_bundled_dirs_match_the_inventory():
    bundled = {name for name in os.listdir(SCHEMA_DIR) if os.path.isdir(os.path.join(SCHEMA_DIR, name))}
    assert bundled == {release for release, _xsd in BUNDLED_SCHEMAS}
