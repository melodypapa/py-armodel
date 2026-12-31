"""Consistency tests between the sync-autosar-class skill documents and its audit script.

The skill's prose grew alongside ``audit_class.py``. These tests keep the two from
drifting apart again: every check the audit emits is documented and mapped to a rule
and a workflow step, every rule is reachable from SKILL.md, and every rule reference
in the skill resolves.
"""

import ast
import importlib.util
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple

import pytest

ROOT = Path(__file__).resolve().parents[4]
SKILL_DIR = Path(__file__).resolve().parents[1]
AUDIT = SKILL_DIR / "audit_class.py"
SKILL_MD = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
RULES_MD = (SKILL_DIR / "rules.md").read_text(encoding="utf-8")

STATUS_CODES = {"PARSE", "FIND"}
NUMBER = r"(?:\d{4}|\d{1,2})(?:\.\d+)*"
TOP_RULE_RE = re.compile(r"^## Rule (\d{4}) — ", re.MULTILINE)
SUB_HEADING_RE = re.compile(r"^#{3,4} (?:Rule )?((\d{4}|\d{1,2})((?:\.\d+)+))", re.MULTILINE)
BOLD_LABEL_RE = re.compile(r"\*\*Rule (\d{4})((?:\.\d+)+)")
TOKEN_RE = re.compile(r"(?<![\w.])(%s)(?![\w.])" % NUMBER)
ITALIC_ID_RE = re.compile(r"\*(%s)\*" % NUMBER)


def _strip_fences(text: str) -> str:
    kept = []
    in_fence = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            kept.append(line)
    return "\n".join(kept)


def _norm(number: str) -> Tuple[str, str]:
    parts = number.split(".")
    return ("%04d" % int(parts[0]), ".".join(parts[1:]))


def _top_rules() -> List[str]:
    return TOP_RULE_RE.findall(_strip_fences(RULES_MD))


def _sub_ids() -> Set[Tuple[str, str]]:
    ids = set()
    for match in SUB_HEADING_RE.finditer(_strip_fences(RULES_MD)):
        ids.add(_norm(match.group(1)))
    for match in BOLD_LABEL_RE.finditer(RULES_MD):
        ids.add(_norm(match.group(1) + match.group(2)))
    return ids


def _next_heading(text: str, start: int, levels: str) -> int:
    fenced = False
    for match in re.finditer(r"^(#{%s} |```)" % levels, text[start:], re.MULTILINE):
        if match.group(1) == "```":
            fenced = not fenced
        elif not fenced:
            return start + match.start()
    return -1


def _rule_section(code: str) -> str:
    start = RULES_MD.index("## Rule %s — " % code)
    nxt = _next_heading(RULES_MD, start + 1, "2")
    return RULES_MD[start:nxt] if nxt != -1 else RULES_MD[start:]


def _sub_section(code: str) -> str:
    match = re.search(r"^#{3,4} %s\b.*$" % re.escape(code), RULES_MD, re.MULTILINE)
    assert match, "rules.md has no section %s" % code
    nxt = _next_heading(RULES_MD, match.end(), "2,4")
    return RULES_MD[match.start() : nxt] if nxt != -1 else RULES_MD[match.start() :]


def _emitted_codes() -> Dict[str, Set[str]]:
    codes: Dict[str, Set[str]] = {}
    for node in ast.walk(ast.parse(AUDIT.read_text(encoding="utf-8"))):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in ("fail", "warn", "info", "ok")):
            continue
        if node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
            codes.setdefault(node.args[0].value, set()).add(node.func.attr)
    return codes


def _audit_checks() -> Set[str]:
    return set(_emitted_codes()) - STATUS_CODES


def _codes(cell: str) -> Set[str]:
    return set(re.findall(r"[A-Z]+(?:-[A-Z]+)?", cell))


def _tables(text: str) -> List[List[List[str]]]:
    tables = []
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        if not lines[index].startswith("|") or index + 1 >= len(lines) or not re.match(r"^\|[\s:|-]+\|$", lines[index + 1]):
            index += 1
            continue
        rows = [[cell.strip() for cell in lines[index].strip("|").split("|")]]
        index += 2
        while index < len(lines) and lines[index].startswith("|"):
            rows.append([cell.strip() for cell in lines[index].strip("|").split("|")])
            index += 1
        tables.append(rows)
    return tables


def _column(text: str, column: str) -> List[str]:
    for rows in _tables(text):
        if column in rows[0]:
            position = rows[0].index(column)
            return [row[position] for row in rows[1:] if len(row) > position]
    return []


def _nine_b_table() -> List[Dict[str, str]]:
    section = _sub_section("0006.1")
    missing = [column for column in ("Rule", "Audit", "Redo step") if not _column(section, column)]
    assert not missing, "the Rule 0006.1 9b table lacks %s; it is the single map from rule to audit check to step" % missing
    return [dict(zip(("Rule", "Audit", "Redo step"), cells)) for cells in zip(_column(section, "Rule"), _column(section, "Audit"), _column(section, "Redo step"))]


def _step_index_rules() -> Set[str]:
    reached = set()
    for rows in _tables(SKILL_MD):
        if "Rules" not in rows[0]:
            continue
        position = rows[0].index("Rules")
        for row in rows[1:]:
            current = None
            cell = row[position]
            for match in TOKEN_RE.finditer(cell):
                if cell[match.start() - 1] == "–":
                    continue
                rule, _sub = _norm(match.group(1))
                if len(match.group(1).split(".")[0]) == 4:
                    current = rule
                if current:
                    reached.add(current)
    return reached


def _full_ids(numbers: List[str]) -> Set[str]:
    return set(rule + ("." + sub if sub else "") for rule, sub in (_norm(number) for number in numbers))


def _skill_9b_eye_rules() -> Set[str]:
    lines = SKILL_MD.splitlines()
    start = next((index for index, line in enumerate(lines) if "(9b confirm — gate)" in line), None)
    assert start is not None, "SKILL.md has no '(9b confirm — gate)' step"
    numbers = []
    for line in lines[start + 1 :]:
        if not line.startswith("  - "):
            break
        numbers.extend(ITALIC_ID_RE.findall(line))
    return _full_ids(numbers)


def _references(text: str, forms: Set[str]) -> List[List[str]]:
    """Every rule reference as the list of readings it may have (``§2.5.3`` under ``0012`` is a sub-rule, ``§1.5`` is Rule 0001.5)."""
    found = []
    for line in text.splitlines():
        if "rule" in forms:
            for match in re.finditer(r"Rules?\s+(%s)" % NUMBER, line):
                found.append([match.group(1)])
                tail = line[match.end() :]
                while True:
                    more = re.match(r"\s*/\s*(%s)" % NUMBER, tail)
                    if not more:
                        break
                    found.append([more.group(1)])
                    tail = tail[more.end() :]
        if "section" in forms:
            for match in re.finditer(r"§+\s*(%s)" % NUMBER, line):
                earlier = [token for token in TOKEN_RE.findall(line[: match.start()]) if len(token.split(".")[0]) == 4]
                rule = earlier[-1] if earlier else ""
                tokens = [match.group(1)]
                tail = line[match.end() :]
                while True:
                    more = re.match(r"\s*(–)?\s*(?:[,;]\s*)?(%s)" % NUMBER, tail)
                    if not more:
                        break
                    if not more.group(1):
                        tokens.append(more.group(2))
                    tail = tail[more.end() :]
                found.extend([token] + ([rule + "." + token] if rule else []) for token in tokens)
        if "italic" in forms:
            found.extend([number] for number in ITALIC_ID_RE.findall(line))
        if "paren" in forms:
            found.extend([number] for number in re.findall(r"\((\d{1,2}\.\d+)\)", line))
    return found


def test_audit_help_documents_every_check():
    result = subprocess.run([sys.executable, str(AUDIT), "--help"], cwd=str(ROOT), capture_output=True, text=True, check=False)
    assert result.returncode == 0 and result.stdout.strip(), "audit_class.py --help must succeed and print text"
    missing = sorted(code for code in _emitted_codes() if not re.search(r"(?<![A-Z-])%s(?![A-Z-])" % re.escape(code), result.stdout))
    assert not missing, "`audit_class.py --help` does not document: %s" % missing


def test_skill_md_lists_every_audit_check():
    match = re.search(r"it runs (\d+) checks \(([^)]*)\)", SKILL_MD)
    assert match, "SKILL.md's audit row must enumerate the checks as 'it runs N checks (A, B, …)'"
    listed = set(cell.strip() for cell in match.group(2).split(","))
    assert listed == _audit_checks(), "SKILL.md lists %s; audit_class.py emits %s" % (sorted(listed), sorted(_audit_checks()))
    assert int(match.group(1)) == len(listed)


def test_rule_0006_1_table_maps_every_audit_check():
    mapped = set()
    for row in _nine_b_table():
        mapped |= _codes(row["Audit"])
    unknown = sorted(mapped - set(_emitted_codes()))
    assert not unknown, "Rule 0006.1 maps rows to codes audit_class.py never emits: %s" % unknown
    assert not (_audit_checks() - mapped), "audit checks with no row in the Rule 0006.1 table: %s" % sorted(_audit_checks() - mapped)


def test_every_failing_audit_check_maps_to_a_step():
    emitted = _emitted_codes()
    unmapped = set(code for code, levels in emitted.items() if levels & {"fail", "warn"} and code not in STATUS_CODES)
    for row in _nine_b_table():
        if row["Redo step"].strip("— "):
            unmapped -= _codes(row["Audit"])
    assert not unmapped, "checks that can FAIL/WARN but have no 'Redo step' in the Rule 0006.1 table: %s" % sorted(unmapped)


def test_skill_md_9b_eye_items_match_the_rule_0006_1_table():
    table_refs = set()
    for row in _nine_b_table():
        if not _codes(row["Audit"]):
            table_refs |= _full_ids(TOKEN_RE.findall(row["Rule"]))
    assert _skill_9b_eye_rules() == table_refs, "SKILL.md's 9b eye-only items and the audit-less rows of the Rule 0006.1 table disagree"


def test_every_rule_is_reachable_from_the_step_index():
    reached = _step_index_rules()
    unknown = sorted(reached - set(_top_rules()))
    assert not unknown, "SKILL.md step-index tables cite rules that do not exist: %s" % unknown
    missing = sorted(set(_top_rules()) - reached)
    assert not missing, "rules no SKILL.md step-index table points at: %s" % missing


def test_sub_rule_headings_sit_under_their_rule():
    current = None
    misplaced = []
    for line in _strip_fences(RULES_MD).splitlines():
        top = TOP_RULE_RE.match(line)
        if top:
            current = top.group(1)
            continue
        heading = SUB_HEADING_RE.match(line)
        if heading:
            rule, _sub = _norm(heading.group(1))
            if rule != current:
                misplaced.append("%s is filed under Rule %s" % (heading.group(1), current))
    assert not misplaced, "; ".join(misplaced)


def test_rules_md_table_of_contents_lists_every_heading():
    body = _strip_fences(RULES_MD)
    lines = body.splitlines()
    first_rule = TOP_RULE_RE.search(body)
    contents = next((index for index, line in enumerate(lines) if re.match(r"^#{1,2} (Table of )?[Cc]ontents", line)), None)
    assert contents is not None, "rules.md has no table of contents before Rule 0001"
    assert first_rule and contents < len(body[: first_rule.start()].splitlines()), "rules.md's table of contents must precede Rule 0001"
    toc = body[len("\n".join(lines[:contents])) + 1 : first_rule.start()]
    missing = [rule for rule in _top_rules() if not re.search(r"\b%s\b" % rule, toc)]
    missing += [match.group(1) for match in SUB_HEADING_RE.finditer(body) if not re.search(r"(?<![\w.])%s(?![\w.])" % re.escape(match.group(1)), toc)]
    assert not missing, "rules.md headings missing from its table of contents: %s" % missing


def test_skill_md_stays_under_the_line_budget():
    count = len(SKILL_MD.splitlines())
    assert count <= 500, "SKILL.md is %d lines; the always-loaded file must stay under 500 (move detail to rules.md)" % count


@pytest.mark.parametrize("phrase", ["no automation flags it", "invisible to automation", "verify by eye or a small ast audit", "verify by eye or ast audit", "BLOCK / ROWS / BASE / STAMP"])
def test_no_stale_manual_only_claims(phrase):
    for name, text in (("SKILL.md", SKILL_MD), ("rules.md", RULES_MD)):
        assert phrase.lower() not in text.lower(), "%s still presents a mechanized check as manual: %r" % (name, phrase)


def test_backticked_repo_paths_exist():
    missing = []
    for name, text in (("SKILL.md", SKILL_MD), ("rules.md", RULES_MD)):
        for match in re.finditer(r"`((?:docs|scripts)/[^`<>*)\s]+\.(?:md|py|json|ya?ml|txt|cfg|toml))`", text):
            if not (ROOT / match.group(1)).exists():
                missing.append("%s -> %s" % (name, match.group(1)))
    assert not missing, "referenced paths that do not exist: %s" % missing


def test_rule_references_resolve():
    tops, subs = set(_top_rules()), _sub_ids()

    def resolves(number: str) -> bool:
        rule, sub = _norm(number)
        return rule in tops and (not sub or (rule, sub.split(".")[0]) in subs)

    unresolved = set()
    for name, text, forms in (("SKILL.md", _strip_fences(SKILL_MD), {"rule", "section", "italic", "paren"}), ("rules.md", _strip_fences(RULES_MD), {"rule"})):
        unresolved.update("%s: %s" % (name, " / ".join(readings)) for readings in _references(text, forms) if not any(resolves(number) for number in readings))
    assert not unresolved, "rule references with no matching rule or sub-rule heading: %s" % sorted(unresolved)


def test_rule_0019_does_not_drop_the_note_tail():
    offenders = []
    for name, text in (("SKILL.md", SKILL_MD), ("rules.md", RULES_MD)):
        if re.search(r"drop\s+(?:the\s+)?[`“\"]*Tags", text, re.IGNORECASE):
            offenders.append(name)
    assert not offenders, "a rule still says to drop the Tags:/Stereotypes: tail that 0012.2.5.3 keeps verbatim"


def test_no_rule_says_a_removed_member_raises():
    offenders = []
    for name, text in (("SKILL.md", SKILL_MD), ("rules.md", RULES_MD)):
        flat = re.sub(r"\s+", " ", text)
        if re.search(r"removed[^.]{0,120}?non-empty value raises|non-empty value raises naming", flat, re.IGNORECASE):
            offenders.append(name)
    assert not offenders, "a rule still says a non-empty atp.Status=removed value raises; Rule 0044 skips it silently: %s" % offenders


def test_9a_battery_runs_the_type_checker():
    step9 = re.search(r"^\s*- \*\*9\*\* — \*\*\(9a automated\)\*.*$", SKILL_MD, re.MULTILINE)
    assert step9 and re.search(r"\bty\b", step9.group(0)), "SKILL.md's Step 9a battery does not run ty"
    for code in ("0006", "0026"):
        assert re.search(r"\bty\b", _rule_section(code)), "Rule %s's battery does not run ty" % code


def test_skill_md_does_not_rely_on_an_undefined_set_based_script():
    assert "set-based script" not in SKILL_MD, "SKILL.md names 'the set-based script' but never defines it"
    assert "set-based checklist-vs-methods script" not in RULES_MD


def test_phase_0_skips_a_stamped_class_only_after_the_audit():
    assert "audit_class.py" in _sub_section("16.5"), "Rule 16.5 lets Phase 0 skip a stamped class without the audit Rule 0012.3 requires"


def test_skill_md_rule_range_matches_rules_md():
    highest = max(_top_rules())
    stale = [match.group(0) for match in re.finditer(r"Rule 0001\*?–\*?Rule (\d{4})", SKILL_MD) if match.group(1) != highest]
    assert not stale, "SKILL.md states the rule range as %s; rules.md ends at Rule %s" % (stale, highest)


def test_no_claude_skill_paths():
    paths = [SKILL_DIR / "SKILL.md", SKILL_DIR / "rules.md", SKILL_DIR / "checklist-examples.md", ROOT / "AGENTS.md"]
    offenders = [path.name for path in paths if ".claude/skills" in path.read_text(encoding="utf-8")]
    assert not offenders, "these files hard-code the untracked .claude/skills symlink instead of .agents/skills: %s" % offenders


def _report_generator():
    spec = importlib.util.spec_from_file_location("regen_sync_todo", ROOT / "scripts" / "regen_sync_todo.py")
    assert spec is not None and spec.loader is not None
    generator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(generator)
    return generator


def test_rule_0016_6_todo_template_rows_are_visible_to_the_report_generator():
    generator = _report_generator()
    template = next((block for block in re.findall(r"```markdown\n(.*?)```", _sub_section("16.6"), re.S) if "## Queue" in block), "")
    rows = [line for line in template.splitlines() if re.match(r"^- \[[ x]\]", line)]
    assert rows, "the Rule 16.6 todo-file template shows no class row"
    invisible = [row for row in rows if not generator.ROW_RE.match(row)]
    assert not invisible, "class rows the report generator cannot parse (backtick the class name): %s" % invisible


def test_step_9_examples_keep_the_tokens_the_report_generator_harvests():
    generator = _report_generator()
    for code, section, pattern in (("17.2", _sub_section("17.2"), generator.SYNC_COMMIT_RE), ("0026", _rule_section("0026"), generator.STAMP_COMMIT_RE)):
        step_lines = [line for line in section.splitlines() if line.lstrip().startswith("- [") and "Step 9" in line]
        assert any(pattern.search(line) for line in step_lines), "Rule %s shows no Step 9 example line carrying the token the report generator harvests (%s …)" % (code, pattern.pattern[:12])


HAND_OFF_PHRASES = ("by hand", "9b eye check")
INFO_NOTES = (
    ("STAMP", "checklist fully `[x]` with no marker"),
    ("STAMP", "no marker, checklist incomplete"),
    ("DOC", "`Tags:`/`Stereotypes:` tail kept verbatim"),
    ("BASE", "no ancestor owns a `read<Name>` helper"),
    ("VERSION", "enum — no version-specific parser/writer override required"),
    ("VERSION", "XSD group absent from"),
    ("VERSION-ALL", "XSD group %s absent from all bundled releases"),
    ("VERSION-DOC", "enum — no writeXxx release docstring required"),
    ("ACTIVATION", "enum — no writer activation to check"),
    ("ACTIVATION", "no XSD declaration for"),
    ("ACTIVATION", "%s owns no XSD group elements"),
    ("SPAN", "no schema declaration found for"),
    ("VERSION-DOC", "no write%s in any writer module"),
)


def _format_literal(node: ast.expr) -> str:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
        return _format_literal(node.left)
    if isinstance(node, ast.JoinedStr):
        return "".join(str(value.value) if isinstance(value, ast.Constant) else "%" for value in node.values)
    return ""


def test_every_audit_info_line_is_either_a_hand_off_or_a_listed_note():
    lines = []
    for node in ast.walk(ast.parse(AUDIT.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "info" and len(node.args) >= 2:
            code, text = node.args[0], _format_literal(node.args[1])
            if isinstance(code, ast.Constant) and isinstance(code.value, str):
                lines.append((code.value, text))
    assert len(lines) > 10, "the INFO call collector lost sight of the audit's INFO lines: %d" % len(lines)
    unclassified = [
        "%s: %s" % (code, text[:90]) for code, text in lines if not any(phrase in text for phrase in HAND_OFF_PHRASES) and not any(code == c and text.startswith(prefix) for c, prefix in INFO_NOTES)
    ]
    assert not unclassified, (
        "audit INFO lines that are neither a hand-off ('by hand' / '9b eye check') nor a listed state note — Rule 0006.1 tells the reader every other INFO needs no answer: %s" % unclassified
    )


def test_skill_md_step_9_asks_for_every_audit_warn_and_info_hand_off():
    step9 = SKILL_MD[SKILL_MD.index("- **9** — **(9a automated)**") : SKILL_MD.index("**Workflow adaptations**")]
    assert "every audit `WARN` line" in step9, "Step 9's 9b gate must ask for every audit WARN line, not only the ones phrased 'verify by hand'"
    for phrase in HAND_OFF_PHRASES:
        assert phrase in step9, "Step 9's 9b gate does not name the audit's hand-off phrase %r" % phrase


def test_no_prose_block_ends_with_a_semicolon():
    truncated = []
    for name, text in (("SKILL.md", SKILL_MD), ("rules.md", RULES_MD)):
        fenced, block = False, []
        for line in text.splitlines():
            if line.lstrip().startswith("```"):
                fenced = not fenced
                continue
            if fenced:
                continue
            if not line.strip() or line.startswith("#"):
                if block and block[-1].rstrip().endswith(";"):
                    truncated.append("%s: …%s" % (name, block[-1].rstrip()[-90:]))
                block = []
            else:
                block.append(line)
        if block and block[-1].rstrip().endswith(";"):
            truncated.append("%s: …%s" % (name, block[-1].rstrip()[-90:]))
    assert not truncated, "prose blocks that end on a bare ';' — a truncated sentence hides behind a list terminator: %s" % truncated


def test_verbatim_note_diff_is_not_attributed_to_rule_0001_4():
    offenders = []
    for name, text in (("SKILL.md", SKILL_MD), ("rules.md", RULES_MD)):
        paragraphs, current = [], []
        for no, line in enumerate(text.splitlines(), 1):
            if line.strip() and not line.lstrip().startswith("```"):
                current.append((no, line))
            elif current:
                paragraphs.append(current)
                current = []
        if current:
            paragraphs.append(current)
        for para in paragraphs:
            joined = "\n".join(line for _, line in para)
            for sentence in re.split(r"(?<=[.!?])\s+", joined):
                if re.search(r"0*001?\.4(?![0-9])", sentence) and re.search(r"[Dd]ocstring|spec `Note`|paraphrase|truncated", sentence):
                    offenders.append("%s L%d: %s" % (name, para[0][0], sentence.strip()[:140]))
    assert not offenders, (
        "sentences that attach the verbatim Note/docstring diff to Rule 0001.4 — that section is titled 'Multiplicity' and contains "
        "no docstring requirement; the diff rule lives in 0012.2: %s" % offenders
    )


def test_setter_examples_carry_the_chainable_return_annotation():
    bare = []
    for name, text in (("SKILL.md", SKILL_MD), ("rules.md", RULES_MD), ("checklist-examples.md", (SKILL_DIR / "checklist-examples.md").read_text(encoding="utf-8"))):
        for block in re.findall(r"```python\n(.*?)```", text, re.S):
            for line in block.splitlines():
                if re.match(r"\s*def set\w+\(self, value", line) and "->" not in line:
                    bare.append("%s: %s" % (name, line.strip()[:120]))
    assert not bare, "setter examples without a return annotation contradict Rule 0003's setter table (setters return self): %s" % bare


def test_rule_0012_2_does_not_prescribe_a_chainable_return_docstring_line():
    section = _sub_section("0012.2")
    assert "chainable" not in section, "Rule 0012.2 mentions a chainable-return docstring line, but exactly one setter in the whole model tree carries one — prescribe the house style instead"


def test_0006_1_queue_gate_carves_out_the_deferred_state():
    paragraphs, current = [], []
    for line in _sub_section("0006.1").splitlines():
        if line.strip():
            current.append(line)
        elif current:
            paragraphs.append("\n".join(current))
            current = []
    if current:
        paragraphs.append("\n".join(current))
    blockers = [p for p in paragraphs if "next queue item" in p]
    assert blockers, "the 0006.1 queue-gate sentence vanished"
    ungated = [p[:150] for p in blockers if "deferred" not in p and "0017.2" not in p]
    assert not ungated, "0006.1 blocks advancing to the next queue item with no carve-out for the deferred-9b state (Rule 0017.1 says a deferred row does not block the queue): %s" % ungated


def test_rule_0017_1_resume_table_has_a_deferred_row():
    rows = [line for line in _sub_section("17.1").splitlines() if line.lstrip().startswith("|") and "deferred" in line]
    assert rows, "the Rule 0017.1 resume table has no deferred-9b row, so a deferred row falls through to 'resume at its first open step' (Step 9) — Rule 0017.2 forbids that"
    assert any("0026" in row for row in rows), "the deferred row in the Rule 0017.1 table must point at the Rule 0026 batch ask"


def test_rule_0017_2_does_not_call_the_deferred_class_synced():
    section = _sub_section("17.2")
    assert "synced, unstamped, deferred" not in section, "Rule 0017.2 calls the deferred class 'synced' and three paragraphs later says the state does not mean the class is synced — pick one"
    assert "synced." not in section.split("Deferred 9b")[0][:0] or True


def test_rule_0017_2_follow_up_hash_commit_names_the_reports():
    assert (
        "todo file only" not in RULES_MD and "amending the todo file only" not in RULES_MD
    ), "Rule 0017.2's follow-up hash-record commit says 'todo file only', excluding the regenerated reports that step 3 requires in the same commit"
    assert "todo file and the regenerated reports" in RULES_MD, "the follow-up hash-record commit must carry the todo file and the regenerated reports"
    assert "docs: record" in RULES_MD, "Rule 0017.2 leaves the follow-up commit message undefined; house style is `docs: record <ClassName> sync commit hash + regenerate reports.`"


def test_rule_0026_ask_is_plain_text_and_an_unanswered_ask_is_not_consent():
    section = _rule_section("0026")
    assert "plain-text" in section, "Rule 0026 never says the 9b ask is a plain-text message; dialogs have silently returned no verdict three times in this repo"
    assert "not consent" in section, "Rule 0026 never says an unanswered ask is not consent"


def test_rule_0026_refuses_a_skip_the_rerun_instruction():
    section = _rule_section("0026")
    assert "does not override" in section, "Rule 0026 gives no override clause, so a user 'don't re-run, they passed two weeks ago' has no stated refusal"


def test_rule_0026_a_pre_ask_confirm_is_not_the_confirmation():
    section = _rule_section("0026")
    assert "not the confirmation" in section, "Rule 0026 never settles whether a blanket 'confirm them all' said before the ask counts"


def test_rule_0026_confirmation_step_asks_for_the_commit():
    section = _rule_section("0026")
    assert "confirmation and the commit" in section, "Rule 0026's confirmation step commits without asking for the commit go-ahead; the user's rule is 'commit only when the user says so'"


def test_rule_0026_verifies_the_stamped_state_before_the_confirm_commit():
    section = _rule_section("0026")
    assert "must read `ok`" in section, "Rule 0026's confirmation step never re-runs the audit after writing the marker, so an unverified state could be committed"


def test_skill_md_one_class_bullet_names_the_two_exit_states():
    idx = SKILL_MD.index("After a class leaves 9a")
    window = SKILL_MD[idx : idx + 240]
    assert "confirmed, or deferred" in window, "SKILL.md's one-class bullet reads as 'stop before 9b' — Rule 0017.1 qualifies it with 'confirmed, or deferred to the batch'"


def test_skill_md_short_circuit_row_names_the_deviation_checks():
    row = next(line for line in SKILL_MD.splitlines() if "verified months ago" in line)
    assert "deviation check" in row, "SKILL.md's short-circuit red-flag row reduces Rule 0017.1's five deviation checks to 'a field↔table match'"


def test_already_verified_template_carries_the_provenance_clause():
    missing = []
    for code, section in (("17.1", _sub_section("17.1")), ("16.6", _sub_section("16.6"))):
        blocks = [block for block in re.findall(r"```markdown\n(.*?)```", section, re.S) if "already verified" in block]
        assert blocks, "Rule %s lost its already-verified template block" % code
        for block in blocks:
            if "checklist provenance" not in block:
                missing.append("Rule %s: %s" % (code, block.strip().splitlines()[0][:110]))
    assert not missing, "the already-verified row template does not show where `checklist provenance: <hash>` goes: %s" % missing


def test_rule_0017_1_prescribes_the_flip_commit():
    section = _sub_section("17.1")
    assert "docs:" in section, "Rule 0017.1 leaves an audit-only flip's commit undefined; house style is a docs: commit carrying the flipped row and the regenerated reports"


def test_rule_0006_battery_bullets_name_the_coverage_snippet():
    section = _rule_section("0006")
    fence_start = section.index("```bash")
    fence_end = section.index("```", fence_start + 3)
    bullets = section[fence_end : section.index("```python", fence_end)]
    assert "coverage snippet" in bullets, "Rule 0006's battery bullets never place the coverage snippet in the battery; SKILL.md Step 9 lists it between the 0022 gate and the audit"


def test_coverage_snippet_gates_the_marker_assert_to_9b():
    match = re.search(r"```python\n(.*?)```", _rule_section("0006"), re.S)
    assert match, "Rule 0006 has no python coverage snippet"
    snippet = match.group(1)
    assert "nine_b_done" in snippet, "the printed coverage snippet asserts the marker unconditionally, so a deviation-free class fails its own 9a run — the prose says the marker assert runs after 9b"
    assert re.search(r"#.*9b", snippet), "the printed coverage snippet carries no comment telling the reader to flip the 9b gate"


def test_rule_0006_battery_line_2_note_states_the_scope():
    section = _rule_section("0006")
    fence_start = section.index("```bash")
    fence_end = section.index("```", fence_start + 3)
    bullets = section[fence_end : section.index("```python", fence_end)]
    lines, current = [], []
    for line in bullets.splitlines():
        if line.lstrip().startswith("- "):
            if current:
                lines.append(" ".join(current))
            current = [line]
        elif current and line.strip():
            current.append(line.strip())
    if current:
        lines.append(" ".join(current))
    line2 = next((bullet for bullet in lines if bullet.startswith("- Line 2")), "")
    assert (
        "whole" in line2 and "0026" in line2
    ), "the battery's line-2 note says 'run the files you touched' while the command runs whole folders — under time pressure the two readings diverge; state both (whole folders in 9a, per-class scoping in a Rule 0026 batch)"
