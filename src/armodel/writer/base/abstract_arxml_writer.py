import logging
import re
import xml.etree.ElementTree as ET
from abc import ABC
from typing import Any, Dict, List, Optional, Set, Tuple
from xml.dom import minidom

from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import ModuleConfiguration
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
    Identifier,
    Integer,
    IntervalTypeEnum,
    Ip4AddressString,
    Ip6AddressString,
    MacAddressString,
    McdIdentifier,
    MetaClassName,
    MimeTypeString,
    NameToken,
    NameTokens,
    Numerical,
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


class AbstractARXMLWriter(ABC):
    """
    Abstract base class for ARXML writers providing common XML
    serialization utilities, namespace handling, and error/warning
    management.
    """

    # Legacy R3.x documents use the pre-R4 namespace and different package
    # wrappers (TOP-LEVEL-PACKAGES at root, SUB-PACKAGES inside AR-PACKAGE);
    # set by save() from the document's schema_location.
    _legacy_namespace = False

    def __init__(self, options=None) -> None:
        if type(self) is AbstractARXMLWriter:
            raise TypeError("AbstractARXMLWriter is an abstract class.")

        self.options: Dict[str, Any] = {}
        self.options["warning"] = False
        self.options["unescape_entities"] = False
        self.options["validate"] = True
        self.release: Optional[str] = None
        self.logger = logging.getLogger(__name__)
        self._status_warning_keys: Set[Tuple[str, str]] = set()

        self._processOptions(options=options)

        self.nsmap = {
            "xmlns": "http://autosar.org/schema/r4.0",
        }

    def _processOptions(self, options):
        if options:
            known_options = {"warning", "unescape_entities", "validate"}
            for key in options:
                if key not in known_options:
                    self.logger.warning("Unknown writer option <%s> ignored", key)
            if "warning" in options:
                self.options["warning"] = options["warning"]
            if "unescape_entities" in options:
                self.options["unescape_entities"] = options["unescape_entities"]
            if "validate" in options:
                self.options["validate"] = options["validate"]

    def _raiseError(self, error_msg):
        if self.options["warning"] is True:
            self.logger.error(error_msg)
        else:
            raise ValueError(error_msg)

    def notImplemented(self, error_msg):
        if self.options["warning"] is True:
            self.logger.error(error_msg)
        else:
            raise NotImplementedError(error_msg)

    def _release_label(self) -> str:
        release = getattr(self, "release", None)
        if release:
            return release
        name = type(self).__name__
        if name.startswith("ARXMLWriterR"):
            parts = name[len("ARXMLWriterR") :].split("_")
            if len(parts) == 3:
                return ".".join(parts)
            if len(parts) == 2 and len(parts[0]) == 1:
                return ".".join(parts)
            if len(parts) == 2:
                return "R%s-%s" % (parts[0], parts[1])
        return "unknown"

    def _warn_obsolete_member(self, class_name: str, tag: str) -> None:
        key = (class_name, tag)
        keys = getattr(self, "_status_warning_keys", None)
        if keys is None:
            keys = set()
            self._status_warning_keys = keys
        if key in keys:
            return
        keys.add(key)
        release = self._release_label()
        logger = getattr(self, "logger", logging.getLogger(__name__))
        logger.warning('%s %s has atp.Status="obsolete" in AUTOSAR release %s; writing it', class_name, tag, release)

    def writeModuleConfiguration(self, element: ET.Element, module_configuration: ModuleConfiguration):
        self.notImplemented("Unsupported ModuleConfiguration <%s>" % module_configuration.getShortName())

    def writeARObject(self, element: ET.Element, ar_obj: ARObject):
        """
        Writer for AUTOSAR versions:
          - R2.0 - LAST
        """
        self.setElementOptionalStringAttrib(element, "S", ar_obj.getChecksum())
        self.setElementOptionalDateTimeAttrib(element, "T", ar_obj.getTimestamp())
        # The uuid attribute (Table 4.4) is owned by Identifiable (see
        # Identifiable.py) and is emitted by writeIdentifiable.

    def writeARType(self, element: ET.Element, ar_type: ARType):
        # The ARType hierarchy (AUTOSAR primitive types) carries the timestamp as a
        # plain string. Per the XSD (AUTOSAR_00052.xsd, AR-OBJECT attributeGroup)
        # primitives carry only S/T — the uuid attribute lives in the IDENTIFIABLE
        # attributeGroup and is emitted by writeIdentifiable (see the uuid move in
        # docs/plan/sync-todo/Group1.md).
        self.setElementOptionalStrAttrib(element, "T", ar_type.timestamp)

    def _setElementOptionalAttribValue(self, element: ET.Element, key: str, value: Optional[ARLiteral]):
        if value is None:
            return
        value_text = value.getText()
        if value_text:
            element.attrib[key] = value_text

    def setElementOptionalAttrib(self, element: ET.Element, key: str, value: Optional[String]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalStringAttrib(self, element: ET.Element, key: str, value: Optional[String]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalStrAttrib(self, element: ET.Element, key: str, value: Optional[str]):
        if value:
            element.attrib[key] = value

    def setElementOptionalBooleanAttrib(self, element: ET.Element, key: str, value: Optional[Boolean]):
        if value is not None and value.getValue() is not None:
            self.setElementOptionalStrAttrib(element, key, value.getText())

    def setElementOptionalNumericalAttrib(self, element: ET.Element, key: str, value: Optional[Numerical]):
        if value is not None and value.getValue() is not None:
            self.setElementOptionalStrAttrib(element, key, value.getText())

    def setElementOptionalIntegerAttrib(self, element: ET.Element, key: str, value: Optional[Integer]):
        self.setElementOptionalNumericalAttrib(element, key, value)

    def setElementOptionalAlignEnumAttrib(self, element: ET.Element, key: str, value: Optional[AlignEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalAreaEnumNohrefAttrib(self, element: ET.Element, key: str, value: Optional[AreaEnumNohref]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalAreaEnumShapeAttrib(self, element: ET.Element, key: str, value: Optional[AreaEnumShape]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalBindingTimeEnumAttrib(self, element: ET.Element, key: str, value: Optional[BindingTimeEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalChapterEnumBreakAttrib(self, element: ET.Element, key: str, value: Optional[ChapterEnumBreak]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalDateTimeAttrib(self, element: ET.Element, key: str, value: Optional[DateTime]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalEEnumAttrib(self, element: ET.Element, key: str, value: Optional[EEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalEEnumFontAttrib(self, element: ET.Element, key: str, value: Optional[EEnumFont]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalFloatEnumAttrib(self, element: ET.Element, key: str, value: Optional[FloatEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalFrameEnumAttrib(self, element: ET.Element, key: str, value: Optional[FrameEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalGraphicFitEnumAttrib(self, element: ET.Element, key: str, value: Optional[GraphicFitEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalGraphicNotationEnumAttrib(self, element: ET.Element, key: str, value: Optional[GraphicNotationEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalIdentifierAttrib(self, element: ET.Element, key: str, value: Optional[Identifier]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalIntervalTypeEnumAttrib(self, element: ET.Element, key: str, value: Optional[IntervalTypeEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalItemLabelPosEnumAttrib(self, element: ET.Element, key: str, value: Optional[ItemLabelPosEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalKeepWithPreviousEnumAttrib(self, element: ET.Element, key: str, value: Optional[KeepWithPreviousEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalListEnumAttrib(self, element: ET.Element, key: str, value: Optional[ListEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalMimeTypeStringAttrib(self, element: ET.Element, key: str, value: Optional[MimeTypeString]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalNameTokenAttrib(self, element: ET.Element, key: str, value: Optional[NameToken]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalNameTokensAttrib(self, element: ET.Element, key: str, value: Optional[NameTokens]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalNoteTypeEnumAttrib(self, element: ET.Element, key: str, value: Optional[NoteTypeEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalOrientEnumAttrib(self, element: ET.Element, key: str, value: Optional[OrientEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalPgwideEnumAttrib(self, element: ET.Element, key: str, value: Optional[PgwideEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalPrimitiveIdentifierAttrib(self, element: ET.Element, key: str, value: Optional[PrimitiveIdentifier]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalRefAttrib(self, element: ET.Element, key: str, value: Optional[Ref]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalResolutionPolicyEnumAttrib(self, element: ET.Element, key: str, value: Optional[ResolutionPolicyEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalShowContentEnumAttrib(self, element: ET.Element, key: str, value: Optional[ShowContentEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalShowResourceAliasNameEnumAttrib(self, element: ET.Element, key: str, value: Optional[ShowResourceAliasNameEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalShowResourceCategoryEnumAttrib(self, element: ET.Element, key: str, value: Optional[ShowResourceCategoryEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalShowResourceLongNameEnumAttrib(self, element: ET.Element, key: str, value: Optional[ShowResourceLongNameEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalShowResourceNumberEnumAttrib(self, element: ET.Element, key: str, value: Optional[ShowResourceNumberEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalShowResourcePageEnumAttrib(self, element: ET.Element, key: str, value: Optional[ShowResourcePageEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalShowResourceShortNameEnumAttrib(self, element: ET.Element, key: str, value: Optional[ShowResourceShortNameEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalShowResourceTypeEnumAttrib(self, element: ET.Element, key: str, value: Optional[ShowResourceTypeEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalShowSeeEnumAttrib(self, element: ET.Element, key: str, value: Optional[ShowSeeEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalTableSeparatorStringAttrib(self, element: ET.Element, key: str, value: Optional[TableSeparatorString]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalValignEnumAttrib(self, element: ET.Element, key: str, value: Optional[ValignEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalViewTokensAttrib(self, element: ET.Element, key: str, value: Optional[ViewTokens]):
        self._setElementOptionalAttribValue(element, key, value)

    def setElementOptionalXmlSpaceEnumAttrib(self, element: ET.Element, key: str, value: Optional[XmlSpaceEnum]):
        self._setElementOptionalAttribValue(element, key, value)

    def setChildElementOptionalValue(self, element: ET.Element, key: str, value: str):
        if value is not None:
            child_element = ET.SubElement(element, key)
            child_element.text = value

    def setChildElementOptionalStringValue(self, element: ET.Element, key: str, value: Optional[str]):
        if value is not None:
            child_element = ET.SubElement(element, key)
            child_element.text = value

    def setChildElementOptionalNumericalValue(self, element: ET.Element, key: str, numerical: Optional[Numerical]):
        if numerical is not None:
            child_element = ET.SubElement(element, key)
            self.writeARType(child_element, numerical)
            self.setElementOptionalStrAttrib(child_element, "SHORT-LABEL", numerical.getShortLabel())
            child_element.text = numerical.getText()

    def setChildElementOptionalIntegerValue(self, element: ET.Element, key: str, value: Optional[Numerical]):
        self.setChildElementOptionalNumericalValue(element, key, value)

    def setChildElementOptionalPositiveInteger(self, element: ET.Element, key: str, value: Optional[Numerical]):
        self.setChildElementOptionalNumericalValue(element, key, value)

    def setChildElementOptionalPositiveUnlimitedInteger(self, element: ET.Element, key: str, value: Optional[PositiveUnlimitedInteger]):
        self.setChildElementOptionalNumericalValue(element, key, value)

    def setChildElementOptionalUnlimitedInteger(self, element: ET.Element, key: str, value: Optional[UnlimitedInteger]):
        self.setChildElementOptionalNumericalValue(element, key, value)

    def setChildElementOptionalNameToken(self, element: ET.Element, key: str, value: Optional[NameToken]):
        self.setChildElementOptionalLiteral(element, key, value)

    def setChildElementOptionalNameTokens(self, element: ET.Element, key: str, value: Optional[NameTokens]):
        self.setChildElementOptionalLiteral(element, key, value)

    def setChildElementOptionalRevisionLabelString(self, element: ET.Element, key: str, literal: Optional[RevisionLabelString]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalStrongRevisionLabelString(self, element: ET.Element, key: str, literal: Optional[StrongRevisionLabelString]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalMacAddressString(self, element: ET.Element, key: str, literal: Optional[MacAddressString]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalAxisIndexType(self, element: ET.Element, key: str, value: Optional[AxisIndexType]):
        self.setChildElementOptionalLiteral(element, key, value)

    def setChildElementOptionalAsamRecordLayoutSemantics(self, element: ET.Element, key: str, value: Optional[AsamRecordLayoutSemantics]):
        self.setChildElementOptionalLiteral(element, key, value)

    def setChildElementOptionalCseCodeType(self, element: ET.Element, key: str, literal: Optional[CseCodeType]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalAlignmentType(self, element: ET.Element, key: str, literal: Optional[AlignmentType]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalRegularExpression(self, element: ET.Element, key: str, literal: Optional[RegularExpression]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalCIdentifier(self, element: ET.Element, key: str, literal: Optional[CIdentifier]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalCategoryString(self, element: ET.Element, key: str, literal: Optional[CategoryString]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalMcdIdentifier(self, element: ET.Element, key: str, literal: Optional[McdIdentifier]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalDiagRequirementIdString(self, element: ET.Element, key: str, literal: Optional[DiagRequirementIdString]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalMetaClassName(self, element: ET.Element, key: str, literal: Optional[MetaClassName]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalIp4AddressString(self, element: ET.Element, key: str, literal: Optional[Ip4AddressString]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalIp6AddressString(self, element: ET.Element, key: str, literal: Optional[Ip6AddressString]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalAddress(self, element: ET.Element, key: str, literal: Optional[Address]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalSymbolString(self, element: ET.Element, key: str, value: Optional[SymbolString]) -> ET.Element:
        if value is not None:
            child_element = ET.SubElement(element, key)
            self.writeARType(child_element, value)
            self.setElementOptionalStringAttrib(child_element, "NAME-PATTERN", value.getNamePattern())
            child_element.text = value.getText()
        return element

    def setChildElementOptionalString(self, element: ET.Element, key: str, value: Optional[String]):
        self.setChildElementOptionalLiteral(element, key, value)

    def setChildElementOptionalDateTime(self, element: ET.Element, key: str, literal: Optional[DateTime]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalVerbatimString(self, element: ET.Element, key: str, literal: Optional[VerbatimString]):
        self.setChildElementOptionalLiteral(element, key, literal)

    def setChildElementOptionalRefType(self, parent: ET.Element, child_tag_name: str, ref: Optional[RefType]):
        if ref is not None:
            child_tag = ET.SubElement(parent, child_tag_name)
            self.setElementOptionalStrAttrib(child_tag, "BASE", ref.getBase())
            self.setElementOptionalStrAttrib(child_tag, "DEST", ref.getDest())
            if ref.value is not None:
                child_tag.text = ref.value

    def setChildElementOptionalRefTypeList(self, element: ET.Element, key: str, refs: Optional[List[RefType]]):
        if refs:
            wrapper_tag_element = ET.SubElement(element, key + "S")
            for ref in refs:
                self.setChildElementOptionalRefType(wrapper_tag_element, key, ref)

    def setChildElementOptionalFloatValue(self, element: ET.Element, key: str, value: Optional[Numerical]):
        if value is not None:
            child_element = ET.SubElement(element, key)
            self.writeARType(child_element, value)
            child_element.text = value.getText()

    def setChildElementOptionalTimeValue(self, element: ET.Element, key: str, value: Optional[TimeValue]):
        self.setChildElementOptionalFloatValue(element, key, value)

    def setChildElementOptionalBooleanValue(self, element: ET.Element, key: str, value: Optional[Boolean]) -> ET.Element:
        if value is not None:
            child_element = ET.SubElement(element, key)
            self.writeARType(child_element, value)
            child_element.text = value.getText()
        return element

    def setChildElementOptionalEnumValue(self, element: ET.Element, key: str, value: Optional[ARLiteral]) -> ET.Element:
        return self.setChildElementOptionalLiteral(element, key, value)

    def setChildElementOptionalUriString(self, element: ET.Element, key: str, value: Optional[UriString]):
        if value is not None:
            child_element = ET.SubElement(element, key)
            self.writeARType(child_element, value)
            child_element.text = value.getText()
        return element

    def setChildElementOptionalLiteral(self, element: ET.Element, key: str, value: Optional[ARLiteral]) -> ET.Element:
        if value is not None:
            child_element = ET.SubElement(element, key)
            self.writeARType(child_element, value)
            child_element.text = value.getText()
        return element

    def setChildElementOptionalNumerical(self, element: ET.Element, key: str, value: Optional[Numerical]) -> ET.Element:
        if value is not None:
            child_element = ET.SubElement(element, key)
            self.writeARType(child_element, value)
            child_element.text = value.getText()
        return element

    def setChildElementOptionalIdentifier(self, element: ET.Element, key: str, value: Optional[Identifier]) -> ET.Element:
        if value is not None:
            child_element = ET.SubElement(element, key)
            self.writeARType(child_element, value)
            child_element.text = value.getText()
        return element

    def _unescape_text_entities(self, xml: str) -> str:
        parts: List[str] = []
        index = 0
        length = len(xml)
        while index < length:
            if xml.startswith("<!--", index):
                end = xml.find("-->", index + 4)
                end = length if end == -1 else end + 3
                parts.append(xml[index:end])
                index = end
            elif xml.startswith("<![CDATA[", index):
                end = xml.find("]]>", index + 9)
                end = length if end == -1 else end + 3
                parts.append(xml[index:end])
                index = end
            elif xml[index] == "<":
                quote = None
                cursor = index + 1
                while cursor < length:
                    character = xml[cursor]
                    if quote is not None:
                        if character == quote:
                            quote = None
                    elif character in ("'", '"'):
                        quote = character
                    elif character == ">":
                        cursor += 1
                        break
                    cursor += 1
                parts.append(xml[index:cursor])
                index = cursor
            else:
                end = xml.find("<", index)
                if end == -1:
                    end = length
                text = xml[index:end].replace("&quot;", '"').replace("&apos;", "'")
                parts.append(text)
                index = end
        return "".join(parts)

    def patch_xml(self, xml: str) -> str:
        xml = re.sub(r"\<([\w-]+)\/\>", r"<\1></\1>", xml)

        if self.options.get("unescape_entities", False):
            xml = self._unescape_text_entities(xml)

        return xml

    def saveToFile(self, filename, root: ET.Element):
        xml = ET.tostring(root, encoding="UTF-8", xml_declaration=True, short_empty_elements=False)

        dom = minidom.parseString(xml.decode())
        xml = dom.toprettyxml(indent="  ", encoding="UTF-8")

        text = self.patch_xml(xml.decode())

        with open(filename, "w", encoding="utf-8") as f_out:
            # f_out.write(xml.decode())
            f_out.write(text)
