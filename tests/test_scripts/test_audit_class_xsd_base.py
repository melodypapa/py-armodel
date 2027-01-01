"""XSD-BASE accepts the AUTOSAR framework-layer base that derives the spec Base."""

import importlib.util
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_xsd_base", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def _patch(monkeypatch) -> None:
    monkeypatch.setattr(MODULE, "_xsd_complex_type_group_refs", lambda name: ["AR-OBJECT", name.upper()])
    monkeypatch.setattr(MODULE, "_tag_class_map", lambda: {"AR-OBJECT": "ARObject"})


def test_framework_base_deriving_spec_base_is_ok(monkeypatch):
    _patch(monkeypatch)
    base_map = {"AUTOSAR": ["AbstractAUTOSAR"], "AbstractAUTOSAR": ["ARObject"], "ARObject": []}
    monkeypatch.setattr(MODULE, "_model_base_map", lambda: base_map)
    rep = MODULE.Report()
    MODULE.check_xsd_base(rep, "AUTOSAR", False, ["# Spec verified: R26-11"])
    assert rep.failed is False
    assert [row for row in rep.rows if row[1] == "XSD-BASE"][0][0] == "ok"


def test_non_framework_intervening_base_still_fails_when_stamped(monkeypatch):
    _patch(monkeypatch)
    base_map = {"AUTOSAR": ["AbstractAUTOSAR"], "AbstractAUTOSAR": ["CollectableElement"], "ARObject": []}
    monkeypatch.setattr(MODULE, "_model_base_map", lambda: base_map)
    rep = MODULE.Report()
    MODULE.check_xsd_base(rep, "AUTOSAR", False, ["# Spec verified: R26-11"])
    assert rep.failed is True
