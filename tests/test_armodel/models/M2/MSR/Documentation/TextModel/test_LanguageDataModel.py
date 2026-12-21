"""
This module contains tests for the LanguageDataModel module in MSR.Documentation.TextModel.
"""

from abc import ABC
from typing import Optional, get_type_hints

import pytest

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Enumerations import XmlSpaceEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import String
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import AtpMixedString
from armodel.models.M2.MSR.Documentation.TextModel.InlineTextElements import Br, EmphasisText, IndexEntry, Superscript, Tt, Xref
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import (
    LanguageSpecific,
    LEnum,
    LLongName,
    LOverviewParagraph,
    LParagraph,
    LPlainText,
    LVerbatim,
    MixedContentForLongName,
    MixedContentForOverviewParagraph,
    MixedContentForParagraph,
    MixedContentForPlainText,
    MixedContentForUnitNames,
    MixedContentForVerbatim,
    SlParagraph,
    WhitespaceControlled,
)


class TestLEnum:
    """Test class for LEnum class."""

    def test_l_enum_members(self):
        """Test that LEnum has the expected members."""
        assert LEnum.AA == "AA"
        assert LEnum.EN == "EN"
        assert LEnum.DE == "DE"
        assert LEnum.FOR_ALL == "FOR-ALL"

    def test_l_enum_values(self):
        """Test that LEnum values are all valid."""
        l_enum = LEnum()
        assert l_enum.validateEnumValue("EN")
        assert l_enum.validateEnumValue("DE")
        assert not l_enum.validateEnumValue("xx")

    def test_l_enum_initialization(self):
        """Test that an LEnum object can be initialized."""
        l_enum = LEnum()
        assert l_enum is not None

    def test_all_literals_match_xsd_wire_values(self):
        """All 137 LEnum literals (Table 9.98) are present with exact XSD wire values."""
        expected = (
            "AA",
            "AB",
            "AF",
            "AM",
            "AR",
            "AS",
            "AY",
            "AZ",
            "BA",
            "BE",
            "BG",
            "BH",
            "BI",
            "BN",
            "BO",
            "BR",
            "CA",
            "CO",
            "CS",
            "CY",
            "DA",
            "DE",
            "DZ",
            "EL",
            "EN",
            "EO",
            "ES",
            "ET",
            "EU",
            "FA",
            "FI",
            "FJ",
            "FO",
            "FOR-ALL",
            "FR",
            "FY",
            "GA",
            "GD",
            "GL",
            "GN",
            "GU",
            "HA",
            "HI",
            "HR",
            "HU",
            "HY",
            "IA",
            "IE",
            "IK",
            "IN",
            "IS",
            "IT",
            "IW",
            "JA",
            "JI",
            "JW",
            "KA",
            "KK",
            "KL",
            "KM",
            "KN",
            "KO",
            "KS",
            "KU",
            "KY",
            "LA",
            "LN",
            "LO",
            "LT",
            "LV",
            "MG",
            "MI",
            "MK",
            "ML",
            "MN",
            "MO",
            "MR",
            "MS",
            "MT",
            "MY",
            "NA",
            "NE",
            "NL",
            "NO",
            "OC",
            "OM",
            "OR",
            "PA",
            "PL",
            "PS",
            "PT",
            "QU",
            "RM",
            "RN",
            "RO",
            "RU",
            "RW",
            "SA",
            "SD",
            "SG",
            "SH",
            "SI",
            "SK",
            "SL",
            "SM",
            "SN",
            "SO",
            "SQ",
            "SR",
            "SS",
            "ST",
            "SU",
            "SV",
            "SW",
            "TA",
            "TE",
            "TG",
            "TH",
            "TI",
            "TK",
            "TL",
            "TN",
            "TO",
            "TR",
            "TS",
            "TT",
            "TW",
            "UK",
            "UR",
            "UZ",
            "VI",
            "VO",
            "WO",
            "XH",
            "YO",
            "ZH",
            "ZU",
        )
        assert len(expected) == 137
        assert tuple(LEnum().getEnumValues()) == expected


class TestLanguageSpecific:
    """Test class for LanguageSpecific abstract class."""

    def test_language_specific_abstract_class(self):
        """Test that LanguageSpecific cannot be instantiated directly."""
        # This should raise NotImplementedError
        with pytest.raises(TypeError):
            LanguageSpecific()

    def test_language_specific_initialization(self):
        """Test that a concrete subclass can be initialized with default values."""

        # Create a concrete subclass for testing
        class ConcreteLanguageSpecific(LanguageSpecific):
            def __init__(self):
                super().__init__()

        concrete_lang_spec = ConcreteLanguageSpecific()
        assert concrete_lang_spec.l is None
        assert concrete_lang_spec.value == ""

    def test_language_specific_l_methods(self):
        """Test the l getter and setter."""

        class ConcreteLanguageSpecific(LanguageSpecific):
            def __init__(self):
                super().__init__()

        concrete_lang_spec = ConcreteLanguageSpecific()
        l_val = LEnum()

        result = concrete_lang_spec.setL(l_val)
        assert concrete_lang_spec.getL() == l_val
        assert result == concrete_lang_spec

        concrete_lang_spec.setL(None)
        assert concrete_lang_spec.getL() == l_val

    def test_language_specific_value_methods(self):
        """Test the value getter and setter."""

        class ConcreteLanguageSpecific(LanguageSpecific):
            def __init__(self):
                super().__init__()

        concrete_lang_spec = ConcreteLanguageSpecific()
        value = "test_value"

        result = concrete_lang_spec.setValue(value)
        assert concrete_lang_spec.getValue() == value
        assert result == concrete_lang_spec

        concrete_lang_spec.setValue(None)
        assert concrete_lang_spec.getValue() == value

    def test_member_annotations(self):
        """l is Optional[LEnum] and value is str, matching spec Mult. 1 (Rule 0003/0022)."""
        import typing

        assert typing.get_type_hints(LanguageSpecific.getL)["return"] == typing.Optional[LEnum]
        assert typing.get_type_hints(LanguageSpecific.setL)["value"] == typing.Optional[LEnum]
        assert typing.get_type_hints(LanguageSpecific.getValue)["return"] is str
        assert typing.get_type_hints(LanguageSpecific.setValue)["value"] is str


class TestLOverviewParagraph:
    """Test class for LOverviewParagraph class."""

    def test_l_overview_paragraph_base_chain(self):
        """LOverviewParagraph must extend MixedContentForOverviewParagraph and LanguageSpecific per Table 9.91."""
        assert issubclass(LOverviewParagraph, MixedContentForOverviewParagraph)
        assert issubclass(LOverviewParagraph, LanguageSpecific)
        assert issubclass(LOverviewParagraph, ARObject)
        assert isinstance(LOverviewParagraph(), LOverviewParagraph)

    def test_l_overview_paragraph_inherits_mixed_content_accessors(self):
        """LOverviewParagraph inherits the mixed-content accessors from MixedContentForOverviewParagraph (Table 9.91 Base row)."""
        l_overview_paragraph = LOverviewParagraph()
        tt = Tt()
        assert l_overview_paragraph.setTt(tt) is l_overview_paragraph
        assert l_overview_paragraph.getTt() is tt
        assert l_overview_paragraph.setTt(None) is l_overview_paragraph
        assert l_overview_paragraph.getTt() is tt

    def test_l_overview_paragraph_initialization(self):
        """Test that an LOverviewParagraph object can be initialized."""
        l_overview_paragraph = LOverviewParagraph()
        assert l_overview_paragraph.l is None
        assert l_overview_paragraph.value == ""
        assert l_overview_paragraph.blueprintValue is None

    def test_l_overview_paragraph_docstring_verbatim(self):
        """Docstring must equal the spec Note from Table 9.91 verbatim."""
        import inspect

        expected = "MixedContentForOverviewParagraph in one particular language. " "The language is denoted in the attribute l."
        assert inspect.cleandoc(LOverviewParagraph.__doc__) == expected

    def test_l_overview_paragraph_blueprint_value_methods(self):
        """Test the blueprintValue getter and setter (Table 9.91 attribute row)."""
        l_overview_paragraph = LOverviewParagraph()
        value = String().setValue("This is the overview text.")

        result = l_overview_paragraph.setBlueprintValue(value)
        assert l_overview_paragraph.getBlueprintValue() is value
        assert result == l_overview_paragraph

        l_overview_paragraph.setBlueprintValue(None)
        assert l_overview_paragraph.getBlueprintValue() is value

    def test_l_overview_paragraph_blueprint_value_annotation_is_optional(self):
        """Accessors must carry Optional[String] hints per Rule 0003 and chain via LOverviewParagraph."""
        getter_hints = get_type_hints(LOverviewParagraph.getBlueprintValue)
        setter_hints = get_type_hints(LOverviewParagraph.setBlueprintValue)

        assert getter_hints["return"] == Optional[String]
        assert setter_hints["value"] == Optional[String]
        assert setter_hints["return"] == LOverviewParagraph


class TestLParagraph:
    """Test class for LParagraph class."""

    def test_l_paragraph_initialization(self):
        """Test that an LParagraph object can be initialized."""
        l_paragraph = LParagraph()
        assert l_paragraph.l is None
        assert l_paragraph.value == ""

    def test_l_paragraph_base_chain(self):
        """LParagraph must extend MixedContentForParagraph and LanguageSpecific per Table 9.92."""
        assert issubclass(LParagraph, MixedContentForParagraph)
        assert issubclass(LParagraph, LanguageSpecific)
        assert isinstance(LParagraph(), LParagraph)

    def test_l_paragraph_docstring_verbatim(self):
        """Docstring must equal the spec Note from Table 9.92 verbatim."""
        import inspect

        expected = "This is the text for a paragraph in one particular language. " "The language is denoted in the attribute l."
        assert inspect.cleandoc(LParagraph.__doc__) == expected

    def test_l_paragraph_inherits_mixed_content_accessors(self):
        """LParagraph inherits the mixed-content accessors from MixedContentForParagraph."""
        l_paragraph = LParagraph()
        tt = Tt()
        assert l_paragraph.setTt(tt) is l_paragraph
        assert l_paragraph.getTt() is tt
        assert l_paragraph.setTt(None) is l_paragraph
        assert l_paragraph.getTt() is tt


class TestSlParagraph:
    def test_initialization(self):
        paragraph = SlParagraph()

        assert paragraph.l is None
        assert paragraph.value == ""
        assert paragraph.br is None
        assert paragraph.xref is None

    def test_l_getter_and_setter(self):
        paragraph = SlParagraph()

        assert paragraph.getL() is None
        assert paragraph.setL("en") is paragraph
        assert paragraph.getL() == "en"
        assert paragraph.setL(None) is paragraph
        assert paragraph.getL() == "en"


class TestMixedContentForOverviewParagraph:
    def test_abstract_guard_and_defaults(self):
        with pytest.raises(TypeError):
            MixedContentForOverviewParagraph()

        class ConcreteMixedContent(MixedContentForOverviewParagraph):
            pass

        content = ConcreteMixedContent()
        assert content.br is None
        assert content.e is None
        assert content.ft is None
        assert content.ie is None
        assert content.sub is None
        assert content.sup is None
        assert content.traceRef is None
        assert content.tt is None
        assert content.xref is None
        assert content.xrefTarget is None
        assert content.getMixedString() is None

    def test_base_anchoring(self):
        """Most-derived base anchoring per Table 9.3 Base row ARObject + the <<atpMixedString>> mixin (hierarchy doc target shape)."""
        assert MixedContentForOverviewParagraph.__bases__ == (ARObject, AtpMixedString, ABC)

    def test_docstring_verbatim(self):
        """Docstring must equal the spec Note from Table 9.3 verbatim."""
        import inspect

        expected = "This is the text model of a restricted paragraph item within a documentation. " "Such restricted paragraphs are used mainly for overview items, e.g. desc."
        assert inspect.cleandoc(MixedContentForOverviewParagraph.__doc__) == expected

    def test_typed_getters_and_setters(self):
        class ConcreteMixedContent(MixedContentForOverviewParagraph):
            pass

        content = ConcreteMixedContent()
        values = {
            "Br": Br(),
            "E": EmphasisText(),
            "Ft": object(),
            "Ie": IndexEntry(),
            "Sub": Superscript(),
            "Sup": Superscript(),
            "TraceRef": object(),
            "Tt": Tt(),
            "Xref": Xref(),
        }
        for name, value in values.items():
            setter = getattr(content, "set" + name)
            getter = getattr(content, "get" + name)
            assert setter(value) is content
            assert getter() is value
            assert setter(None) is content
            assert getter() is value
        assert content.getXrefTarget() is None
        assert content.createXrefTarget("T").parent is content

    def test_mixin_accessors(self):
        """getMixedString/setMixedString are stereotype-inherent (no spec rows) via the AtpMixedString mixin."""

        class ConcreteMixedContent(MixedContentForOverviewParagraph):
            pass

        content = ConcreteMixedContent()
        assert content.setMixedString("overview text") is content
        assert content.getMixedString() == "overview text"
        content.setMixedString(None)
        assert content.getMixedString() == "overview text"

    def test_annotation_hints(self):
        """PDF-typed accessors per Rule 0003; ft/traceRef carry forward references (SlOverviewParagraph queued)."""
        expected_hints = {
            "Br": Optional[Br],
            "E": Optional[EmphasisText],
            "Ie": Optional[IndexEntry],
            "Sub": Optional[Superscript],
            "Sup": Optional[Superscript],
            "Tt": Optional[Tt],
            "Xref": Optional[Xref],
        }
        for name, expected in expected_hints.items():
            getter_hints = get_type_hints(getattr(MixedContentForOverviewParagraph, "get" + name))
            setter_hints = get_type_hints(getattr(MixedContentForOverviewParagraph, "set" + name))
            assert getter_hints["return"] == expected, name
            assert setter_hints["value"] == expected, name

        assert MixedContentForOverviewParagraph.setFt.__annotations__["value"] == "Optional[SlOverviewParagraph]"
        assert MixedContentForOverviewParagraph.setTraceRef.__annotations__["value"] == "Optional[RefType]"


class TestInlineReferrableFactories:
    def test_create_inline_referrables_sets_parent_and_short_name(self):
        content = SlParagraph()

        std = content.createStd("S1")
        xdoc = content.createXdoc("D1")
        xfile = content.createXfile("F1")
        xref_target = content.createXrefTarget("T1")

        for created, short_name in ((std, "S1"), (xdoc, "D1"), (xfile, "F1"), (xref_target, "T1")):
            assert created.parent is content
            assert created.getShortName() == short_name

    def test_create_returns_existing_on_same_short_name(self):
        content = SlParagraph()

        assert content.createStd("S1") is content.createStd("S1")
        assert content.createXdoc("D1") is content.createXdoc("D1")
        assert content.createXfile("F1") is content.createXfile("F1")
        assert content.createXrefTarget("T1") is content.createXrefTarget("T1")

    def test_no_setters_for_referrable_derived_children(self):
        for name in ("Std", "Xdoc", "Xfile", "XrefTarget"):
            assert not hasattr(MixedContentForParagraph, "set" + name)
        assert not hasattr(MixedContentForOverviewParagraph, "setXrefTarget")


class TestMixedContentForParagraph:
    def test_abstract_guard_and_defaults(self):
        with pytest.raises(TypeError):
            MixedContentForParagraph()

        class ConcreteMixedContent(MixedContentForParagraph):
            pass

        content = ConcreteMixedContent()
        assert content.br is None
        assert content.e is None
        assert content.ft is None
        assert content.ie is None
        assert content.std is None
        assert content.sub is None
        assert content.sup is None
        assert content.traceRef is None
        assert content.tt is None
        assert content.xdoc is None
        assert content.xfile is None
        assert content.xref is None
        assert content.xrefTarget is None

    def test_typed_getters_and_setters(self):
        class ConcreteMixedContent(MixedContentForParagraph):
            pass

        content = ConcreteMixedContent()
        values = {
            "Br": object(),
            "E": object(),
            "Ft": object(),
            "Ie": object(),
            "Sub": object(),
            "Sup": object(),
            "TraceRef": object(),
            "Tt": object(),
            "Xref": object(),
        }
        for name, value in values.items():
            setter = getattr(content, "set" + name)
            getter = getattr(content, "get" + name)
            assert setter(value) is content
            assert getter() is value
            assert setter(None) is content
            assert getter() is value


class TestMixedContentForLongName:
    """Spec-contract tests for MixedContentForLongName (Table 4.9, p.63)."""

    SPEC_NOTES = {
        "E": "This is emphasized text Tags: xml.sequenceOffset=40",
        "Ie": "This is an index entry. Tags: xml.sequenceOffset=70",
        "Sub": "This is subscript text. Tags: xml.sequenceOffset=60",
        "Sup": "This is superscript text. Tags: xml.sequenceOffset=50",
        "Tt": "This is a technical term. Tags: xml.sequenceOffset=30",
    }

    def test_abstract_guard_and_defaults(self):
        with pytest.raises(TypeError):
            MixedContentForLongName()

        class ConcreteMixedContent(MixedContentForLongName):
            pass

        content = ConcreteMixedContent()
        assert content.e is None
        assert content.ie is None
        assert content.sub is None
        assert content.sup is None
        assert content.tt is None
        assert content.getMixedString() is None

    def test_base_anchoring(self):
        """Most-derived base anchoring per Table 4.9 Base row ARObject + the <<atpMixedString>> mixin."""
        assert MixedContentForLongName.__bases__ == (ARObject, AtpMixedString, ABC)

    def test_docstring_verbatim(self):
        """Docstring must equal the spec Note from Table 4.9 verbatim."""
        import inspect

        expected = (
            "This is the model for titles and long-names. It allows some emphasis and index entries but no reference "
            "target (which is provided by the identifiable in question). It is intended that the content model can also be "
            "rendered as plain text. The abstract class can be used for single language as well as for multi language elements."
        )
        assert inspect.cleandoc(MixedContentForLongName.__doc__) == expected

    def test_member_notes_verbatim(self):
        """Every attribute Note is copied verbatim from Table 4.9 — inline __init__ comment,
        getter docstring and setter docstring — including the ``Tags:`` tail (Rule 0001.4 / 0012.2.5.3)."""
        import inspect

        init_source = inspect.getsource(MixedContentForLongName.__init__)
        for name, note in self.SPEC_NOTES.items():
            field = name[0].lower() + name[1:]
            assert f"# {note}\n" in init_source, f"__init__ comment for {field}: {note}"

            getter_doc = inspect.cleandoc(getattr(MixedContentForLongName, "get" + name).__doc__ or "")
            assert getter_doc == note, f"get{name} docstring"

            setter_doc = inspect.cleandoc(getattr(MixedContentForLongName, "set" + name).__doc__ or "")
            assert setter_doc.startswith(note), f"set{name} docstring"
            assert f"A None value is a no-op and does not overwrite an existing {field}." in setter_doc, f"set{name} None-no-op sentence"

    def test_typed_getters_and_setters(self):
        class ConcreteMixedContent(MixedContentForLongName):
            pass

        content = ConcreteMixedContent()
        values = {
            "E": EmphasisText(),
            "Ie": IndexEntry(),
            "Sub": Superscript(),
            "Sup": Superscript(),
            "Tt": Tt(),
        }
        for name, value in values.items():
            setter = getattr(content, "set" + name)
            getter = getattr(content, "get" + name)
            assert setter(value) is content
            assert getter() is value
            assert setter(None) is content
            assert getter() is value

    def test_mixin_accessors(self):
        """getMixedString/setMixedString are stereotype-inherent (no spec rows) via the AtpMixedString mixin."""

        class ConcreteMixedContent(MixedContentForLongName):
            pass

        content = ConcreteMixedContent()
        assert content.setMixedString("long name text") is content
        assert content.getMixedString() == "long name text"
        content.setMixedString(None)
        assert content.getMixedString() == "long name text"

    def test_annotation_hints(self):
        """PDF-typed accessors per Rule 0003; all five Table 4.9 rows are Mult. 1 ⇒ Optional[T]."""
        expected_hints = {
            "E": Optional[EmphasisText],
            "Ie": Optional[IndexEntry],
            "Sub": Optional[Superscript],
            "Sup": Optional[Superscript],
            "Tt": Optional[Tt],
        }
        for name, expected in expected_hints.items():
            getter_hints = get_type_hints(getattr(MixedContentForLongName, "get" + name))
            setter_hints = get_type_hints(getattr(MixedContentForLongName, "set" + name))
            assert getter_hints["return"] == expected, name
            assert setter_hints["value"] == expected, name


class TestLLongName:
    """Test class for LLongName class."""

    def test_l_long_name_initialization(self):
        """Test that an LLongName object can be initialized."""
        l_long_name = LLongName()
        assert l_long_name.l is None
        assert l_long_name.value == ""
        assert l_long_name.e is None
        assert l_long_name.ie is None
        assert l_long_name.sub is None
        assert l_long_name.sup is None
        assert l_long_name.tt is None
        assert l_long_name.blueprintValue is None

    def test_l_long_name_e_methods(self):
        """Test the e getter and setter."""
        l_long_name = LLongName()
        e = EmphasisText()

        result = l_long_name.setE(e)
        assert l_long_name.getE() == e
        assert result == l_long_name

        l_long_name.setE(None)
        assert l_long_name.getE() == e

    def test_l_long_name_ie_methods(self):
        """Test the ie getter and setter."""
        l_long_name = LLongName()
        ie = IndexEntry()

        result = l_long_name.setIe(ie)
        assert l_long_name.getIe() == ie
        assert result == l_long_name

        l_long_name.setIe(None)
        assert l_long_name.getIe() == ie

    def test_l_long_name_sub_methods(self):
        """Test the sub getter and setter."""
        l_long_name = LLongName()
        sub = Superscript()

        result = l_long_name.setSub(sub)
        assert l_long_name.getSub() == sub
        assert result == l_long_name

        l_long_name.setSub(None)
        assert l_long_name.getSub() == sub

    def test_l_long_name_sup_methods(self):
        """Test the sup getter and setter."""
        l_long_name = LLongName()
        sup = Superscript()

        result = l_long_name.setSup(sup)
        assert l_long_name.getSup() == sup
        assert result == l_long_name

        l_long_name.setSup(None)
        assert l_long_name.getSup() == sup

    def test_l_long_name_tt_methods(self):
        """Test the tt getter and setter."""
        l_long_name = LLongName()
        tt = Tt()

        result = l_long_name.setTt(tt)
        assert l_long_name.getTt() == tt
        assert result == l_long_name

        l_long_name.setTt(None)
        assert l_long_name.getTt() == tt

    def test_l_long_name_blueprint_value_methods(self):
        """Test the blueprintValue getter and setter (Table 4.8 attribute row)."""
        l_long_name = LLongName()
        value = String().setValue("This is the long name.")

        result = l_long_name.setBlueprintValue(value)
        assert l_long_name.getBlueprintValue() is value
        assert result == l_long_name

        l_long_name.setBlueprintValue(None)
        assert l_long_name.getBlueprintValue() is value

    def test_l_long_name_blueprint_value_annotation_is_optional(self):
        """Accessors must carry Optional[String] hints per Rule 0003 and chain via LLongName."""
        getter_hints = get_type_hints(LLongName.getBlueprintValue)
        setter_hints = get_type_hints(LLongName.setBlueprintValue)

        assert getter_hints["return"] == Optional[String]
        assert setter_hints["value"] == Optional[String]
        assert setter_hints["return"] == LLongName

    def test_l_long_name_docstring_verbatim(self):
        """Docstring must equal the spec Note from Table 4.8 verbatim."""
        import inspect

        expected = "MixedContentForLongNames in one particular language. The language is denoted in the attribute l."
        assert inspect.cleandoc(LLongName.__doc__) == expected


class TestWhitespaceControlled:
    """Spec-contract tests for WhitespaceControlled (Table 9.7)."""

    def test_abstract_guard_and_defaults(self):
        with pytest.raises(TypeError):
            WhitespaceControlled()

        class ConcreteWhitespace(WhitespaceControlled):
            pass

        whitespace = ConcreteWhitespace()
        assert whitespace.getXmlSpace() is None

    def test_base_anchoring(self):
        """Most-derived base anchoring per Table 9.7 Base row ARObject (no atpMixedString stereotype — XSD group appinfo is atpObject only)."""
        assert WhitespaceControlled.__bases__ == (ARObject, ABC)

    def test_docstring_verbatim(self):
        """Docstring must equal the spec Note from Table 9.7 verbatim."""
        import inspect

        expected = 'This meta-class represents the ability to control the white-space handling e.g. in xml serialization. This is implemented by adding the attribute "space".'
        assert inspect.cleandoc(WhitespaceControlled.__doc__) == expected

    def test_typed_getter_and_setter(self):
        """getXmlSpace/setXmlSpace round-trip the XmlSpaceEnum value (Table 9.7 single attribute row xmlSpace, Mult. 1, kind attr)."""

        class ConcreteWhitespace(WhitespaceControlled):
            pass

        whitespace = ConcreteWhitespace()
        value = XmlSpaceEnum().setValue(XmlSpaceEnum.PRESERVE)
        assert whitespace.setXmlSpace(value) is whitespace
        assert whitespace.getXmlSpace() is value
        assert whitespace.getXmlSpace().getValue() == "preserve"
        whitespace.setXmlSpace(None)
        assert whitespace.getXmlSpace() is value

    def test_has_exact_own_members(self):
        """Field-to-spec cross-check: Table 9.7 carries exactly one Attribute row (xmlSpace), so the class adds exactly that field beyond the ARObject anchor."""

        class _BareARObject(ARObject):
            pass

        class ConcreteWhitespace(WhitespaceControlled):
            pass

        assert set(vars(ConcreteWhitespace()).keys()) == set(vars(_BareARObject()).keys()) | {"xmlSpace"}


class TestMixedContentForPlainText:
    def test_abstract_guard_and_defaults(self):
        with pytest.raises(TypeError):
            MixedContentForPlainText()

        class ConcreteMixedContent(MixedContentForPlainText):
            pass

        content = ConcreteMixedContent()
        assert content.getMixedString() is None

    def test_base_anchoring(self):
        """Most-derived base anchoring per the Table 9.94 Base row `ARObject , WhitespaceControlled` (WhitespaceControlled already derives ARObject) + the <<atpMixedString>> mixin per Rule 0021."""
        assert MixedContentForPlainText.__bases__ == (WhitespaceControlled, AtpMixedString, ABC)
        assert issubclass(MixedContentForPlainText, WhitespaceControlled)
        assert issubclass(MixedContentForPlainText, ARObject)

    def test_docstring_verbatim(self):
        """Docstring must equal the spec Note from Table 9.94 verbatim."""
        import inspect

        expected = "This represents a plain text which conceptually is handled as mixed contents. " "It is modeled as such for symmetry reasons."
        assert inspect.cleandoc(MixedContentForPlainText.__doc__) == expected

    def test_mixin_accessors(self):
        """getMixedString/setMixedString are stereotype-inherent (no spec rows) via the AtpMixedString mixin."""

        class ConcreteMixedContent(MixedContentForPlainText):
            pass

        content = ConcreteMixedContent()
        assert content.setMixedString("plain text") is content
        assert content.getMixedString() == "plain text"
        content.setMixedString(None)
        assert content.getMixedString() == "plain text"

    def test_inherits_whitespace_controlled_accessors(self):
        """Table 9.94 Base row names WhitespaceControlled, so the class inherits getXmlSpace/setXmlSpace (the value serializes on the consuming L-10 element, not on this class)."""

        class ConcreteMixedContent(MixedContentForPlainText):
            pass

        content = ConcreteMixedContent()
        assert content.getXmlSpace() is None
        value = XmlSpaceEnum().setValue(XmlSpaceEnum.PRESERVE)
        assert content.setXmlSpace(value) is content
        assert content.getXmlSpace() is value
        assert content.getXmlSpace().getValue() == "preserve"
        content.setXmlSpace(None)
        assert content.getXmlSpace() is value

    def test_has_no_own_members(self):
        """Field-to-spec cross-check: Table 9.94 carries no Attribute rows, so MixedContentForPlainText adds no fields beyond its declared bases."""

        class _BareBases(WhitespaceControlled, AtpMixedString, ABC):
            pass

        class ConcreteMixedContent(MixedContentForPlainText):
            pass

        assert set(vars(ConcreteMixedContent()).keys()) == set(vars(_BareBases()).keys())


class TestLPlainText:
    """Test class for LPlainText class."""

    def test_l_plain_text_base_chain(self):
        """LPlainText must extend MixedContentForPlainText and LanguageSpecific per Table 9.96; WhitespaceControlled is inherited transitively via MixedContentForPlainText."""
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject

        assert issubclass(LPlainText, MixedContentForPlainText)
        assert issubclass(LPlainText, LanguageSpecific)
        assert issubclass(LPlainText, WhitespaceControlled)
        assert issubclass(LPlainText, ARObject)
        assert isinstance(LPlainText(), LPlainText)

    def test_l_plain_text_inherits_mixed_content_accessors(self):
        """LPlainText inherits the mixed-content accessors from MixedContentForPlainText (Table 9.96 Base row)."""
        l_plain_text = LPlainText()
        assert l_plain_text.setMixedString("plain text") is l_plain_text
        assert l_plain_text.getMixedString() == "plain text"
        assert l_plain_text.setMixedString(None) is l_plain_text
        assert l_plain_text.getMixedString() == "plain text"

    def test_l_plain_text_initialization(self):
        """Test that an LPlainText object can be initialized."""
        l_plain_text = LPlainText()
        assert l_plain_text.l is None
        assert l_plain_text.value == ""

    def test_l_plain_text_docstring_verbatim(self):
        """Docstring must equal the spec Note from Table 9.96 verbatim."""
        import inspect

        expected = "This represents plain string in one particular language. " "The language is denoted in the attribute l."
        assert inspect.cleandoc(LPlainText.__doc__) == expected

    def test_l_plain_text_inherited_accessors(self):
        """LPlainText inherits the l/value accessors from LanguageSpecific (Table 9.96 has no own Attribute rows)."""
        l_plain_text = LPlainText()

        result = l_plain_text.setL("DE")
        assert l_plain_text.getL() == "DE"
        assert result is l_plain_text

        result = l_plain_text.setValue("plain text")
        assert l_plain_text.getValue() == "plain text"
        assert result is l_plain_text

        l_plain_text.setL(None)
        assert l_plain_text.getL() == "DE"

        l_plain_text.setValue(None)
        assert l_plain_text.getValue() == "plain text"

    def test_l_plain_text_has_no_own_members(self):
        """Field-to-spec cross-check: Table 9.96 carries no own Attribute rows, so LPlainText adds no fields beyond its bases (LanguageSpecific l/value + the WhitespaceControlled xmlSpace)."""

        class _BareLanguageSpecific(LanguageSpecific):
            pass

        assert set(vars(LPlainText()).keys()) == set(vars(_BareLanguageSpecific()).keys()) | {"xmlSpace"}


class TestMixedContentForVerbatim:
    def test_abstract_guard_and_defaults(self):
        with pytest.raises(TypeError):
            MixedContentForVerbatim()

        class ConcreteMixedContent(MixedContentForVerbatim):
            pass

        content = ConcreteMixedContent()
        assert content.br is None
        assert content.e is None
        assert content.tt is None
        assert content.xref is None
        assert content.getMixedString() is None

    def test_base_anchoring(self):
        """Most-derived base anchoring per the Table 9.6 Base row ARObject , WhitespaceControlled (WhitespaceControlled already derives ARObject) + the <<atpMixedString>> mixin per Rule 0021."""
        assert MixedContentForVerbatim.__bases__ == (WhitespaceControlled, AtpMixedString, ABC)
        assert issubclass(MixedContentForVerbatim, WhitespaceControlled)
        assert issubclass(MixedContentForVerbatim, ARObject)

    def test_docstring_verbatim(self):
        """Docstring must equal the spec Note from Table 9.6 verbatim."""
        import inspect

        expected = "This is the text model for preformatted (verbatim) text. It mainly consists of attributes which do not change the length on rendering. This class represents multilingual verbatim. Verbatim, sometimes called preformatted text, means that white-space is maintained. When verbatim is rendered in PDF or Online media, it is rendered using a monospaced font while white-space is obeyed. Blanks are rendered as well as newline characters. Even if there are inline elements, the length of the data shall not be influenced by formatting."
        assert inspect.cleandoc(MixedContentForVerbatim.__doc__) == expected

    def test_typed_getters_and_setters(self):
        class ConcreteMixedContent(MixedContentForVerbatim):
            pass

        content = ConcreteMixedContent()
        values = {
            "Br": Br(),
            "E": EmphasisText(),
            "Tt": Tt(),
            "Xref": Xref(),
        }
        for name, value in values.items():
            setter = getattr(content, "set" + name)
            getter = getattr(content, "get" + name)
            assert setter(value) is content
            assert getter() is value
            assert setter(None) is content
            assert getter() is value

    def test_mixin_accessors(self):
        """getMixedString/setMixedString are stereotype-inherent (no spec rows) via the AtpMixedString mixin."""

        class ConcreteMixedContent(MixedContentForVerbatim):
            pass

        content = ConcreteMixedContent()
        assert content.setMixedString("verbatim text") is content
        assert content.getMixedString() == "verbatim text"
        content.setMixedString(None)
        assert content.getMixedString() == "verbatim text"

    def test_inherits_whitespace_controlled_accessors(self):
        """Table 9.6 Base row names WhitespaceControlled, so the class inherits getXmlSpace/setXmlSpace (the value serializes on the consuming L-5 element, not on this class)."""

        class ConcreteMixedContent(MixedContentForVerbatim):
            pass

        content = ConcreteMixedContent()
        assert content.getXmlSpace() is None
        value = XmlSpaceEnum().setValue(XmlSpaceEnum.PRESERVE)
        assert content.setXmlSpace(value) is content
        assert content.getXmlSpace() is value
        assert content.getXmlSpace().getValue() == "preserve"
        content.setXmlSpace(None)
        assert content.getXmlSpace() is value

    def test_field_to_spec_cross_check(self):
        """Field-to-spec cross-check: Table 9.6 Attribute rows br/e/tt/xref are this class's own fields (inherited xmlSpace comes from the WhitespaceControlled base)."""

        class _BareBases(WhitespaceControlled, AtpMixedString, ABC):
            pass

        class ConcreteMixedContent(MixedContentForVerbatim):
            pass

        assert set(vars(ConcreteMixedContent()).keys()) == set(vars(_BareBases()).keys()) | {"br", "e", "tt", "xref"}

    def test_annotation_hints(self):
        """PDF-typed accessors per Rule 0003 (Table 9.6 rows br/e/tt/xref, all runtime-resolvable types)."""
        expected_hints = {
            "Br": Optional[Br],
            "E": Optional[EmphasisText],
            "Tt": Optional[Tt],
            "Xref": Optional[Xref],
        }
        for name, expected in expected_hints.items():
            getter_hints = get_type_hints(getattr(MixedContentForVerbatim, "get" + name))
            setter_hints = get_type_hints(getattr(MixedContentForVerbatim, "set" + name))
            assert getter_hints["return"] == expected, name
            assert setter_hints["value"] == expected, name


class TestLVerbatim:
    """Test class for LVerbatim class."""

    def test_l_verbatim_base_chain(self):
        """LVerbatim must extend MixedContentForVerbatim and LanguageSpecific per the Table 9.89 Base row; WhitespaceControlled (listed in that row) is inherited transitively via MixedContentForVerbatim."""
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject

        assert issubclass(LVerbatim, MixedContentForVerbatim)
        assert issubclass(LVerbatim, LanguageSpecific)
        assert issubclass(LVerbatim, WhitespaceControlled)
        assert issubclass(LVerbatim, ARObject)
        assert isinstance(LVerbatim(), LVerbatim)

    def test_l_verbatim_inherits_mixed_content_accessors(self):
        """LVerbatim inherits the Table 9.6 mixed-content accessors from MixedContentForVerbatim (Table 9.89 Base row)."""
        l_verbatim = LVerbatim()
        tt = Tt()
        assert l_verbatim.setTt(tt) is l_verbatim
        assert l_verbatim.getTt() is tt
        assert l_verbatim.setTt(None) is l_verbatim
        assert l_verbatim.getTt() is tt

    def test_l_verbatim_initialization(self):
        """Test that an LVerbatim object can be initialized."""
        l_verbatim = LVerbatim()
        assert l_verbatim.l is None
        assert l_verbatim.value == ""

    def test_l_verbatim_docstring_verbatim(self):
        """Docstring must equal the spec Note from Table 9.89 verbatim."""
        import inspect

        expected = "MixedContentForVerbatim in one particular language. " "The language is denoted in the attribute l."
        assert inspect.cleandoc(LVerbatim.__doc__) == expected

    def test_l_verbatim_inherited_accessors(self):
        """LVerbatim inherits the l/value accessors from LanguageSpecific (Table 9.89 has no own Attribute rows)."""
        l_verbatim = LVerbatim()

        result = l_verbatim.setL("DE")
        assert l_verbatim.getL() == "DE"
        assert result is l_verbatim

        result = l_verbatim.setValue("verbatim text")
        assert l_verbatim.getValue() == "verbatim text"
        assert result is l_verbatim

        l_verbatim.setL(None)
        assert l_verbatim.getL() == "DE"

        l_verbatim.setValue(None)
        assert l_verbatim.getValue() == "verbatim text"

    def test_l_verbatim_has_no_own_members(self):
        """Field-to-spec cross-check: Table 9.89 carries no own Attribute rows, so LVerbatim adds no fields beyond its bases (LanguageSpecific l/value + the MixedContentForVerbatim Table 9.6 members + the WhitespaceControlled xmlSpace)."""

        class _ReferenceBases(MixedContentForVerbatim, LanguageSpecific):
            pass

        assert set(vars(LVerbatim()).keys()) == set(vars(_ReferenceBases()).keys())


class TestMixedContentForUnitNames:
    def test_abstract_guard_and_defaults(self):
        with pytest.raises(TypeError):
            MixedContentForUnitNames()

        class ConcreteUnitNamesContent(MixedContentForUnitNames):
            pass

        content = ConcreteUnitNamesContent()
        assert content.sub is None
        assert content.sup is None

    def test_base_anchoring(self):
        """Most-derived base per the Table E.55 Base row ARObject; the <<atpMixedString>> stereotype rides the AtpMixedString mixin per Rule 0021 (XSD group MIXED-CONTENT-FOR-UNIT-NAMES appinfo stereotypes "atpMixedString,atpObject") — 2026-09-27 unification."""
        assert MixedContentForUnitNames.__bases__ == (ARObject, AtpMixedString, ABC)

    def test_docstring_verbatim(self):
        """Docstring must equal the spec Note from Table E.55 verbatim."""
        import inspect

        expected = "This is the text model for items with subscript and superscripts such as measurement unit designations. It is intended, that such models can easily be transcribed to a plain text model either by using appropriate characters or by transcribing like mˆ2."
        assert inspect.cleandoc(MixedContentForUnitNames.__doc__) == expected

    def test_get_set_sub_sup(self):
        class ConcreteUnitNamesContent(MixedContentForUnitNames):
            pass

        content = ConcreteUnitNamesContent()
        sub = Superscript().setValue("2")
        sup = Superscript().setValue("n")
        assert content.setSub(sub) is content
        assert content.getSub() is sub
        assert content.setSup(sup) is content
        assert content.getSup() is sup
        assert content.setSub(None) is content
        assert content.getSub() is sub
        assert content.setSup(None) is content
        assert content.getSup() is sup

    def test_annotation_hints(self):
        """PDF-typed accessors per Rule 0003: sub/sup are 1..1 Superscript attrs, optional members per repo convention."""
        expected_hints = {
            "Sub": Optional[Superscript],
            "Sup": Optional[Superscript],
        }
        for name, expected in expected_hints.items():
            getter_hints = get_type_hints(getattr(MixedContentForUnitNames, "get" + name))
            setter_hints = get_type_hints(getattr(MixedContentForUnitNames, "set" + name))
            assert getter_hints["return"] == expected, name
            assert setter_hints["value"] == expected, name

    def test_member_order(self):
        """Field-to-spec cross-check: exactly the two Table E.55 attribute rows, in displayed order (sub then sup) after the ARObject base attrs."""
        assert list(vars(type("ConcreteUnitNamesContent", (MixedContentForUnitNames,), {})()).keys())[-2:] == ["sub", "sup"]
