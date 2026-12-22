"""Tests for the Std inline text element."""

import inspect

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, String, UriString
from armodel.models.M2.MSR.Documentation.BlockElements import Url
from armodel.models.M2.MSR.Documentation.TextModel.InlineTextElements import Std
from armodel.models.M2.MSR.Documentation.TextModel.SingleLanguageData import SingleLanguageLongName


class TestStd:
    def test_std_initialization(self):
        std = Std(AUTOSAR.getInstance(), "STD")

        assert std.getDate() is None
        assert std.getPosition() is None
        assert std.getState() is None
        assert std.getSubtitle() is None
        assert std.getUrl() is None
        assert std.getLongName1() is None

    def test_std_get_set_attributes(self):
        std = Std(AUTOSAR.getInstance(), "STD")
        date = DateTime().setValue("2026-09-12")
        position = String().setValue("section 1")
        state = String().setValue("final")
        subtitle = String().setValue("STANDARD")
        url = Url().setValue(UriString().setValue("https://example.com/std"))

        assert std.setDate(date) is std
        assert std.setPosition(position) is std
        assert std.setState(state) is std
        assert std.setSubtitle(subtitle) is std
        assert std.setUrl(url) is std
        assert std.getDate() is date
        assert std.getPosition() is position
        assert std.getState() is state
        assert std.getSubtitle() is subtitle
        assert std.getUrl() is url

        assert std.setDate(None) is std
        assert std.setPosition(None) is std
        assert std.setState(None) is std
        assert std.setSubtitle(None) is std
        assert std.setUrl(None) is std
        assert std.getDate() is date
        assert std.getPosition() is position
        assert std.getState() is state
        assert std.getSubtitle() is subtitle
        assert std.getUrl() is url

    def test_std_inherited_long_name(self):
        std = Std(AUTOSAR.getInstance(), "STD")
        long_name = SingleLanguageLongName().setMixedString("Standard")

        assert std.setLongName1(long_name) is std
        assert std.getLongName1() is long_name
        assert std.setLongName1(None) is std
        assert std.getLongName1() is long_name

    def test_docstrings_verbatim_from_r26_11_table_9_37(self):
        assert inspect.cleandoc(Std.__doc__) == "This represents a reference to external standards."

        notes = {
            "getDate": "This element specifies the release date of the external standard if applicable. Tags: xml.sequenceOffset=50",
            "getPosition": "This represents the reference to the relevant positions of a standard. Kept as a string. Tags: xml.sequenceOffset=70",
            "getState": "This represents version and state of a standard. Kept as a string. Tags: xml.sequenceOffset=40",
            "getSubtitle": "This represents the subtitle of the standard. Tags: xml.sequenceOffset=30",
            "getUrl": "This represents the URL of the standard. Tags: atp.Splitkey=url xml.sequenceOffset=60",
        }
        for method_name, note in notes.items():
            assert inspect.cleandoc(getattr(Std, method_name).__doc__) == note

        set_notes = {
            "setDate": (notes["getDate"], "date"),
            "setPosition": (notes["getPosition"], "position"),
            "setState": (notes["getState"], "state"),
            "setSubtitle": (notes["getSubtitle"], "subtitle"),
            "setUrl": (notes["getUrl"], "url"),
        }
        for method_name, (note, field_name) in set_notes.items():
            expected = note + ". A None value is a no-op and does not overwrite an existing %s." % field_name
            assert inspect.cleandoc(getattr(Std, method_name).__doc__) == expected
