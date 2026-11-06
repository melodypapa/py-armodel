"""This module contains tests for the Note module in MSR.Documentation.BlockElements."""

import inspect
import typing
from inspect import cleandoc

from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.BlockElements.Note import Note, NoteTypeEnum
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName


class TestNoteTypeEnum:
    """Test class for NoteTypeEnum class."""

    def test_note_type_enum_members(self):
        """Test that NoteTypeEnum has the expected members."""
        assert NoteTypeEnum.CAUTION == "CAUTION"
        assert NoteTypeEnum.EXAMPLE == "EXAMPLE"
        assert NoteTypeEnum.HINT == "HINT"
        assert NoteTypeEnum.OTHER == "OTHER"

    def test_note_type_enum_initialization(self):
        """Test that a NoteTypeEnum object can be initialized."""
        note_type_enum = NoteTypeEnum()
        assert note_type_enum.validateEnumValue("HINT")
        assert not note_type_enum.validateEnumValue("unknown")


class TestNote:
    """Test class for Note class (Table 9.27, AUTOSAR_FO_TPS_GenericStructureTemplate)."""

    LABEL_NOTE = 'This label can be used to superseed the default label specified by the noteType attribute. It is in particular useful for noteType="other". Tags: xml.sequenceOffset=20'
    NOTE_TEXT_NOTE = "This is the text content of the note. Tags: xml.roleElement=false xml.roleWrapperElement=false xml.sequenceOffset=30 xml.typeElement=false xml.typeWrapperElement=false"
    NOTE_TYPE_NOTE = 'Type of the Note. Default is "HINT" Tags: xml.attribute=true'

    def test_note_inheritance(self):
        """Note derives from Paginateable (Table 9.27 Base row, most-derived; covers DocumentViewSelectable/ARObject) and carries the VariationPointCapable mixin (XSD 00052 group NOTE carries VARIATION-POINT, mmt.qualifiedName="Note.variationPoint")."""
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
        from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import DocumentViewSelectable, Paginateable

        note = Note()
        assert isinstance(note, Paginateable)
        assert isinstance(note, DocumentViewSelectable)
        assert isinstance(note, VariationPointCapable)

    def test_note_has_spec_note(self):
        """The class docstring carries the Table 9.27 Note verbatim."""
        assert (
            cleandoc(Note.__doc__)
            == "This represents a note in a documentation, which may be used to highlight specific issues such as hints or caution notes. N.B., Documentation notes can be nested recursively, even if this is not really intended. In case of nested notes e.g. the note icon of inner notes might be omitted while rendering the note."
        )

    def test_note_init_has_no_docstring(self):
        """__init__ has no docstring (spec Notes live in inline member comments)."""
        assert Note.__init__.__doc__ is None

    def test_note_initialization(self):
        """Test that a Note object can be initialized with default values."""
        note = Note()
        assert note.label is None
        assert note.noteText is None
        assert note.noteType is None

    def test_note_label_methods(self):
        """Test the label getter and setter."""
        note = Note()
        label = MultilanguageLongName()

        result = note.setLabel(label)
        assert note.getLabel() == label
        assert result == note

        note.setLabel(None)
        assert note.getLabel() == label

    def test_note_note_text_methods(self):
        """Test the noteText getter and setter."""
        note = Note()
        note_text = DocumentationBlock()

        result = note.setNoteText(note_text)
        assert note.getNoteText() == note_text
        assert result == note

        note.setNoteText(None)
        assert note.getNoteText() == note_text

    def test_note_note_type_methods(self):
        """Test the noteType getter and setter."""
        note = Note()
        note_type = NoteTypeEnum()

        result = note.setNoteType(note_type)
        assert note.getNoteType() == note_type
        assert result == note

        note.setNoteType(None)
        assert note.getNoteType() == note_type

    def test_label_annotation_is_optional_long_name(self):
        """getLabel return and setLabel value shall be Optional[MultilanguageLongName] (Rule 0003, Table 9.27 Type MultilanguageLongName, Mult 0..1)."""
        assert typing.get_type_hints(Note.getLabel)["return"] == typing.Optional[MultilanguageLongName]
        assert typing.get_type_hints(Note.setLabel)["value"] == typing.Optional[MultilanguageLongName]

    def test_note_text_annotation_is_optional_documentation_block(self):
        """getNoteText return and setNoteText value shall be Optional[DocumentationBlock] (Rule 0003, Table 9.27 Type DocumentationBlock, Mult 1)."""
        assert Note.getNoteText.__annotations__["return"] == "Optional[DocumentationBlock]"
        assert Note.setNoteText.__annotations__["value"] == "Optional[DocumentationBlock]"

    def test_note_type_annotation_is_optional_note_type_enum(self):
        """getNoteType return and setNoteType value shall be Optional[NoteTypeEnum] (Rule 0003, Table 9.27 Type NoteTypeEnum, Mult 0..1)."""
        assert typing.get_type_hints(Note.getNoteType)["return"] == typing.Optional[NoteTypeEnum]
        assert typing.get_type_hints(Note.setNoteType)["value"] == typing.Optional[NoteTypeEnum]

    def test_note_member_order(self):
        """Field-to-spec cross-check: Note adds exactly the 3 Table 9.27 attribute rows over its base, in displayed order (label, noteText, noteType)."""
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
        from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import Paginateable

        class _ConcreteBase(Paginateable, VariationPointCapable):
            pass

        base_fields = set(vars(_ConcreteBase()).keys())
        own_fields = [key for key in vars(Note()).keys() if key not in base_fields]
        assert own_fields == ["label", "noteText", "noteType"]

    def test_note_accessor_order(self):
        """Accessor groups in spec row order (label, noteText, noteType), Rule 0001.11."""
        methods = [name for name in vars(Note) if not name.startswith("_")]
        assert methods == ["getLabel", "setLabel", "getNoteText", "setNoteText", "getNoteType", "setNoteType"]

    def test_label_member_notes_verbatim(self):
        """The label Note is verbatim (incl. the Tags: tail, Rule 0012.2.5.3) on the __init__ comment and both accessors."""
        assert self.LABEL_NOTE in inspect.getsource(Note.__init__)

        assert Note.getLabel.__doc__.strip() == self.LABEL_NOTE
        assert Note.setLabel.__doc__.strip() == self.LABEL_NOTE + ". A None value is a no-op and does not overwrite an existing label."

    def test_note_text_member_notes_verbatim(self):
        """The noteText Note is verbatim (incl. the Tags: tail, Rule 0012.2.5.3) on the __init__ comment and both accessors."""
        assert self.NOTE_TEXT_NOTE in inspect.getsource(Note.__init__)

        assert Note.getNoteText.__doc__.strip() == self.NOTE_TEXT_NOTE
        assert Note.setNoteText.__doc__.strip() == self.NOTE_TEXT_NOTE + ". A None value is a no-op and does not overwrite an existing noteText."

    def test_note_type_member_notes_verbatim(self):
        """The noteType Note is verbatim (incl. the Tags: tail, Rule 0012.2.5.3) on the __init__ comment and both accessors."""
        assert self.NOTE_TYPE_NOTE in inspect.getsource(Note.__init__)

        assert Note.getNoteType.__doc__.strip() == self.NOTE_TYPE_NOTE
        assert Note.setNoteType.__doc__.strip() == self.NOTE_TYPE_NOTE + ". A None value is a no-op and does not overwrite an existing noteType."
