#!/usr/bin/env python3
"""Regenerate docs/plan/sync-todo/SyncTodoIndex.md and sync-report.md from the Group*.md queue files.

The two reports are pure derivations of the Group files plus a stamp scan over src/armodel.
Default mode is --check (regenerate in memory, exit 1 if the on-disk reports differ);
pass --write to apply. Stdlib only; run from anywhere inside the repo.

Conventions this encodes (do not "simplify" without re-deriving them):
- Commit IDs deliberately backfilled into the reports may have no counterpart in the
  Group row text — they are kept as long as they resolve to a real commit.
- `commit:` patterns are harvested from the row HEADER only; block-wide harvesting
  grabs unrelated prose (dependency notes, parallel-worktree mentions).
- Row-scoped tiers are stamp commit > sync commit > checklist provenance, all searched
  across header+block. The provenance tier covers audit-only flips (Rule 0023/0026),
  which change no src code and so have no sync commit of their own but cite the earlier
  src sync commit as the class's checklist provenance.
- Repeated class rows may occur within one Group file, but the same class may not
  appear in different Group files; cross-group duplicates fail parsing immediately.
- The report's commit cell is a fallback source only when a class appears in one group.
"""

import argparse
import ast
import difflib
import re
import subprocess
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SYNC = ROOT / "docs/plan/sync-todo"
SRC = ROOT / "src/armodel"
GROUPS = sorted(
    (p.stem for p in SYNC.glob("Group*.md")),
    key=lambda name: int(re.search(r"\d+", name).group()),
)
COMMIT_ABBREV_LENGTH = 10

HASH_RE = re.compile(r"[0-9a-fA-F]{7,40}")
COMMIT_MARKUP = r"[:\s]*`?\*{0,2}"
COMMIT_HASH = r"([0-9a-fA-F]{7,40})"
STAMP_COMMIT_RE = re.compile(r"stamp commit" + COMMIT_MARKUP + COMMIT_HASH, re.I)
SYNC_COMMIT_RE = re.compile(r"sync commit" + COMMIT_MARKUP + COMMIT_HASH, re.I)
PROVENANCE_COMMIT_RE = re.compile(r"checklist provenance" + COMMIT_MARKUP + COMMIT_HASH, re.I)
COMMIT_RE = re.compile(r"commit" + COMMIT_MARKUP + COMMIT_HASH, re.I)
ROW_RE = re.compile(r"^\s*- \[([ x])\] `([A-Za-z0-9_]+)`")
STEP_RE = re.compile(r"^\s*- \[([ x])\] \*{0,2}Step (\d+)")
CLASS_RE = re.compile(r"^class ([A-Za-z0-9_]+)")
STAMP_VALUE_RE = re.compile(r"^\s*# (?:Spec|XSD) verified:\s*(\S+)")
SRC_ALIAS_RE = re.compile(r"·\s*src:\s*([A-Za-z0-9_]+)")
XSD_NAME = "AUTOSAR_00052.xsd"
UNKNOWN_STANDARD = "—"
RELEASE_ORDER = ("R23-11", "R4.3.1", "R4.2.1", "R4.1.3", "R3.2.3")
#: Newest first, used to find the last release in which an XSD class was still live.
LIVE_RELEASE_ORDER = ("R26-11", "R25-11", "R24-11", "R23-11", "R22-11", "R4.3.1", "R4.2.1", "R4.1.3", "R3.2.3")
RELEASE_RE = re.compile(r"\b(R23-11|R4\.3\.1|R4\.2\.1|R4\.1\.3|R3\.2\.3)\b")
DOCUMENTED_IN_RE = re.compile(r"documented in (R[\d.-]+)")
ALL_CLASSES_RE = re.compile(r"^\| `([A-Za-z0-9_]+)` \|[^|]*\|[^|]*\|[^|]*\|\s*(R[^|]+?)\s*\|")
XSD_CLASS_RE = re.compile(r"^\| `([A-Za-z0-9_]+)` \|")

INDEX_INTRO = (
    "# All Sync Todo Classes by Group",
    "",
    "Generated from all Group files in `docs/plan/sync-todo/` — Classes ordered by group, then by appearance order within each group.",
    "",
    "Status `*` (or an explicit `Deferred` status) = sync complete (Steps 1–8) but the `# Spec verified:` stamp is "
    "**deferred to a batch 9b user confirmation** (audited 2026-09-27 against the src stamps). `# XSD verified:` alone does "
    "**not** count as Done — those classes are shown as `Implemented` until verified against an AUTOSAR standard.",
    "Class-availability lifecycle: `Created` = the class exists in src as an empty stub (dependency placeholder — e.g. the "
    "Group21–36 stub pass) but implementation has not started · `Implemented` = the class exists in src with members but the "
    "queued 9-step sync is not complete · `Pending` = the class is not available (not defined in src at all).",
    "",
    "Column `Standard / XSD` = the AUTOSAR standard version (e.g. `R23-11`) to synchronize against; for XSD-only classes it "
    "is the release owning their XSD (`AUTOSAR_00052.xsd` → `R23-11`) (`—` = none detectable).",
    "",
)
REPORT_INTRO = (
    "# All Sync Todo Classes (Consolidated)",
    "",
    "Generated from all Group files in `docs/plan/sync-todo/` — Classes ordered by name with status and commit ID.",
    "",
    "**Status legend:** `[x] Done` = 9-step sync complete AND `# Spec verified:` stamped in src · `[x]`/`[ ] Deferred` "
    "= sync complete (Steps 1–8 green) but the stamp is **deferred to a batch 9b user confirmation** · `# XSD verified:` alone is "
    "**not** Done — shown as `[ ] Implemented` until verified against an AUTOSAR standard · `[ ] Created` = the class exists "
    "in src as an empty stub (dependency placeholder) but implementation has not started · `[ ] Implemented` = the class exists in src "
    "with members but the queued 9-step sync is not complete · `[ ] Pending` = the class is not available (not defined in src at all). "
    "(Deferred set audited 2026-09-27 against the src stamps.)",
    "",
    "**Column legend:** `Standard / XSD` = the AUTOSAR standard version (e.g. `R23-11`) to synchronize against; for XSD-only classes "
    "it is the release owning their XSD (`AUTOSAR_00052.xsd` → `R23-11`) (`—` = none detectable).",
    "",
)


def is_hash(tok):
    return 7 <= len(tok) <= 40


_revparse_cache = {}
_short_hash_cache = {}


def revparse_ok(tok):
    if tok not in _revparse_cache:
        r = subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"{tok}^{{commit}}"], cwd=ROOT, capture_output=True)
        _revparse_cache[tok] = r.returncode == 0
    return _revparse_cache[tok]


def short_commit(tok):
    if tok not in _short_hash_cache:
        result = subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"--short={COMMIT_ABBREV_LENGTH}", f"{tok}^{{commit}}"], cwd=ROOT, capture_output=True, text=True)
        _short_hash_cache[tok] = result.stdout.strip() if result.returncode == 0 else tok
    return _short_hash_cache[tok]


def valid_hashes(text):
    out = []
    for m in HASH_RE.finditer(text):
        tok = m.group(0)
        if is_hash(tok) and revparse_ok(tok) and tok not in out:
            out.append(tok)
    return out


def parse_current_index():
    cur = {}
    group_now = None
    for line in (SYNC / "SyncTodoIndex.md").read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^## (Group\d+)$", line)
        if m:
            group_now = m.group(1)
            continue
        m = re.match(r"^\| `([A-Za-z0-9_]+)`\s*\| (.+?) \| ([0-9a-fA-F]+|N/A)\s*\|$", line)
        if m and group_now:
            cur.setdefault((group_now, m.group(1)), []).append(m.group(3))
    return cur


def parse_current_report():
    cur = {}
    for line in (SYNC / "sync-report.md").read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^\| `([A-Za-z0-9_]+)`\s*\| .+? \| ([0-9a-fA-F]+|N/A)", line)
        if m:
            cur[m.group(1)] = m.group(2)
    return cur


def scan_stamp_values():
    """src class name -> '# Spec verified:'/'# XSD verified:' value (R23-11, AUTOSAR_00052.xsd, ...)."""
    values = {}
    for py in SRC.rglob("*.py"):
        cls = None
        for line in py.read_text(encoding="utf-8", errors="replace").split("\n"):
            m = CLASS_RE.match(line)
            if m:
                cls = m.group(1)
                continue
            m = STAMP_VALUE_RE.match(line)
            if m and cls:
                values.setdefault(cls, m.group(1))
    return values


def scan_stamps():
    return set(scan_stamp_values())


def newest_release(releases):
    for release in RELEASE_ORDER:
        if release in releases:
            return release
    return sorted(releases)[0] if releases else None


_xsd_release_cache = {}


def xsd_release(value):
    """AUTOSAR release whose bundled schemas directory contains the given XSD file (AUTOSAR_00052.xsd -> R23-11)."""
    if value not in _xsd_release_cache:
        release = None
        if value.lower().endswith(".xsd"):
            for path in (ROOT / "src" / "armodel" / "validation" / "schemas").glob("*/" + value):
                if path.is_file():
                    release = path.parent.name
                    break
        _xsd_release_cache[value] = release
    return _xsd_release_cache[value]


def _group_name(name: str) -> str:
    """Class name -> XSD group name (ComFindServiceGrant -> COM-FIND-SERVICE-GRANT)."""
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "-", name).upper()


@lru_cache(maxsize=None)
def _xsd_group_live(release: str):
    """{XSD group name: still live (no atp.Status="removed")} for one release's bundled XSDs."""
    statuses = {}
    for path in (ROOT / "src" / "armodel" / "validation" / "schemas" / release).glob("*.xsd"):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for match in re.finditer(r'<xsd:group[^>]*name="([^"]+)"[^>]*>(.*?)</xsd:group>', text, re.S):
            annotation = match.group(2).split("</xsd:annotation>")[0]
            statuses[match.group(1)] = 'atp.Status="removed"' not in annotation
    return statuses


def last_live_release(name: str):
    """Newest release whose bundled XSD declares the class group without atp.Status="removed"."""
    group = _group_name(name)
    for release in LIVE_RELEASE_ORDER:
        if _xsd_group_live(release).get(group) is True:
            return release
    return None


def build_standard_index():
    """(stamp_values, releases_by_class, xsd_classes) used to resolve the Standard / XSD column."""
    stamp_values = scan_stamp_values()
    releases = {}
    all_classes = SYNC / "all_classes.md"
    if all_classes.exists():
        for line in all_classes.read_text(encoding="utf-8").split("\n"):
            m = ALL_CLASSES_RE.match(line)
            if m:
                releases.setdefault(m.group(1), set()).add(m.group(2))
    xsd_classes = set()
    xsd_report = SYNC / "xsd_classes.md"
    if xsd_report.exists():
        for line in xsd_report.read_text(encoding="utf-8").split("\n"):
            m = XSD_CLASS_RE.match(line)
            if m:
                xsd_classes.add(m.group(1))
    return stamp_values, releases, xsd_classes


def standard_for(name, src_name, header_line, block, standard_index):
    """Resolve the AUTOSAR release / XSD reference for one row.

    Synced classes take the src stamp (authoritative). Unsynced classes take the standard
    they shall be referred to: the older corpus whose table documents a legacy class first,
    then XSD-only membership/marker, then the release in the row header, then all_classes.md,
    then `—`. A legacy row's `R23-11 XSD ... atp.Status="removed"` mention is not the release
    to sync against when the same row names the corpus carrying its table.
    """
    stamp_values, releases, xsd_classes = standard_index
    stamped = stamp_values.get(src_name)
    # `# Spec verified: <release>` makes a class Done — the src stamp is authoritative.
    # `# XSD verified: <xsd-file>` does NOT count as Done (Rule 0002 / status legend):
    # for those rows resolve the plan release from the spec corpora / row provenance,
    # never from the src stamp. Otherwise a legacy class removed in R23-11 would be
    # reported as R23-11 merely because AUTOSAR_00052.xsd owns the marker.
    if stamped and not stamped.lower().endswith(".xsd"):
        return stamped
    documented = DOCUMENTED_IN_RE.findall(header_line)
    if documented:
        return newest_release(documented)
    if "documented in" not in header_line and ("legacy:" in header_line or "XSD-only" in header_line or XSD_NAME in header_line):
        live = last_live_release(name)
        if live:
            return live
    if "XSD-only" in header_line:
        return xsd_release(XSD_NAME) or XSD_NAME
    found = set(RELEASE_RE.findall(header_line))
    if "R23-11" in found:
        return "R23-11"
    if found:
        return newest_release(found)
    release = newest_release(releases.get(name, set()))
    if release:
        return release
    # No spec-derived release detectable — fall back to the stamped XSD's own release.
    if stamped:
        return xsd_release(stamped) or stamped
    if name in xsd_classes or XSD_NAME in header_line:
        return xsd_release(XSD_NAME) or XSD_NAME
    return UNKNOWN_STANDARD


def scan_src_classes():
    """(stub_classes, defined_classes) from an AST scan of src/armodel — stubs are classes with an
    EMPTY body (only docstring/pass/comments; dependency placeholders from the Group21-36 stub pass),
    defined is every class name found. Drives the Created / Implemented / Pending lifecycle statuses."""
    stubs, defined = set(), set()
    for py in SRC.rglob("*.py"):
        try:
            tree = ast.parse(py.read_text(encoding="utf-8", errors="replace"))
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                defined.add(node.name)
                if all(isinstance(s, (ast.Pass, ast.Expr)) for s in node.body):
                    stubs.add(node.name)
    return stubs, defined


class DuplicateClassError(ValueError):
    pass


def parse_group_rows(cur_index, name_groups):
    parsed = {}
    class_rows = {}
    for g in GROUPS:
        rows = []
        header = None
        block_lines = []
        for line_number, line in enumerate((SYNC / f"{g}.md").read_text(encoding="utf-8").split("\n"), start=1):
            m = ROW_RE.match(line)
            if m:
                if header is not None:
                    rows.append((header, "\n".join(block_lines)))
                header = (m.group(1), m.group(2), line)
                block_lines = []
                class_name = m.group(2)
                previous_row = class_rows.get(class_name)
                if previous_row is not None:
                    previous_group, previous_line = previous_row
                    raise DuplicateClassError(f"Duplicate class {class_name!r} found at {previous_group}.md:{previous_line} and {g}.md:{line_number}")
                class_rows[class_name] = (g, line_number)
                name_groups.setdefault(class_name, set()).add(g)
            elif header is not None and line.startswith("#"):
                rows.append((header, "\n".join(block_lines)))
                header = None
                block_lines = []
            elif header is not None:
                block_lines.append(line)
        if header is not None:
            rows.append((header, "\n".join(block_lines)))
        parsed[g] = rows
    return parsed


def resolve_row(g, name, checked, header_line, block, stamped, stubs, defined, cur_index, cur_report, name_groups, standard_index=None):
    steps = {}
    for bl in block.split("\n"):
        sm = STEP_RE.match(bl)
        if sm:
            steps[int(sm.group(2))] = sm.group(1) == "x"
    steps_complete = all(steps.get(n, False) for n in range(1, 9))
    row_text = header_line + "\n" + block
    retired = "RETIRED" in header_line
    alias = SRC_ALIAS_RE.search(block)
    src_name = alias.group(1) if alias else name

    cv_lst = cur_index.get((g, name))
    cv = cv_lst.pop(0) if cv_lst else None
    cv_ok = cv is not None and cv != "N/A" and revparse_ok(cv)
    sc = None
    for pattern in (STAMP_COMMIT_RE, SYNC_COMMIT_RE, PROVENANCE_COMMIT_RE):
        m = pattern.search(row_text)
        if m and is_hash(m.group(1)) and revparse_ok(m.group(1)):
            sc = m.group(1)
            break
    hc = None
    for m in COMMIT_RE.finditer(header_line):
        if is_hash(m.group(1)) and revparse_ok(m.group(1)):
            hc = m.group(1)
            break

    if sc:
        commit = sc
    elif hc:
        commit = hc
    elif cv_ok:
        commit = cv
    else:
        commit = "N/A"
        hs = valid_hashes(header_line)
        if hs:
            commit = hs[0]
    if commit == "N/A" and len(name_groups.get(name, ())) == 1:
        rv = cur_report.get(name)
        if rv and rv != "N/A" and revparse_ok(rv):
            commit = rv

    if standard_index is None:
        standard_index = build_standard_index()
    stamp_value = standard_index[0].get(src_name)
    xsd_verified = stamp_value is not None and stamp_value.lower().endswith(".xsd")

    if checked == "x":
        if retired:
            status = "Retired"
        elif xsd_verified:
            status = "Implemented"
        else:
            status = "Done" if src_name in stamped else "Done*"
    elif xsd_verified:
        status = "Implemented"
    elif steps_complete:
        status = "Done" if src_name in stamped else "Pending*"
    elif src_name in stubs:
        status = "Created"
    elif src_name in defined:
        status = "Implemented"
    else:
        status = "Pending"
    if commit != "N/A":
        commit = short_commit(commit)
    standard = standard_for(name, src_name, header_line, block, standard_index)
    return {"name": name, "commit": commit, "status": status, "standard": standard}


REPORT_STATUS_ORDER = ("[x] Done", "[x] Deferred", "[x] Retired", "[ ] Deferred", "[ ] Implemented", "[ ] Created", "[ ] Pending")


def report_status(statuses):
    if any(s == "Retired" for s in statuses):
        return "[x] Retired"
    if any(s == "Done" for s in statuses):
        return "[x] Done"
    if any(s == "Done*" for s in statuses):
        return "[x] Deferred"
    if any(s == "Pending*" for s in statuses):
        return "[ ] Deferred"
    if any(s == "Implemented" for s in statuses):
        return "[ ] Implemented"
    if any(s == "Created" for s in statuses):
        return "[ ] Created"
    return "[ ] Pending"


def build(parsed, stamped, stubs, defined, cur_index, cur_report, name_groups, standard_index):
    resolved = {}
    for g in GROUPS:
        resolved[g] = [
            resolve_row(g, name, checked, header_line, block, stamped, stubs, defined, cur_index, cur_report, name_groups, standard_index) for (checked, name, header_line), block in parsed[g]
        ]

    idx_lines = list(INDEX_INTRO)
    for g in GROUPS:
        rows = resolved[g]
        done = sum(1 for r in rows if r["status"] in ("Done", "Done*"))
        cells = [
            ["Class Name"] + [f"`{r['name']}`" for r in rows],
            ["Standard / XSD"] + [r["standard"] for r in rows],
            ["Status"] + [f"[{'x' if r['status'] in ('Done', 'Done*', 'Retired') else ' '}] {r['status']}" for r in rows],
            ["Commit ID"] + [r["commit"] for r in rows],
        ]
        widths = [max(len(c) for c in col) for col in cells]
        idx_lines += [f"## {g}", "", f"Status: **{done}/{len(rows)}** completed", ""]
        idx_lines.append("| " + " | ".join(f"{col[0]:<{w}}" for col, w in zip(cells, widths)) + " |")
        idx_lines.append("| " + " | ".join("-" * w for w in widths) + " |")
        for i in range(len(rows)):
            idx_lines.append("| " + " | ".join(f"{col[i + 1]:<{w}}" for col, w in zip(cells, widths)) + " |")
        idx_lines.append("")
    index_text = "\n".join(idx_lines).rstrip("\n") + "\n"

    merged = {}
    order = []
    for g in GROUPS:
        for r in resolved[g]:
            if r["name"] not in merged:
                merged[r["name"]] = []
                order.append(r["name"])
            merged[r["name"]].append((g, r))

    status_counts = Counter(report_status([r["status"] for _, r in merged[name]]) for name in order)
    total = len(order)

    rep_lines = list(REPORT_INTRO)
    rep_lines.append("## Summary")
    rep_lines.append("")
    rep_lines.append(f"**{total} classes total**")
    rep_lines.append("")
    rep_lines.append("| Status | Classes | Percent |")
    rep_lines.append("| --- | --- | --- |")
    for s in REPORT_STATUS_ORDER:
        n = status_counts.get(s, 0)
        rep_lines.append(f"| {s} | {n} | {n / total:.1%} |")
    rep_lines.append("")
    report_row = "| {c1:<55} | {c2:<20} | {c3:<12}| {c4:<40} | {c5:<16} |"
    rep_lines.append(report_row.format(c1="Class Name", c2="Standard / XSD", c3="Status", c4="Commit ID", c5="Groups"))
    rep_lines.append("| " + "-" * 55 + " | " + "-" * 20 + " | " + "-" * 12 + "| " + "-" * 40 + " | " + "-" * 16 + " |")
    for name in sorted(order):
        entries = merged[name]
        status = report_status([r["status"] for _, r in entries])
        commit = "N/A"
        for _, r in entries:
            if r["commit"] != "N/A":
                commit = r["commit"]
        standard = entries[0][1]["standard"]
        rep_lines.append(report_row.format(c1=f"`{name}`", c2=standard, c3=status, c4=commit, c5=", ".join(g for g, _ in entries)))
    report_text = "\n".join(rep_lines) + "\n"
    return index_text, report_text, resolved


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true", help="apply changes to the report files (default: check only)")
    ap.add_argument("--check", action="store_true", help="explicit check mode (the default); exits 1 if the reports are stale")
    args = ap.parse_args()

    name_groups = {}
    try:
        parsed = parse_group_rows({}, name_groups)
    except DuplicateClassError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    cur_index = parse_current_index()
    cur_report = parse_current_report()
    stamped = scan_stamps()
    stubs, defined = scan_src_classes()
    standard_index = build_standard_index()
    index_text, report_text, resolved = build(parsed, stamped, stubs, defined, cur_index, cur_report, name_groups, standard_index)

    targets = {"SyncTodoIndex.md": index_text, "sync-report.md": report_text}
    changed = [n for n, txt in targets.items() if (SYNC / n).read_text(encoding="utf-8") != txt]

    counts = {g: Counter(r["status"] for r in resolved[g]) for g in GROUPS}
    for g in GROUPS:
        c = counts[g]
        print(f"{g}: {len(resolved[g])} rows, Done={c['Done'] + c['Done*']} " f"({', '.join(f'{k}={v}' for k, v in sorted(c.items()))})")

    if not changed:
        print("reports up to date")
        return 0
    if not args.write:
        for n in changed:
            diff = list(difflib.unified_diff((SYNC / n).read_text(encoding="utf-8").split("\n"), targets[n].split("\n"), lineterm="", n=1))
            print(f"\n--- {n} differs ({len(diff)} diff lines) ---")
            for line in diff[:60]:
                print(line)
        print("\nrun with --write to apply", file=sys.stderr)
        return 1
    for n, txt in targets.items():
        (SYNC / n).write_text(txt, encoding="utf-8")
    print(f"wrote {', '.join(changed)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
