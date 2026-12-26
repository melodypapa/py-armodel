"""Shared fixtures for the audit_class test modules."""

import pytest

CACHE_NAME = "audit_class_cache.json"


@pytest.fixture(scope="module", autouse=True)
def private_audit_cache(tmp_path_factory, request):
    """No audit test reads or writes the developer's real `.cache/audit_class_cache.json`.

    Every audit test module loads its own copy of audit_class; each copy gets a
    private cache file for the module. A synthetic `_REPO_ROOT` then cannot
    clobber the real indexes, and a warm real file cannot serve a test an index
    that was built outside the test's own tree."""

    originals = {}
    for value in vars(request.module).values():
        if hasattr(value, "AUDIT_CACHE_FILE") and hasattr(value, "reset_caches"):
            originals[value] = value.AUDIT_CACHE_FILE
            value.AUDIT_CACHE_FILE = tmp_path_factory.mktemp("audit-cache") / CACHE_NAME
            value.reset_caches()
    yield
    for value, path in originals.items():
        value.AUDIT_CACHE_FILE = path
        value.reset_caches()
