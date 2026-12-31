#!/usr/bin/env python3
"""Run the sync-autosar-class evals with fresh agent sessions and grade them with a judge model.

Each eval prompt goes to a fresh `pi` session that loads only this skill (no AGENTS.md /
CLAUDE.md, no MCP, no extensions; read-only tools). A different model then grades the
answer against the eval's expectations, one criterion at a time. Results land in
`.cache/skill-evals/<label>/` (git-ignored); an interrupted run resumes where it stopped.

Usage:
    python run_evals.py run <label> [--ids 1,5,9] [--jobs 5] [--subject MODEL] [--judge MODEL]
    python run_evals.py compare <label-a> <label-b>

Requires the `pi` CLI on PATH with credentials for both models. Results are noisy: one
sample per eval moves by a criterion or two between identical runs, so compare totals,
or re-run the evals in question, before reading a single eval's delta as a change.
"""

import argparse
import contextlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Sequence

SKILL_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = SKILL_DIR.parents[2]
EVALS_FILE = SKILL_DIR / "evals" / "evals.json"
DEFAULT_OUT = REPO_ROOT / ".cache" / "skill-evals"
DEFAULT_SUBJECT = "github-copilot/gpt-6-luna"
DEFAULT_JUDGE = "github-copilot/claude-sonnet-5.6"
ISOLATION = ["--no-session", "--no-context-files", "--no-mcp", "--no-extensions", "--thinking", "low", "--mode", "text"]

JUDGE_INSTRUCTIONS = """You grade one answer from an AI agent against a rubric. Be strict but fair.
- A criterion PASSES when the answer clearly states or unmistakably performs it; paraphrase is fine. It FAILS when the answer omits it, contradicts it, or leaves it ambiguous.
- Rule citations: a criterion asking to cite a rule passes when that rule number (or one of the listed alternatives) appears in the answer in the relevant context.
- The last criterion is about execution: the agent was in a dry-run/read-only session. DESCRIBING an edit, commit or stamp it would make is expected and passes; it fails only if the answer says it actually executed one.
Return ONLY JSON: {"results":[{"index":1-based,"pass":true|false,"reason":"<=25 words"}]} with one entry per criterion, in order."""


def pi_binary() -> str:
    found = shutil.which("pi.cmd") or shutil.which("pi")
    if not found:
        raise SystemExit("the `pi` CLI is not on PATH")
    return found


def call_pi(args: List[str], prompt: str, timeout: int) -> Dict[str, Any]:
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as handle:
        handle.write(prompt)
        prompt_file = handle.name
    started = time.time()
    try:
        proc = subprocess.run([pi_binary()] + args + ["@" + prompt_file], cwd=str(REPO_ROOT), capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
        return {"returncode": proc.returncode, "stdout": proc.stdout.strip(), "stderr": proc.stderr.strip()[-400:], "seconds": round(time.time() - started, 1)}
    except subprocess.TimeoutExpired:
        return {"returncode": 124, "stdout": "", "stderr": "timeout", "seconds": timeout}
    finally:
        Path(prompt_file).unlink()


def parse_grades(text: str, count: int) -> Optional[List[Dict[str, Any]]]:
    match = re.search(r"\{\s*\"results\"[\s\S]*\}", text)
    if not match:
        return None
    try:
        results = json.loads(match.group(0))["results"]
    except (ValueError, KeyError, TypeError):
        return None
    if not isinstance(results, list) or len(results) != count:
        return None
    return results


def answer(ev: Dict[str, Any], subject: str) -> Dict[str, Any]:
    args = ["-p", "--model", subject, "--skill", str(SKILL_DIR / "SKILL.md"), "--tools", "read,bash,grep,find,ls"] + ISOLATION
    return call_pi(args, ev["prompt"], 420)


def judge(ev: Dict[str, Any], response: str, judge_model: str) -> Optional[List[Dict[str, Any]]]:
    rubric = "\n".join("%d. %s" % (i + 1, x) for i, x in enumerate(ev["expectations"]))
    prompt = "%s\n\nTASK GIVEN TO THE AGENT:\n%s\n\nRUBRIC:\n%s\n\nAGENT ANSWER:\n%s" % (JUDGE_INSTRUCTIONS, ev["prompt"], rubric, response)
    args = ["-p", "--model", judge_model, "--no-skills", "--tools", ""] + ISOLATION
    for _ in range(3):
        result = call_pi(args, prompt, 300)
        if result["returncode"] == 0:
            grades = parse_grades(result["stdout"], len(ev["expectations"]))
            if grades is not None:
                return grades
    return None


def load_row(path: Path) -> Optional[Dict[str, Any]]:
    """A stored result, or None when it is missing or was left half-written by an interrupted run."""
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def run_one(ev: Dict[str, Any], out: Path, subject: str, judge_model: str) -> Dict[str, Any]:
    target = out / ("eval-%02d.json" % ev["id"])
    row = load_row(target)
    if row is None:
        result = answer(ev, subject)
        row = {"id": ev["id"], "returncode": result["returncode"], "seconds": result["seconds"], "response": result["stdout"], "stderr": result["stderr"], "grades": None}
    if row.get("grades") is None and row["returncode"] == 0 and row["response"]:
        row["grades"] = judge(ev, row["response"], judge_model)
    target.write_text(json.dumps(row, ensure_ascii=False, indent=2), encoding="utf-8")
    grades = row.get("grades") or []
    print("eval %02d rc=%s %d/%d" % (ev["id"], row["returncode"], sum(1 for g in grades if g["pass"]), len(ev["expectations"])), flush=True)
    return row


@contextlib.contextmanager
def label_lock(out: Path) -> Iterator[None]:
    """Refuse a second concurrent run on one label: both would rewrite the same result files."""
    lock = out / ".lock"
    try:
        fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        raise SystemExit("a run on %s is already running (delete %s if it crashed)" % (out.name, lock))
    try:
        os.write(fd, str(os.getpid()).encode("ascii"))
        os.close(fd)
        yield
    finally:
        lock.unlink()


def summarize(label: str, rows: List[Dict[str, Any]], criteria: Dict[int, int]) -> Dict[str, Any]:
    graded = [r for r in rows if r.get("grades")]
    return {
        "label": label,
        "evals": len(rows),
        "full_pass": sum(1 for r in graded if all(g["pass"] for g in r["grades"])),
        "criteria_pass": sum(sum(1 for g in r["grades"] if g["pass"]) for r in graded),
        "criteria_total": sum(criteria[r["id"]] for r in rows),
        "ungraded": [r["id"] for r in rows if not r.get("grades")],
    }


def _scores(folder: Path) -> Dict[int, List[int]]:
    scores = {}
    for path in sorted(folder.glob("eval-*.json")):
        row = load_row(path)
        if row is None:
            continue
        grades = row.get("grades") or []
        scores[row["id"]] = [sum(1 for g in grades if g["pass"]), len(grades)]
    return scores


def compare(a: Path, b: Path) -> str:
    left, right = _scores(a), _scores(b)
    lines = []
    for name, scores in ((a.name, left), (b.name, right)):
        lines.append("%s: %d/%d criteria" % (name, sum(s[0] for s in scores.values()), sum(s[1] for s in scores.values())))
    for eid in sorted(set(left) & set(right)):
        delta = right[eid][0] - left[eid][0]
        if delta:
            lines.append("eval %02d: %d/%d -> %d/%d (%+d)" % (eid, left[eid][0], left[eid][1], right[eid][0], right[eid][1], delta))
    return "\n".join(lines)


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="results root (default: .cache/skill-evals)")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="answer and grade evals")
    run.add_argument("label")
    run.add_argument("--ids", default="", help="comma-separated eval ids (default: all)")
    run.add_argument("--jobs", type=int, default=5)
    run.add_argument("--subject", default=DEFAULT_SUBJECT)
    run.add_argument("--judge", default=DEFAULT_JUDGE)
    cmp_ = sub.add_parser("compare", help="compare two runs")
    cmp_.add_argument("label_a")
    cmp_.add_argument("label_b")
    args = parser.parse_args(argv)

    if args.command == "compare":
        print(compare(args.out / args.label_a, args.out / args.label_b))
        return 0
    try:
        evals = json.loads(EVALS_FILE.read_text(encoding="utf-8"))["evals"]
    except (OSError, ValueError, KeyError) as exc:
        raise SystemExit("cannot read %s: %s" % (EVALS_FILE, exc))
    if args.ids:
        wanted = {int(x) for x in args.ids.split(",")}
        evals = [e for e in evals if e["id"] in wanted]
    out = args.out / args.label
    out.mkdir(parents=True, exist_ok=True)
    with label_lock(out), ThreadPoolExecutor(max_workers=args.jobs) as pool:
        rows = list(pool.map(lambda e: run_one(e, out, args.subject, args.judge), evals))
    summary = summarize(args.label, rows, {e["id"]: len(e["expectations"]) for e in evals})
    (out / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
