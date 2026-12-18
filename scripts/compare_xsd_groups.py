"""Print and compare an AUTOSAR XSD group sequence between two releases."""

import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List

XSD_NS = "{http://www.w3.org/2001/XMLSchema}"

RELEASE_XSDS: Dict[str, str] = {
    "4.3.1": "src/armodel/validation/schemas/R4.3.1/AUTOSAR_00044.xsd",
    "R23-11": "src/armodel/validation/schemas/R23-11/AUTOSAR_00052.xsd",
}


def _is_removed(element: ET.Element) -> bool:
    for appinfo in element.findall(XSD_NS + "annotation/" + XSD_NS + "appinfo"):
        if 'atp.Status="removed"' in (appinfo.text or ""):
            return True
    return False


def group_sequence(xsd_path: Path, group_name: str) -> List[str]:
    """Returns the child element names of `group_name` in schema order, skipping removed members."""
    root = ET.parse(str(xsd_path)).getroot()
    for group in root.iter(XSD_NS + "group"):
        if group.get("name") != group_name:
            continue
        sequence = group.find(XSD_NS + "sequence")
        if sequence is None:
            return []
        return [element.get("name", "") for element in sequence.findall(XSD_NS + "element") if not _is_removed(element)]
    return []


def main(argv: List[str]) -> int:
    if len(argv) != 2:
        print("usage: python scripts/compare_xsd_groups.py <GROUP-NAME>")
        return 2
    group_name = argv[1]
    sequences = {release: group_sequence(Path(path), group_name) for release, path in RELEASE_XSDS.items()}
    for release, sequence in sequences.items():
        print("%s: %s" % (release, sequence))
    only_r4_3_1 = [name for name in sequences["4.3.1"] if name not in sequences["R23-11"]]
    only_r23_11 = [name for name in sequences["R23-11"] if name not in sequences["4.3.1"]]
    print("only in 4.3.1: %s" % only_r4_3_1)
    print("only in R23-11: %s" % only_r23_11)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
