"""Guard: the documented quick-start idiom runs, and the docs never show the class-level form."""

import re
from pathlib import Path

import pytest

from armodel.models import AUTOSAR

REPO_ROOT = Path(__file__).resolve().parents[2]

DOCUMENTED_FILES = ["README.md", "AGENTS.md", "CLAUDE.md"]

CLASS_LEVEL_CALL = re.compile(r"\bAUTOSAR\.(setARRelease|new|clear)\(")


def _fenced_code(text: str):
    inside = False
    for line in text.splitlines():
        if line.startswith("```"):
            inside = not inside
            continue
        if inside:
            yield line


def test_documented_quickstart_idiom_runs():
    document = AUTOSAR.getInstance()
    document.clear()
    try:
        document.setARRelease("R23-11")
        assert document.getARRelease() == "R23-11"
        document.new()
        assert document.getARRelease() is None
    finally:
        document.clear()


@pytest.mark.parametrize("name", DOCUMENTED_FILES)
def test_docs_do_not_call_instance_methods_on_the_class(name):
    lines = list(_fenced_code((REPO_ROOT / name).read_text(encoding="utf-8")))
    offenders = [line.strip() for line in lines if CLASS_LEVEL_CALL.search(line)]
    assert not offenders, offenders
