"""The skill's command-line scripts must run on any console encoding and explain their own output.

Agents read the scripts' stdout through whatever console encoding the machine has. On a
Windows GBK console the audit used to crash with UnicodeEncodeError on the first `↔` it
printed, so the agent got no audit result at all. And an agent that sees `x BASE` without a
legend can read it as a pass.
"""

import importlib.util
import os
import subprocess
import sys
from pathlib import Path

import pytest

SKILL_DIR = Path(__file__).resolve().parents[1]
PROJECT_ROOT = SKILL_DIR.parents[2]
SCRIPTS = ["audit_class.py", "pdf_page.py", "spec_table.py"]
NM_NODE_FILE = PROJECT_ROOT / "src" / "armodel" / "models" / "M2" / "AUTOSARTemplates" / "SystemTemplate" / "NetworkManagement.py"


def _load(name):
    spec = importlib.util.spec_from_file_location("skill_" + name.replace(".", "_"), SKILL_DIR / name)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize("script", SCRIPTS)
def test_script_help_survives_a_non_utf8_console(script):
    env = dict(os.environ, PYTHONIOENCODING="ascii")
    result = subprocess.run([sys.executable, str(SKILL_DIR / script), "--help"], capture_output=True, env=env, check=False)
    assert result.returncode == 0, "%s --help crashed under an ascii console: %s" % (script, result.stderr.decode("ascii", "replace")[-300:])


@pytest.mark.parametrize("script", SCRIPTS)
def test_script_output_tolerates_unencodable_characters(script):
    code = (
        "import importlib.util, sys\n"
        "spec = importlib.util.spec_from_file_location('m', %r)\n"
        "m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)\n"
        "m.configure_console()\n"
        "print('checklist \\u2194 methods \\u2014 ok')\n"
    ) % str(SKILL_DIR / script)
    env = dict(os.environ, PYTHONIOENCODING="ascii")
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, env=env, check=False)
    assert result.returncode == 0, "%s output crashed on a character the console cannot encode: %s" % (script, result.stderr.decode("ascii", "replace")[-300:])
    assert b"checklist" in result.stdout and b"methods" in result.stdout


def test_audit_report_ends_with_a_symbol_legend():
    audit = _load("audit_class.py")
    rep = audit.Report()
    rep.fail("BASE", "reader never calls a base helper")
    rep.warn("SPAN", "no `# Releases:` line")
    text = audit.render("FooDebounce", Path("foo.py"), rep)
    assert "  x BASE reader never calls a base helper" in text
    assert "  ! SPAN no `# Releases:` line" in text
    legend = text.splitlines()[-1]
    for symbol, level in (("x", "FAIL"), ("!", "WARN"), ("i", "INFO"), (".", "ok")):
        assert "%s = %s" % (symbol, level) in legend, "the audit report's last line must explain %r; got %r" % (symbol, legend)


@pytest.mark.parametrize("extra", [[], ["--file", str(NM_NODE_FILE)]], ids=["by-name", "absolute-file"])
def test_audit_cli_works_from_any_working_directory(tmp_path, extra):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    result = subprocess.run([sys.executable, str(SKILL_DIR / "audit_class.py"), "NmNode"] + extra, cwd=str(tmp_path), capture_output=True, env=env, check=False)
    out = result.stdout.decode("utf-8", "replace")
    assert "NmNode  (" in out, "audit_class.py run outside the project root found no class: %s" % (out + result.stderr.decode("utf-8", "replace"))[-400:]


def test_audit_cli_accepts_a_file_path_relative_to_the_working_directory():
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    relative = os.path.relpath(str(NM_NODE_FILE), str(NM_NODE_FILE.parent.parent))
    result = subprocess.run([sys.executable, str(SKILL_DIR / "audit_class.py"), "NmNode", "--file", relative], cwd=str(NM_NODE_FILE.parent.parent), capture_output=True, env=env, check=False)
    assert "NmNode  (" in result.stdout.decode("utf-8", "replace")


def test_tests_run_from_the_project_root():
    assert Path.cwd().resolve() == PROJECT_ROOT, "conftest.py must pin the working directory to the project root; got %s" % Path.cwd()
