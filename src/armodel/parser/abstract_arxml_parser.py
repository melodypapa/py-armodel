import logging
import re
import xml.etree.ElementTree as ET
from abc import ABC
from typing import Any, List, Optional, Type, TypeVar, cast

from colorama import Fore

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Enumerations import BindingTimeEnum, XmlSpaceEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    Address,
    AlignmentType,
    ARLiteral,
    ARType,
    Boolean,
    CategoryString,
    CIdentifier,
    CseCodeType,
    DateTime,
    DiagRequirementIdString,
    Float,
    Identifier,
    Integer,
    IntervalTypeEnum,
    Ip4AddressString,
    Ip6AddressString,
    Limit,
    MacAddressString,
    McdIdentifier,
    MetaClassName,
    MimeTypeString,
    NameToken,
    NameTokens,
    Numerical,
    PositiveInteger,
    PositiveUnlimitedInteger,
    PrimitiveIdentifier,
    Ref,
    RefType,
    RegularExpression,
    RevisionLabelString,
    String,
    StrongRevisionLabelString,
    SymbolString,
    TimeValue,
    UnlimitedInteger,
    UriString,
    VerbatimString,
    ViewTokens,
)
from armodel.models.M2.MSR.DataDictionary.RecordLayout import AsamRecordLayoutSemantics, AxisIndexType
from armodel.models.M2.MSR.Documentation.BlockElements.Figure import AreaEnumNohref, AreaEnumShape, GraphicFitEnum, GraphicNotationEnum
from armodel.models.M2.MSR.Documentation.BlockElements.ListElements import ItemLabelPosEnum, ListEnum
from armodel.models.M2.MSR.Documentation.BlockElements.Note import NoteTypeEnum
from armodel.models.M2.MSR.Documentation.BlockElements.OasisExchangeTable import AlignEnum, FloatEnum, FrameEnum, OrientEnum, PgwideEnum, TableSeparatorString, ValignEnum
from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import ChapterEnumBreak, KeepWithPreviousEnum
from armodel.models.M2.MSR.Documentation.TextModel.InlineAttributeEnums import (
    EEnum,
    EEnumFont,
    ResolutionPolicyEnum,
    ShowContentEnum,
    ShowResourceAliasNameEnum,
    ShowResourceCategoryEnum,
    ShowResourceLongNameEnum,
    ShowResourceNumberEnum,
    ShowResourcePageEnum,
    ShowResourceShortNameEnum,
    ShowResourceTypeEnum,
    ShowSeeEnum,
)

_EnumT = TypeVar("_EnumT", bound=ARLiteral)
_AttribT = TypeVar("_AttribT", bound=ARType)


class AbstractARXMLParser(ABC):
    """
    Abstract base class for ARXML parsers providing common XML parsing
    utilities, namespace handling, and error/warning management.
    """

    def __init__(self, options=None) -> None:
        if type(self) is AbstractARXMLParser:
            raise TypeError("AbstractArxmlParser is an abstract class.")

        self.nsmap = {"xmlns": "http://autosar.org/schema/r4.0"}
        self.release: Optional[str] = None
        self.options = {}
        self.options["warning"] = False
        self.options["validate"] = True
        self.logger = logging.getLogger()

        self._processOptions(options=options)

    def getTagName(self, tag: ET.Element) -> str:
        name = tag.tag if isinstance(tag, ET.Element) else tag
        if isinstance(name, str):
            return name.replace("{%s}" % self.nsmap["xmlns"], "")
        self.raiseError("Invalid Tag type <%s>" % type(name))
        return ""

    def _processOptions(self, options):
        if options:
            if "warning" in options:
                self.options["warning"] = options["warning"]
            if "validate" in options:
                self.options["validate"] = options["validate"]

    def raiseError(self, error_msg):
        if self.options["warning"] is True:
            self.logger.error(Fore.RED + error_msg + Fore.WHITE)
        else:
            raise ValueError(error_msg)

    def notImplemented(self, error_msg):
        if self.options["warning"] is True:
            self.logger.error(Fore.RED + error_msg + Fore.WHITE)
        else:
            raise NotImplementedError(error_msg)

    def raiseWarning(self, error_msg):
        self.logger.warning(error_msg)

    def getPureTagName(self, tag):
        return re.sub(r"\{[\w:\/.]+\}(\w+)", r"\1", tag)

    """
    def getChildElement(self, short_name: str, element: ET.Element, key: str) -> str:
        child_element = element.find("./xmlns:%s" % key, self.nsmap)
        if (child_element is not None):
            return child_element.text
        self._raiseError("The attribute %s of <%s> has not been defined" % (key, short_name))
    """
    """
    def getChildElementOptionalValue(self, element: ET.Element, key: str) -> str:
        child_element = element.find("./xmlns:%s" % key, self.nsmap)
        if (child_element is not None):
            if child_element.text is None:
                return ""
            return child_element.text
        return None
    """

    def getChildElementOptionalStringValue(self, element: ET.Element, key: str) -> Optional[str]:
        child_element = self.find(element, key)
        if child_element is not None:
            return child_element.text
        return None

    def getChildElementLiteral(self, short_name: str, element: ET.Element, key: str) -> Optional[ARLiteral]:
        child_element = self.find(element, key)
        if child_element is not None:
            literal = ARLiteral()
            self.readARType(child_element, literal)
            literal.setValue(child_element.text)
            return literal
        self.raiseError("The attribute %s of <%s> has not been defined" % (key, short_name))
        return None

    def getChildElementLiteralValueList(self, element: ET.Element, key: str) -> List[ARLiteral]:
        child_elements = self.findall(element, key)
        results = []
        for child_element in child_elements:
            literal = ARLiteral()
            literal.setValue(child_element.text)
            results.append(literal)
        return results

    def getChildElementIdentifierValueList(self, element: ET.Element, key: str) -> List[Identifier]:
        child_elements = self.findall(element, key)
        results = []
        for child_element in child_elements:
            identifier = Identifier()
            identifier.setValue(child_element.text)
            results.append(identifier)
        return results

    def getChildElementOptionalAlignmentType(self, element: ET.Element, key: str) -> Optional[AlignmentType]:
        child_element = self.find(element, key)
        literal = None
        if child_element is not None:
            literal = AlignmentType()
            self.readARType(child_element, literal)
            if child_element.text is None:
                literal.setValue("")
            else:
                literal.setValue(child_element.text)
        return literal

    def getChildElementOptionalCIdentifier(self, element: ET.Element, key: str) -> Optional[CIdentifier]:
        child_element = self.find(element, key)
        literal = None
        if child_element is not None:
            literal = CIdentifier()
            self.readARType(child_element, literal)
            if child_element.text is None:
                literal.setValue("")
            else:
                literal.setValue(child_element.text)
        return literal

    def getChildElementOptionalMacAddressString(self, element: ET.Element, key: str) -> Optional[MacAddressString]:
        child_element = self.find(element, key)
        literal = None
        if child_element is not None:
            literal = MacAddressString()
            self.readARType(child_element, literal)
            if child_element.text is None:
                literal.setValue("")
            else:
                literal.setValue(child_element.text)
        return literal

    def getChildElementOptionalLiteral(self, element: ET.Element, key: str) -> Optional[ARLiteral]:
        child_element = self.find(element, key)
        literal = None
        if child_element is not None:
            # self.logger.debug("getChildElementOptionalLiteral : %s" % child_element.text)
            literal = ARLiteral()
            self.readARType(child_element, literal)
            # Patch for empty element <USED-CODE-GENERATOR></USED-CODE-GENERATOR>
            if child_element.text is None:
                literal.setValue("")
            else:
                literal.setValue(child_element.text)
        return literal

    def getChildElementOptionalEnumValue(self, element: ET.Element, key: str, enum_cls: Type[_EnumT]) -> Optional[_EnumT]:
        literal = self.getChildElementOptionalLiteral(element, key)
        if literal is None:
            return None
        enum_value = enum_cls()
        try:
            enum_value.setValue(literal.getText())
        except ValueError:
            self.notImplemented("Unsupported %s <%s>" % (key, literal.getText()))
            return None
        enum_value.timestamp = literal.timestamp
        return enum_value

    def getChildElementOptionalAxisIndexType(self, element: ET.Element, key: str) -> Optional[AxisIndexType]:
        child_element = self.find(element, key)
        axis_index = None
        if child_element is not None:
            axis_index = AxisIndexType()
            self.readARType(child_element, axis_index)
            if child_element.text is None:
                axis_index.setValue("")
            else:
                axis_index.setValue(child_element.text)
        return axis_index

    def getChildElementOptionalAsamRecordLayoutSemantics(self, element: ET.Element, key: str) -> Optional[AsamRecordLayoutSemantics]:
        child_element = self.find(element, key)
        semantics: Optional[AsamRecordLayoutSemantics] = None
        if child_element is not None:
            semantics = AsamRecordLayoutSemantics()
            self.readARType(child_element, semantics)
            semantics.setValue("" if child_element.text is None else child_element.text)
        return semantics

    def getChildElementOptionalCseCodeType(self, element: ET.Element, key: str) -> Optional[CseCodeType]:
        child_element = self.find(element, key)
        literal = None
        if child_element is not None:
            literal = CseCodeType()
            self.readARType(child_element, literal)
            if child_element.text is None:
                literal.setValue("")
            else:
                literal.setValue(child_element.text)
        return literal

    def getChildElementOptionalVerbatimString(self, element: ET.Element, key: str) -> Optional[VerbatimString]:
        child_element = self.find(element, key)
        literal = None
        if child_element is not None:
            literal = VerbatimString()
            self.readARType(child_element, literal)
            if child_element.text is None:
                literal.setValue("")
            else:
                literal.setValue(child_element.text)
        return literal

    def getChildElementOptionalIdentifier(self, element: ET.Element, key: str) -> Optional[Identifier]:
        child_element = self.find(element, key)
        identifier = None
        if child_element is not None:
            identifier = Identifier()
            self.readARType(child_element, identifier)
            # Patch for empty element <USED-CODE-GENERATOR></USED-CODE-GENERATOR>
            if child_element.text is None:
                identifier.setValue("")
            else:
                identifier.setValue(child_element.text)
        return identifier

    def getChildElementOptionalCategoryString(self, element: ET.Element, key: str) -> Optional[CategoryString]:
        child_element = self.find(element, key)
        category = None
        if child_element is not None:
            category = CategoryString()
            self.readARType(child_element, category)
            category.setValue("" if child_element.text is None else child_element.text)
        return category

    def getChildElementOptionalAddress(self, element: ET.Element, key: str) -> Optional[Address]:
        child_element = self.find(element, key)
        value = None
        if child_element is not None:
            value = Address()
            self.readARType(child_element, value)
            value.setValue("" if child_element.text is None else child_element.text)
        return value

    def getChildElementOptionalIp4AddressString(self, element: ET.Element, key: str) -> Optional[Ip4AddressString]:
        child_element = self.find(element, key)
        value = None
        if child_element is not None:
            value = Ip4AddressString()
            self.readARType(child_element, value)
            value.setValue("" if child_element.text is None else child_element.text)
        return value

    def getChildElementOptionalIp6AddressString(self, element: ET.Element, key: str) -> Optional[Ip6AddressString]:
        child_element = self.find(element, key)
        value = None
        if child_element is not None:
            value = Ip6AddressString()
            self.readARType(child_element, value)
            value.setValue("" if child_element.text is None else child_element.text)
        return value

    def getChildElementOptionalDiagRequirementIdString(self, element: ET.Element, key: str) -> Optional[DiagRequirementIdString]:
        child_element = self.find(element, key)
        value = None
        if child_element is not None:
            value = DiagRequirementIdString()
            self.readARType(child_element, value)
            value.setValue("" if child_element.text is None else child_element.text)
        return value

    def getChildElementOptionalMetaClassName(self, element: ET.Element, key: str) -> Optional[MetaClassName]:
        child_element = self.find(element, key)
        value = None
        if child_element is not None:
            value = MetaClassName()
            self.readARType(child_element, value)
            value.setValue("" if child_element.text is None else child_element.text)
        return value

    def getChildElementOptionalSymbolString(self, element: ET.Element, key: str) -> Optional[SymbolString]:
        child_element = self.find(element, key)
        symbol = None
        if child_element is not None:
            symbol = SymbolString()
            self.readARType(child_element, symbol)
            name_pattern = self.getElementOptionalStringAttrib(child_element, "NAME-PATTERN")
            if name_pattern is not None:
                symbol.setNamePattern(name_pattern)
            symbol.setValue("" if child_element.text is None else child_element.text)
        return symbol

    def getChildElementOptionalMcdIdentifier(self, element: ET.Element, key: str) -> Optional[McdIdentifier]:
        child_element = self.find(element, key)
        identifier = None
        if child_element is not None:
            identifier = McdIdentifier()
            self.readARType(child_element, identifier)
            identifier.setValue("" if child_element.text is None else child_element.text)
        return identifier

    def getChildElementOptionalNameToken(self, element: ET.Element, key: str) -> Optional[NameToken]:
        child_element = self.find(element, key)
        name_token = None
        if child_element is not None:
            name_token = NameToken()
            self.readARType(child_element, name_token)
            # Patch for empty element <USED-CODE-GENERATOR></USED-CODE-GENERATOR>
            if child_element.text is None:
                name_token.setValue("")
            else:
                name_token.setValue(child_element.text)
        return name_token

    def getChildElementOptionalNameTokens(self, element: ET.Element, key: str) -> Optional[NameTokens]:
        child_element = self.find(element, key)
        name_tokens = None
        if child_element is not None:
            name_tokens = NameTokens()
            self.readARType(child_element, name_tokens)
            if child_element.text is None:
                name_tokens.setValue("")
            else:
                name_tokens.setValue(child_element.text)
        return name_tokens

    def getChildElementOptionalRegularExpression(self, element: ET.Element, key: str) -> Optional[RegularExpression]:
        child_element = self.find(element, key)
        literal = None
        if child_element is not None:
            literal = RegularExpression()
            self.readARType(child_element, literal)
            if child_element.text is None:
                literal.setValue("")
            else:
                literal.setValue(child_element.text)
        return literal

    def getChildElementOptionalRevisionLabelString(self, element: ET.Element, key: str) -> Optional[RevisionLabelString]:
        child_element = self.find(element, key)
        literal = None
        if (child_element is not None) and (child_element.text is not None):
            # self.logger.debug("getChildElementOptionalRevisionLabelString : %s" % child_element.text)
            m = re.match(r"[0-9]+\.[0-9]+\.[0-9]+([\._;].*)?", child_element.text)
            if not m:
                raise ValueError("Invalid RevisionLabelString <%s>" % child_element.text)
            literal = RevisionLabelString()
            self.readARType(child_element, literal)
            # Patch for empty element <USED-CODE-GENERATOR></USED-CODE-GENERATOR>
            if child_element.text is None:
                literal.setValue("")
            else:
                literal.setValue(child_element.text)
        return literal

    def getChildElementOptionalStrongRevisionLabelString(self, element: ET.Element, key: str) -> Optional[StrongRevisionLabelString]:
        child_element = self.find(element, key)
        literal = None
        if child_element is not None:
            literal = StrongRevisionLabelString()
            self.readARType(child_element, literal)
            # Patch for empty element <VERSION></VERSION>
            if child_element.text is None:
                literal.setValue("")
            else:
                literal.setValue(child_element.text)
        return literal

    def getChildElementOptionalDateTime(self, element: ET.Element, key: str) -> Optional[DateTime]:
        child_element = self.find(element, key)
        literal = None
        if child_element is not None:
            literal = DateTime()
            self.readARType(child_element, literal)
            if child_element.text is None:
                literal.setValue("")
            else:
                literal.setValue(child_element.text)
        return literal

    def getChildElementOptionalString(self, element: ET.Element, key: str) -> Optional[String]:
        child_element = self.find(element, key)
        literal = None
        if child_element is not None:
            literal = String()
            self.readARType(child_element, literal)
            if child_element.text is None:
                literal.setValue("")
            else:
                literal.setValue(child_element.text)
        return literal

    def getChildElementOptionalUriString(self, element: ET.Element, key: str) -> Optional[UriString]:
        child_element = self.find(element, key)
        literal = None
        if child_element is not None:
            literal = UriString()
            self.readARType(child_element, literal)
            literal.setValue(child_element.text if child_element.text is not None else "")
        return literal

    def _convertStringToBooleanValue(self, value: str) -> bool:
        if value == "true":
            return True
        return False

    def getChildElementOptionalFloatValue(self, element: ET.Element, key: str) -> Optional[Float]:
        child_element = self.find(element, key)
        float_value = None
        if (child_element is not None) and (child_element.text is not None):
            float_value = Float()
            self.readARType(child_element, float_value)
            float_value.setValue(child_element.text)
        return float_value

    def getChildElementFloatValueList(self, element: ET.Element, key: str) -> List[Float]:
        child_elements = self.findall(element, key)
        results = []
        for child_element in child_elements:
            float_value = Float()
            float_value.setValue(child_element.text)
            results.append(float_value)
        return results

    def getChildElementNumericalList(self, element: ET.Element, key: str) -> List[Numerical]:
        child_elements = self.findall(element, key)
        results = []
        for child_element in child_elements:
            numerical_value = Numerical()
            self.readARType(child_element, numerical_value)
            if child_element.text is not None:
                numerical_value.setValue(child_element.text)
            results.append(numerical_value)
        return results

    def getChildElementOptionalTimeValue(self, element: ET.Element, key: str) -> Optional[TimeValue]:
        child_element = self.find(element, key)
        time_value = None
        if (child_element is not None) and (child_element.text is not None):
            time_value = TimeValue()
            self.readARType(child_element, time_value)
            time_value.setValue(child_element.text)
        return time_value

    """
    def getChildElementBooleanValue(self, short_name: str, element: ET.Element, key: str) -> Boolean:
        literal = self.getChildElementLiteral(short_name, element, key)
        bool_value = Boolean()
        bool_value.timestamp = literal.timestamp
        bool_value.value = self._convertStringToBooleanValue(literal._value)
        return bool_value
    """

    def getChildElementOptionalBooleanValue(self, element: ET.Element, key: str) -> Optional[Boolean]:
        literal = self.getChildElementOptionalLiteral(element, key)
        if literal is None:
            return None
        if literal.getText() == "":
            return None
        bool_value = Boolean()
        bool_value.timestamp = literal.timestamp
        bool_value.setValue(literal.getText())
        return bool_value

    def _convertStringToNumberValue(self, value) -> int:
        m = re.match(r"0x([0-9a-f]+)", value, re.I)
        if m:
            return int(m.group(1), 16)
        return int(value)

    def getChildElementOptionalNumericalValue(self, element: ET.Element, key: str) -> Optional[Numerical]:
        child_element = self.find(element, key)
        if child_element is None:
            return None
        numerical = Numerical()
        self.readARType(child_element, numerical)
        short_label_value = self.getElementOptionalStrAttrib(child_element, "SHORT-LABEL")
        if short_label_value is not None:
            numerical.setShortLabel(short_label_value)
        numerical.setValue(child_element.text)
        return numerical

    def getChildElementOptionalNumerical(self, element: ET.Element, key: str) -> Optional[Numerical]:
        child_element = self.find(element, key)
        numerical_value = None
        if child_element is not None:
            numerical_value = Numerical()
            self.readARType(child_element, numerical_value)
            if child_element.text is not None:
                numerical_value.setValue(child_element.text)
        return numerical_value

    def getChildElementOptionalIntegerValue(self, element: ET.Element, key: str) -> Optional[Integer]:
        child_element = self.find(element, key)
        if child_element is None:
            return None
        numerical = Integer()
        self.readARType(child_element, numerical)
        numerical.setValue(child_element.text)
        return numerical

    def getChildElementOptionalPositiveInteger(self, element: ET.Element, key: str) -> Optional[PositiveInteger]:
        child_element = self.find(element, key)
        if child_element is None:
            return None
        if child_element.text is None:
            return None
        numerical = PositiveInteger()
        self.readARType(child_element, numerical)
        numerical.setValue(child_element.text)
        value = numerical.value
        if value is not None and value < 0:
            raise ValueError("Invalid PositiveInteger <%s>" % child_element.text)
        return numerical

    def getChildElementOptionalPositiveUnlimitedInteger(self, element: ET.Element, key: str) -> Optional[PositiveUnlimitedInteger]:
        child_element = self.find(element, key)
        if child_element is None:
            return None
        if child_element.text is None:
            return None
        numerical = PositiveUnlimitedInteger()
        self.readARType(child_element, numerical)
        numerical.setValue(child_element.text)
        value = numerical.value
        if value is not None and value < 0:
            raise ValueError("Invalid PositiveUnlimitedInteger <%s>" % child_element.text)
        return numerical

    def getChildElementOptionalUnlimitedInteger(self, element: ET.Element, key: str) -> Optional[UnlimitedInteger]:
        child_element = self.find(element, key)
        if child_element is None:
            return None
        if child_element.text is None:
            return None
        numerical = UnlimitedInteger()
        self.readARType(child_element, numerical)
        numerical.setValue(child_element.text)
        return numerical

    def getChildElementNumericalValueList(self, element: ET.Element, key: str) -> List[Numerical]:
        child_elements = self.findall(element, key)
        results = []
        for child_element in child_elements:
            numerical = Numerical()
            numerical.setValue(child_element.text)
            results.append(numerical)
        return results

    def getChildElementPositiveIntegerValueList(self, element: ET.Element, key: str) -> List[PositiveInteger]:
        child_elements = self.findall(element, key)
        results = []
        for child_element in child_elements:
            numerical = PositiveInteger()
            numerical.setValue(child_element.text)
            value = numerical.value
            if value is not None and value < 0:
                raise ValueError("Invalid PositiveInteger <%s>" % child_element.text)
            results.append(numerical)
        return results

    def getChildLimitElement(self, element: ET.Element, key: str) -> Optional[Limit]:
        child_element = self.find(element, key)
        if child_element is not None:
            limit = Limit()
            self.readARType(child_element, limit)
            if "INTERVAL-TYPE" in child_element.attrib:
                interval_type = IntervalTypeEnum()
                try:
                    interval_type.setValue(child_element.attrib["INTERVAL-TYPE"])
                except ValueError:
                    self.notImplemented("Unsupported INTERVAL-TYPE <%s>" % child_element.attrib["INTERVAL-TYPE"])
                else:
                    limit.setIntervalType(interval_type)
            limit.setValue(child_element.text)
            return limit
        return None

    def _getChildElementRefTypeDestAndValue(self, element: ET.Element) -> RefType:
        ref = RefType()
        base_value = self.getElementOptionalStrAttrib(element, "BASE")
        if base_value is not None:
            ref.setBase(base_value)
        dest_value = self.getElementOptionalStrAttrib(element, "DEST")
        if dest_value is not None:
            ref.setDest(dest_value)
        if element.text is not None:
            ref.setValue(element.text)
        return ref

    def getChildElementRefType(self, short_name: str, element: ET.Element, key: str) -> Optional[RefType]:
        child_element = self.find(element, key)
        if child_element is not None:
            return self._getChildElementRefTypeDestAndValue(child_element)
        self.raiseError("The attribute %s of <%s> has not been defined" % (key, short_name))
        return None

    def getChildElementOptionalRefType(self, element: ET.Element, key: str) -> Optional[RefType]:
        child_element = self.find(element, key)
        if child_element is not None:
            return self._getChildElementRefTypeDestAndValue(child_element)
        return None

    def getChildElementRefTypeList(self, element: ET.Element, key: str) -> List[RefType]:
        child_elements = self.findall(element, key)
        results = []
        for child_element in child_elements:
            ref = RefType()
            base_value = self.getElementOptionalStrAttrib(child_element, "BASE")
            if base_value is not None:
                ref.setBase(base_value)
            dest_value = self.getElementOptionalStrAttrib(child_element, "DEST")
            if dest_value is not None:
                ref.setDest(dest_value)
            if child_element.text is not None:
                ref.setValue(child_element.text)
            results.append(ref)
        return results

    def getChildElementOptionalRefTypeList(self, element: ET.Element, key: str) -> List[RefType]:
        wrapper = self.find(element, key + "S")
        if wrapper is None:
            return []
        return self.getChildElementRefTypeList(wrapper, key)

    def _getElementOptionalAttribValue(self, element: ET.Element, key: str, attrib_type: Type[_AttribT]) -> Optional[_AttribT]:
        if key not in element.attrib:
            return None
        value = attrib_type()
        cast(Any, value).setValue(element.attrib[key])
        return value

    def getElementOptionalAttrib(self, element: ET.Element, key: str) -> Optional[String]:
        return self._getElementOptionalAttribValue(element, key, String)

    def getElementOptionalStringAttrib(self, element: ET.Element, key: str) -> Optional[String]:
        return self._getElementOptionalAttribValue(element, key, String)

    def getElementOptionalStrAttrib(self, element: ET.Element, key: str) -> Optional[str]:
        return element.attrib.get(key)

    def getElementOptionalBooleanAttrib(self, element: ET.Element, key: str) -> Optional[Boolean]:
        return self._getElementOptionalAttribValue(element, key, Boolean)

    def getElementOptionalIntegerAttrib(self, element: ET.Element, key: str) -> Optional[Integer]:
        return self._getElementOptionalAttribValue(element, key, Integer)

    def getElementOptionalNumericalAttrib(self, element: ET.Element, key: str) -> Optional[Numerical]:
        return self._getElementOptionalAttribValue(element, key, Numerical)

    def getElementOptionalAlignEnumAttrib(self, element: ET.Element, key: str) -> Optional[AlignEnum]:
        return self._getElementOptionalAttribValue(element, key, AlignEnum)

    def getElementOptionalAreaEnumNohrefAttrib(self, element: ET.Element, key: str) -> Optional[AreaEnumNohref]:
        return self._getElementOptionalAttribValue(element, key, AreaEnumNohref)

    def getElementOptionalAreaEnumShapeAttrib(self, element: ET.Element, key: str) -> Optional[AreaEnumShape]:
        return self._getElementOptionalAttribValue(element, key, AreaEnumShape)

    def getElementOptionalBindingTimeEnumAttrib(self, element: ET.Element, key: str) -> Optional[BindingTimeEnum]:
        return self._getElementOptionalAttribValue(element, key, BindingTimeEnum)

    def getElementOptionalChapterEnumBreakAttrib(self, element: ET.Element, key: str) -> Optional[ChapterEnumBreak]:
        return self._getElementOptionalAttribValue(element, key, ChapterEnumBreak)

    def getElementOptionalDateTimeAttrib(self, element: ET.Element, key: str) -> Optional[DateTime]:
        return self._getElementOptionalAttribValue(element, key, DateTime)

    def getElementOptionalEEnumAttrib(self, element: ET.Element, key: str) -> Optional[EEnum]:
        return self._getElementOptionalAttribValue(element, key, EEnum)

    def getElementOptionalEEnumFontAttrib(self, element: ET.Element, key: str) -> Optional[EEnumFont]:
        return self._getElementOptionalAttribValue(element, key, EEnumFont)

    def getElementOptionalFloatEnumAttrib(self, element: ET.Element, key: str) -> Optional[FloatEnum]:
        return self._getElementOptionalAttribValue(element, key, FloatEnum)

    def getElementOptionalFrameEnumAttrib(self, element: ET.Element, key: str) -> Optional[FrameEnum]:
        return self._getElementOptionalAttribValue(element, key, FrameEnum)

    def getElementOptionalGraphicFitEnumAttrib(self, element: ET.Element, key: str) -> Optional[GraphicFitEnum]:
        return self._getElementOptionalAttribValue(element, key, GraphicFitEnum)

    def getElementOptionalGraphicNotationEnumAttrib(self, element: ET.Element, key: str) -> Optional[GraphicNotationEnum]:
        return self._getElementOptionalAttribValue(element, key, GraphicNotationEnum)

    def getElementOptionalIdentifierAttrib(self, element: ET.Element, key: str) -> Optional[Identifier]:
        return self._getElementOptionalAttribValue(element, key, Identifier)

    def getElementOptionalIntervalTypeEnumAttrib(self, element: ET.Element, key: str) -> Optional[IntervalTypeEnum]:
        return self._getElementOptionalAttribValue(element, key, IntervalTypeEnum)

    def getElementOptionalItemLabelPosEnumAttrib(self, element: ET.Element, key: str) -> Optional[ItemLabelPosEnum]:
        return self._getElementOptionalAttribValue(element, key, ItemLabelPosEnum)

    def getElementOptionalKeepWithPreviousEnumAttrib(self, element: ET.Element, key: str) -> Optional[KeepWithPreviousEnum]:
        return self._getElementOptionalAttribValue(element, key, KeepWithPreviousEnum)

    def getElementOptionalListEnumAttrib(self, element: ET.Element, key: str) -> Optional[ListEnum]:
        return self._getElementOptionalAttribValue(element, key, ListEnum)

    def getElementOptionalMimeTypeStringAttrib(self, element: ET.Element, key: str) -> Optional[MimeTypeString]:
        return self._getElementOptionalAttribValue(element, key, MimeTypeString)

    def getElementOptionalNameTokenAttrib(self, element: ET.Element, key: str) -> Optional[NameToken]:
        return self._getElementOptionalAttribValue(element, key, NameToken)

    def getElementOptionalNameTokensAttrib(self, element: ET.Element, key: str) -> Optional[NameTokens]:
        return self._getElementOptionalAttribValue(element, key, NameTokens)

    def getElementOptionalNoteTypeEnumAttrib(self, element: ET.Element, key: str) -> Optional[NoteTypeEnum]:
        return self._getElementOptionalAttribValue(element, key, NoteTypeEnum)

    def getElementOptionalOrientEnumAttrib(self, element: ET.Element, key: str) -> Optional[OrientEnum]:
        return self._getElementOptionalAttribValue(element, key, OrientEnum)

    def getElementOptionalPgwideEnumAttrib(self, element: ET.Element, key: str) -> Optional[PgwideEnum]:
        return self._getElementOptionalAttribValue(element, key, PgwideEnum)

    def getElementOptionalPrimitiveIdentifierAttrib(self, element: ET.Element, key: str) -> Optional[PrimitiveIdentifier]:
        return self._getElementOptionalAttribValue(element, key, PrimitiveIdentifier)

    def getElementOptionalRefAttrib(self, element: ET.Element, key: str) -> Optional[Ref]:
        return self._getElementOptionalAttribValue(element, key, Ref)

    def getElementOptionalResolutionPolicyEnumAttrib(self, element: ET.Element, key: str) -> Optional[ResolutionPolicyEnum]:
        return self._getElementOptionalAttribValue(element, key, ResolutionPolicyEnum)

    def getElementOptionalShowContentEnumAttrib(self, element: ET.Element, key: str) -> Optional[ShowContentEnum]:
        return self._getElementOptionalAttribValue(element, key, ShowContentEnum)

    def getElementOptionalShowResourceAliasNameEnumAttrib(self, element: ET.Element, key: str) -> Optional[ShowResourceAliasNameEnum]:
        return self._getElementOptionalAttribValue(element, key, ShowResourceAliasNameEnum)

    def getElementOptionalShowResourceCategoryEnumAttrib(self, element: ET.Element, key: str) -> Optional[ShowResourceCategoryEnum]:
        return self._getElementOptionalAttribValue(element, key, ShowResourceCategoryEnum)

    def getElementOptionalShowResourceLongNameEnumAttrib(self, element: ET.Element, key: str) -> Optional[ShowResourceLongNameEnum]:
        return self._getElementOptionalAttribValue(element, key, ShowResourceLongNameEnum)

    def getElementOptionalShowResourceNumberEnumAttrib(self, element: ET.Element, key: str) -> Optional[ShowResourceNumberEnum]:
        return self._getElementOptionalAttribValue(element, key, ShowResourceNumberEnum)

    def getElementOptionalShowResourcePageEnumAttrib(self, element: ET.Element, key: str) -> Optional[ShowResourcePageEnum]:
        return self._getElementOptionalAttribValue(element, key, ShowResourcePageEnum)

    def getElementOptionalShowResourceShortNameEnumAttrib(self, element: ET.Element, key: str) -> Optional[ShowResourceShortNameEnum]:
        return self._getElementOptionalAttribValue(element, key, ShowResourceShortNameEnum)

    def getElementOptionalShowResourceTypeEnumAttrib(self, element: ET.Element, key: str) -> Optional[ShowResourceTypeEnum]:
        return self._getElementOptionalAttribValue(element, key, ShowResourceTypeEnum)

    def getElementOptionalShowSeeEnumAttrib(self, element: ET.Element, key: str) -> Optional[ShowSeeEnum]:
        return self._getElementOptionalAttribValue(element, key, ShowSeeEnum)

    def getElementOptionalTableSeparatorStringAttrib(self, element: ET.Element, key: str) -> Optional[TableSeparatorString]:
        return self._getElementOptionalAttribValue(element, key, TableSeparatorString)

    def getElementOptionalValignEnumAttrib(self, element: ET.Element, key: str) -> Optional[ValignEnum]:
        return self._getElementOptionalAttribValue(element, key, ValignEnum)

    def getElementOptionalViewTokensAttrib(self, element: ET.Element, key: str) -> Optional[ViewTokens]:
        return self._getElementOptionalAttribValue(element, key, ViewTokens)

    def getElementOptionalXmlSpaceEnumAttrib(self, element: ET.Element, key: str) -> Optional[XmlSpaceEnum]:
        return self._getElementOptionalAttribValue(element, key, XmlSpaceEnum)

    def readARObject(self, element: ET.Element, ar_object: ARObject):
        checksum = self.getElementOptionalStringAttrib(element, "S")
        if checksum is not None:
            ar_object.setChecksum(checksum)
        timestamp = self.getElementOptionalDateTimeAttrib(element, "T")
        if timestamp is not None:
            ar_object.setTimestamp(timestamp)

    def readARType(self, element: ET.Element, ar_type: ARType):
        # The ARType hierarchy (AUTOSAR primitive types) carries the timestamp as a
        # plain string. Per the XSD (AUTOSAR_00052.xsd, AR-OBJECT attributeGroup)
        # primitives carry only S/T — the uuid attribute lives in the IDENTIFIABLE
        # attributeGroup and is read by readIdentifiable (see the uuid move in
        # docs/plan/sync-todo/Group1.md).
        ar_type.timestamp = self.getElementOptionalStrAttrib(element, "T")

    def getAUTOSARInfo(self, element: ET.Element, document: AUTOSAR):
        key = "{http://www.w3.org/2001/XMLSchema-instance}schemaLocation"
        schema_location = self.getElementOptionalStrAttrib(element, key)
        if schema_location is not None:
            document.setSchemaLocation(schema_location)

        self.logger.debug("schemaLocation %s" % document.schema_location)

    def detectNamespace(self, element: ET.Element):
        """Detect the AUTOSAR namespace of the document from the root element tag.

        Supports the R4.x namespace (http://autosar.org/schema/r4.0) and the
        legacy R3.x namespace (http://autosar.org).
        """
        tag = element.tag
        if isinstance(tag, str) and tag.startswith("{"):
            self.nsmap = {"xmlns": tag[1 : tag.index("}")]}

    def getShortName(self, element: ET.Element) -> str:
        child_element = self.find(element, "SHORT-NAME")
        if child_element is None or child_element.text is None:
            raise ValueError("Short Name is required")
        return child_element.text

    def convert_find_key(self, key: str) -> str:
        keys = key.split("/")
        for idx, item in enumerate(keys):
            if item != "*" and item != ".":
                keys[idx] = "xmlns:%s" % item
        return "/".join(keys)

    def find(self, parent: ET.Element, key: str) -> Optional[ET.Element]:
        return parent.find(self.convert_find_key(key), self.nsmap)

    def findall(self, parent: ET.Element, key: str) -> List[ET.Element]:
        return parent.findall(self.convert_find_key(key), self.nsmap)
