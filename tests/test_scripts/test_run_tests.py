import sys

from scripts.run_tests import generate_coverage_markdown, run_command


def test_run_command_decodes_utf8_subprocess_output():
    success, output = run_command(
        [sys.executable, "-c", "import sys; sys.stdout.buffer.write('✓'.encode('utf-8'))"],
        "UTF-8 subprocess output",
    )

    assert success is True
    assert output.strip() == "✓"


def test_generate_coverage_markdown_creates_reports_dir(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    generate_coverage_markdown(None, None)

    report = tmp_path / "reports" / "coverage.md"
    assert report.exists()
    assert "Test Coverage Report" in report.read_text()
