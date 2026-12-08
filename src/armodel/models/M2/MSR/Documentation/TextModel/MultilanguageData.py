from __future__ import annotations
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable

from typing import List, Optional
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import NameToken, String
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LOverviewParagraph, LParagraph, LPlainText
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LLongName
from armodel.models.M2.MSR.Documentation.TextModel.LanguageDataModel import LVerbatim
from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import Paginateable
from armodel.models.M2.MSR.Documentation.BlockElements.OasisExchangeTable import FloatEnum, PgwideEnum


class MultiLanguageParagraph(Paginateable):
    """
    This is the content model of a multilingual paragraph in a documentation.
    """

    # MultiLanguageParagraph method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.4, p.290
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setHelpEntry  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getHelpEntry  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addL1         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getL1s        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()

        # This specifies an entry point in an online help system to be linked with the parent class. The syntax shall be defined by the applied help system respectively help system generator. Tags: xml.attribute=true
        self.helpEntry: Optional[String] = None

        # This is the paragraph content in one partiucular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false
        self.l1s: List[LParagraph] = []

    def setHelpEntry(self, value: Optional[String]) -> MultiLanguageParagraph:
        """
        This specifies an entry point in an online help system to be linked with the parent class. The syntax shall be defined by the applied help system respectively help system generator. Tags: xml.attribute=true

        A None value is a no-op and does not overwrite an existing helpEntry.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.helpEntry = value
        return self

    def getHelpEntry(self) -> Optional[String]:
        """
        This specifies an entry point in an online help system to be linked with the parent class. The syntax shall be defined by the applied help system respectively help system generator. Tags: xml.attribute=true

        Returns:
            The help entry linked with the parent paragraph
        """
        return self.helpEntry

    def addL1(self, value: Optional[LParagraph]) -> MultiLanguageParagraph:
        """
        This is the paragraph content in one partiucular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false

        A None value is a no-op and is not appended.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.l1s.append(value)
        return self

    def getL1s(self) -> List[LParagraph]:
        """
        This is the paragraph content in one partiucular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false

        Returns:
            List of the paragraph content entries
        """
        return self.l1s


class MultiLanguageOverviewParagraph(ARObject):
    """
    This is the content of a multilingual paragraph in an overview item.
    """

    # MultiLanguageOverviewParagraph method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.90, p.348
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addL2       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getL2s      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()

        # This represents the text in one particular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false
        self.l2s: List[LOverviewParagraph] = []

    def addL2(self, l2: Optional[LOverviewParagraph]) -> MultiLanguageOverviewParagraph:
        """
        This represents the text in one particular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false. A None value is a no-op and is not appended.
        """
        if l2 is not None:
            self.l2s.append(l2)
        return self

    def getL2s(self) -> List[LOverviewParagraph]:
        """
        This represents the text in one particular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false
        """
        return self.l2s


class MultilanguageLongName(ARObject):
    """
    This meta-class represents the ability to specify a long name which acts in the role of a headline. It is intended for human readers. Per language it should be around max 80 characters.
    """

    # MultilanguageLongName method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.6, p.62
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addL4        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getL4s       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()

        # This is the long name in one particular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false
        self.l4s: List[LLongName] = []

    def addL4(self, l4: Optional[LLongName]) -> MultilanguageLongName:
        """
        This is the long name in one particular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false. A None value is a no-op and is not appended.
        """
        if l4 is not None:
            self.l4s.append(l4)
        return self

    def getL4s(self) -> List[LLongName]:
        """
        This is the long name in one particular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false
        """
        return self.l4s


class MultiLanguagePlainText(ARObject):
    """
    This is a multilingual plaint Text.It is intended to be rendered as a paragraph.
    """

    # MultiLanguagePlainText method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.95, p.349
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addL10       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getL10s      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()

        # This is the plain text in one particular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false
        self.l10s: List[LPlainText] = []

    def addL10(self, value: Optional[LPlainText]) -> MultiLanguagePlainText:
        """
        This is the plain text in one particular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false. A None value is a no-op and is not appended.
        """
        if value is not None:
            self.l10s.append(value)
        return self

    def getL10s(self) -> List[LPlainText]:
        """
        This is the plain text in one particular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false
        """
        return self.l10s


class MultiLanguageVerbatim(Paginateable, VariationPointCapable):
    """
    This class represents multilingual Verbatim. Verbatim means, that white-space is maintained. When Verbatim is rendered in PDF or Online media, white-space is obeyed. Blanks are rendered as well as newline characters.
    """

    # MultiLanguageVerbatim method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.5, p.291
    # Spec verified: R23-11 (2026-10-17, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__         [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAllowBreak    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setAllowBreak    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getFloat         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setFloat         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getHelpEntry     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setHelpEntry     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addL5            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getL5s           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getPgwide        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setPgwide        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # getVariationPoint / setVariationPoint provided by the VariationPointCapable base (mixin) — no spec row (stereotype-inherent)

    def __init__(self):
        super().__init__()

        # This indicates if the verbatim text might be split on multiple pages. Default is "1". Tags: xml.attribute=true
        self.allowBreak: Optional[NameToken] = None

        # Indicate whether it is allowed to break the element. The following values are allowed: Tags: xml.attribute=true
        self.float: Optional[FloatEnum] = None

        # This specifies an entry point in an online help system to be linked with the parent class. The syntax shall be defined by the applied help system respectively help system generator. Tags: xml.attribute=true
        self.helpEntry: Optional[String] = None

        # This the text in one particular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false
        self.l5s: List[LVerbatim] = []

        # Used to indicate wether the figure should take the complete page width (value = "pgwide") or not (value = "noPgwide"). Tags: xml.attribute=true
        self.pgwide: Optional[PgwideEnum] = None

    def getAllowBreak(self) -> Optional[NameToken]:
        """
        This indicates if the verbatim text might be split on multiple pages. Default is "1". Tags: xml.attribute=true

        Returns:
            Whether the verbatim text might be split on multiple pages
        """
        return self.allowBreak

    def setAllowBreak(self, value: Optional[NameToken]) -> MultiLanguageVerbatim:
        """
        This indicates if the verbatim text might be split on multiple pages. Default is "1". Tags: xml.attribute=true. A None value is a no-op and does not overwrite an existing allowBreak.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.allowBreak = value
        return self

    def getFloat(self) -> Optional[FloatEnum]:
        """
        Indicate whether it is allowed to break the element. The following values are allowed: Tags: xml.attribute=true

        Returns:
            Whether it is allowed to break the element
        """
        return self.float

    def setFloat(self, value: Optional[FloatEnum]) -> MultiLanguageVerbatim:
        """
        Indicate whether it is allowed to break the element. The following values are allowed: Tags: xml.attribute=true. A None value is a no-op and does not overwrite an existing float.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.float = value
        return self

    def getHelpEntry(self) -> Optional[String]:
        """
        This specifies an entry point in an online help system to be linked with the parent class. The syntax shall be defined by the applied help system respectively help system generator. Tags: xml.attribute=true

        Returns:
            The entry point in an online help system
        """
        return self.helpEntry

    def setHelpEntry(self, value: Optional[String]) -> MultiLanguageVerbatim:
        """
        This specifies an entry point in an online help system to be linked with the parent class. The syntax shall be defined by the applied help system respectively help system generator. Tags: xml.attribute=true. A None value is a no-op and does not overwrite an existing helpEntry.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.helpEntry = value
        return self

    def addL5(self, value: Optional[LVerbatim]) -> MultiLanguageVerbatim:
        """
        This the text in one particular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false. A None value is a no-op and is not appended.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.l5s.append(value)
        return self

    def getL5s(self) -> List[LVerbatim]:
        """
        This the text in one particular language. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false

        Returns:
            The texts in particular languages
        """
        return self.l5s

    def getPgwide(self) -> Optional[PgwideEnum]:
        """
        Used to indicate wether the figure should take the complete page width (value = "pgwide") or not (value = "noPgwide"). Tags: xml.attribute=true

        Returns:
            Whether the figure should take the complete page width
        """
        return self.pgwide

    def setPgwide(self, value: Optional[PgwideEnum]) -> MultiLanguageVerbatim:
        """
        Used to indicate wether the figure should take the complete page width (value = "pgwide") or not (value = "noPgwide"). Tags: xml.attribute=true. A None value is a no-op and does not overwrite an existing pgwide.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.pgwide = value
        return self
