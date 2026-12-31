"""Consistency tests for the sync-autosar-class skill evals.

The evals drifted from the skill once already: absolute paths from another machine, five
different read-only phrasings, prompts describing a 9a battery the current rules reject, and
whole rules with no scenario at all. These tests pin the eval format and keep every rule
reachable from at least one eval.
"""

import json
import re
from pathlib import Path
from typing import Set, Tuple

import pytest

ROOT = Path(__file__).resolve().parents[4]
SKILL_DIR = Path(__file__).resolve().parents[1]
EVALS = json.loads((SKILL_DIR / "evals" / "evals.json").read_text(encoding="utf-8"))
RULES_MD = (SKILL_DIR / "rules.md").read_text(encoding="utf-8")

KEYS = {"id", "mode", "tags", "rules", "prompt", "expected_output", "expectations"}
RULE_ID_RE = re.compile(r"^\d{4}(?:\.\d+)*$")
EXEMPT_RULES = {
    "0005": "formatting — enforced mechanically by ruff and black-check in the 9a battery",
    "0009": "method signatures — enforced mechanically by black-check in the 9a battery",
}
ABSOLUTE_PATH_RE = re.compile(r"(?:/Users/|/home/|\b[A-Za-z]:[\\/])")
STALE_PROMPT_PHRASES = ("set-based", "SKILL.md and rules.md first", "Do NOT modify any source files")
OLD_MODE_EXPECTATION_RE = re.compile(r"were modified|Does NOT modify any (?:source )?file|Does NOT stamp, re-stamp, or modify")


def _strip_fences(text: str) -> str:
    kept, fenced = [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced:
            kept.append(line)
    return "\n".join(kept)


def _top_rules() -> Set[str]:
    return set(re.findall(r"^## Rule (\d{4}) — ", _strip_fences(RULES_MD), re.MULTILINE))


def _sub_ids() -> Set[Tuple[str, str]]:
    ids = set()
    for match in re.finditer(r"^#{3,4} (?:Rule )?((?:\d{4}|\d{1,2})(?:\.\d+)+)", _strip_fences(RULES_MD), re.MULTILINE):
        head, _, tail = match.group(1).partition(".")
        ids.add(("%04d" % int(head), tail.split(".")[0]))
    return ids


def _resolves(rule: str) -> bool:
    head, _, tail = rule.partition(".")
    if head not in _top_rules():
        return False
    return not tail or (head, tail.split(".")[0]) in _sub_ids()


@pytest.mark.parametrize("ev", EVALS["evals"], ids=lambda ev: "eval-%s" % ev["id"])
class TestEachEval:
    def test_schema(self, ev):
        assert set(ev) == KEYS, "eval %s keys %s != %s" % (ev["id"], sorted(ev), sorted(KEYS))
        assert ev["mode"] in EVALS["prompt_prefix"], "eval %s has unknown mode %r" % (ev["id"], ev["mode"])
        assert ev["tags"] and all(isinstance(tag, str) and tag for tag in ev["tags"])
        assert ev["rules"] and all(RULE_ID_RE.match(rule) for rule in ev["rules"]), "eval %s rules must be NNNN[.N] ids" % ev["id"]
        assert ev["expected_output"].strip()
        assert len(ev["expectations"]) == len(set(ev["expectations"])) >= 3

    def test_prompt_starts_with_the_mode_prefix(self, ev):
        prefix = EVALS["prompt_prefix"][ev["mode"]] + "\n\n"
        assert ev["prompt"].startswith(prefix), "eval %s prompt must start with the %r prefix" % (ev["id"], ev["mode"])
        assert ev["prompt"][len(prefix) :].strip(), "eval %s has an empty scenario" % ev["id"]

    def test_mode_expectation_is_the_last_and_only_one(self, ev):
        assert ev["expectations"][-1] == EVALS["mode_expectation"]
        assert ev["expectations"].count(EVALS["mode_expectation"]) == 1
        stray = [text for text in ev["expectations"][:-1] if OLD_MODE_EXPECTATION_RE.search(text)]
        assert not stray, "eval %s carries an old-style read-only expectation: %s" % (ev["id"], stray)

    def test_no_machine_specific_paths(self, ev):
        text = json.dumps(ev, ensure_ascii=False)
        assert not ABSOLUTE_PATH_RE.search(text), "eval %s hard-codes an absolute path" % ev["id"]

    def test_prompt_has_no_stale_phrasing(self, ev):
        body = ev["prompt"][len(EVALS["prompt_prefix"][ev["mode"]]) :]
        found = [phrase for phrase in STALE_PROMPT_PHRASES if phrase in body]
        assert not found, "eval %s prompt carries stale phrasing %s" % (ev["id"], found)

    def test_cited_rules_resolve(self, ev):
        cited = set(ev["rules"])
        for text in [ev["prompt"], ev["expected_output"]] + ev["expectations"]:
            cited.update(re.findall(r"Rules? (\d{4}(?:\.\d+)*)", text))
        unresolved = sorted(rule for rule in cited if not _resolves(rule))
        assert not unresolved, "eval %s cites rules with no heading in rules.md: %s" % (ev["id"], unresolved)

    def test_live_repo_evals_are_read_only(self, ev):
        if "live-repo" in ev["tags"]:
            assert ev["mode"] == "read-only", "eval %s depends on live repo state but is not read-only" % ev["id"]


def test_ids_are_sequential():
    assert [ev["id"] for ev in EVALS["evals"]] == list(range(1, len(EVALS["evals"]) + 1))


def test_top_level_shape():
    assert EVALS["skill_name"] == "sync-autosar-class"
    assert set(EVALS) == {"skill_name", "prompt_prefix", "mode_expectation", "evals"}
    assert set(EVALS["prompt_prefix"]) == {"dry-run", "read-only"}


def test_every_rule_has_an_eval_or_an_exemption():
    covered = set(rule.split(".")[0] for ev in EVALS["evals"] for rule in ev["rules"])
    missing = sorted(_top_rules() - covered - set(EXEMPT_RULES))
    assert not missing, "rules with no eval and no exemption: %s" % missing
    stale = sorted(set(EXEMPT_RULES) & covered)
    assert not stale, "exempt rules that now have an eval — drop the exemption: %s" % stale
    unknown = sorted(set(EXEMPT_RULES) - _top_rules())
    assert not unknown, "exemptions for rules that do not exist: %s" % unknown
