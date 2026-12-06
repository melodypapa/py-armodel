"""Guard: a local ``build/`` directory must not hold modules that no longer exist under ``src/``."""

from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
BUILD_LIB = REPO_ROOT / "build" / "lib" / "armodel"
SRC = REPO_ROOT / "src" / "armodel"


def test_build_lib_has_no_stale_modules():
    if not BUILD_LIB.is_dir():
        pytest.skip("no local build directory")
    stale = sorted(str(path.relative_to(BUILD_LIB)) for path in BUILD_LIB.rglob("*.py") if not (SRC / path.relative_to(BUILD_LIB)).exists())
    assert not stale, "%d stale files under build/lib; run `rm -rf build dist` before building" % len(stale)
