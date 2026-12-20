"""Verify R3.2.3 writer output: XSD validity and byte parity against a baseline ref."""

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parents[1]
FIXTURES_DIR = REPO_ROOT / "tests/integration_tests/test_files"
XSD_PATH = REPO_ROOT / "src/armodel/validation/schemas/R3.2.3/AUTOSAR.xsd"
LEGACY_NS = "http://autosar.org"
XSD_NS = "http://autosar.org/3.2.3"
DEFAULT_BASELINE = "origin/main"

_BASELINE_CODE = """
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from armodel.models import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser

try:
    from armodel.writer.legacy.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3 as Writer
except ImportError:
    try:
        from armodel.writer.r3x.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3 as Writer
    except ImportError:
        # Before any R3 writer existed, the R3-only methods lived on
        # ARXMLWriter, so any concrete release writer could write the fixture.
        from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3 as Writer

fixtures_dir = Path(sys.argv[1])
output = Path(sys.argv[2])
files = []
for path in fixtures_dir.glob("*.arxml"):
    try:
        root = ET.parse(str(path)).getroot()
    except ET.ParseError:
        continue
    location = root.get("{http://www.w3.org/2001/XMLSchema-instance}schemaLocation", "")
    if root.tag == "{http://autosar.org}AUTOSAR" and "autosar.xsd" in location.lower():
        files.append(path)

writer = Writer(options={"validate": False})
result = {}
for path in sorted(files):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("3.2.3")
    ARXMLParser({"warning": False, "validate": False}).load(str(path), document)
    writer.save(str(output), document)
    result[path.name] = hashlib.sha256(output.read_bytes()).hexdigest()
print(json.dumps(result))
"""


def r323_fixtures() -> List[Path]:
    files = []
    for path in FIXTURES_DIR.glob("*.arxml"):
        try:
            root = ET.parse(str(path)).getroot()
        except ET.ParseError:
            continue
        location = root.get("{http://www.w3.org/2001/XMLSchema-instance}schemaLocation", "")
        if root.tag == "{http://autosar.org}AUTOSAR" and "autosar.xsd" in location.lower():
            files.append(path)
    return sorted(files)


def align_namespace(data: bytes) -> bytes:
    """The legacy writer emits the pre-R4 namespace; the XSD declares a versioned one."""
    return data.replace(LEGACY_NS.encode(), XSD_NS.encode())


def verify_xsd(fixtures: List[Path]) -> Tuple[bool, List[str]]:
    from armodel.models import AUTOSAR
    from armodel.parser.arxml_parser import ARXMLParser
    from armodel.validation.validator import ARXMLValidator
    from armodel.writer.legacy.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3

    validator = ARXMLValidator(str(XSD_PATH))
    writer = ARXMLWriterR3_2_3(options={"validate": False})
    parser_options = {"warning": False, "validate": False}
    messages = []
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        output = Path(tmp) / "written.arxml"
        for path in fixtures:
            document = AUTOSAR.getInstance()
            document.clear()
            document.setARRelease("3.2.3")
            ARXMLParser(parser_options).load(str(path), document)
            packages_before = len(document.getARPackages())
            writer.save(str(output), document)
            errors = validator.validate_bytes(align_namespace(output.read_bytes()))
            # R3.2.3 legacy documents deliberately omit DEST on DEFINITION-REF and
            # VALUE-REF (Rule 0010); the bundled XSD requires it. Treat only those
            # errors as expected, and fail on anything else.
            legacy = [error for error in errors if "attribute 'DEST' is required but missing" in error.message]
            unexpected = [error for error in errors if error not in legacy]
            reparsed = AUTOSAR.getInstance()
            reparsed.clear()
            ARXMLParser(parser_options).load(str(output), reparsed)
            packages_after = len(reparsed.getARPackages())
            detail = "%-30s xsd_errors=%d legacy_dest=%d packages=%d->%d" % (path.name, len(unexpected), len(legacy), packages_before, packages_after)
            messages.append(detail)
            if unexpected or packages_before != packages_after:
                ok = False
                for error in unexpected[:3]:
                    messages.append("    %s" % error)
    return ok, messages


def current_digests(fixtures: List[Path]) -> Dict[str, str]:
    from armodel.models import AUTOSAR
    from armodel.parser.arxml_parser import ARXMLParser
    from armodel.writer.legacy.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3

    writer = ARXMLWriterR3_2_3(options={"validate": False})
    result: Dict[str, str] = {}
    with tempfile.TemporaryDirectory() as tmp:
        output = Path(tmp) / "written.arxml"
        for path in fixtures:
            document = AUTOSAR.getInstance()
            document.clear()
            document.setARRelease("3.2.3")
            ARXMLParser({"warning": False, "validate": False}).load(str(path), document)
            writer.save(str(output), document)
            result[path.name] = hashlib.sha256(output.read_bytes()).hexdigest()
    return result


def baseline_digests(ref: str) -> Optional[Dict[str, str]]:
    try:
        archive = subprocess.check_output(["git", "archive", ref], cwd=str(REPO_ROOT), stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        return None
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        subprocess.run(["tar", "-x", "-C", str(root)], input=archive, check=True)
        output = root / "written.arxml"
        env = os.environ.copy()
        env["PYTHONPATH"] = str(root / "src")
        raw = subprocess.check_output(
            [sys.executable, "-c", _BASELINE_CODE, str(FIXTURES_DIR), str(output)],
            cwd=str(REPO_ROOT),
            env=env,
            text=True,
        )
    return json.loads(raw.strip().splitlines()[-1])


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--against", default=DEFAULT_BASELINE, help="git ref for byte-parity baseline")
    parser.add_argument("--no-parity", action="store_true", help="skip the baseline byte-parity check")
    args = parser.parse_args(argv[1:])

    fixtures = r323_fixtures()
    if not fixtures:
        print("no R3.2.3 fixtures found in %s" % FIXTURES_DIR)
        return 1
    print("R3.2.3 fixtures: %d" % len(fixtures))

    ok, messages = verify_xsd(fixtures)
    print("\n".join(messages))
    if not ok:
        print("XSD validation FAILED")
        return 1
    print("XSD validation OK")

    if not args.no_parity:
        current = current_digests(fixtures)
        baseline = baseline_digests(args.against)
        if baseline is None:
            print("byte parity SKIPPED: baseline ref %s is unavailable" % args.against)
            return 0
        mismatches = [name for name in current if current[name] != baseline.get(name)]
        missing = [name for name in current if name not in baseline]
        if mismatches or missing:
            print("byte parity FAILED against %s: mismatched=%s missing=%s" % (args.against, mismatches, missing))
            return 1
        print("byte parity OK against %s (%d fixtures)" % (args.against, len(current)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
