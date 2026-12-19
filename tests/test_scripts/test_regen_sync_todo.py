import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT_PATH = Path(__file__).parents[2] / "scripts" / "regen_sync_todo.py"
SPEC = importlib.util.spec_from_file_location("regen_sync_todo", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def test_parse_group_rows_rejects_a_class_queued_in_different_groups(tmp_path, monkeypatch):
    (tmp_path / "Group1.md").write_text("- [x] `SharedClass` — sync record\n", encoding="utf-8")
    (tmp_path / "Group2.md").write_text("- [ ] `SharedClass` — duplicate sync record\n", encoding="utf-8")
    monkeypatch.setattr(MODULE, "SYNC", tmp_path)
    monkeypatch.setattr(MODULE, "GROUPS", ["Group1", "Group2"])

    with pytest.raises(ValueError, match=r"SharedClass.*Group1\.md:1.*Group2\.md:1"):
        MODULE.parse_group_rows({}, {})


def test_parse_group_rows_rejects_repeated_class_rows_within_one_group(tmp_path, monkeypatch):
    (tmp_path / "Group1.md").write_text("- [x] `SharedClass` — first row\n- [ ] `SharedClass` — second row\n", encoding="utf-8")
    monkeypatch.setattr(MODULE, "SYNC", tmp_path)
    monkeypatch.setattr(MODULE, "GROUPS", ["Group1"])

    with pytest.raises(ValueError, match=r"SharedClass.*Group1\.md:1.*Group1\.md:2"):
        MODULE.parse_group_rows({}, {})


def test_resolve_row_normalizes_commit_id_to_git_abbreviation_length():
    full_commit = subprocess.run(["git", "rev-parse", "HEAD"], check=True, capture_output=True, text=True).stdout.strip()
    expected = subprocess.run(
        ["git", "rev-parse", "--verify", "--quiet", "--short=10", f"{full_commit}^{{commit}}"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()

    row = MODULE.resolve_row(
        "Group1",
        "SharedClass",
        "x",
        f"- [x] `SharedClass` — commit: {full_commit}",
        "",
        {"SharedClass"},
        set(),
        set(),
        {},
        {},
        {"SharedClass": {"Group1"}},
    )

    assert row["commit"] == expected
    assert len(row["commit"]) >= 10


def test_resolve_row_reads_audit_only_flip_from_checklist_provenance():
    provenance = subprocess.run(["git", "rev-parse", "HEAD"], check=True, capture_output=True, text=True).stdout.strip()
    expected = subprocess.run(
        ["git", "rev-parse", "--verify", "--quiet", "--short=10", f"{provenance}^{{commit}}"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()

    row = MODULE.resolve_row(
        "Group29",
        "SharedClass",
        "x",
        "- [x] `SharedClass` — AREnum — R23-11 Table 7.32, p.562",
        f"  - Audit-only flip (Rule 0023/0026): class already carries `# Spec verified: R23-11` in src (checklist provenance `{provenance}`).",
        {"SharedClass"},
        set(),
        set(),
        {},
        {},
        {"SharedClass": {"Group29"}},
    )

    assert row["commit"] == expected
    assert row["commit"] != "N/A"


def test_resolve_row_prefers_sync_commit_over_checklist_provenance(monkeypatch):
    """`sync commit` outranks `checklist provenance` when a row carries both.

    Hermetic on purpose: proving precedence needs two *distinct* hashes that both pass
    `revparse_ok`, but the test must not depend on the checkout having history. CI clones
    shallow (`actions/checkout` defaults to `fetch-depth: 1`), where `HEAD~1` does not
    exist and a real-hash version of this test fails with
    `git rev-parse HEAD~1` -> exit 128. The ordering is the whole subject here, so `HEAD`
    provenance is stubbed instead; the real-hash path stays covered by the two tests above.
    """
    sync_commit = "a" * 40
    provenance = "b" * 40
    monkeypatch.setattr(MODULE, "revparse_ok", lambda tok: tok in {sync_commit, provenance})
    monkeypatch.setattr(MODULE, "short_commit", lambda tok: tok)

    row = MODULE.resolve_row(
        "Group29",
        "SharedClass",
        "x",
        "- [x] `SharedClass` — AREnum — R23-11 Table 7.32, p.562",
        f"  - note (Step 9): sync commit {sync_commit}\n  - note: checklist provenance `{provenance}`",
        {"SharedClass"},
        set(),
        set(),
        {},
        {},
        {"SharedClass": {"Group29"}},
    )

    assert row["commit"] == sync_commit


def test_resolve_row_prefers_stamp_commit_over_sync_commit(monkeypatch):
    """`stamp commit` outranks `sync commit` — the first entry in resolve_row's tier order."""
    stamp_commit = "c" * 40
    sync_commit = "d" * 40
    monkeypatch.setattr(MODULE, "revparse_ok", lambda tok: tok in {stamp_commit, sync_commit})
    monkeypatch.setattr(MODULE, "short_commit", lambda tok: tok)

    row = MODULE.resolve_row(
        "Group29",
        "SharedClass",
        "x",
        "- [x] `SharedClass` — AREnum — R23-11 Table 7.32, p.562",
        f"  - note: stamp commit {stamp_commit}\n  - note: sync commit {sync_commit}",
        {"SharedClass"},
        set(),
        set(),
        {},
        {},
        {"SharedClass": {"Group29"}},
    )

    assert row["commit"] == stamp_commit


def test_resolve_row_reads_bold_and_capitalized_commit_notes(monkeypatch):
    """Group21 writes `Sync commit **hash**`; the note regex must accept case + markdown bold."""
    stamp_commit = "1" * 40
    sync_commit = "2" * 40
    monkeypatch.setattr(MODULE, "revparse_ok", lambda tok: tok in {stamp_commit, sync_commit})
    monkeypatch.setattr(MODULE, "short_commit", lambda tok: tok[:10])

    row = MODULE.resolve_row(
        "Group21",
        "SharedClass",
        "x",
        "- [x] `SharedClass` — Paginateable — R23-11 Table 9.12, p.296",
        f"  - note (9b): Stamp commit **{stamp_commit}** written.\n  - note: Sync commit **{sync_commit}** (branch `feature/x`).",
        {"SharedClass"},
        set(),
        set(),
        {},
        {},
        {"SharedClass": {"Group21"}},
    )

    assert row["commit"] == stamp_commit[:10]

    row = MODULE.resolve_row(
        "Group21",
        "SharedClass",
        "x",
        "- [x] `SharedClass` — Paginateable — R23-11 Table 9.12, p.296",
        f"  - note (9b): Sync commit **{sync_commit}** (branch `feature/x`).",
        {"SharedClass"},
        set(),
        set(),
        {},
        {},
        {"SharedClass": {"Group21"}},
    )

    assert row["commit"] == sync_commit[:10]


def test_resolve_row_falls_through_to_next_tier_when_previous_hash_does_not_resolve(monkeypatch):
    """A higher-tier hash that no longer resolves must not shadow a lower-tier real one."""
    stale = "e" * 40
    provenance = "f" * 40
    monkeypatch.setattr(MODULE, "revparse_ok", lambda tok: tok == provenance)
    monkeypatch.setattr(MODULE, "short_commit", lambda tok: tok)

    row = MODULE.resolve_row(
        "Group29",
        "SharedClass",
        "x",
        "- [x] `SharedClass` — AREnum — R23-11 Table 7.32, p.562",
        f"  - note: sync commit {stale}\n  - note: checklist provenance `{provenance}`",
        {"SharedClass"},
        set(),
        set(),
        {},
        {},
        {"SharedClass": {"Group29"}},
    )

    assert row["commit"] == provenance


def test_main_uses_utf8_for_all_sync_file_reads_and_writes(tmp_path, monkeypatch):
    source = tmp_path / "src"
    source.mkdir()
    (source / "example.py").write_text("# non-ASCII — source\n", encoding="utf-8")
    (tmp_path / "Group1.md").write_text("- [x] `SharedClass` — sync record\n", encoding="utf-8")
    (tmp_path / "SyncTodoIndex.md").write_text("existing — index\n", encoding="utf-8")
    (tmp_path / "sync-report.md").write_text("existing — report\n", encoding="utf-8")
    monkeypatch.setattr(MODULE, "SYNC", tmp_path)
    monkeypatch.setattr(MODULE, "SRC", source)
    monkeypatch.setattr(MODULE, "GROUPS", ["Group1"])
    monkeypatch.setattr(sys, "argv", [str(SCRIPT_PATH), "--write"])
    original_open = Path.open

    def require_utf8(path, mode="r", buffering=-1, encoding=None, errors=None, newline=None):
        assert encoding == "utf-8", f"{path} opened without explicit UTF-8 encoding"
        return original_open(path, mode, buffering=buffering, encoding=encoding, errors=errors, newline=newline)

    monkeypatch.setattr(Path, "open", require_utf8)

    assert MODULE.main() == 0
    assert "`SharedClass`" in (tmp_path / "SyncTodoIndex.md").read_text(encoding="utf-8")
    assert "`SharedClass`" in (tmp_path / "sync-report.md").read_text(encoding="utf-8")


def test_main_reports_cross_group_duplicate_before_writing_reports(tmp_path, monkeypatch, capsys):
    (tmp_path / "src").mkdir()
    (tmp_path / "Group1.md").write_text("- [x] `SharedClass` — sync record\n", encoding="utf-8")
    (tmp_path / "Group2.md").write_text("- [ ] `SharedClass` — duplicate sync record\n", encoding="utf-8")
    index = tmp_path / "SyncTodoIndex.md"
    report = tmp_path / "sync-report.md"
    index.write_text("existing index\n", encoding="utf-8")
    report.write_text("existing report\n", encoding="utf-8")
    monkeypatch.setattr(MODULE, "SYNC", tmp_path)
    monkeypatch.setattr(MODULE, "SRC", tmp_path / "src")
    monkeypatch.setattr(MODULE, "GROUPS", ["Group1", "Group2"])
    monkeypatch.setattr(sys, "argv", [str(SCRIPT_PATH), "--write"])

    result = MODULE.main()

    assert result == 1
    assert "SharedClass" in capsys.readouterr().err
    assert index.read_text() == "existing index\n"
    assert report.read_text() == "existing report\n"


def test_resolve_row_maps_renamed_spec_class_through_src_alias_annotation():
    """A row whose spec class name differs from its src class name must still resolve as Done.

    `List` (Table 9.8) is realized in src as `ARList` (the spec name shadows the Python builtin), so the
    `# Spec verified:` stamp binds to `class ARList`. The row's `· src: ARList` alias annotation is what
    maps the stamp back onto the spec-named row.
    """
    row = MODULE.resolve_row(
        "Group21",
        "List",
        "x",
        "- [x] `List` — Paginateable — R23-11 FO_TPS_GenericStructureTemplate Table 9.8, p.295",
        "  - module: M2/MSR/Documentation/BlockElements/ListElements.py (· src: ARList)",
        {"ARList"},
        set(),
        set(),
        {},
        {},
        {"List": {"Group21"}},
    )

    assert row["status"] == "Done"


def test_resolve_row_without_src_alias_annotation_stays_deferred():
    """The alias must be the only thing that resolves a renamed row — no annotation, no Done."""
    row = MODULE.resolve_row(
        "Group21",
        "List",
        "x",
        "- [x] `List` — Paginateable — R23-11 FO_TPS_GenericStructureTemplate Table 9.8, p.295",
        "  - module: M2/MSR/Documentation/BlockElements/ListElements.py",
        {"ARList"},
        set(),
        set(),
        {},
        {},
        {"List": {"Group21"}},
    )

    assert row["status"] == "Done*"


def test_standard_for_prefers_src_stamp():
    index = ({"ARList": "R23-11"}, {}, set())
    assert MODULE.standard_for("List", "ARList", "- [x] `List` — XSD-only", "", index) == "R23-11"


def test_xsd_release_maps_xsd_file_to_autosar_release():
    assert MODULE.xsd_release("AUTOSAR_00052.xsd") == "R23-11"
    assert MODULE.xsd_release("AUTOSAR_00044.xsd") == "R4.3.1"


def test_standard_for_xsd_marker_precedes_r23_mention():
    """XSD-only rows literally contain 'no R23-11/R4.3.1 Class table' — XSD wins, resolved to its release."""
    header = "- [ ] `Foo` (XSD-only · no R23-11/R4.3.1 PDF/markdown Class table · AUTOSAR_00052.xsd complexType FOO)"
    index = ({}, {}, {"Foo"})
    assert MODULE.standard_for("Foo", "Foo", header, "", index) == "R23-11"


def test_standard_for_legacy_documented_release_beats_r23_xsd_mention():
    """A legacy row's R23-11 XSD (atp.Status="removed") is not the plan release when an older corpus documents the table."""
    header = (
        "- [ ] `ClientServerPrimitiveTypeMapping` — ARObject — legacy: R23-11 XSD "
        '`CLIENT-SERVER-PRIMITIVE-TYPE-MAPPING` declares it with `atp.Status="removed"`; '
        "no R23-11 table, documented in R4.1.3 `AUTOSAR_TPS_SystemTemplate.pdf` (Table 5.26)"
    )
    assert MODULE.standard_for("ClientServerPrimitiveTypeMapping", "ClientServerPrimitiveTypeMapping", header, "", ({}, {}, set())) == "R4.1.3"


def test_standard_for_legacy_documented_r43_release():
    header = (
        "- [ ] `DiagnosticDataCaptureEnum` — ARObject — legacy: R23-11 XSD "
        '`DIAGNOSTIC-DATA-CAPTURE-ENUM` declares it with `atp.Status="removed"`; '
        "no R23-11 table, documented in R4.3.1 `AUTOSAR_TPS_DiagnosticExtractTemplate.pdf` (Table 4.21, p.65)"
    )
    assert MODULE.standard_for("DiagnosticDataCaptureEnum", "DiagnosticDataCaptureEnum", header, "", ({}, {}, set())) == "R4.3.1"


def test_standard_for_legacy_xsd_only_uses_last_live_release():
    """XSD-only legacy rows resolve to the last release where the XSD class was still live."""
    header = "- [ ] `ComFindServiceGrant` — ARElement — legacy: R23-11 XSD " '`COM-FIND-SERVICE-GRANT` declares it with `atp.Status="removed"` (no R23-11/R4.3.1 table)'
    assert MODULE.standard_for("ComFindServiceGrant", "ComFindServiceGrant", header, "", ({}, {}, set())) == "R22-11"
    assert MODULE.last_live_release("ComFindServiceGrant") == "R22-11"
    assert MODULE.last_live_release("NoSuchClass") is None


def test_standard_for_xsd_stamp_shows_xsd_filename():
    """XSD-only classes show their XSD filename, never a release label derived from it."""
    header = (
        "- [x] `SoftwareClusterDoipDiagnosticAddress` — ARObject — legacy: R23-11 XSD " '`SOFTWARE-CLUSTER-DOIP-DIAGNOSTIC-ADDRESS` declares it with `atp.Status="removed"` (no R23-11/R4.3.1 table)'
    )
    index = ({"SoftwareClusterDoipDiagnosticAddress": "AUTOSAR_00052.xsd"}, {}, set())
    assert MODULE.standard_for("SoftwareClusterDoipDiagnosticAddress", "SoftwareClusterDoipDiagnosticAddress", header, "", index) == "AUTOSAR_00052.xsd"


def test_standard_for_stamp_beats_documented_in():
    """A Done row's src stamp stays authoritative even when its header names a documenting corpus."""
    index = ({"Foo": "R4.1.3"}, {}, set())
    header = "- [x] `Foo` — legacy: R23-11 XSD ... no R23-11 table, documented in R4.3.1 AUTOSAR_TPS_SystemTemplate.pdf"
    assert MODULE.standard_for("Foo", "Foo", header, "", index) == "R4.1.3"


def test_standard_for_header_release():
    index = ({}, {}, set())
    header = "- [ ] `Foo` — R23-11 markdown · Table 6.1"
    assert MODULE.standard_for("Foo", "Foo", header, "", index) == "R23-11"
    header = "- [ ] `Foo` — R4.3.1 markdown · Table 6.122"
    assert MODULE.standard_for("Foo", "Foo", header, "", index) == "R4.3.1"


def test_standard_for_all_classes_fallback_prefers_newest_release():
    index = ({}, {"Foo": {"R4.3.1", "R23-11"}}, set())
    assert MODULE.standard_for("Foo", "Foo", "- [ ] `Foo` — no release marker", "", index) == "R23-11"


def test_standard_for_ignores_stale_xsd_marker_in_row_block():
    """A note describing a *removed* `# XSD verified:` marker must not override a real R23-11 table."""
    header = "- [ ] `AbsoluteTolerance` — TimeRangeTypeTolerance — R23-11 CP_TPS_SystemTemplate Table 6.69, p.398"
    block = "  - Note: the legacy `# XSD verified: AUTOSAR_00052.xsd` marker was stale and was removed"
    index = ({}, {"AbsoluteTolerance": {"R23-11", "R4.3.1"}}, set())
    assert MODULE.standard_for("AbsoluteTolerance", "AbsoluteTolerance", header, block, index) == "R23-11"


def test_standard_for_unknown():
    assert MODULE.standard_for("Foo", "Foo", "- [ ] `Foo` — nothing", "", ({}, {}, set())) == "—"


def test_resolve_row_includes_standard():
    index = ({"SharedClass": "AUTOSAR_00052.xsd"}, {}, set())
    row = MODULE.resolve_row(
        "Group1",
        "SharedClass",
        "x",
        "- [x] `SharedClass` — sync record",
        "",
        {"SharedClass"},
        set(),
        set(),
        {},
        {},
        {"SharedClass": {"Group1"}},
        index,
    )

    assert row["standard"] == "AUTOSAR_00052.xsd"
    assert row["status"] == "Implemented"


def test_xsd_verified_checked_row_is_not_done():
    """`# XSD verified: AUTOSAR_00052.xsd` alone never counts as Done, even on a checked row."""
    index = ({"SharedClass": "AUTOSAR_00052.xsd"}, {}, set())
    row = MODULE.resolve_row(
        "Group1",
        "SharedClass",
        "x",
        "- [x] `SharedClass` — XSD verified",
        "",
        {"SharedClass"},
        set(),
        set(),
        {},
        {},
        {"SharedClass": {"Group1"}},
        index,
    )

    assert row["status"] == "Implemented"
