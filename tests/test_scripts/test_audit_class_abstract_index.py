"""The audit's abstract-class lookup indexes the model tree once instead of re-parsing it per class."""

import ast
import importlib.util
from pathlib import Path
from typing import List, Tuple

SCRIPT_PATH = Path(__file__).parents[2] / ".agents" / "skills" / "sync-autosar-class" / "audit_class.py"
SPEC = importlib.util.spec_from_file_location("audit_class_abstract_index", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def _reset_caches() -> None:
    for value in vars(MODULE).values():
        if callable(value) and hasattr(value, "cache_clear"):
            value.cache_clear()
    # the registry (and its disk persistence) is not an lru_cache — synthetic
    # MODELS_DIR trees must not be served stale real-tree indexes
    MODULE._INDEXES.clear()


def _count_parses(monkeypatch) -> List[str]:
    parses: List[str] = []
    real_parse = ast.parse

    def counting_parse(source, *args, **kwargs):
        parses.append(source)
        return real_parse(source, *args, **kwargs)

    monkeypatch.setattr(ast, "parse", counting_parse)
    return parses


def _subclass_tree(tmp_path: Path, count: int) -> Path:
    """`count` files, one subclass of `ARObject` each; odd indexes carry the abstract guard."""
    package = tmp_path / "models"
    package.mkdir()
    for index in range(count):
        body = 'if type(self) is Sub%d: raise TypeError("abstract")' % index if index % 2 else "pass"
        (package / ("sub%d.py" % index)).write_text("class Sub%d(ARObject):\n    def __init__(self):\n        %s\n" % (index, body), encoding="utf-8")
    return package


class TestAbstractClassIndex:
    def test_concrete_subtypes_of_the_hierarchy_root_parse_the_tree_a_bounded_number_of_times(self, tmp_path, monkeypatch):
        count = 12
        monkeypatch.setattr(MODULE, "MODELS_DIR", _subclass_tree(tmp_path, count))
        monkeypatch.setattr(MODULE, "AUDIT_CACHE_FILE", tmp_path / "no-cache.json")
        parses = _count_parses(monkeypatch)
        _reset_caches()
        concrete = MODULE._concrete_subtypes("ARObject", MODULE._model_base_map())
        assert set(concrete) == {"Sub%d" % index for index in range(0, count, 2)}
        assert len(parses) <= 3 * count, "abstract-class lookup re-parses the tree per subclass: %d parses for %d files" % (len(parses), count)

    def test_real_tree_lookup_of_the_hierarchy_root_stays_bounded(self, monkeypatch):
        parses = _count_parses(monkeypatch)
        _reset_caches()
        concrete = MODULE._concrete_subtypes("ARObject", MODULE._model_base_map())
        files = len(list(MODULE.MODELS_DIR.rglob("*.py")))
        assert concrete, "ARObject has concrete subtypes in the real tree"
        assert len(parses) <= 4 * files, "abstract-class lookup re-parses the tree per subclass: %d parses for %d files" % (len(parses), files)

    def test_guard_and_abc_base_both_mark_a_class_abstract(self, tmp_path, monkeypatch):
        package = tmp_path / "models"
        package.mkdir()
        (package / "a.py").write_text(
            "class Guarded(ARObject):\n"
            "    def __init__(self):\n"
            '        if type(self) is Guarded: raise TypeError("abstract")\n'
            "\n"
            "\n"
            "class Marked(ARObject, ABC):\n"
            "    def __init__(self):\n"
            "        pass\n"
            "\n"
            "\n"
            "class Plain(ARObject):\n"
            "    def __init__(self):\n"
            '        if type(self) is Other: raise TypeError("not this class")\n',
            encoding="utf-8",
        )
        monkeypatch.setattr(MODULE, "MODELS_DIR", package)
        monkeypatch.setattr(MODULE, "AUDIT_CACHE_FILE", tmp_path / "no-cache.json")
        _reset_caches()
        base_map = MODULE._model_base_map()
        verdicts: List[Tuple[str, bool]] = [(name, MODULE._is_abstract_class(name, base_map)) for name in ("Guarded", "Marked", "Plain", "NotInTree")]
        assert verdicts == [("Guarded", True), ("Marked", True), ("Plain", False), ("NotInTree", False)]
