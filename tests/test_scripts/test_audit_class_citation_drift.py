"""Tests for mechanical detection of stale XSD-only / older-release spec provenance (Rule 0016.3)."""

import importlib.util
from pathlib import Path

import pytest

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_citation_drift", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


@pytest.fixture(autouse=True)
def _private_cache(monkeypatch, tmp_path):
    monkeypatch.setattr(MODULE, "AUDIT_CACHE_FILE", tmp_path / "audit_class_cache.json")
    monkeypatch.setattr(MODULE, "_release_order", lambda: ("R4.1.3", "R22-11", "R23-11", "R26-11"))
    MODULE.reset_caches()
    yield
    MODULE.reset_caches()


class _Collector:
    def __init__(self):
        self.info_lines = []
        self.fail_lines = []
        self.ok_lines = []

    def info(self, code, text):
        self.info_lines.append((code, text))

    def fail(self, code, text):
        self.fail_lines.append((code, text))

    def ok(self, code, text):
        self.ok_lines.append((code, text))


def _corpus(tmp_path, release, table_id, cls):
    docs = tmp_path / "autosar" / release / "markdown"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "AUTOSAR_TPS_ManifestSpecification.md").write_text("Table %s: %s\n" % (table_id, cls), encoding="utf-8")


def test_xsd_only_claim_fails_when_a_new_corpus_has_the_table(monkeypatch, tmp_path):
    """A corpus added after an XSD-only sync invalidates the XSD-only provenance."""
    _corpus(tmp_path, "R22-11", "10.80", "ComFindServiceGrant")
    monkeypatch.setattr(MODULE, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(MODULE, "_corpora", lambda: ("R22-11",))

    rep = _Collector()
    MODULE.check_citation(
        rep,
        "ComFindServiceGrant",
        ["# Spec: AUTOSAR_00052.xsd, group COM-FIND-SERVICE-GRANT line 19344", "# XSD verified: AUTOSAR_00051.xsd"],
    )

    assert len(rep.fail_lines) == 1
    code, message = rep.fail_lines[0]
    assert code == "CITATION"
    assert "R22-11" in message and "Table 10.80" in message and "Rule 0016.3" in message
    assert "# Spec verified: R22-11" in message


def test_older_stamp_fails_when_a_newer_corpus_has_the_table(monkeypatch, tmp_path):
    """A stale release stamp fails even with an otherwise valid `# Spec:` citation."""
    _corpus(tmp_path, "R22-11", "10.80", "ComFindServiceGrant")
    monkeypatch.setattr(MODULE, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(MODULE, "_corpora", lambda: ("R22-11",))

    rep = _Collector()
    MODULE.check_citation(
        rep,
        "ComFindServiceGrant",
        [
            "# Spec: AUTOSAR_TPS_ManifestSpecification.pdf (R22-11), Table 10.80, p.480",
            "# Spec verified: R4.1.3",
        ],
    )

    assert len(rep.fail_lines) == 1
    assert "R22-11" in rep.fail_lines[0][1] and "Rule 0016.3" in rep.fail_lines[0][1]


def test_genuine_xsd_only_class_stays_ok(monkeypatch, tmp_path):
    monkeypatch.setattr(MODULE, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(MODULE, "_corpora", lambda: ("R22-11",))

    rep = _Collector()
    MODULE.check_citation(rep, "NoSpecTableAtAll", ["# Spec: AUTOSAR_00052.xsd, group NO-SPEC-TABLE-AT-ALL line 1"])

    assert not rep.fail_lines
    assert any(code == "CITATION" and "XSD-only" in text for code, text in rep.ok_lines)


def test_citation_at_newest_corpus_stays_ok(monkeypatch, tmp_path):
    _corpus(tmp_path, "R22-11", "10.80", "ComFindServiceGrant")
    monkeypatch.setattr(MODULE, "_REPO_ROOT", tmp_path)
    monkeypatch.setattr(MODULE, "_corpora", lambda: ("R22-11",))

    rep = _Collector()
    MODULE.check_citation(
        rep,
        "ComFindServiceGrant",
        [
            "# Spec: AUTOSAR_TPS_ManifestSpecification.pdf (R22-11), Table 10.80, p.480",
            "# Spec verified: R22-11",
        ],
    )

    assert not rep.fail_lines
    assert any(code == "CITATION" and "Table 10.80" in text for code, text in rep.ok_lines)
