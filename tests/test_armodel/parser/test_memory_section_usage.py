"""Parser tests for MemorySection and SectionNamePrefix (readMemorySections / readSectionNamePrefixes)."""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ResourceConsumption import ResourceConsumption
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    AlignmentType,
    CIdentifier,
    Identifier,
    PositiveInteger,
    RefType,
)
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"

MEMORY_SECTIONS_XML = (
    "<ROOT xmlns='{ns}'>"
    "<MEMORY-SECTIONS>"
    "<MEMORY-SECTION>"
    "<SHORT-NAME>MemSec</SHORT-NAME>"
    "<ALIGNMENT>16</ALIGNMENT>"
    "<EXECUTABLE-ENTITY-REFS>"
    "<EXECUTABLE-ENTITY-REF DEST='EXECUTABLE-ENTITY'>/Swc/Entity</EXECUTABLE-ENTITY-REF>"
    "</EXECUTABLE-ENTITY-REFS>"
    "<MEM-CLASS-SYMBOL>MEMCLASS</MEM-CLASS-SYMBOL>"
    "<OPTIONS><OPTION>INLINE</OPTION><OPTION>LOCAL_INLINE</OPTION></OPTIONS>"
    "<PREFIX-REF DEST='SECTION-NAME-PREFIX'>/Pkg/Prefix</PREFIX-REF>"
    "<SIZE>128</SIZE>"
    "<SW-ADDRMETHOD-REF DEST='SW-ADDR-METHOD'>/Pkg/AddrMethod</SW-ADDRMETHOD-REF>"
    "<SYMBOL>SecSym</SYMBOL>"
    "<VARIATION-POINT><SHORT-LABEL>VP1</SHORT-LABEL></VARIATION-POINT>"
    "</MEMORY-SECTION>"
    "</MEMORY-SECTIONS>"
    "</ROOT>"
).format(ns=NS)

SECTION_NAME_PREFIXES_XML = (
    "<ROOT xmlns='{ns}'>"
    "<SECTION-NAME-PREFIXS>"
    "<SECTION-NAME-PREFIX>"
    "<SHORT-NAME>Prefix</SHORT-NAME>"
    "<SYMBOL>PfxSym</SYMBOL>"
    "<IMPLEMENTED-IN-REF DEST='AUTOSAR-ENGINEERING-OBJECT'>/Pkg/Header</IMPLEMENTED-IN-REF>"
    "<VARIATION-POINT><SHORT-LABEL>VP2</SHORT-LABEL></VARIATION-POINT>"
    "</SECTION-NAME-PREFIX>"
    "</SECTION-NAME-PREFIXS>"
    "</ROOT>"
).format(ns=NS)


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def parser():
    return ARXMLParser()


def _consumption():
    pkg = AUTOSAR.getInstance().createARPackage("Pkg")
    return ResourceConsumption(pkg, "RC")


class TestReadMemorySections:
    def test_read_child_element_order_matches_xsd_group(self):
        """readMemorySections child lookups follow the XSD MEMORY-SECTION group sequence (Rule 0001.11).

        XSD 00052 group MEMORY-SECTION: ALIGNMENT, EXECUTABLE-ENTITY-REFS, MEM-CLASS-SYMBOL,
        OPTIONS, PREFIX-REF, SIZE, SW-ADDRMETHOD-REF, SYMBOL (VARIATION-POINT is read inside
        readIdentifiable; the OPTIONS items are read by the readMemorySectionOptions helper,
        so its call position is pinned between MEM-CLASS-SYMBOL and PREFIX-REF).
        """
        import inspect
        import re

        source = inspect.getsource(ARXMLParser.readMemorySections)
        xsd_order = ["ALIGNMENT", "EXECUTABLE-ENTITY-REFS", "MEM-CLASS-SYMBOL", "PREFIX-REF", "SIZE", "SW-ADDRMETHOD-REF", "SYMBOL"]
        tokens = []
        for match in re.finditer(r'"([A-Z][A-Z0-9-/]+)"', source):
            tokens.extend((match.start(), raw) for raw in match.group(1).split("/"))
        for match in re.finditer(r'getChildElementOptionalRefTypeList\([^,]+,\s*"([A-Z][A-Z0-9-]+)"\)', source):
            tokens.append((match.start(), match.group(1) + "S"))
        seen = [t for _, t in sorted(tokens) if t in xsd_order]
        seen = list(dict.fromkeys(seen))
        assert seen == xsd_order
        assert source.index('"MEM-CLASS-SYMBOL"') < source.index("self.readMemorySectionOptions") < source.index('"PREFIX-REF"')

    def test_read_typed_members(self, parser):
        """ALIGNMENT, MEM-CLASS-SYMBOL, OPTIONS items and SYMBOL read into their spec-typed instances."""
        consumption = _consumption()
        parser.readMemorySections(ET.fromstring(MEMORY_SECTIONS_XML), consumption)
        assert len(consumption.getMemorySections()) == 1
        section = consumption.getMemorySections()[0]
        assert isinstance(section.getAlignment(), AlignmentType)
        assert isinstance(section.getMemClassSymbol(), CIdentifier)
        assert isinstance(section.getSymbol(), Identifier)
        assert len(section.getOptions()) == 2
        for option in section.getOptions():
            assert isinstance(option, Identifier)
        assert isinstance(section.getSize(), PositiveInteger)

    def test_read_field_values(self, parser):
        consumption = _consumption()
        parser.readMemorySections(ET.fromstring(MEMORY_SECTIONS_XML), consumption)
        section = consumption.getMemorySections()[0]
        assert section.getShortName() == "MemSec"
        assert section.getAlignment().getValue() == "16"
        assert section.getMemClassSymbol().getValue() == "MEMCLASS"
        assert [o.getValue() for o in section.getOptions()] == ["INLINE", "LOCAL_INLINE"]
        assert section.getSize().getValue() == 128
        assert section.getSymbol().getValue() == "SecSym"
        refs = section.getExecutableEntityRefs()
        assert len(refs) == 1
        assert isinstance(refs[0], RefType)
        assert refs[0].getDest() == "EXECUTABLE-ENTITY"
        assert refs[0].value == "/Swc/Entity"
        assert section.getPrefixRef().getDest() == "SECTION-NAME-PREFIX"
        assert section.getPrefixRef().value == "/Pkg/Prefix"
        assert section.getSwAddrMethodRef().getDest() == "SW-ADDR-METHOD"
        assert section.getSwAddrMethodRef().value == "/Pkg/AddrMethod"

    def test_read_variation_point(self, parser):
        consumption = _consumption()
        parser.readMemorySections(ET.fromstring(MEMORY_SECTIONS_XML), consumption)
        section = consumption.getMemorySections()[0]
        assert section.getVariationPoint() is not None
        assert section.getVariationPoint().getShortLabel().getValue() == "VP1"

    def test_read_empty_section(self, parser):
        consumption = _consumption()
        element = ET.fromstring(f"<ROOT xmlns='{NS}'><MEMORY-SECTIONS><MEMORY-SECTION><SHORT-NAME>Empty</SHORT-NAME></MEMORY-SECTION></MEMORY-SECTIONS></ROOT>")
        parser.readMemorySections(element, consumption)
        section = consumption.getMemorySections()[0]
        assert section.getAlignment() is None
        assert section.getExecutableEntityRefs() == []
        assert section.getMemClassSymbol() is None
        assert section.getOptions() == []
        assert section.getPrefixRef() is None
        assert section.getSize() is None
        assert section.getSwAddrMethodRef() is None
        assert section.getSymbol() is None
        assert section.getVariationPoint() is None


class TestReadSectionNamePrefixes:
    def test_read_prefix_fields(self, parser):
        consumption = _consumption()
        parser.readSectionNamePrefixes(ET.fromstring(SECTION_NAME_PREFIXES_XML), consumption)
        assert len(consumption.getSectionNamePrefixes()) == 1
        prefix = consumption.getSectionNamePrefixes()[0]
        assert prefix.getShortName() == "Prefix"
        assert prefix.getImplementedInRef() is not None
        assert prefix.getImplementedInRef().getDest() == "AUTOSAR-ENGINEERING-OBJECT"
        assert prefix.getImplementedInRef().value == "/Pkg/Header"

    def test_read_prefix_symbol(self, parser):
        """The inherited SYMBOL (IMPLEMENTATION-PROPS group) round-trips."""
        consumption = _consumption()
        parser.readSectionNamePrefixes(ET.fromstring(SECTION_NAME_PREFIXES_XML), consumption)
        prefix = consumption.getSectionNamePrefixes()[0]
        assert prefix.getSymbol() is not None
        assert prefix.getSymbol().getValue() == "PfxSym"

    def test_read_prefix_variation_point(self, parser):
        consumption = _consumption()
        parser.readSectionNamePrefixes(ET.fromstring(SECTION_NAME_PREFIXES_XML), consumption)
        prefix = consumption.getSectionNamePrefixes()[0]
        assert prefix.getVariationPoint() is not None
        assert prefix.getVariationPoint().getShortLabel().getValue() == "VP2"
