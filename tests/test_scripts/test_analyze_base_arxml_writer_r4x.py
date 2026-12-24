"""Tests for the read-only R4.0.3 writer-base selector."""

import hashlib
from pathlib import Path

import pytest

from scripts import analyze_base_arxml_writer_r4x as analyzer

REPO_ROOT = Path(__file__).resolve().parents[2]

SOURCE = """\
import xml.etree.cElementTree as ET


class ARXMLWriter(object):
    def __init__(self, options=None) -> None:
        pass

    def save(self):
        self.writeRoot(None, None)
        self.writeCanCluster(None, None)
        self.writeBuildActionManifest(None, None)
        self.writeNmConfigNmIfEcus(None, None)

    def writeRoot(self, element, instance):
        ET.SubElement(element, "NEW-ELEMENT")
        self.helper(element, instance)

    def helper(self, element, instance):
        pass

    def writeAbstractCanCluster(self, element, instance):
        ET.SubElement(element, "LATER-ONLY")

    def writeCanCluster(self, element, instance):
        ET.SubElement(element, "NEW-ELEMENT")
        self.writeAbstractCanCluster(element, instance)

    def writeBuildActionManifest(self, element, instance):
        ET.SubElement(element, "LATER-ONLY")
        self.writeBuildActionEnvironment(element, instance)

    def writeBuildActionEnvironment(self, element, instance):
        ET.SubElement(element, "NEW-ELEMENT")

    def writeNmConfigNmIfEcus(self, element, instance):
        ET.SubElement(element, "LATER-ONLY")
        self.writeBusDependentNmEcus(element, instance)

    def writeBusDependentNmEcus(self, element, instance):
        ET.SubElement(element, "LATER-ONLY")
        self.writeCanNmEcu(element, instance)

    def writeCanNmEcu(self, element, instance):
        ET.SubElement(element, "NEW-ELEMENT")

    def _validateDocument(self, root, filename):
        pass

    def writeUncalledClass(self, element, instance):
        ET.SubElement(element, "LATER-ONLY")
"""

XSD = """\
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
  <xs:element name="NEW-ELEMENT" type="xs:string"/>
  <xs:group name="ABSTRACT-CAN-CLUSTER"><xs:sequence/></xs:group>
  <xs:group name="UNCALLED-CLASS"><xs:sequence/></xs:group>
</xs:schema>
"""


@pytest.fixture
def synthetic(monkeypatch, tmp_path):
    writer = tmp_path / "arxml_writer.py"
    writer.write_text(SOURCE, encoding="utf-8")
    xsd = tmp_path / "mini.xsd"
    xsd.write_text(XSD, encoding="utf-8")
    monkeypatch.setattr(analyzer, "WRITER_PATH", writer)
    monkeypatch.setattr(analyzer, "XSD_PATH", xsd)
    return analyzer.selection()


def test_three_rule_cases(synthetic):
    move, stay = synthetic
    assert "writeRoot" in move
    assert "writeAbstractCanCluster" in move
    assert "helper" in move
    assert "writeBuildActionEnvironment" in stay
    assert "writeCanNmEcu" in stay
    assert "writeUncalledClass" in move


def test_special_methods_never_move(synthetic):
    move, _stay = synthetic
    for name in ("__init__", "save", "_validateDocument"):
        assert name not in move


def test_selection_is_deterministic(synthetic):
    assert analyzer.selection() == synthetic


def test_real_tree_has_disjoint_non_empty_lists():
    move, stay = analyzer.selection()
    assert not (set(move) & set(stay))
    writer = analyzer._methods(analyzer.WRITER_PATH.read_text(encoding="utf-8"))
    assert len(move) + len(stay) == len(writer)
    base = analyzer._methods(analyzer.BASE_PATH.read_text(encoding="utf-8"), "BaseARXMLWriterR4x")
    assert len(writer) > 900
    # The 4.0.3→R26-11 class writers now live in BaseARXMLWriterR4x; no method
    # is defined in both ARXMLWriter and BaseARXMLWriterR4x.
    assert "__init__" in base
    assert len(base) > 1
    assert not ((set(writer) & set(base)) - {"__init__"})


def test_analysis_does_not_modify_the_writer_file():
    before = hashlib.sha256(analyzer.WRITER_PATH.read_bytes()).hexdigest()
    assert analyzer.main(["analyze_base_arxml_writer_r4x.py", "--json"]) == 0
    assert hashlib.sha256(analyzer.WRITER_PATH.read_bytes()).hexdigest() == before
