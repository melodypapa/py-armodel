from __future__ import annotations

from typing import TYPE_CHECKING, List, Optional

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import NameToken, String
from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import Paginateable

if TYPE_CHECKING:
    from armodel.models.M2.MSR.Documentation.Chapters import Chapter, Topic1, TopicContent
    from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock


class MsrQueryArg(ARObject):
    """
    This represents an argument to the query. Note that the arguments are not standardized and therefore subject to mutual agreement.
    """

    # MsrQueryArg method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.86, p.344
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getArg       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setArg       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSi        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSi        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This is the value of the argument. Tags: xml.roleElement=false xml.roleWrapperElement=false xml.typeElement=false xml.typeWrapperElement=false
        self.arg: Optional[String] = None

        # This denotes the name of the query argument (semantic information) Tags: xml.attribute=true
        self.si: Optional[NameToken] = None

    def getArg(self) -> Optional[String]:
        """
        This is the value of the argument. Tags: xml.roleElement=false xml.roleWrapperElement=false xml.typeElement=false xml.typeWrapperElement=false
        """
        return self.arg

    def setArg(self, value: Optional[String]) -> MsrQueryArg:
        """
        This is the value of the argument. Tags: xml.roleElement=false xml.roleWrapperElement=false xml.typeElement=false xml.typeWrapperElement=false. A None value is a no-op and does not overwrite an existing arg.
        """
        if value is not None:
            self.arg = value
        return self

    def getSi(self) -> Optional[NameToken]:
        """
        This denotes the name of the query argument (semantic information) Tags: xml.attribute=true
        """
        return self.si

    def setSi(self, value: Optional[NameToken]) -> MsrQueryArg:
        """
        This denotes the name of the query argument (semantic information) Tags: xml.attribute=true. A None value is a no-op and does not overwrite an existing si.
        """
        if value is not None:
            self.si = value
        return self


class MsrQueryProps(ARObject):
    """
    This metaclass represents the ability to specificy a query which yields some documentation text. The qualities of the result are determined by the context in which the query is used.
    """

    # MsrQueryProps method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.85, p.344
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getComment        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setComment        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addMsrQueryArg    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMsrQueryArgs   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getMsrQueryName   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMsrQueryName   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This element contains a commentary in text form. Tags: xml.sequenceOffset=40
        self.comment: Optional[String] = None

        # This element specifies an argument within an MsrQuery. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=30 xml.typeElement=false xml.typeWrapperElement=false
        self.msrQueryArgs: List[MsrQueryArg] = []

        # This element specifies the name of the MSR-QUERY triggered. Tags: xml.sequenceOffset=20
        self.msrQueryName: Optional[String] = None

    def getComment(self) -> Optional[String]:
        """
        This element contains a commentary in text form. Tags: xml.sequenceOffset=40
        """
        return self.comment

    def setComment(self, value: Optional[String]) -> MsrQueryProps:
        """
        This element contains a commentary in text form. Tags: xml.sequenceOffset=40. A None value is a no-op and does not overwrite an existing comment.
        """
        if value is not None:
            self.comment = value
        return self

    def addMsrQueryArg(self, value: Optional[MsrQueryArg]) -> MsrQueryProps:
        """
        This element specifies an argument within an MsrQuery. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=30 xml.typeElement=false xml.typeWrapperElement=false. A None value is a no-op and is not appended.
        """
        if value is not None:
            self.msrQueryArgs.append(value)
        return self

    def getMsrQueryArgs(self) -> List[MsrQueryArg]:
        """
        This element specifies an argument within an MsrQuery. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=30 xml.typeElement=false xml.typeWrapperElement=false
        """
        return self.msrQueryArgs

    def getMsrQueryName(self) -> Optional[String]:
        """
        This element specifies the name of the MSR-QUERY triggered. Tags: xml.sequenceOffset=20
        """
        return self.msrQueryName

    def setMsrQueryName(self, value: Optional[String]) -> MsrQueryProps:
        """
        This element specifies the name of the MSR-QUERY triggered. Tags: xml.sequenceOffset=20. A None value is a no-op and does not overwrite an existing msrQueryName.
        """
        if value is not None:
            self.msrQueryName = value
        return self


class MsrQueryP2(ARObject):
    """
    This meta-class represents the ability to express a query which yields the content of a Documentation Block as a result.
    """

    # MsrQueryP2 method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.56, p.456
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer   ([—] = no XML element)
    # [x] __init__                [x] impl  [x] docstring  [x] test  [—] reader  [—] writer
    # [x] getMsrQueryProps        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer
    # [x] setMsrQueryProps        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer
    # [x] getMsrQueryResultP2     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer
    # [x] setMsrQueryResultP2     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer

    def __init__(self):
        super().__init__()

        # This is argument and properties of the Documentation Block query.
        self.msrQueryProps: Optional[MsrQueryProps] = None

        # This represents the result of the query.
        self.msrQueryResultP2: Optional[DocumentationBlock] = None

    def getMsrQueryProps(self) -> Optional[MsrQueryProps]:
        """
        This is argument and properties of the Documentation Block query.

        Returns:
            The argument and properties of the Documentation Block query
        """
        return self.msrQueryProps

    def setMsrQueryProps(self, value: Optional[MsrQueryProps]) -> MsrQueryP2:
        """
        This is argument and properties of the Documentation Block query. A None value is a no-op and does not overwrite an existing msrQueryProps.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.msrQueryProps = value
        return self

    def getMsrQueryResultP2(self) -> Optional[DocumentationBlock]:
        """
        This represents the result of the query.

        Returns:
            The result of the query
        """
        return self.msrQueryResultP2

    def setMsrQueryResultP2(self, value: Optional[DocumentationBlock]) -> MsrQueryP2:
        """
        This represents the result of the query. A None value is a no-op and does not overwrite an existing msrQueryResultP2.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.msrQueryResultP2 = value
        return self


class MsrQueryP1(Paginateable):
    """
    This meta-class represents the ability to express a query which yields the content of a topic as a result.
    """

    # MsrQueryP1 method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.82, p.343
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setMsrQueryProps     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMsrQueryProps     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMsrQueryResultP1  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMsrQueryResultP1  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()

        # This is argument and properties of the paragraph query. Tags: xml.sequenceOffset=20
        self.msrQueryProps: Optional[MsrQueryProps] = None

        # This represents the result of the query. Tags: xml.sequenceOffset=30
        self.msrQueryResultP1: Optional[TopicContent] = None

    def setMsrQueryProps(self, value: Optional[MsrQueryProps]) -> MsrQueryP1:
        """
        This is argument and properties of the paragraph query. Tags: xml.sequenceOffset=20. A None value is a no-op and does not overwrite an existing msrQueryProps.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.msrQueryProps = value
        return self

    def getMsrQueryProps(self) -> Optional[MsrQueryProps]:
        """
        This is argument and properties of the paragraph query. Tags: xml.sequenceOffset=20
        """
        return self.msrQueryProps

    def setMsrQueryResultP1(self, value: Optional[TopicContent]) -> MsrQueryP1:
        """
        This represents the result of the query. Tags: xml.sequenceOffset=30. A None value is a no-op and does not overwrite an existing msrQueryResultP1.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.msrQueryResultP1 = value
        return self

    def getMsrQueryResultP1(self) -> Optional[TopicContent]:
        """
        This represents the result of the query. Tags: xml.sequenceOffset=30
        """
        return self.msrQueryResultP1


class MsrQueryChapter(Paginateable):
    """
    This meta-class represents the ability to express a query which yields a set of chapters as a result.
    """

    # MsrQueryChapter method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.84, p.343
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setMsrQueryProps            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMsrQueryProps            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMsrQueryResultChapter    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMsrQueryResultChapter    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()

        # This is argument and properties of the chapter query. Tags: xml.sequenceOffset=20
        self.msrQueryProps: Optional[MsrQueryProps] = None

        # This represents the result of the query. Tags: xml.sequenceOffset=30
        self.msrQueryResultChapter: Optional[MsrQueryResultChapter] = None

    def setMsrQueryProps(self, value: Optional[MsrQueryProps]) -> MsrQueryChapter:
        """
        This is argument and properties of the chapter query. Tags: xml.sequenceOffset=20. A None value is a no-op and does not overwrite an existing msrQueryProps.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.msrQueryProps = value
        return self

    def getMsrQueryProps(self) -> Optional[MsrQueryProps]:
        """
        This is argument and properties of the chapter query. Tags: xml.sequenceOffset=20
        """
        return self.msrQueryProps

    def setMsrQueryResultChapter(self, value: Optional[MsrQueryResultChapter]) -> MsrQueryChapter:
        """
        This represents the result of the query. Tags: xml.sequenceOffset=30. A None value is a no-op and does not overwrite an existing msrQueryResultChapter.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.msrQueryResultChapter = value
        return self

    def getMsrQueryResultChapter(self) -> Optional[MsrQueryResultChapter]:
        """
        This represents the result of the query. Tags: xml.sequenceOffset=30
        """
        return self.msrQueryResultChapter


class MsrQueryTopic1(Paginateable):
    """
    This meta-class represents the ability to specify a query which yields a set of topics as a result.
    """

    # MsrQueryTopic1 method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.83, p.343
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setMsrQueryProps         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMsrQueryProps         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMsrQueryResultTopic1  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMsrQueryResultTopic1  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()
        self.msrQueryProps: Optional[MsrQueryProps] = None
        self.msrQueryResultTopic1: Optional[MsrQueryResultTopic1] = None

    def setMsrQueryProps(self, value: Optional[MsrQueryProps]) -> MsrQueryTopic1:
        if value is not None:
            self.msrQueryProps = value
        return self

    def getMsrQueryProps(self) -> Optional[MsrQueryProps]:
        return self.msrQueryProps

    def setMsrQueryResultTopic1(self, value: Optional[MsrQueryResultTopic1]) -> MsrQueryTopic1:
        if value is not None:
            self.msrQueryResultTopic1 = value
        return self

    def getMsrQueryResultTopic1(self) -> Optional[MsrQueryResultTopic1]:
        return self.msrQueryResultTopic1


class MsrQueryResultChapter(ARObject):
    """
    This metaclass represents the result of an msrquery which is a set of chapters.
    """

    # MsrQueryResultChapter method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.87, p.345
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createChapter    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getChapters     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()

        # This is one particular chapter in the query result. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false
        self.chapters: List[Chapter] = []

    def createChapter(self, short_name: str) -> Chapter:
        """
        This is one particular chapter in the query result. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false

        Args:
            short_name: The short name of the Chapter

        Returns:
            The created (or existing) Chapter
        """
        for item in self.chapters:
            if item.getShortName() == short_name:
                return item
        item = Chapter(self, short_name)
        self.chapters.append(item)
        return item

    def getChapters(self) -> List[Chapter]:
        """
        This is one particular chapter in the query result. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false
        """
        return self.chapters


class MsrQueryResultTopic1(ARObject):
    """
    This metaclass represents the ability to express the result of a query which is a set of topics.
    """

    # MsrQueryResultTopic1 method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.88, p.345
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createTopic1    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTopic1s     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()

        # This represents one particular topic in the query result. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false
        self.topic1s: List[Topic1] = []

    def createTopic1(self, short_name: str) -> Topic1:
        """
        This represents one particular topic in the query result. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false

        Args:
            short_name: The short name of the Topic1

        Returns:
            The created (or existing) Topic1
        """
        for item in self.topic1s:
            if item.getShortName() == short_name:
                return item
        item = Topic1(self, short_name)
        self.topic1s.append(item)
        return item

    def getTopic1s(self) -> List[Topic1]:
        """
        This represents one particular topic in the query result. Tags: xml.roleElement=true xml.roleWrapperElement=false xml.sequenceOffset=20 xml.typeElement=false xml.typeWrapperElement=false
        """
        return self.topic1s


# Runtime cycle-breaker (Rule 0005): Chapters imports this module at its BOTTOM, so the
# reverse import is placed here at the BOTTOM too — after this module's own class
# definitions — rather than at the top where it would be a partially initialized module.
from armodel.models.M2.MSR.Documentation.Chapters import Chapter as Chapter, Topic1 as Topic1, TopicContent as TopicContent  # noqa: E402
