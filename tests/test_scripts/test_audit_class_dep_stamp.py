"""Tests for the sync-autosar-class audit DEP-STAMP check (Rule 0016.8)."""

import importlib.util
import textwrap
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_dep_stamp", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)

Report = MODULE.Report
check_dep_stamp = MODULE.check_dep_stamp


def _run(monkeypatch, stored=None, accessors=None, index=None, enum=False):
    monkeypatch.setattr(MODULE, "_model_class_stored", lambda: stored or {})
    monkeypatch.setattr(MODULE, "_model_class_accessors", lambda: accessors or {})
    monkeypatch.setattr(MODULE, "_class_checklist_index", lambda: index or {})
    report = Report()
    check_dep_stamp(report, "Foo", enum)
    return report


def _rows(report):
    return [(lvl, msg) for lvl, code, msg in report.rows if code == "DEP-STAMP"]


class TestCheckDepStamp:
    def test_enum_has_no_member_dependencies(self, monkeypatch):
        report = _run(monkeypatch, enum=True, index={"Bar": ("src/bar.py", "")})
        assert not report.failed
        assert any(lvl == "ok" and "enum" in msg for lvl, msg in _rows(report))

    def test_no_modeled_checklist_dependencies_is_ok(self, monkeypatch):
        report = _run(monkeypatch, accessors={"Foo": (("RefType", "setX"),)})
        assert not report.failed
        assert any(lvl == "ok" and "no modeled checklist" in msg for lvl, msg in _rows(report))

    def test_stamped_dependency_is_ok(self, monkeypatch):
        report = _run(
            monkeypatch,
            accessors={"Foo": (("Bar", "setBar"),)},
            index={"Bar": ("src/bar.py", "# Spec verified: R26-11")},
        )
        assert not report.failed
        assert not any(lvl == "WARN" for lvl, _ in _rows(report))
        message = next(msg for lvl, msg in _rows(report) if lvl == "ok")
        assert "Bar" in message

    def test_unstamped_dependency_warns_as_9b_blocker(self, monkeypatch):
        report = _run(
            monkeypatch,
            accessors={"Foo": (("Bar", "setBar"),)},
            index={"Bar": ("src/models/bar.py", "")},
        )
        assert not report.failed
        message = next(msg for lvl, msg in _rows(report) if lvl == "WARN")
        assert "Bar" in message
        assert "src/models/bar.py" in message
        assert "setBar" in message
        assert "Rule 0016.8" in message
        assert "queue dependency-first" in message

    def test_self_reference_is_ignored(self, monkeypatch):
        report = _run(
            monkeypatch,
            stored={"Foo": (("Foo", "Foo"),)},
            accessors={"Foo": (("Foo", "addFoo"),)},
            index={"Foo": ("src/foo.py", "")},
        )
        assert not report.failed
        assert not any(lvl == "WARN" for lvl, _ in _rows(report))

    def test_only_unstamped_dependencies_are_listed(self, monkeypatch):
        report = _run(
            monkeypatch,
            accessors={"Foo": (("Bar", "setBar"), ("Baz", "setBaz"))},
            index={
                "Bar": ("src/bar.py", "# Spec verified: R26-11"),
                "Baz": ("src/baz.py", ""),
            },
        )
        message = next(msg for lvl, msg in _rows(report) if lvl == "WARN")
        assert "Baz" in message
        assert "Bar" not in message


class TestChecklistIndex:
    def _write(self, root: Path, rel: str, text: str) -> None:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(text), encoding="utf-8")

    def test_index_tracks_checklist_classes_with_spec_line_only(self, tmp_path, monkeypatch):
        root = tmp_path / "repo"
        self._write(
            root,
            "src/armodel/models/foo.py",
            """
            class Unstamped:
                # Unstamped method parity checklist:
                # Spec: Doc.pdf, Table 1.1, p.1
                # [ ] __init__
                pass

            class Stamped:
                # Stamped method parity checklist:
                # Spec: Doc.pdf, Table 1.2, p.2
                # Spec verified: R26-11
                # [x] __init__
                pass

            class LegacyNoSpec:
                # LegacyNoSpec method parity checklist:
                # [ ] __init__
                pass
            """,
        )
        monkeypatch.setattr(MODULE, "_REPO_ROOT", root)
        monkeypatch.setattr(MODULE, "MODELS_DIR", root / "src" / "armodel" / "models")
        monkeypatch.setattr(MODULE, "_CLASS_CHECKLIST_INDEX", None)
        index = MODULE._class_checklist_index()
        assert index["Unstamped"] == ("src/armodel/models/foo.py", "")
        assert index["Stamped"] == ("src/armodel/models/foo.py", "# Spec verified: R26-11")
        assert "LegacyNoSpec" not in index
