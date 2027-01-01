"""Tests for the skill eval runner's offline parts (no model calls).

The runner drives the `pi` CLI, which tests cannot call. These tests pin what decides a
result: parsing the judge's JSON, the summary arithmetic and the run comparison.
"""

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

RUNNER = Path(__file__).resolve().parents[1] / "evals" / "run_evals.py"
SPEC = importlib.util.spec_from_file_location("run_evals_under_test", RUNNER)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_help_runs_without_a_model():
    result = subprocess.run([sys.executable, str(RUNNER), "--help"], capture_output=True, check=False)
    assert result.returncode == 0


def test_parse_grades_accepts_json_wrapped_in_prose():
    text = 'Here you go:\n```json\n{"results": [{"index": 1, "pass": true, "reason": "ok"}, {"index": 2, "pass": false, "reason": "no"}]}\n```'
    assert MODULE.parse_grades(text, 2) == [{"index": 1, "pass": True, "reason": "ok"}, {"index": 2, "pass": False, "reason": "no"}]


def test_parse_grades_rejects_a_wrong_criterion_count():
    assert MODULE.parse_grades('{"results": [{"index": 1, "pass": true, "reason": "ok"}]}', 2) is None


def test_parse_grades_rejects_non_json():
    assert MODULE.parse_grades("I think it passes.", 1) is None


def _row(eid, passes):
    return {"id": eid, "returncode": 0, "grades": [{"index": i + 1, "pass": p, "reason": ""} for i, p in enumerate(passes)]}


def test_summarize_counts_full_passes_and_criteria():
    rows = [_row(1, [True, True]), _row(2, [True, False]), {"id": 3, "returncode": 1, "grades": None}]
    summary = MODULE.summarize("run", rows, {1: 2, 2: 2, 3: 3})
    assert summary == {"label": "run", "evals": 3, "full_pass": 1, "criteria_pass": 3, "criteria_total": 7, "ungraded": [3]}


def test_compare_reports_totals_and_per_eval_deltas(tmp_path):
    for label, rows in (("a", [_row(1, [True, False]), _row(2, [True, True])]), ("b", [_row(1, [True, True]), _row(2, [False, True])])):
        folder = tmp_path / label
        folder.mkdir()
        for row in rows:
            (folder / ("eval-%02d.json" % row["id"])).write_text(json.dumps(row), encoding="utf-8")
    text = MODULE.compare(tmp_path / "a", tmp_path / "b")
    assert "a: 3/4 criteria" in text and "b: 3/4 criteria" in text
    assert "eval 01: 1/2 -> 2/2 (+1)" in text
    assert "eval 02: 2/2 -> 1/2 (-1)" in text


def test_a_corrupt_result_file_counts_as_missing(tmp_path):
    path = tmp_path / "eval-07.json"
    path.write_text('{"id": 7, "respon', encoding="utf-8")
    assert MODULE.load_row(path) is None
    assert MODULE.load_row(tmp_path / "eval-08.json") is None


def test_compare_skips_corrupt_result_files(tmp_path):
    for label in ("a", "b"):
        (tmp_path / label).mkdir()
        (tmp_path / label / "eval-01.json").write_text(json.dumps(_row(1, [True])), encoding="utf-8")
    (tmp_path / "b" / "eval-02.json").write_text("{broken", encoding="utf-8")
    assert "b: 1/1 criteria" in MODULE.compare(tmp_path / "a", tmp_path / "b")


def test_a_second_run_on_the_same_label_is_refused(tmp_path):
    with MODULE.label_lock(tmp_path):
        try:
            with MODULE.label_lock(tmp_path):
                raise AssertionError("a second concurrent run on the same label must be refused")
        except SystemExit as exc:
            assert "already running" in str(exc)
    with MODULE.label_lock(tmp_path):
        pass
