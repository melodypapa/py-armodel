from __future__ import annotations
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable

from typing import TYPE_CHECKING, Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum
from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import Paginateable
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultilanguageLongName

if TYPE_CHECKING:
    from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock


class NoteTypeEnum(AREnum):
    """
    This enumerator specifies the type of the note. It can be used to render a note label or even a note icon.
    """

    # NoteTypeEnum method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.28, p.311
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on Note.noteType
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # This indicates that the note is an alert which shall be considered carefully. Tags: atp.EnumerationLiteralIndex=0
    CAUTION = "CAUTION"
    # This indicates that the note represents an example, e.g. a code example etc. Tags: atp.EnumerationLiteralIndex=1
    EXAMPLE = "EXAMPLE"
    # This indicates that the note represents an exercise for the reader. Tags: atp.EnumerationLiteralIndex=2
    EXERCISE = "EXERCISE"
    # This indicates that the note represents a hint which helps the user for better understanding. Tags: atp.EnumerationLiteralIndex=3
    HINT = "HINT"
    # This indicates that the note represents an instruction, e.g. a step by step procedure. Tags: atp.EnumerationLiteralIndex=4
    INSTRUCTION = "INSTRUCTION"
    # This indicates that the note is something else. The particular type of the note shall then be specified in the label of the note. Tags: atp.EnumerationLiteralIndex=5
    OTHER = "OTHER"
    # This indicates that the note represents which is good to know. It is similar to a hint, but focuses more to good practice than to better understanding. Tags: atp.EnumerationLiteralIndex=6
    TIP = "TIP"

    def __init__(self):
        super().__init__(
            (
                NoteTypeEnum.CAUTION,
                NoteTypeEnum.EXAMPLE,
                NoteTypeEnum.EXERCISE,
                NoteTypeEnum.HINT,
                NoteTypeEnum.INSTRUCTION,
                NoteTypeEnum.OTHER,
                NoteTypeEnum.TIP,
            )
        )


class Note(Paginateable, VariationPointCapable):
    """
    This represents a note in a documentation, which may be used to highlight specific issues such as hints or caution notes. N.B., Documentation notes can be nested recursively, even if this is not really intended. In case of nested notes e.g. the note icon of inner notes might be omitted while rendering the note.
    """

    # Note method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.27, p.310
    # Spec verified: R23-11 (2026-11-07, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getLabel     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setLabel     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getNoteText  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setNoteText  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getNoteType  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setNoteType  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This label can be used to superseed the default label specified by the noteType attribute. It is in particular useful for noteType="other". Tags: xml.sequenceOffset=20
        self.label: Optional[MultilanguageLongName] = None

        # This is the text content of the note. Tags: xml.roleElement=false xml.roleWrapperElement=false xml.sequenceOffset=30 xml.typeElement=false xml.typeWrapperElement=false
        self.noteText: Optional[DocumentationBlock] = None

        # Type of the Note. Default is "HINT" Tags: xml.attribute=true
        self.noteType: Optional[NoteTypeEnum] = None

    def getLabel(self) -> Optional[MultilanguageLongName]:
        """
        This label can be used to superseed the default label specified by the noteType attribute. It is in particular useful for noteType="other". Tags: xml.sequenceOffset=20
        """
        return self.label

    def setLabel(self, value: Optional[MultilanguageLongName]) -> Note:
        """
        This label can be used to superseed the default label specified by the noteType attribute. It is in particular useful for noteType="other". Tags: xml.sequenceOffset=20. A None value is a no-op and does not overwrite an existing label.
        """
        if value is not None:
            self.label = value
        return self

    def getNoteText(self) -> Optional[DocumentationBlock]:
        """
        This is the text content of the note. Tags: xml.roleElement=false xml.roleWrapperElement=false xml.sequenceOffset=30 xml.typeElement=false xml.typeWrapperElement=false
        """
        return self.noteText

    def setNoteText(self, value: Optional[DocumentationBlock]) -> Note:
        """
        This is the text content of the note. Tags: xml.roleElement=false xml.roleWrapperElement=false xml.sequenceOffset=30 xml.typeElement=false xml.typeWrapperElement=false. A None value is a no-op and does not overwrite an existing noteText.
        """
        if value is not None:
            self.noteText = value
        return self

    def getNoteType(self) -> Optional[NoteTypeEnum]:
        """
        Type of the Note. Default is "HINT" Tags: xml.attribute=true
        """
        return self.noteType

    def setNoteType(self, value: Optional[NoteTypeEnum]) -> Note:
        """
        Type of the Note. Default is "HINT" Tags: xml.attribute=true. A None value is a no-op and does not overwrite an existing noteType.
        """
        if value is not None:
            self.noteType = value
        return self
