"""Shared fixtures for the skill's tests."""

from pathlib import Path

import pytest

CACHE_NAME = "audit_class_cache.json"
PROJECT_ROOT = Path(__file__).resolve().parents[4]


@pytest.fixture(autouse=True)
def run_from_project_root(monkeypatch):
    """audit_class.py resolves its `src/...` constants against the working directory, as its CLI does
    after `run_cli` switches to the project root — so tests behave the same wherever pytest starts."""
    monkeypatch.chdir(PROJECT_ROOT)


@pytest.fixture(scope="session")
def _audit_cache_file(tmp_path_factory):
    """One cache file shared by every real-tree audit module of the session.

    The first module pays the cold index builds (xsd_index, the model tree, the
    repo-wide scans); every other module reuses the per-file partials, which are
    stamp-keyed and so cannot serve stale data. A module that runs against a
    synthetic `_REPO_ROOT` must re-point `AUDIT_CACHE_FILE` to its own tmp file
    first, so its fingerprints never land in the shared document."""
    return tmp_path_factory.mktemp("audit-cache") / CACHE_NAME


@pytest.fixture(scope="module", autouse=True)
def private_audit_cache(_audit_cache_file, request):
    """No audit test reads or writes the developer's real `.cache/audit_class_cache.json`.

    Every audit test module loads its own copy of audit_class; each copy points
    at the session-shared cache file for the module, and is reset on entry and
    exit so in-process indexes never leak between modules."""
    originals = {}
    for value in vars(request.module).values():
        if hasattr(value, "AUDIT_CACHE_FILE") and hasattr(value, "reset_caches"):
            originals[value] = value.AUDIT_CACHE_FILE
            value.AUDIT_CACHE_FILE = _audit_cache_file
            value.reset_caches()
    yield
    for value, path in originals.items():
        value.AUDIT_CACHE_FILE = path
        value.reset_caches()
