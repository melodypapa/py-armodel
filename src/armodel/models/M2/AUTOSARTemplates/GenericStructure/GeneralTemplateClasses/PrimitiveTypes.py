"""
This module contains primitive type classes for AUTOSAR models
in the GenericStructure module.
"""

from __future__ import annotations

from abc import ABC
import logging
import re
from typing import Dict, List, Optional, Sequence, Union
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.validation import PrimitivePatternError, get_context, is_warning_mode

_logger = logging.getLogger(__name__)
_PATTERN_CACHE: Dict[str, re.Pattern] = {}


class ARType(ABC):
    """
    Abstract base class for all AUTOSAR types.
    This class provides the basic structure for all AUTOSAR type definitions.
    """

    # ARType method parity checklist:
    # [ ] __init__                     [x] impl  [ ] docstring  [x] test
    # [x] getText                      [x] impl  [x] docstring  [x] test

    def __init__(self) -> None:
        self.timestamp: Optional[str] = None
        self.shortLabel: Optional[str] = None

    def getText(self) -> str:
        """
        Gets the text representation of this type.

        Returns:
            String representation of this type
        """
        return str(self)

    def setShortLabel(self, val: Optional[str]):
        """
        Sets the short label for this type.
        Only sets the value if it is not None.

        Args:
            val: The short label to set

        Returns:
            self for method chaining
        """
        if val is not None:
            self.shortLabel = val
        return self

    def getShortLabel(self) -> Optional[str]:
        """
        Gets the short label of this type.

        Returns:
            The short label, or None if not set
        """
        return self.shortLabel


class ARLiteral(ARType):
    """
    Base class for literal AUTOSAR types.
    This class provides functionality for literal values in AUTOSAR models.
    """

    # ARLiteral method parity checklist:
    # [ ] __init__                     [x] impl  [ ] docstring  [x] test
    # [ ] value                        [x] impl  [x] docstring  [ ] test
    # [ ] value                        [x] impl  [x] docstring  [ ] test
    # [ ] __str__                      [x] impl  [x] docstring  [ ] test
    # [ ] upper                        [x] impl  [x] docstring  [ ] test
    # [ ] getValue                     [x] impl  [x] docstring  [ ] test
    # [ ] setValue                     [x] impl  [x] docstring  [ ] test

    PATTERN: Optional[str] = None

    def __init__(self) -> None:
        super().__init__()

        self._value: Optional[str] = None

    def checkValue(self, val: Optional[str]) -> None:
        """Raises PrimitivePatternError if val violates the class PATTERN; logs a warning instead when warning mode is active."""
        if self.PATTERN is None or not isinstance(val, str) or val == "":
            return
        compiled = _PATTERN_CACHE.get(self.PATTERN)
        if compiled is None:
            compiled = re.compile(self.PATTERN)
            _PATTERN_CACHE[self.PATTERN] = compiled
        if compiled.fullmatch(val) is None:
            if is_warning_mode():
                context = get_context()
                if context is not None:
                    _logger.warning('<%s> value "%s" does not match pattern "%s" (%s)', context, val, self.PATTERN, type(self).__name__)
                else:
                    _logger.warning('value "%s" does not match pattern "%s" (%s)', val, self.PATTERN, type(self).__name__)
                return
            raise PrimitivePatternError(type(self).__name__, val, self.PATTERN)

    @property
    def value(self) -> str:
        """str: The literal value (empty string if unset)."""
        if self._value is None:
            return ""
        return self._value

    @value.setter
    def value(self, val: str):
        if not isinstance(val, str):
            raise ValueError("Unsupported Type <%s>" % type(val))
        self.checkValue(val)
        self._value = val

    def __str__(self) -> str:
        return self.value

    def upper(self) -> str:
        """
        Gets the uppercase representation of this literal.

        Returns:
            Uppercase string representation
        """
        return self.value.upper()

    def getValue(self) -> str:
        """Gets the literal value (empty string if unset)."""
        return self.value

    def setValue(self, val: Optional[str]):
        """Sets the literal value if val is not None; returns self for chaining."""
        if val is not None:
            self.value = val
        return self


class Numerical(ARType):
    """
    This primitive specifies a numerical value. It can be denoted in different formats such as Decimal, Octal, Hexadecimal, Float. See the xsd pattern for details. The value can be expressed in octal, hexadecimal, binary representation. Negative numbers can only be expressed in decimal or float notation.

    Tags:
        * xml.xsd.customType=NUMERICAL-VALUE
        * xml.xsd.pattern=(0[xX][0-9a-fA-F]+)|(0[0-7]+)|(0[bB][0-1]+)|(([+\\-]?[1-9][0-9]+(\\.[0-9]+)?|[+\\-]?[0-9](\\.[0-9]+)?)([eE]([+\\-]?)[0-9]+)?)|\\.0|INF|-INF|NaN
        * xml.xsd.type=string
    """

    # Numerical method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.58, p.457
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer
    # (ARNumerical merged into Numerical (2026-09-27); base of Float, PositiveInteger, Integer.
    #  Derives from ARType, not ARLiteral: numeric value domain, while ARLiteral is str-only.)
    # [ ] getValue     [x] impl  [x] docstring  [ ] test  [—] reader  [—] writer
    # [ ] setValue     [x] impl  [x] docstring  [ ] test  [—] reader  [—] writer

    def __init__(self) -> None:
        super().__init__()

        self._text: Optional[str] = None
        self._value: Optional[float] = None

    def _convertStringToNumberValue(self, value: str) -> Union[int, float]:
        """
        Converts a string value to a numerical value.

        Args:
            value: The string value to convert

        Returns:
            The converted numerical value

        Raises:
            ValueError: If the value cannot be converted to a numerical type
        """
        try:
            if value == "true":
                return 1
            elif value == "false":
                return 0
            else:
                m = re.match(r"0x([0-9a-f]+)", value, re.I)
                if m:
                    return int(m.group(1), 16)
                m = re.match(r"0b([\d]+)", value, re.I)
                if m:
                    return int(m.group(1), 2)
                m = re.match(r"^[-+]?(\d+(\.\d*)?|\.\d+)([eE][-+]?\d+)?$", value)
                if m:
                    return float(value)
                return int(value)
        except:  # noqa E722
            raise ValueError("Invalid Numerical Type <%s>" % value)

    @property
    def value(self) -> Optional[float]:
        """Optional[float]: The numerical value."""
        return self._value

    @value.setter
    def value(self, val: Union[int, float, str]):
        if isinstance(val, int):
            self._value = val
        elif isinstance(val, float):
            self._value = val
        elif isinstance(val, str):
            self._text = val
            self._value = self._convertStringToNumberValue(val)
        else:
            raise ValueError("Unsupported Type <%s>", type(val))

    def __str__(self) -> str:
        if self._text is not None:
            return self._text
        else:
            return str(self._value)

    def getValue(self) -> Optional[float]:
        """Gets the numerical value, or None if not set."""
        return self._value

    def setValue(self, val: Optional[Union[int, float, str]]):
        """Sets the numerical value if val is not None; returns self for chaining."""
        if val is not None:
            self.value = val
        return self


class Float(Numerical):
    """
    An instance of Float is an element from the set of real numbers.

    Tags:
        * xml.xsd.customType=FLOAT
        * xml.xsd.type=double
    """

    # Float method parity checklist:
    # [ ] value                        [x] impl  [x] docstring  [ ] test
    # (_text/_convertStringToNumberValue/__str__/getValue/setValue inherited from Numerical)

    @property
    def value(self) -> Optional[float]:
        """Optional[float]: The floating-point value."""
        return self._value

    @value.setter
    def value(self, val: Union[int, float, str]):
        if isinstance(val, int):
            self._value = val * 1.0
        elif isinstance(val, float):
            self._value = val
        elif isinstance(val, str):
            self._text = val
            self._value = self._convertStringToNumberValue(val)
        else:
            raise ValueError("Unsupported Type <%s>", type(val))


class TimeValue(Float):
    """
    This primitive type is taken for expressing time values. The numerical value is supposed to be interpreted in the physical unit second.

    Tags:
        * xml.xsd.customType=TIME-VALUE
        * xml.xsd.type=double
    """

    # TimeValue method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.66, p.174
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no own XML element) — value form serialized on consuming elements via the shared leaf helpers setChildElementOptionalTimeValue/getChildElementOptionalTimeValue (ExecutableEntity.minimumStartInterval, BswTimingEvent.period, ReceptionComSpecProps.timeout, NvBlockNeeds.cyclicWritingPeriod); round-trip: tests/test_armodel/writer/test_reception_com_spec_props.py::TestReceptionPropsRoundTrip (R23-11)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class AREnum(ARLiteral):
    """
    Base class for enumeration AUTOSAR types.
    This class provides functionality for enumeration values in AUTOSAR models.
    """

    # AREnum method parity checklist:
    # Spec: AUTOSAR_00052.xsd (base for all `--SIMPLE` enumeration types; no Class/Enumeration table in the R4.3.1/R23-11 corpora)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] value        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] value        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getEnumValues [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setEnumValues [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] validateEnumValue [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # (setValue is inherited from ARLiteral; it delegates to the validated value setter)

    def __init__(self, enum_values: Sequence[str]):
        super().__init__()

        self.enumValues: Sequence[str] = enum_values

    @property
    def value(self) -> str:
        """str: The enumeration value (empty string if unset)."""
        return ARLiteral.value.fget(self)

    @value.setter
    def value(self, val: str):
        """
        Sets the enumeration value; rejects values that are not part of the enumeration.
        ``setValue(None)`` keeps the previous value; an empty string is not a valid
        enumeration value.

        Args:
            val: The value to set

        Raises:
            ValueError: If val is not one of the enumeration values
        """
        if not isinstance(val, str):
            raise ValueError("Unsupported Type <%s>" % type(val))
        if not self.validateEnumValue(val):
            raise ValueError("Invalid value <%s> for enumeration <%s>; expected one of %s" % (val, type(self).__name__, list(self.enumValues)))
        ARLiteral.value.fset(self, val)

    def getEnumValues(self) -> Sequence[str]:
        """
        Gets the list of possible enum values.

        Returns:
            List of possible enum values
        """
        return self.enumValues

    def setEnumValues(self, values: List[str]):
        """
        Sets the list of possible enum values.

        Args:
            values: The list of possible enum values to set

        Returns:
            self for method chaining
        """
        self.enumValues = values
        return self

    def validateEnumValue(self, value: str) -> bool:
        """
        Validates if the provided value is one of the allowed enum values.

        Args:
            value: The value to validate

        Returns:
            True if the value is valid, False otherwise
        """
        if value in self.enumValues:
            return True
        return False


class String(ARLiteral):
    """
    This represents a String in which white-space shall be normalized before processing. For example: in order to compare two Strings: • leading and trailing white-space needs to be removed • consecutive white-space (blank, cr, lf, tab) needs to be replaced by one blank.

    Tags:
        * xml.xsd.customType=STRING
        * xml.xsd.type=string
    """

    # String method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.63, p.113
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer

    def __init__(self):
        super().__init__()


class UriString(ARLiteral):
    """
    A Uniform Resource Identifier (URI), is a compact string of characters used to identify or name a resource.

    Tags:
        * xml.xsd.customType=URI-STRING
        * xml.xsd.type=string
    """

    # UriString method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.66, p.114
    # Spec verified: R23-11 (2026-10-15, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class AlignmentType(ARLiteral):
    """
    This primitive represents the alignment of objects within a memory section. The value is in number of bits or UNKNOWN (deprecated), 8 , 16, 32, 64 UNSPECIFIED, BOOLEAN, or PTR. Typical values for numbers are 8, 16, 32, 64.

    Tags:
        * xml.xsd.customType=ALIGNMENT-TYPE
        * xml.xsd.pattern=[1-9][0-9]*|0[xX][0-9a-fA-F]*|0[bB] [0-1]+|0[0-7]*|UNSPECIFIED|UNKNOWN|BOOLEAN|PTR
        * xml.xsd.type=string
    """

    # AlignmentType method parity checklist:
    # Spec: AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate.pdf, Table 8.3, p.144
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"[1-9][0-9]*|0[xX][0-9a-fA-F]*|0[bB][0-1]+|0[0-7]*|UNSPECIFIED|UNKNOWN|BOOLEAN|PTR"

    def __init__(self):
        super().__init__()


class SectionInitializationPolicyType(ARLiteral):
    """
    SectionInitializationPolicyType describes the intended initialization of MemorySections. The following values are standardized in AUTOSAR Methodology:
    • INIT : To be used for (explicitly or not explicitly) initialized variables.
    • CLEARED : To be used for not explicitly initialized variables.
    • POWER-ON-CLEARED : To be used for variables that are not explicitly initialized (cleared) during normal start-up. Instead these are cleared only after power on reset.
    Please note that the values are defined similar to the representation of enumeration types in the XML schema to ensure backward compatibility.

    Tags
        * xml.xsd.customType=SECTION-INITIALIZATION-POLICY-TYPE
        * xml.xsd.type=NMTOKEN
    """

    # SectionInitializationPolicyType method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.93, p.417
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # To be used for (explicitly or not explicitly) initialized variables.
    INIT = "INIT"

    # To be used for not explicitly initialized variables.
    CLEARED = "CLEARED"

    # To be used for variables that are not explicitly initialized (cleared) during normal start-up. Instead these are cleared only after power on reset.
    POWER_ON_CLEARED = "POWER-ON-CLEARED"

    def __init__(self):
        super().__init__()


class CseCodeType(ARLiteral):
    """
    This primitive represents an ASAM CSE (Codes for Scaling Units) based on the
    definition in the ASAM-MCD-2MC-ASAP2 specification. The particular semantics
    is specified in [TPS_GST_00354].

    Tags:
        * xml.xsd.customType=CSE-CODE-TYPE-STRING
        * xml.xsd.type=unsignedInt
    """

    # CseCodeType method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.75, p.165
    # Spec verified: R23-11 (2026-10-17, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class DisplayFormatString(ARLiteral):
    """
    This is a display format specifier for the display of values e.g. in documents or in measurement and calibration systems. The display format specifier is a subset of the ANSI C printf specifiers with the following form: %[flags] [width] [.prec] type character.

    Tags:
        * xml.xsd.customType=DISPLAY-FORMAT-STRING
        * xml.xsd.type=string
    """

    # DisplayFormatString method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.42, p.334
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer

    PATTERN = r"%[ \-+#]?[0-9]*(\.[0-9]+)?[bBdiouxXfeEgGcs]"

    def __init__(self):
        super().__init__()


class NativeDeclarationString(ARLiteral):
    """
    This string contains a native data declaration of a data type in a programming language. It is basically a string, but white-space shall be preserved.

    Tags:
        * xml.xsd.customType=NATIVE-DECLARATION-STRING
        * xml.xsd.type=string
        * xml.xsd.whiteSpace=preserve
    """

    # NativeDeclarationString method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.40, p.333
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer

    def __init__(self):
        super().__init__()


class BaseTypeEncodingString(ARLiteral):
    """
    This is the string denotion of a BaseType encoding. It may be refined by specific use-cases. Tags: xml.xsd.customType=BASE-TYPE-ENCODING-STRING xml.xsd.type=string

    Tags:
        * xml.xsd.customType=BASE-TYPE-ENCODING-STRING
        * xml.xsd.type=string
    """

    # BaseTypeEncodingString method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.25, p.291
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer

    def __init__(self):
        super().__init__()


class PrimitiveIdentifier(ARLiteral):
    """
    This meta-class has the ability to contain a string. Please note that this meta-class has only been introduced to fix an issue with the generation of attributes on primitives in context with [TPS_XMLSPR_00024].

    Tags:
        * xml.xsd.customType=PRIMITIVE-IDENTIFIER
        * xml.xsd.maxLength=128
        * xml.xsd.pattern= ``[a-zA-Z][a-zA-Z0-9]([a-zA-Z0-9]|_[a-zA-Z0-9])*_?``
        * xml.xsd.type=string
    """

    # PrimitiveIdentifier method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.58, p.112
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer

    PATTERN = r"[a-zA-Z]([a-zA-Z0-9]|_[a-zA-Z0-9])*_?"

    def __init__(self):
        super().__init__()


class ReferrableSubtypesEnum(ARLiteral):
    """
    This primitive is a proxy for an enum generated by the MMT. It allows to refer to any subclass of Referrable. Due to technical reasons the possible values are not shown in this class table.

    Tags:
        * xml.mds.type=REFERRABLE-SUBTYPES-ENUM
        * xml.xsd.type=string
    """

    # ReferrableSubtypesEnum method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.15, p.73
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class PositiveInteger(Numerical):
    """
    This is a positive integer which can be denoted in decimal, binary, octal and hexadecimal. The value is between 0 and 4294967295.

    Tags:
        * xml.xsd.customType=POSITIVE-INTEGER
        * xml.xsd.pattern=0|[\\+]?[1-9][0-9]*|0[xX][0-9a-fA-F]+|0[bB][0-1]+|0[0-7]+
        * xml.xsd.type=string
    """

    # PositiveInteger method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.64, p.459
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer
    # [ ] value                        [x] impl  [x] docstring  [ ] test  [—] reader  [—] writer
    # (_text/_convertStringToNumberValue/__str__/getValue/setValue inherited from Numerical)

    def __init__(self) -> None:
        super().__init__()

    @property
    def value(self) -> Optional[int]:
        """Optional[int]: The positive integer value."""
        return None if self._value is None else int(self._value)

    @value.setter
    def value(self, val: Union[int, float, str]):
        if isinstance(val, int):
            if val < 0:
                raise ValueError("Invalid Positive Integer <%s>" % val)
            self._value = val
        elif isinstance(val, str):
            converted = self._convertStringToNumberValue(val)
            if converted != int(converted):
                raise ValueError("Invalid Positive Integer <%s>" % val)
            self._text = val
            self._value = int(converted)
        else:
            raise ValueError("Unsupported Type <%s>", type(val))


class Boolean(ARType):
    """
    A Boolean value denotes a logical condition that is either 'true' or 'false'. It can be one of "0", "1", "true",
    "false"

    Tags:
        * xml.xsd.customType=BOOLEAN
        * xml.xsd.pattern=0|1|true|false
        * xml.xsd.type=string
    """

    # Boolean method parity checklist:
    # [x] __init__                     [x] impl  [x] docstring  [x] test
    # [x] _convertNumberToBoolean      [x] impl  [x] docstring  [x] test
    # [x] _convertStringToBoolean      [x] impl  [x] docstring  [x] test
    # [ ] value                        [x] impl  [x] docstring  [ ] test
    # [ ] __str__                      [x] impl  [ ] docstring  [ ] test
    # [ ] getValue                     [x] impl  [x] docstring  [ ] test
    # [ ] setValue                     [x] impl  [x] docstring  [ ] test

    def __init__(self) -> None:
        super().__init__()

        self._text: Optional[str] = None
        self._value: Optional[bool] = None

    def _convertNumberToBoolean(self, value: int) -> bool:
        """
        Converts a numerical value to a boolean value.

        Args:
            value: The numerical value to convert

        Returns:
            Boolean representation of the value
        """
        if value == 0:
            return False
        return True

    def _convertStringToBoolean(self, value: str) -> bool:
        """
        Converts a string value to a boolean value.

        Args:
            value: The string value to convert

        Returns:
            Boolean representation of the value
        """
        value = value.lower()
        if value == "true" or value == "1":
            return True
        elif value == "false" or value == "0":
            return False
        else:
            return self._convertNumberToBoolean(int(value))

    @property
    def value(self) -> Optional[bool]:
        """Optional[bool]: The boolean value."""
        return self._value

    @value.setter
    def value(self, val: Optional[Union[bool, int, str]]):
        if isinstance(val, bool):
            self._value = val
        elif isinstance(val, int):
            self._value = self._convertNumberToBoolean(val)
            self._text = str(val)
        elif isinstance(val, str):
            self._value = self._convertStringToBoolean(val.strip())
            self._text = val.strip()
        else:
            raise ValueError("Unsupported Type <%s>", type(val))

    def __str__(self) -> str:
        if self._text is not None:
            return self._text
        else:
            if self._value:
                return "true"
            else:
                return "false"

    def getValue(self) -> Optional[bool]:
        """Gets the boolean value, or None if not set."""
        return self._value

    def setValue(self, val: Optional[Union[bool, int, str]]):
        """Sets the boolean value (bool, 0/1, "true"/"false" are converted) if val is not None; returns self for chaining."""
        if val is not None:
            self.value = val
        return self


class NameToken(ARLiteral):
    """
    This is an identifier as used in xml, e.g. xml-names. Typical usages are, for example, the names of type
    emitters, protocols, or profiles. For details see NMTOKEN definition on the W3C website
    (https://www.w3.org/TR/xml/#NT-Nmtoken).

    Note: Although NameToken supports a wide range of characters, the actually allowed patterns for a
    certain attribute typed by NameToken may be further restricted by the specification of that attribute.

    Tags:
        * xml.xsd.customType=NMTOKEN-STRING
        * xml.xsd.type=NMTOKEN
    """

    # NameToken method parity checklist:
    # [ ] __init__                     [x] impl  [ ] docstring  [x] test

    def __init__(self):
        super().__init__()


class PositiveUnlimitedInteger(PositiveInteger):
    r"""
    This is a positive unlimited integer which can be denoted in decimal, binary, octal and hexadecimal.

    Tags:
        * xml.xsd.customType=POSITIVE-UNLIMITED-INTEGER
        * xml.xsd.pattern=0|[\+]?[1-9][0-9]*|0[xX][0-9a-fA-F]+|0[bB][0-1]+|0[0-7]+
        * xml.xsd.type=string
    """

    # PositiveUnlimitedInteger method parity checklist:
    # (no methods)


class Integer(Numerical):
    r"""
    An instance of Integer is an element in the set of integer numbers ( ..., -2, -1, 0, 1, 2, ...).
    The value can be expressed in decimal, octal, hexadecimal and binary representation. Negative numbers
    can only be expressed in decimal notation
    Range is from -2147483648 and 2147483647.

    Tags:
        * xml.xsd.customType=INTEGER
        * xml.xsd.pattern=0|[\+\-]?[1-9][0-9]*|0[xX][0-9a-fA-F]+|0[bB][0-1]+|0[0-7]+
        * xml.xsd.type=string
    """

    # Integer method parity checklist:
    # [ ] __init__                     [x] impl  [ ] docstring  [ ] test
    # (_text/_convertStringToNumberValue/value/__str__ inherited from Numerical)

    def __init__(self):
        super().__init__()


class UnlimitedInteger(Integer):
    r"""
    An instance of UnlimitedInteger is an element in the set of integer numbers ( ..., -2, -1, 0, 1, 2, ...).
    The range is limited by constraint 2534.
    The value can be expressed in decimal, octal, hexadecimal and binary representation. Negative numbers
    can only be expressed in decimal notation.

    Tags:
        * xml.xsd.customType=UNLIMITED-INTEGER
        * xml.xsd.pattern=0|[\+\-]?[1-9][0-9]*|0[xX][0-9a-fA-F]+|0[bB][0-1]+|0[0-7]+
        * xml.xsd.type=string
    """

    # UnlimitedInteger method parity checklist:
    # [ ] __init__                     [x] impl  [ ] docstring  [ ] test

    def __init__(self):
        super().__init__()


class Identifier(ARLiteral):
    """
    An Identifier is a string with a number of constraints on its appearance, satisfying the requirements typical programming languages define for their Identifiers. This datatype represents a string, that can be used as a c-Identifier. It shall start with a letter, may consist of letters, digits and underscores.

    Tags:

    * xml.xsd.customType=IDENTIFIER
    * xml.xsd.maxLength=128
    * xml.xsd.pattern=[a-zA-Z][a-zA-Z0-9_]*
    * xml.xsd.type=string
    """

    # Identifier method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.5, p.61
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBlueprintValue   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setBlueprintValue   [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getNamePattern      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setNamePattern      [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"[a-zA-Z][a-zA-Z0-9_]*"

    def __init__(self):
        super().__init__()

        # This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: atp.Status=draft xml.attribute=true
        self.blueprintValue: Optional[String] = None

        # This attribute represents a pattern which shall be used to define the value of the identifier if the identifier in question is part of a blueprint. For more details refer to TPS_StandardizationTemplate. Tags: xml.attribute=true
        self.namePattern: Optional[String] = None

    def getBlueprintValue(self) -> Optional[String]:
        """
        This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: atp.Status=draft xml.attribute=true

        Returns:
            The blueprint value, or None if not set
        """
        return self.blueprintValue

    def setBlueprintValue(self, value: Optional[String]) -> Identifier:
        """
        This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: atp.Status=draft xml.attribute=true

        A None value is a no-op and does not overwrite an existing blueprintValue.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.blueprintValue = value
        return self

    def getNamePattern(self) -> Optional[String]:
        """
        This attribute represents a pattern which shall be used to define the value of the identifier if the identifier in question is part of a blueprint. For more details refer to TPS_StandardizationTemplate. Tags: xml.attribute=true

        Returns:
            The name pattern, or None if not set
        """
        return self.namePattern

    def setNamePattern(self, value: Optional[String]) -> Identifier:
        """
        This attribute represents a pattern which shall be used to define the value of the identifier if the identifier in question is part of a blueprint. For more details refer to TPS_StandardizationTemplate. Tags: xml.attribute=true

        A None value is a no-op and does not overwrite an existing namePattern.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.namePattern = value
        return self


class CIdentifier(ARLiteral):
    """
    This datatype represents a string, that follows the rules of C-identifiers.

    Tags:

    * xml.xsd.customType=C-IDENTIFIER
    * xml.xsd.pattern= ``[a-zA-Z_][a-zA-Z0-9_]*``
    * xml.xsd.type=string
    """

    # CIdentifier method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.45, p.108
    # Spec verified: R23-11 (2026-10-12, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBlueprintValue        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setBlueprintValue        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getNamePattern           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setNamePattern           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"[a-zA-Z_][a-zA-Z0-9_]*"

    def __init__(self):
        super().__init__()

        # This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: atp.Status=draft xml.attribute=true
        self.blueprintValue: Optional[String] = None

        # This attribute represents a pattern which shall be used to define the value of the identifier if the CIdentifier in question is part of a blueprint. For more details refer to TPS_StandardizationTemplate. Tags: xml.attribute=true
        self.namePattern: Optional[String] = None

    def getBlueprintValue(self) -> Optional[String]:
        """
        This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: atp.Status=draft xml.attribute=true
        """
        return self.blueprintValue

    def setBlueprintValue(self, value: Optional[String]) -> CIdentifier:
        """
        This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: atp.Status=draft xml.attribute=true

        A None value is a no-op and does not overwrite an existing blueprintValue.
        """
        if value is not None:
            self.blueprintValue = value
        return self

    def getNamePattern(self) -> Optional[String]:
        """
        This attribute represents a pattern which shall be used to define the value of the identifier if the CIdentifier in question is part of a blueprint. For more details refer to TPS_StandardizationTemplate. Tags: xml.attribute=true
        """
        return self.namePattern

    def setNamePattern(self, value: Optional[String]) -> CIdentifier:
        """
        This attribute represents a pattern which shall be used to define the value of the identifier if the CIdentifier in question is part of a blueprint. For more details refer to TPS_StandardizationTemplate. Tags: xml.attribute=true

        A None value is a no-op and does not overwrite an existing namePattern.
        """
        if value is not None:
            self.namePattern = value
        return self


class RevisionLabelString(ARLiteral):
    r"""
    This primitive represents an internal AUTOSAR revision label which identifies an engineering object. It
    represents a pattern which

    * supports three integers representing from left to right MajorVersion, MinorVersion, PatchVersion.
    * may add an application specific suffix separated by one of ".", "_", ";".

    Legal patterns are for example:

    * 4.0.0
    * 4.0.0.1234565
    * 4.0.0_vendor specific;13
    * 4.0.0;12

    Tags:

    * xml.xsd.customType=REVISION-LABEL-STRING
    * xml.xsd.pattern=[0-9]+\.[0-9]+\.[0-9]+([\._;].*)?
    * xml.xsd.type=string
    """

    # RevisionLabelString method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.61, p.113
    # Spec verified: R23-11 (2026-10-14, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"[0-9]+\.[0-9]+\.[0-9]+([\._;].*)?"

    def __init__(self):
        super().__init__()


class IntervalTypeEnum(AREnum):
    """
    This enumerator specifies the type of an interval.
    """

    # IntervalTypeEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.88, p.409
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on Limit.intervalType, LimitValueVariationPoint.intervalType;
    # the XSD wire tokens (AR:INTERVAL-TYPE-ENUM--SIMPLE: CLOSED|INFINITE|OPEN — INFINITE carries
    # atp.Status="removed" in the XSD and is absent from the Table 5.88 Literal rows, so not modeled)
    # are validated by IntervalTypeEnum.setValue (round-trip pinned on Limit)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The area is limited by the value given. The value itself is included. Tags: atp.EnumerationLiteralIndex=0
    CLOSED = "CLOSED"

    # The area is limited by the value given. The value itself is not included. Tags: atp.EnumerationLiteralIndex=2
    OPEN = "OPEN"

    def __init__(self):
        super().__init__(
            [
                IntervalTypeEnum.CLOSED,
                IntervalTypeEnum.OPEN,
            ]
        )


class Limit(ARLiteral):
    """
    This class represents the ability to express a numerical limit. Note that this is in fact a NumericalVariation Point but has the additional attribute intervalType.

    Tags:
        * xml.xsd.customType=LIMIT-VALUE
        * xml.xsd.pattern=(0[xX][0-9a-fA-F]+)|(0[0-7]+)|(0[bB][0-1]+)|(([+\\-]?[1-9][0-9]+(\\.[0-9]+)?|[+\\-]?[0-9](\\.[0-9]+)?)([eE]([+\\-]?)[0-9]+)?)|\\.0|INF|-INF|NaN
        * xml.xsd.type=string
    """

    # Limit method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.86, p.408
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getIntervalType   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIntervalType   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # value (the limit content) rides ARLiteral/ARType — no spec row (primitive content);
    # the class serializes on the consuming element (LOWER-LIMIT, UPPER-LIMIT, ...) via the shared
    # parser getChildLimitElement / writer setChildLimitElement helpers (abstract_arxml_parser.py /
    # arxml_writer.py); reader [x] = getChildLimitElement calls setIntervalType, writer [x] =
    # setChildLimitElement reads getIntervalType

    def __init__(self):
        super().__init__()

        # This specifies the type of the interval. If the attribute is missing the interval shall be considered as "CLOSED". Tags: xml.attribute=true
        self.intervalType: Optional[IntervalTypeEnum] = None

    def getIntervalType(self) -> Optional[IntervalTypeEnum]:
        """
        This specifies the type of the interval. If the attribute is missing the interval shall be considered as "CLOSED".

        Returns:
            The interval type, or None if not set
        """
        return self.intervalType

    def setIntervalType(self, value: Optional[IntervalTypeEnum]) -> Limit:
        """
        This specifies the type of the interval. If the attribute is missing the interval shall be considered as "CLOSED".

        A None value is a no-op and does not overwrite an existing intervalType.

        Returns:
            self for method chaining
        """
        if value is not None:
            self.intervalType = value
        return self


class Ref(ARLiteral):
    """
    This primitive denotes a name based reference. For detailed syntax see the xsd.pattern. • first slash (relative or absolute reference) [optional] • Identifier [required] • a sequence of slashes and Identifiers [optional] This primitive is used by the meta-model tools to create the references.

    Tags:
        * xml.xsd.customType=REF
        * xml.xsd.pattern=/?[a-zA-Z][a-zA-Z0-9_]{0,127}(/[a-zA-Z][a-zA-Z0-9_]{0,127})*
        * xml.xsd.type=string
    """

    # Ref method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.35, p.318
    # Spec verified: R23-11 (2026-09-27, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBase            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setBase            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBlueprintValue  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setBlueprintValue  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getIndex           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] setIndex           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # value (the reference path) rides ARLiteral/ARType — no spec row (primitive content);
    # base/blueprintValue/index serialize on AR:REF element content only (XSD attributeGroup REF, AUTOSAR_00052.xsd L96322);
    # the sole src consumer of this class is AbstractEnumerationValueVariationPoint.enumTableRef, typed AR:REF--SIMPLE
    # (value-only, AUTOSAR_00052.xsd L96364) → no reader/writer carrier exists yet.

    PATTERN = r"/?[a-zA-Z][a-zA-Z0-9_]{0,127}(/[a-zA-Z][a-zA-Z0-9_]{0,127})*"

    def __init__(self):
        super().__init__()

        # This attribute reflects the base to be used for this reference. Tags: xml.attribute=true
        self.base: Optional[Identifier] = None

        # This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: atp.Status=draft xml.attribute=true Tags: atp.Status=draft xml.attribute=true
        self.blueprintValue: Optional[String] = None

        # This attribute supports the use case to point on specific elements in an array. This is in particular required if arrays are used to implement particular data objects. The counting of array indices starts with the value 0, i.e. the index of the first array element is 0. Tags: xml.attribute=true
        self.index: Optional[PositiveInteger] = None

    def getBase(self) -> Optional[Identifier]:
        """This attribute reflects the base to be used for this reference."""
        return self.base

    def setBase(self, value: Optional[Identifier]) -> Ref:
        """This attribute reflects the base to be used for this reference. A None value is a no-op and does not overwrite an existing base."""
        if value is not None:
            self.base = value
        return self

    def getBlueprintValue(self) -> Optional[String]:
        """This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: atp.Status=draft xml.attribute=true"""
        return self.blueprintValue

    def setBlueprintValue(self, value: Optional[String]) -> Ref:
        """This represents a description that documents how the value shall be defined when deriving objects from the blueprint. Tags: atp.Status=draft xml.attribute=true A None value is a no-op and does not overwrite an existing blueprintValue."""
        if value is not None:
            self.blueprintValue = value
        return self

    def getIndex(self) -> Optional[PositiveInteger]:
        """This attribute supports the use case to point on specific elements in an array. This is in particular required if arrays are used to implement particular data objects. The counting of array indices starts with the value 0, i.e. the index of the first array element is 0."""
        return self.index

    def setIndex(self, value: Optional[PositiveInteger]) -> Ref:
        """This attribute supports the use case to point on specific elements in an array. This is in particular required if arrays are used to implement particular data objects. The counting of array indices starts with the value 0, i.e. the index of the first array element is 0. A None value is a no-op and does not overwrite an existing index."""
        if value is not None:
            self.index = value
        return self


class RefType(ARObject):
    """
    Represents a reference type in AUTOSAR models.
    This class defines references with base, destination and value properties.
    """

    # RefType method parity checklist:
    # [ ] __init__                     [x] impl  [ ] docstring  [x] test
    # [ ] getBase                      [x] impl  [x] docstring  [ ] test
    # [ ] setBase                      [x] impl  [x] docstring  [ ] test
    # [ ] getDest                      [x] impl  [x] docstring  [ ] test
    # [ ] setDest                      [x] impl  [x] docstring  [ ] test
    # [ ] getValue                     [x] impl  [x] docstring  [ ] test
    # [ ] setValue                     [x] impl  [x] docstring  [ ] test
    # [x] getShortValue                [x] impl  [x] docstring  [x] test

    def __init__(self):
        super().__init__()

        self.base: Optional[str] = None
        self.dest: Optional[str] = None
        self.value: Optional[str] = None

    def getBase(self) -> Optional[str]:
        """
        Gets the base of this reference type.

        Returns:
            The base string, or None if not set
        """
        return self.base

    def setBase(self, value: str):
        """
        Sets the base of this reference type.

        Args:
            value: The base to set

        Returns:
            self for method chaining
        """
        self.base = value
        return self

    def getDest(self) -> Optional[str]:
        """
        Gets the destination of this reference type.

        Returns:
            The destination string, or None if not set
        """
        return self.dest

    def setDest(self, value: str):
        """
        Sets the destination of this reference type.

        Args:
            value: The destination to set

        Returns:
            self for method chaining
        """
        self.dest = value
        return self

    def getValue(self) -> Optional[str]:
        """
        Gets the value of this reference type.

        Returns:
            The reference value, or None if not set
        """
        return self.value

    def setValue(self, value: str):
        """
        Sets the value of this reference type.

        Args:
            value: The reference value to set

        Returns:
            self for method chaining
        """
        self.value = value
        return self

    def getShortValue(self) -> str:
        """
        Gets the short value of this reference type.

        Returns:
            The short value as a string

        Raises:
            ValueError: If the value is None
        """
        if self.value is None:
            raise ValueError("Invalid value of RefType")
        m = re.match(r"\/[\w\/]+\/(\w+)", self.value)
        if m:
            return m.group(1)
        return self.value


class TRefType(RefType):
    """
    Represents a typed reference type in AUTOSAR models.
    This class extends RefType with additional type-specific functionality.
    """

    # TRefType method parity checklist:
    # [ ] __init__                     [x] impl  [ ] docstring  [x] test

    def __init__(self):
        super().__init__()


class DiagRequirementIdString(ARLiteral):
    r"""
    This string denotes an Identifier for a requirement.

    Tags:

    * xml.xsd.customType=DIAG-REQUIREMENT-ID-STRING
    * xml.xsd.pattern= ``[0-9a-zA-Z_\-]+``
    * xml.xsd.type=string
    """

    # DiagRequirementIdString method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.49, p.109
    # Spec verified: R23-11 (2026-10-13, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"[0-9a-zA-Z_\-]+"

    def __init__(self):
        super().__init__()


class ArgumentDirectionEnum(AREnum):
    """
    Use cases: • Arguments in ClientServerOperation can have different directions that need to be formally indicated because they have an impact on how the function signature looks like eventually. • Arguments in BswModuleEntry already determine a function signature, but the direction is used to specify the semantics, especially of pointer arguments.
    """

    # ArgumentDirectionEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.9, p.104
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # (no methods) — serialized as an attribute value on the consuming class

    # The argument value is passed to the callee. Tags: atp.EnumerationLiteralIndex=0
    IN = "IN"

    # The argument value is passed to the callee but also passed back from the callee to the caller. Tags: atp.EnumerationLiteralIndex=1
    INOUT = "INOUT"

    # The argument value is passed from the callee to the caller. Tags: atp.EnumerationLiteralIndex=2
    OUT = "OUT"

    def __init__(self):
        super().__init__((ArgumentDirectionEnum.IN, ArgumentDirectionEnum.INOUT, ArgumentDirectionEnum.OUT))


class Address(ARLiteral):
    """
    This is used to specify an address within the CPU.

    Tags:
        * xml.xsd.customType=ADDRESS
        * xml.xsd.pattern=0[xX][0-9a-fA-F]+
        * xml.xsd.type=string
    """

    # Address method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.40, p.107
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"0[xX][0-9a-fA-F]+"

    def __init__(self):
        super().__init__()


class Ip4AddressString(ARLiteral):
    r"""
    This is used to specify an IP4 address. Notation: 255.255.255.255

    Tags:
        * xml.xsd.customType=IP4-ADDRESS-STRING
        * xml.xsd.pattern=(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)|ANY
        * xml.xsd.type=string
    """

    # Ip4AddressString method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.51, p.110
    # Spec verified: R23-11 (2026-10-13, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)|ANY"

    def __init__(self):
        super().__init__()


class Ip6AddressString(ARLiteral):
    r"""
    This is used to specify an IP6 address. Notation: FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF:FFFF
    Alternative notations, short-cuts with duplicate colons like ::, etc. or mixtures using colons and dots, are
    not allowed.

    Tags:
        * xml.xsd.customType=IP6-ADDRESS-STRING
        * xml.xsd.pattern=[0-9A-Fa-f]{1,4}(:[0-9A-Fa-f]{1,4}){7,7}|ANY
        * xml.xsd.type=string
    """

    # Ip6AddressString method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.52, p.110
    # Spec verified: R23-11 (2026-10-13, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"[0-9A-Fa-f]{1,4}(:[0-9A-Fa-f]{1,4}){7,7}|ANY"

    def __init__(self):
        super().__init__()


class MacAddressString(ARLiteral):
    """
    This primitive specifies a Mac Address. Notation: FF:FF:FF:FF:FF:FF Alternative notations, e.g. using dash instead of colon, or another grouping of numbers, is not allowed.

    Tags:
        * xml.xsd.customType=MAC-ADDRESS-STRING
        * xml.xsd.pattern=([0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}
        * xml.xsd.type=string
    """

    # MacAddressString method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.53, p.111
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"([0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}"

    def __init__(self):
        super().__init__()


class CategoryString(ARLiteral):
    """
    This represents the pattern applicable to categories.
    It is basically the same as Identifier but has a different semantics. Therefore it is modeled as a primitive
    of its own.

    Tags:
        * xml.xsd.customType=CATEGORY-STRING
        * xml.xsd.pattern= ``[a-zA-Z][a-zA-Z0-9_]*``
        * xml.xsd.type=string
    """

    # CategoryString method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.47, p.109
    # Spec verified: R23-11 (2026-10-12, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"[a-zA-Z][a-zA-Z0-9_]*"

    def __init__(self):
        super().__init__()


class AnyServiceInstanceId(ARLiteral):
    r"""
    This is a positive integer or the literal ALL (the value ANY is technically supported but deprecated) which can be denoted in decimal, octal and hexadecimal. The value is between 0 and 65535.

    Tags:
        * xml.xsd.customType=ANY-SERVICE-INSTANCE-ID
        * xml.xsd.pattern=[1-9][0-9]*|0[xX][0-9a-fA-F]+|0[0-7]*|0[bB][0-1]+|ANY|ALL
        * xml.xsd.type=string
    """

    # AnyServiceInstanceId method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.6, p.423
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer

    PATTERN = r"[1-9][0-9]*|0[xX][0-9a-fA-F]+|0[0-7]*|0[bB][0-1]+|ANY|ALL"

    def __init__(self):
        super().__init__()


class AnyVersionString(ARLiteral):
    r"""
    Tags:
        * xml.xsd.customType=ANY-VERSION-STRING
        * xml.xsd.pattern=[0-9]+|ANY
        * xml.xsd.type=string
    """

    # AnyVersionString method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.7, p.423
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer

    PATTERN = r"[0-9]+|ANY"

    def __init__(self):
        super().__init__()


class ByteOrderEnum(AREnum):
    """
    When more than one byte is stored in the memory the order of those bytes may differ depending on the architecture of the processing unit. If the least significant byte is stored at the lowest address, this architecture is called little endian and otherwise it is called big endian. ByteOrder is very important in case of communication between different PUs or ECUs.
    """

    # ByteOrderEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.27, p.297
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on BaseTypeDirectDefinition.byteOrder, DiagnosticCommonProps.defaultEndianness, ISignalToIPduMapping.packingByteOrder, MultiplexedIPdu.selectorFieldByteOrder, PduToFrameMapping.packingByteOrder, SegmentPosition.segmentByteOrder, System.containerIPduHeaderByteOrder (R23-11)

    # Most significant byte shall come at the lowest address (also known as BigEndian or as Motorola-Format) Tags: atp.EnumerationLiteralIndex=0
    MOST_SIGNIFICANT_BYTE_FIRST = "MOST-SIGNIFICANT-BYTE-FIRST"

    # Most significant byte shall come highest address (also known as LittleEndian or as Intel-Format) Tags: atp.EnumerationLiteralIndex=1
    MOST_SIGNIFICANT_BYTE_LAST = "MOST-SIGNIFICANT-BYTE-LAST"

    # For opaque data endianness conversion has to be configured to Opaque. See AUTOSAR COM Specification for more details. Tags: atp.EnumerationLiteralIndex=2
    OPAQUE = "OPAQUE"

    def __init__(self):
        super().__init__(
            [
                ByteOrderEnum.MOST_SIGNIFICANT_BYTE_FIRST,
                ByteOrderEnum.MOST_SIGNIFICANT_BYTE_LAST,
                ByteOrderEnum.OPAQUE,
            ]
        )


class MonotonyEnum(AREnum):
    """
    This enumerator denotes the values for specification of monotony for e.g. curves.
    """

    # MonotonyEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 5.87, p.408
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on InternalConstrs.monotony, PhysConstrs.monotony,
    # SwCalprmAxisTypeProps.monotony; the XSD wire tokens (AR:MONOTONY-ENUM--SIMPLE: DECREASING,
    # INCREASING, MONOTONOUS, NO-MONOTONY, STRICT-MONOTONOUS, STRICTLY-DECREASING, STRICTLY-INCREASING)
    # are validated by MonotonyEnum.setValue (round-trip pinned on the consuming classes)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # This indicates that the related curve needs to be monotony decreasing. Tags: atp.EnumerationLiteralIndex=0
    DECREASING = "DECREASING"

    # This indicates that the related curve needs to be monotony increasing. Tags: atp.EnumerationLiteralIndex=1
    INCREASING = "INCREASING"

    # This indicates that the values shall be monotonously decreasing or increasing, depending on the trend set by the first values of the series. Tags: atp.EnumerationLiteralIndex=2
    MONOTONOUS = "MONOTONOUS"

    # This indicates that the related curve needs not to be monotony. Tags: atp.EnumerationLiteralIndex=3
    NO_MONOTONY = "NO-MONOTONY"

    # This indicates that the related curve needs to be strictly monotony decreasing. Tags: atp.EnumerationLiteralIndex=4
    STRICTLY_DECREASING = "STRICTLY-DECREASING"

    # This indicates that the related curve needs to be strictly monotony increasing. Tags: atp.EnumerationLiteralIndex=5
    STRICTLY_INCREASING = "STRICTLY-INCREASING"

    # This indicates that the values shall be strict monotonously decreasing or increasing, depending on the trend set by the first values of the series. Tags: atp.EnumerationLiteralIndex=6
    STRICT_MONOTONOUS = "STRICT-MONOTONOUS"

    def __init__(self):
        super().__init__(
            [
                MonotonyEnum.DECREASING,
                MonotonyEnum.INCREASING,
                MonotonyEnum.MONOTONOUS,
                MonotonyEnum.NO_MONOTONY,
                MonotonyEnum.STRICTLY_DECREASING,
                MonotonyEnum.STRICTLY_INCREASING,
                MonotonyEnum.STRICT_MONOTONOUS,
            ]
        )


class DateTime(ARLiteral):
    r"""
    A datatype representing a timestamp. The smallest granularity is 1 second.
    This datatype represents a timestamp in the format yyyy-mm-dd followed by an optional time. The lead-in
    character for the time is "T" and the format is hh:mm:ss. In addition, a time zone designator shall be
    specified. The time zone designator can either be "Z" (for UTC) or the time offset to UTC, i.e. (+|-)hh:mm.

    Examples:
        2009-07-23
        2009-07-23T14:38:00+01:00
        2009-07-23T13:38:00Z
    Tags:
        xml.xsd.customType=DATE
        xml.xsd.pattern=([0-9]{4}-[0-9]{2}-[0-9]{2})(T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|([+\-][0-9]{2}:[0-9]{2})))?
        xml.xsd.type=string
    """

    # DateTime method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.48, p.109
    # Spec verified: R23-11 (2026-10-13, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"([0-9]{4}-[0-9]{2}-[0-9]{2})(T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|([+\-][0-9]{2}:[0-9]{2})))?"

    def __init__(self):
        super().__init__()


class VerbatimString(ARLiteral):
    """
    This primitive represents a string in which white-space needs to be preserved.

    Tags: xml.xsd.customType=VERBATIM-STRING xml.xsd.type=string xml.xsd.whiteSpace=preserve

    Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.66, p.115

    Attributes (per Table 4.67):
    - blueprintValue (String, 0..1, attr): Not implemented (atp.Status=draft)
    - xmlSpace (XmlSpaceEnum, 0..1, attr): Not implemented (deferred to the VerbatimString sync row — XmlSpaceEnum exists since the 2026-09-24 Sd sync; wiring spans the ad-hoc VT/VALUE writer sites)
    """

    # VerbatimString method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.66–4.67, p.115
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer

    def __init__(self):
        super().__init__()


class VerbatimStringPlain(ARLiteral):
    """
    This primitive represents a string in which white-space needs to be preserved.
    This primitive is applied in cases where xml:space attribute cannot be provided by
    the primitive type but needs to be provided by the container class. This is in
    particular the case in applications of [TPS_XMLSPR_00024].

    Tags:
        * xml.xsd.customType=VERBATIM-STRING-PLAIN
        * xml.xsd.type=string
        * xml.xsd.whiteSpace=preserve
    """

    # VerbatimStringPlain method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.68, p.115
    # Spec verified: R23-11 (2026-10-17, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class RegularExpression(ARLiteral):
    """
    This is a regular expression as defined in http://www.w3.org/TR/xmlschema-2 As of now it is still produced as a string in XSD.

    Tags:
        * xml.xsd.customType=REGULAR-EXPRESSION
        * xml.xsd.type=string
    """

    # RegularExpression method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.60, p.112
    # Spec verified: R23-11 (2026-10-14, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class SymbolString(ARLiteral):
    """
    This meta-class has the ability to contain a string plus an additional namePattern. Please note that this meta-class has only been introduced to fix an issue with the backwards compatibility between R4.0.3 and R4.1.1 in the context of McDataInstance.

    Tags:
        * xml.xsd.customType=SYMBOL-STRING
        * xml.xsd.type=string
    """

    # SymbolString method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.65, p.114
    # Spec verified: R23-11 (2026-10-14, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getNamePattern      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setNamePattern      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This attribute represents a pattern which shall be used to define the value of the identifier if the CIdentifier in question is part of a blueprint. For more details refer to TPS_StandardizationTemplate. Tags: xml.attribute=true
        self.namePattern: Optional[String] = None

    def getNamePattern(self) -> Optional[String]:
        """
        This attribute represents a pattern which shall be used to define the value of the identifier if the CIdentifier in question is part of a blueprint. For more details refer to TPS_StandardizationTemplate. Tags: xml.attribute=true
        """
        return self.namePattern

    def setNamePattern(self, value: Optional[String]) -> SymbolString:
        """
        This attribute represents a pattern which shall be used to define the value of the identifier if the CIdentifier in question is part of a blueprint. For more details refer to TPS_StandardizationTemplate. Tags: xml.attribute=true

        A None value is a no-op and does not overwrite an existing namePattern.
        """
        if value is not None:
            self.namePattern = value
        return self


class McdIdentifier(ARLiteral):
    r"""
    This primitive denotes a name used for measurement and calibration systems and shall follow the restrictions for an ASAM ASAP2 ident. For detailed syntax see the xsd.pattern. The size limitations are not captured.

    McdIdentifiers are random names which may contain characters A through Z, a through z, underscore (_), numerals 0 through 9, points ('.') and brackets ( '[',']' ).
    However, the following limitations apply: the first character shall be a letter or an underscore, brackets shall occur in pairs at the end of a partial string and shall contain a number or an alpha-numerical string (description of the index of an array element).

    Tags:
        * xml.xsd.customType=MCD-IDENTIFIER
        * xml.xsd.pattern= ``[a-zA-Z_][a-zA-Z0-9_]*(\[([a-zA-Z_][a-zA-Z0-9_]*|[0-9]+)\])*(\.[a-zA-Z_][a-zA-Z0-9_]*(\[([a-zA-Z_][a-zA-Z0-9_]*|[0-9]+)\])*)*``
        * xml.xsd.type=string
    """

    # McdIdentifier method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.54, p.111
    # Spec verified: R23-11 (2026-10-13, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"[a-zA-Z_][a-zA-Z0-9_]*(\[([a-zA-Z_][a-zA-Z0-9_]*|[0-9]+)\])*(\.[a-zA-Z_][a-zA-Z0-9_]*(\[([a-zA-Z_][a-zA-Z0-9_]*|[0-9]+)\])*)*"

    def __init__(self):
        super().__init__()


class MimeTypeString(ARLiteral):
    """
    This primitive denotes the an Internet media type, originally called a MIME type after MIME and sometimes a Content-type after the name of a header in several protocols whose value is such a type, is a two-part identifier for file formats on the Internet.

    Tags:
        * xml.xsd.customType=MIME-TYPE-STRING
        * xml.xsd.type=string
    """

    # MimeTypeString method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.55, p.111
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class NameTokens(ARLiteral):
    """
    This is a white-space separated list of name tokens.

    Tags:
        * xml.xsd.customType=NMTOKENS-STRING
        * xml.xsd.type=NMTOKENS
    """

    # NameTokens method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.56, p.111
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()


class ViewTokens(ARLiteral):
    """
    This primitive specifies the tokens to specify a documentation view.

    Tags:
        * xml.xsd.customType=VIEW-TOKENS
        * xml.xsd.pattern= ``(-?[a-zA-Z_]+)(( )+-?[a-zA-Z_]+)*``
        * xml.xsd.type=string
    """

    # ViewTokens method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 9.78, p.340
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"(-?[a-zA-Z_]+)(( )+-?[a-zA-Z_]+)*"

    def __init__(self):
        super().__init__()


class AclScopeEnum(AREnum):
    """
    This enumerator represents the scope of a definition in context of access control.
    """

    # AclScopeEnum method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 11.6, p.384
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # This specifies that the AclPermission applies to dependant (in particular referenced) operations / objects as well. Note that this includes the descendant ones. Tags: atp.EnumerationLiteralIndex=0
    DEPENDANT = "DEPENDANT"

    # This specifies that the AclPermission applies to descendant operations / objects as well. Tags: atp.EnumerationLiteralIndex=1
    DESCENDANT = "DESCENDANT"

    # This is indicates that the AclPermission applies to explicit objects / operations only. Tags: atp.EnumerationLiteralIndex=2
    EXPLICIT = "EXPLICIT"

    def __init__(self):
        super().__init__(
            [
                AclScopeEnum.DEPENDANT,
                AclScopeEnum.DESCENDANT,
                AclScopeEnum.EXPLICIT,
            ]
        )


class AdditionalBindingTimeEnum(AREnum):
    """
    This enumeration specifies the additional binding times applicable for vh.latestBindingTime of variation points.
    """

    # AdditionalBindingTimeEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 12.4, p.700
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The point in time when an object is created from a blueprint. Tags: atp.EnumerationLiteralIndex=0
    BLUEPRINT_DERIVATION_TIME = "BLUEPRINT-DERIVATION-TIME"

    # After the executable has been built. Tags: atp.EnumerationLiteralIndex=1
    POST_BUILD = "POST-BUILD"

    def __init__(self):
        super().__init__(
            [
                AdditionalBindingTimeEnum.BLUEPRINT_DERIVATION_TIME,
                AdditionalBindingTimeEnum.POST_BUILD,
            ]
        )


class CryptoServiceKeyGenerationEnum(AREnum):
    """
    This enumeration shall be taken to express the handling of a crypto key in terms of whether it is obtained from e.g. a diagnostic tester or whether it is created by derivation from a master key.
    """

    # CryptoServiceKeyGenerationEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.52, p.378
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on CryptoServiceKey.keyGeneration members
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # This means that the crypto key is created by derivation from a master key. Tags: atp.EnumerationLiteralIndex=0
    KEY_DERIVATION = "KEY-DERIVATION"

    # This means that the crypto key is obtained from an external entity, e.g. a diagnostic tester. Tags: atp.EnumerationLiteralIndex=1
    KEY_STORAGE = "KEY-STORAGE"

    def __init__(self):
        super().__init__(
            [
                CryptoServiceKeyGenerationEnum.KEY_DERIVATION,
                CryptoServiceKeyGenerationEnum.KEY_STORAGE,
            ]
        )


class DataConsistencyPolicyEnum(AREnum):
    """
    Defines how data consistency is ensured in the cross cluster communication.

    # DataConsistencyPolicyEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.11, p.903
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods; serialized as an enumeration literal on the consuming attribute dataConsistencyPolicy)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    """

    # In this case the data consistency is ensured by the implementation of the SwClucC module. Tags: atp.EnumerationLiteralIndex=0
    CONSISTENCY_MECHANISM_REQUIRED = "CONSISTENCY-MECHANISM-REQUIRED"

    # In this case the data consistency is not ensured by the SwClucC module. In this case it has to be ensured by scheduling. Tags: atp.EnumerationLiteralIndex=1
    NO_CONSISTENCY_MECHANISM = "NO-CONSISTENCY-MECHANISM"

    def __init__(self):
        super().__init__(
            [
                DataConsistencyPolicyEnum.CONSISTENCY_MECHANISM_REQUIRED,
                DataConsistencyPolicyEnum.NO_CONSISTENCY_MECHANISM,
            ]
        )


class DdsDestinationOrderKindEnum(AREnum):
    """
    Defines the DDS DESTINATION_ORDER kind. Tags: atp.Status=candidate
    """

    # DdsDestinationOrderKindEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.197, p.536
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on DdsDestinationOrder.destinationOrderKind members
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # See "DESTINATION_ORDER" chapter of DDS. Tags: atp.EnumerationLiteralIndex=0 atp.Status=candidate
    BY_RECEPTION_TIMESTAMP = "BY-RECEPTION-TIMESTAMP"

    # See "DESTINATION_ORDER" chapter of DDS. Tags: atp.EnumerationLiteralIndex=1 atp.Status=candidate
    BY_SOURCE_TIMESTAMP = "BY-SOURCE-TIMESTAMP"

    def __init__(self):
        super().__init__(
            [
                DdsDestinationOrderKindEnum.BY_RECEPTION_TIMESTAMP,
                DdsDestinationOrderKindEnum.BY_SOURCE_TIMESTAMP,
            ]
        )


class DdsDurabilityKindEnum(AREnum):
    """
    Defines the DDS DURABILITY kind. Tags: atp.Status=candidate
    """

    # DdsDurabilityKindEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.182, p.530
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on DdsDurability.durabilityKind members
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # See "DURABILITY" chapter of DDS. Tags: atp.EnumerationLiteralIndex=3 atp.Status=candidate
    PERSISTENT = "PERSISTENT"

    # See "DURABILITY" chapter of DDS. Tags: atp.EnumerationLiteralIndex=2 atp.Status=candidate
    TRANSIENT = "TRANSIENT"

    # See "DURABILITY" chapter of DDS. Tags: atp.EnumerationLiteralIndex=1 atp.Status=candidate
    TRANSIENT_LOCAL = "TRANSIENT-LOCAL"

    # See "DURABILITY" chapter of DDS. Tags: atp.EnumerationLiteralIndex=0 atp.Status=candidate
    VOLATILE = "VOLATILE"

    def __init__(self):
        super().__init__(
            [
                DdsDurabilityKindEnum.PERSISTENT,
                DdsDurabilityKindEnum.TRANSIENT,
                DdsDurabilityKindEnum.TRANSIENT_LOCAL,
                DdsDurabilityKindEnum.VOLATILE,
            ]
        )


class DdsDurabilityServiceHistoryKindEnum(AREnum):
    """
    Defines the DDS DURABILITY_SERVICE HISTORY kind. Tags: atp.Status=candidate
    """

    # DdsDurabilityServiceHistoryKindEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.184, p.531
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on DdsDurabilityService.durabilityServiceHistoryKind members
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # See "DURABILITY_SERVICE" chapter of DDS. Tags: atp.EnumerationLiteralIndex=0 atp.Status=candidate
    KEEP_ALL = "KEEP-ALL"

    # See "DURABILITY_SERVICE" chapter of DDS. Tags: atp.EnumerationLiteralIndex=1 atp.Status=candidate
    KEEP_LAST = "KEEP-LAST"

    def __init__(self):
        super().__init__(
            [
                DdsDurabilityServiceHistoryKindEnum.KEEP_ALL,
                DdsDurabilityServiceHistoryKindEnum.KEEP_LAST,
            ]
        )


class DdsHistoryKindEnum(AREnum):
    """
    Defines the DDS HISTORY kind. Tags: atp.Status=candidate
    """

    # DdsHistoryKindEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.199, p.537
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on DdsHistory.historyKind members
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # See "HISTORY" chapter of DDS. Tags: atp.EnumerationLiteralIndex=1 atp.Status=candidate
    KEEP_ALL = "KEEP-ALL"

    # See "HISTORY" chapter of DDS. Tags: atp.EnumerationLiteralIndex=0 atp.Status=candidate
    KEEP_LAST = "KEEP-LAST"

    def __init__(self):
        super().__init__(
            [
                DdsHistoryKindEnum.KEEP_ALL,
                DdsHistoryKindEnum.KEEP_LAST,
            ]
        )


class DdsLivenessKindEnum(AREnum):
    """
    Defines the DDS LIVELINESS kind. Tags: atp.Status=candidate
    """

    # DdsLivenessKindEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.191, p.534
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on DdsLiveliness.livenessKind members
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # See "LIVELINESS" chapter of DDS. Tags: atp.EnumerationLiteralIndex=0 atp.Status=candidate
    AUTOMATIC = "AUTOMATIC"

    # See "LIVELINESS" chapter of DDS. Tags: atp.EnumerationLiteralIndex=2 atp.Status=candidate
    MANUAL_BY_PARTICIPANT = "MANUAL-BY-PARTICIPANT"

    # See "LIVELINESS" chapter of DDS. Tags: atp.EnumerationLiteralIndex=1 atp.Status=candidate
    MANUAL_BY_TOPIC = "MANUAL-BY-TOPIC"

    def __init__(self):
        super().__init__(
            [
                DdsLivenessKindEnum.AUTOMATIC,
                DdsLivenessKindEnum.MANUAL_BY_PARTICIPANT,
                DdsLivenessKindEnum.MANUAL_BY_TOPIC,
            ]
        )


class DdsOwnershipKindEnum(AREnum):
    """
    Defines the DDS OWNERSHIP kind. Tags: atp.Status=candidate
    """

    # DdsOwnershipKindEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.188, p.533
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on DdsOwnership.ownershipKind members
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # See "OWNERSHIP" chapter of DDS. Tags: atp.EnumerationLiteralIndex=1 atp.Status=candidate
    EXCLUSIVE = "EXCLUSIVE"

    # See "OWNERSHIP" chapter of DDS. Tags: atp.EnumerationLiteralIndex=0 atp.Status=candidate
    SHARED = "SHARED"

    def __init__(self):
        super().__init__(
            [
                DdsOwnershipKindEnum.EXCLUSIVE,
                DdsOwnershipKindEnum.SHARED,
            ]
        )


class DdsReliabilityKindEnum(AREnum):
    """
    See "RELIABILITY" chapter of DDS. Tags: atp.Status=candidate
    """

    # DdsReliabilityKindEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.193, p.535
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on DdsReliability.reliabilityKind members
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # See "RELIABILITY" chapter of DDS. Tags: atp.EnumerationLiteralIndex=1 atp.Status=candidate
    BEST_EFFORT = "BEST-EFFORT"

    # See "RELIABILITY" chapter of DDS. Tags: atp.EnumerationLiteralIndex=0 atp.Status=candidate
    RELIABLE = "RELIABLE"

    def __init__(self):
        super().__init__(
            [
                DdsReliabilityKindEnum.BEST_EFFORT,
                DdsReliabilityKindEnum.RELIABLE,
            ]
        )


class DiagPduType(AREnum):
    """
    Used to distinguish a diagnostic request from a response.
    """

    # DiagPduType method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.23, p.344
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on DcmIPdu.diagPduType members
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Diagnostic Request Tags: atp.EnumerationLiteralIndex=0
    DIAG_REQUEST = "DIAG-REQUEST"

    # Diagnostic Response Tags: atp.EnumerationLiteralIndex=1
    DIAG_RESPONSE = "DIAG-RESPONSE"

    def __init__(self):
        super().__init__(
            [
                DiagPduType.DIAG_REQUEST,
                DiagPduType.DIAG_RESPONSE,
            ]
        )


class DiagnosticClearDtcLimitationEnum(AREnum):
    """
    Scope of the DEM_ClearDTC Api.
    """

    # DiagnosticClearDtcLimitationEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.169, p.183
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # DEM_ClearDtc API accepts all supported DTC values. Tags: atp.EnumerationLiteralIndex=0
    ALL_SUPPORTED_DTCS = "ALL-SUPPORTED-DTCS"

    # DEM_ClearDtc API accepts ClearAllDTCs only. Tags: atp.EnumerationLiteralIndex=1
    CLEAR_ALL_DTCS = "CLEAR-ALL-DTCS"

    def __init__(self):
        super().__init__(
            [
                DiagnosticClearDtcLimitationEnum.ALL_SUPPORTED_DTCS,
                DiagnosticClearDtcLimitationEnum.CLEAR_ALL_DTCS,
            ]
        )


class DiagnosticClearEventAllowedBehaviorEnum(AREnum):
    """
    This enumeration defines the possible behavior for clear event allowed
    """

    # DiagnosticClearEventAllowedBehaviorEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.150, p.166
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The event status byte keeps unchanged. Tags: atp.EnumerationLiteralIndex=0
    NO_STATUS_BYTE_CHANGE = "NO-STATUS-BYTE-CHANGE"

    # The OperationCycle and readiness bits of the event status byte are reset. Tags: atp.EnumerationLiteralIndex=1
    ONLY_THIS_CYCLE_AND_READINESS = "ONLY-THIS-CYCLE-AND-READINESS"

    def __init__(self):
        super().__init__(
            [
                DiagnosticClearEventAllowedBehaviorEnum.NO_STATUS_BYTE_CHANGE,
                DiagnosticClearEventAllowedBehaviorEnum.ONLY_THIS_CYCLE_AND_READINESS,
            ]
        )


class DiagnosticConnectedIndicatorBehaviorEnum(AREnum):
    """
    Behavior of the indicator.
    """

    # DiagnosticConnectedIndicatorBehaviorEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.155, p.168
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The indicator blinks when the event has status FAILED. Tags: atp.EnumerationLiteralIndex=0
    BLINK_MODE = "BLINK-MODE"

    # The indicator is active and blinks when the event has status FAILED. Tags: atp.EnumerationLiteralIndex=1
    BLINK_OR_CONTINUOUS_ON_MODE = "BLINK-OR-CONTINUOUS-ON-MODE"

    # The indicator is active when the event has status FAILED. Tags: atp.EnumerationLiteralIndex=2
    CONTINUOUS_ON_MODE = "CONTINUOUS-ON-MODE"

    # Flash Indicator Lamp should be set to "Fast Flash". Tags: atp.EnumerationLiteralIndex=3
    FAST_FLASHING_MODE = "FAST-FLASHING-MODE"

    # Flash Indicator Lamp should be set to "Slow Flash". Tags: atp.EnumerationLiteralIndex=4
    SLOW_FLASHING_MODE = "SLOW-FLASHING-MODE"

    def __init__(self):
        super().__init__(
            [
                DiagnosticConnectedIndicatorBehaviorEnum.BLINK_MODE,
                DiagnosticConnectedIndicatorBehaviorEnum.BLINK_OR_CONTINUOUS_ON_MODE,
                DiagnosticConnectedIndicatorBehaviorEnum.CONTINUOUS_ON_MODE,
                DiagnosticConnectedIndicatorBehaviorEnum.FAST_FLASHING_MODE,
                DiagnosticConnectedIndicatorBehaviorEnum.SLOW_FLASHING_MODE,
            ]
        )


class DiagnosticDebounceBehaviorEnum(AREnum):
    """
    Event debounce algorithm behavior options.
    """

    # DiagnosticDebounceBehaviorEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.192, p.199
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The event debounce counter will be frozen with the current value and will not change while a related enable condition is not fulfilled or ControlDTCSetting of the related event is disabled. After all related enable conditions are fulfilled and ControlDTCSetting of the related event is enabled again, the event qualification will continue with the next report of the event (i.e. SetEventStatus). Tags: atp.EnumerationLiteralIndex=0
    FREEZE = "FREEZE"

    # The event debounce counter will be reset to initial value if a related enable condition is not fulfilled or ControlDTCSetting of the related event is disabled. The qualification of the event will be restarted with the next valid event report. Tags: atp.EnumerationLiteralIndex=1
    RESET = "RESET"

    def __init__(self):
        super().__init__(
            [
                DiagnosticDebounceBehaviorEnum.FREEZE,
                DiagnosticDebounceBehaviorEnum.RESET,
            ]
        )


class DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum(AREnum):
    """
    This meta-class contains a list of possible subfunctions for the UDS service 0x2C.
    """

    # DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.96, p.129
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Clear the specified dynamic data identifier. Tags: atp.EnumerationLiteralIndex=0
    CLEAR_DYNAMICALLY_DEFINE_DATA_IDENTIFIER = "CLEAR-DYNAMICALLY-DEFINE-DATA-IDENTIFIER"

    # The definition of dynamic data identifier shall be done via a reference to a diagnostic data identifier. Tags: atp.EnumerationLiteralIndex=1
    DEFINE_BY_IDENTIFIER = "DEFINE-BY-IDENTIFIER"

    # The definition of dynamic data identifier shall be done via a reference to a memory address. Tags: atp.EnumerationLiteralIndex=2
    DEFINE_BY_MEMORY_ADDRESS = "DEFINE-BY-MEMORY-ADDRESS"

    def __init__(self):
        super().__init__(
            [
                DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum.CLEAR_DYNAMICALLY_DEFINE_DATA_IDENTIFIER,
                DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum.DEFINE_BY_IDENTIFIER,
                DiagnosticDynamicallyDefineDataIdentifierSubfunctionEnum.DEFINE_BY_MEMORY_ADDRESS,
            ]
        )


class DiagnosticEventClearAllowedEnum(AREnum):
    """
    Denotes whether clearing of events is allowed.
    """

    # DiagnosticEventClearAllowedEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.153, p.167
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The clearing is allowed unconditionally. Tags: atp.EnumerationLiteralIndex=0
    ALWAYS = "ALWAYS"

    # In case the clearing of a Diagnostic Event has to be allowed or prohibited through the SWC interface CallbackClearEventAllowed, the SWC has to indicate this by defining appropriate ServiceNeeds (i.e. DiagnosticEventNeeds). Tags: atp.EnumerationLiteralIndex=2
    REQUIRES_CALLBACK_EXECUTION = "REQUIRES-CALLBACK-EXECUTION"

    def __init__(self):
        super().__init__(
            [
                DiagnosticEventClearAllowedEnum.ALWAYS,
                DiagnosticEventClearAllowedEnum.REQUIRES_CALLBACK_EXECUTION,
            ]
        )


class DiagnosticEventCombinationBehaviorEnum(AREnum):
    """
    Select type of Event Combination support
    """

    # DiagnosticEventCombinationBehaviorEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.23, p.67
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Event combination on retrieval is used to combine events. For each event an individual event memory entry is created, while reporting the data via UDS, the data is combined. Tags: atp.EnumerationLiteralIndex=1
    EVENT_COMBINATION_ON_RETRIEVAL = "EVENT-COMBINATION-ON-RETRIEVAL"

    # Event combination on storage is used to combine events. Only one memory entry exists for each DTC which is also reported via UDS. Tags: atp.EnumerationLiteralIndex=0
    EVENT_COMBINATION_ON_STORAGE = "EVENT-COMBINATION-ON-STORAGE"

    def __init__(self):
        super().__init__(
            [
                DiagnosticEventCombinationBehaviorEnum.EVENT_COMBINATION_ON_RETRIEVAL,
                DiagnosticEventCombinationBehaviorEnum.EVENT_COMBINATION_ON_STORAGE,
            ]
        )


class DiagnosticEventCombinationReportingBehaviorEnum(AREnum):
    """
    Select reporting format of events. Applicable only for Event Combination on Retrieval.
    """

    # DiagnosticEventCombinationReportingBehaviorEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.24, p.67
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The reporting order for event combination on retrieval is the chronological storage order of the events Tags: atp.EnumerationLiteralIndex=0
    REPORTING_IN_CHRONLOGICAL_ORDER_OLDEST_FIRST = "REPORTING-IN-CHRONLOGICAL-ORDER-OLDEST-FIRST"

    def __init__(self):
        super().__init__(
            [
                DiagnosticEventCombinationReportingBehaviorEnum.REPORTING_IN_CHRONLOGICAL_ORDER_OLDEST_FIRST,
            ]
        )


class DiagnosticEventDisplacementStrategyEnum(AREnum):
    """
    Defines the displacement strategy.
    """

    # DiagnosticEventDisplacementStrategyEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.170, p.183
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Event memory entry displacement is enabled, by consideration of priority active/passive status, and occurrence. Tags: atp.EnumerationLiteralIndex=0
    FULL = "FULL"

    # Event memory entry displacement is disabled. Tags: atp.EnumerationLiteralIndex=1
    NONE = "NONE"

    # Event memory entry displacement is enabled, by consideration of priority and occurrence (but without active/passive status). Tags: atp.EnumerationLiteralIndex=2
    PRIO_OCC = "PRIO-OCC"

    def __init__(self):
        super().__init__(
            [
                DiagnosticEventDisplacementStrategyEnum.FULL,
                DiagnosticEventDisplacementStrategyEnum.NONE,
                DiagnosticEventDisplacementStrategyEnum.PRIO_OCC,
            ]
        )


class DiagnosticEventKindEnum(AREnum):
    """
    Applicability of the diagnostic event.
    """

    # DiagnosticEventKindEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.154, p.167
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The event is assigned to a BSW module. Tags: atp.EnumerationLiteralIndex=0
    BSW = "BSW"

    # The event is assigned to a SWC. Tags: atp.EnumerationLiteralIndex=1
    SWC = "SWC"

    def __init__(self):
        super().__init__(
            [
                DiagnosticEventKindEnum.BSW,
                DiagnosticEventKindEnum.SWC,
            ]
        )


class DiagnosticEventWindowTimeEnum(AREnum):
    """
    This represents the ability to define the semantics of the event window.
    """

    # DiagnosticEventWindowTimeEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.104, p.133
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1, R23-11

    # This means that the window extends to this and the following cycle. Tags: atp.EnumerationLiteralIndex=0
    EVENT_WINDOW_CURRENT_AND_FOLLOWING_CYCLE = "EVENT-WINDOW-CURRENT-AND-FOLLOWING-CYCLE"

    # This means that the window is limited to the current cycle. Tags: atp.EnumerationLiteralIndex=1
    EVENT_WINDOW_CURRENT_CYCLE = "EVENT-WINDOW-CURRENT-CYCLE"

    # This means that the window extents without a border. Tags: atp.EnumerationLiteralIndex=2
    EVENT_WINDOW_INFINITE = "EVENT-WINDOW-INFINITE"

    # This value specifies that the event window shall stay active for an infinite amount of time (e.g. open window until power off). Tags: atp.EnumerationLiteralIndex=3
    INFINITE_TIME_TO_RESPONSE = "INFINITE-TIME-TO-RESPONSE"

    # This enumeration value specifies that the server shall send response on event messages until the server is powered down. The server stops sending response on event messages with the power down and will send no more response on event messages after server is up again. Tags: atp.EnumerationLiteralIndex=4
    POWER_WINDOW_TIME = "POWER-WINDOW-TIME"

    def __init__(self):
        super().__init__(
            [
                DiagnosticEventWindowTimeEnum.EVENT_WINDOW_CURRENT_AND_FOLLOWING_CYCLE,
                DiagnosticEventWindowTimeEnum.EVENT_WINDOW_CURRENT_CYCLE,
                DiagnosticEventWindowTimeEnum.EVENT_WINDOW_INFINITE,
                DiagnosticEventWindowTimeEnum.INFINITE_TIME_TO_RESPONSE,
                DiagnosticEventWindowTimeEnum.POWER_WINDOW_TIME,
            ]
        )


class DiagnosticHandleDDDIConfigurationEnum(AREnum):
    """
    This meta-class represents the options for controlling how the configuration of the DynamicallyDefineDataIdentifiers is done in the given context.
    """

    # DiagnosticHandleDDDIConfigurationEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.95, p.128
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # This indicates that the configuration of DynamicallyDefineDataIdentifier shall be stored as non-volatile data. Tags: atp.EnumerationLiteralIndex=0
    NON_VOLATILE = "NON-VOLATILE"

    # This indicates that the configuration of DynamicallyDefineDataIdentifier shall be handled as volatile data. Tags: atp.EnumerationLiteralIndex=1
    VOLATILE = "VOLATILE"

    def __init__(self):
        super().__init__(
            [
                DiagnosticHandleDDDIConfigurationEnum.NON_VOLATILE,
                DiagnosticHandleDDDIConfigurationEnum.VOLATILE,
            ]
        )


class DiagnosticInhibitionMaskEnum(AREnum):
    """
    This meta-class represents the ability to define different kinds of inhibition mask behavior.
    """

    # DiagnosticInhibitionMaskEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.217, p.216
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # This represents the inhibition mask behavior "last failed". Tags: atp.EnumerationLiteralIndex=0
    LAST_FAILED = "LAST-FAILED"

    # This represents the inhibition mask behavior "not tested". Tags: atp.EnumerationLiteralIndex=1
    NOT_TESTED = "NOT-TESTED"

    # This represents the inhibition mask behavior "TESTED". Tags: atp.EnumerationLiteralIndex=3
    TESTED = "TESTED"

    # This represents the inhibition mask behavior "tested and failed". Tags: atp.EnumerationLiteralIndex=2
    TESTED_AND_FAILED = "TESTED-AND-FAILED"

    def __init__(self):
        super().__init__(
            [
                DiagnosticInhibitionMaskEnum.LAST_FAILED,
                DiagnosticInhibitionMaskEnum.NOT_TESTED,
                DiagnosticInhibitionMaskEnum.TESTED,
                DiagnosticInhibitionMaskEnum.TESTED_AND_FAILED,
            ]
        )


class DiagnosticIumprKindEnum(AREnum):
    """
    This enumeration is used to control the ratio calculation behavior.
    """

    # DiagnosticIumprKindEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.208, p.210
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The calculation is based on the usage of an API. Tags: atp.EnumerationLiteralIndex=0
    API_BASED = "API-BASED"

    # The calculation is based on the usage of an observer. Tags: atp.EnumerationLiteralIndex=1
    OBSERVER_BASED = "OBSERVER-BASED"

    def __init__(self):
        super().__init__(
            [
                DiagnosticIumprKindEnum.API_BASED,
                DiagnosticIumprKindEnum.OBSERVER_BASED,
            ]
        )


class DiagnosticMemoryEntryStorageTriggerEnum(AREnum):
    """
    Trigger types to allocate an event memory entry.
    """

    # DiagnosticMemoryEntryStorageTriggerEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.168, p.183
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1, R23-11

    # Status information of UDS DTC status bit 3 Tags: atp.EnumerationLiteralIndex=0
    CONFIRMED = "CONFIRMED"

    # Threshold to allocate an event memory entry and to capture the Freeze Frame. Tags: atp.EnumerationLiteralIndex=1
    FDC_THRESHOLD = "FDC-THRESHOLD"

    # Status information of UDS DTC status bit 2. Tags: atp.EnumerationLiteralIndex=2
    PENDING = "PENDING"

    # Status information of UDS DTC status bit 0. Tags: atp.EnumerationLiteralIndex=3
    TEST_FAILED = "TEST-FAILED"

    def __init__(self):
        super().__init__(
            [
                DiagnosticMemoryEntryStorageTriggerEnum.CONFIRMED,
                DiagnosticMemoryEntryStorageTriggerEnum.FDC_THRESHOLD,
                DiagnosticMemoryEntryStorageTriggerEnum.PENDING,
                DiagnosticMemoryEntryStorageTriggerEnum.TEST_FAILED,
            ]
        )


class DiagnosticObdSupportEnum(AREnum):
    """
    This meta-class represents the ability to model the roles in which a participation in OBD is foreseen. At the moment, this applies exclusively to the Dem. However, future extension of the Dcm may require this setting as well.
    """

    # DiagnosticObdSupportEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.206, p.207
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # This represent the role "master ECU". Tags: atp.EnumerationLiteralIndex=0
    MASTER_ECU = "MASTER-ECU"

    # This represents the ability to explicitly specify that no participation in OBD is foreseen. Tags: atp.EnumerationLiteralIndex=1
    NO_OBD_SUPPORT = "NO-OBD-SUPPORT"

    # This represents the role "primary ECU". Tags: atp.EnumerationLiteralIndex=2
    PRIMARY_ECU = "PRIMARY-ECU"

    # This represents the role "secondary ECU". Tags: atp.EnumerationLiteralIndex=3
    SECONDARY_ECU = "SECONDARY-ECU"

    def __init__(self):
        super().__init__(
            [
                DiagnosticObdSupportEnum.MASTER_ECU,
                DiagnosticObdSupportEnum.NO_OBD_SUPPORT,
                DiagnosticObdSupportEnum.PRIMARY_ECU,
                DiagnosticObdSupportEnum.SECONDARY_ECU,
            ]
        )


class DiagnosticOccurrenceCounterProcessingEnum(AREnum):
    """
    The occurrence counter triggering types.
    """

    # DiagnosticOccurrenceCounterProcessingEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.20, p.66
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The occurrence counter is incremented when TestFailed bit transitions from 0 to 1 if the fault confirmation was successful (ConfirmedDTC bit is already set). Tags: atp.EnumerationLiteralIndex=0
    CONFIRMED_DTC_BIT = "CONFIRMED-DTC-BIT"

    # The occurrence counter is incremented when TestFailed bit transitions from 0 to 1 (and the fault confirmation is not considered). Tags: atp.EnumerationLiteralIndex=1
    TEST_FAILED_BIT = "TEST-FAILED-BIT"

    def __init__(self):
        super().__init__(
            [
                DiagnosticOccurrenceCounterProcessingEnum.CONFIRMED_DTC_BIT,
                DiagnosticOccurrenceCounterProcessingEnum.TEST_FAILED_BIT,
            ]
        )


class DiagnosticOperationCycleTypeEnum(AREnum):
    """
    Operation cycles types used to identify certain Operation cycles with a certain semantics.
    """

    # DiagnosticOperationCycleTypeEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.197, p.201
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1, R23-11

    # Ignition ON / OFF cycle Tags: atp.EnumerationLiteralIndex=0
    IGNITION = "IGNITION"

    # OBD Driving cycle Tags: atp.EnumerationLiteralIndex=1
    OBD_DRIVING_CYCLE = "OBD-DRIVING-CYCLE"

    # further operation cycle Tags: atp.EnumerationLiteralIndex=2
    OTHER = "OTHER"

    # Power ON / OFF cycle Tags: atp.EnumerationLiteralIndex=3
    POWER = "POWER"

    # Time based operation cycle Tags: atp.EnumerationLiteralIndex=4
    TIME = "TIME"

    # OBD Warm up cycle Tags: atp.EnumerationLiteralIndex=5
    WARMUP = "WARMUP"

    def __init__(self):
        super().__init__(
            [
                DiagnosticOperationCycleTypeEnum.IGNITION,
                DiagnosticOperationCycleTypeEnum.OBD_DRIVING_CYCLE,
                DiagnosticOperationCycleTypeEnum.OTHER,
                DiagnosticOperationCycleTypeEnum.POWER,
                DiagnosticOperationCycleTypeEnum.TIME,
                DiagnosticOperationCycleTypeEnum.WARMUP,
            ]
        )


class DiagnosticPeriodicRateCategoryEnum(AREnum):
    """
    This meta-class provides possible values for the setting of the periodic rate.
    """

    # DiagnosticPeriodicRateCategoryEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.100, p.131
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # This value represents a fast periodic rate. Tags: atp.EnumerationLiteralIndex=0
    PERIODIC_RATE_FAST = "PERIODIC-RATE-FAST"

    # This value represents a medium periodic rate. Tags: atp.EnumerationLiteralIndex=1
    PERIODIC_RATE_MEDIUM = "PERIODIC-RATE-MEDIUM"

    # This value represents a slow periodic rate. Tags: atp.EnumerationLiteralIndex=2
    PERIODIC_RATE_SLOW = "PERIODIC-RATE-SLOW"

    def __init__(self):
        super().__init__(
            [
                DiagnosticPeriodicRateCategoryEnum.PERIODIC_RATE_FAST,
                DiagnosticPeriodicRateCategoryEnum.PERIODIC_RATE_MEDIUM,
                DiagnosticPeriodicRateCategoryEnum.PERIODIC_RATE_SLOW,
            ]
        )


class DiagnosticRecordTriggerEnum(AREnum):
    """
    Triggers to allocate an event memory entry.
    """

    # DiagnosticRecordTriggerEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.182, p.191
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # capture on "Confirmed" Tags: atp.EnumerationLiteralIndex=0
    CONFIRMED = "CONFIRMED"

    # implement custom capture Tags: atp.EnumerationLiteralIndex=4
    CUSTOM = "CUSTOM"

    # capture on "FDC Threshold" Tags: atp.EnumerationLiteralIndex=1
    FDC_THRESHOLD = "FDC-THRESHOLD"

    # capture on "Pending" Tags: atp.EnumerationLiteralIndex=2
    PENDING = "PENDING"

    # capture on "Test Failed" Tags: atp.EnumerationLiteralIndex=3
    TEST_FAILED = "TEST-FAILED"

    # Test Failed This Operation Cycle. Tags: atp.EnumerationLiteralIndex=5
    TEST_FAILED_THIS_OPERATION_CYCLE = "TEST-FAILED-THIS-OPERATION-CYCLE"

    # Capture on testFailed bit transition 1 -> 0. Tags: atp.EnumerationLiteralIndex=6
    TEST_PASSED = "TEST-PASSED"

    def __init__(self):
        super().__init__(
            [
                DiagnosticRecordTriggerEnum.CONFIRMED,
                DiagnosticRecordTriggerEnum.CUSTOM,
                DiagnosticRecordTriggerEnum.FDC_THRESHOLD,
                DiagnosticRecordTriggerEnum.PENDING,
                DiagnosticRecordTriggerEnum.TEST_FAILED,
                DiagnosticRecordTriggerEnum.TEST_FAILED_THIS_OPERATION_CYCLE,
                DiagnosticRecordTriggerEnum.TEST_PASSED,
            ]
        )


class DiagnosticResponseOnEventActionEnum(AREnum):
    """
    This meta-class has the ability to define sub-functions of the UDS service ResponseOnEvent.
    """

    # DiagnosticResponseOnEventActionEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.105, p.134
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Clears the configured events. Tags: atp.EnumerationLiteralIndex=2
    CLEAR = "CLEAR"

    # Reports based on change of data identifier. Tags: atp.EnumerationLiteralIndex=6
    ON_CHANGE_OF_DATA_IDENTIFIER = "ON-CHANGE-OF-DATA-IDENTIFIER"

    # Triggered if data condition is met (e.g. RPM over 5000 1/min). Tags: atp.EnumerationLiteralIndex=8
    ON_COMPARISON_OF_VALUES = "ON-COMPARISON-OF-VALUES"

    # Reports based on change of DTC status. Tags: atp.EnumerationLiteralIndex=7
    ON_DTC_STATUS_CHANGE = "ON-DTC-STATUS-CHANGE"

    # Reports the activated events. Tags: atp.EnumerationLiteralIndex=3
    REPORT = "REPORT"

    # Reports the DTC record-related information based on a DTC status change. (Subfunction 0x09) Tags: atp.EnumerationLiteralIndex=5
    REPORT_DTC_RECORD_INFORMATION_ON_DTC_STATUS_CHANGE = "REPORT-DTC-RECORD-INFORMATION-ON-DTC-STATUS-CHANGE"

    # Triggers the report of the most recent failed or confirmed DTC (Subfunction 0x08). Tags: atp.EnumerationLiteralIndex=4
    REPORT_MOST_RECENT_DTC_ON_STATUS_CHANGE = "REPORT-MOST-RECENT-DTC-ON-STATUS-CHANGE"

    # Starts the response on event service. Tags: atp.EnumerationLiteralIndex=1
    START = "START"

    # Stops the response on event service. Tags: atp.EnumerationLiteralIndex=0
    STOP = "STOP"

    def __init__(self):
        super().__init__(
            [
                DiagnosticResponseOnEventActionEnum.CLEAR,
                DiagnosticResponseOnEventActionEnum.ON_CHANGE_OF_DATA_IDENTIFIER,
                DiagnosticResponseOnEventActionEnum.ON_COMPARISON_OF_VALUES,
                DiagnosticResponseOnEventActionEnum.ON_DTC_STATUS_CHANGE,
                DiagnosticResponseOnEventActionEnum.REPORT,
                DiagnosticResponseOnEventActionEnum.REPORT_DTC_RECORD_INFORMATION_ON_DTC_STATUS_CHANGE,
                DiagnosticResponseOnEventActionEnum.REPORT_MOST_RECENT_DTC_ON_STATUS_CHANGE,
                DiagnosticResponseOnEventActionEnum.START,
                DiagnosticResponseOnEventActionEnum.STOP,
            ]
        )


class DiagnosticResponseToEcuResetEnum(AREnum):
    """
    This enumeration controls the point in time in which a response to the reception of an EcuReset service shall be generated.
    """

    # DiagnosticResponseToEcuResetEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.62, p.102
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Answer to EcuReset service should come after the reset. Tags: atp.EnumerationLiteralIndex=0
    RESPOND_AFTER_RESET = "RESPOND-AFTER-RESET"

    # Answer to EcuReset service should come before the reset. Tags: atp.EnumerationLiteralIndex=1
    RESPOND_BEFORE_RESET = "RESPOND-BEFORE-RESET"

    def __init__(self):
        super().__init__(
            [
                DiagnosticResponseToEcuResetEnum.RESPOND_AFTER_RESET,
                DiagnosticResponseToEcuResetEnum.RESPOND_BEFORE_RESET,
            ]
        )


class DiagnosticSignificanceEnum(AREnum):
    """
    Significance level of a diagnostic event.
    """

    # DiagnosticSignificanceEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.176, p.187
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Failure, which affects the component/ECU itself. Tags: atp.EnumerationLiteralIndex=0
    FAULT = "FAULT"

    # Issue, which indicates additional information concerning insufficient system behavior. Tags: atp.EnumerationLiteralIndex=1
    OCCURENCE = "OCCURENCE"

    def __init__(self):
        super().__init__(
            [
                DiagnosticSignificanceEnum.FAULT,
                DiagnosticSignificanceEnum.OCCURENCE,
            ]
        )


class DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum(AREnum):
    """
    This enumeration controls whether the aging and displacement mechanism shall be applied to the 'TestFailedSinceLastClear' status bits.
    """

    # DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.171, p.184
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The "TestFailedSinceLastClear" status bits are reset to 0, if aging or displacement applies. Tags: atp.EnumerationLiteralIndex=0
    STATUS_BIT_AGING_AND_DISPLACEMENT = "STATUS-BIT-AGING-AND-DISPLACEMENT"

    # Aging and displacement has no impact on the "TestFailedSinceLastClear" status bits. Tags: atp.EnumerationLiteralIndex=1
    STATUS_BIT_NORMAL = "STATUS-BIT-NORMAL"

    def __init__(self):
        super().__init__(
            [
                DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum.STATUS_BIT_AGING_AND_DISPLACEMENT,
                DiagnosticStatusBitHandlingTestFailedSinceLastClearEnum.STATUS_BIT_NORMAL,
            ]
        )


class DiagnosticTestResultUpdateEnum(AREnum):
    """
    This meta-class represents the ability to define the update behavior of a DiagnosticTestResult.
    """

    # DiagnosticTestResultUpdateEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.202, p.205
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Any DTR result reported by the monitor is used by the Dem. Tags: atp.EnumerationLiteralIndex=0
    ALWAYS = "ALWAYS"

    # The Dem accepts reported DTRs only when the configured debouncing mechanism is stable at the FAIL or PASS limit. Tags: atp.EnumerationLiteralIndex=1
    STEADY = "STEADY"

    def __init__(self):
        super().__init__(
            [
                DiagnosticTestResultUpdateEnum.ALWAYS,
                DiagnosticTestResultUpdateEnum.STEADY,
            ]
        )


class DiagnosticTroubleCodeJ1939DtcKindEnum(AREnum):
    """
    This meta-class represents the ability to further specify a J1939 DTC in terms of its semantics.
    """

    # DiagnosticTroubleCodeJ1939DtcKindEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.222, p.221
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # this represents a DTC that is only relevant for service in a garage, reported by e.g. DM53. Tags: atp.EnumerationLiteralIndex=0
    SERVICE_ONLY = "SERVICE-ONLY"

    # This represents a non-specific DTC reported by e.g. DM1. Tags: atp.EnumerationLiteralIndex=1
    STANDARD = "STANDARD"

    def __init__(self):
        super().__init__(
            [
                DiagnosticTroubleCodeJ1939DtcKindEnum.SERVICE_ONLY,
                DiagnosticTroubleCodeJ1939DtcKindEnum.STANDARD,
            ]
        )


class DiagnosticTypeOfDtcSupportedEnum(AREnum):
    """
    Supported Dtc Types
    """

    # DiagnosticTypeOfDtcSupportedEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.21, p.66
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # ISO11992-4 DTC format Tags: atp.EnumerationLiteralIndex=0 xml.name=ISO-11992-4
    ISO11992_4 = "ISO-11992--4"

    # ISO14229-1 DTC format (3 byte format) Tags: atp.EnumerationLiteralIndex=1 xml.name=ISO-14229-1
    ISO14229_1 = "ISO-14229--1"

    # ISO15031-6 DTC format (2 byte format) Tags: atp.EnumerationLiteralIndex=2 xml.name=ISO-15031-6
    ISO15031_6 = "ISO-15031--6"

    # SAEJ1939-73 DTC format Tags: atp.EnumerationLiteralIndex=3 xml.name=SAE-J-1939-73
    SAEJ1939_73 = "SAE-J-1939--73"

    # SAE_J2012-DA_DTCFormat_00 (3 byte format) Tags: atp.EnumerationLiteralIndex=4 xml.name=SAE-J-2012-DA
    SAEJ2012_DA = "SAE-J-2012--DA"

    def __init__(self):
        super().__init__(
            [
                DiagnosticTypeOfDtcSupportedEnum.ISO11992_4,
                DiagnosticTypeOfDtcSupportedEnum.ISO14229_1,
                DiagnosticTypeOfDtcSupportedEnum.ISO15031_6,
                DiagnosticTypeOfDtcSupportedEnum.SAEJ1939_73,
                DiagnosticTypeOfDtcSupportedEnum.SAEJ2012_DA,
            ]
        )


class DiagnosticTypeOfFreezeFrameRecordNumerationEnum(AREnum):
    """
    FreezeFrame record numeration type
    """

    # DiagnosticTypeOfFreezeFrameRecordNumerationEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.172, p.184
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Freeze frame records will be numbered consecutive starting by 1 in their chronological order. Tags: atp.EnumerationLiteralIndex=0
    CALCULATED = "CALCULATED"

    # Freeze frame records will be numbered based on the given configuration in their chronological order. Tags: atp.EnumerationLiteralIndex=1
    CONFIGURED = "CONFIGURED"

    def __init__(self):
        super().__init__(
            [
                DiagnosticTypeOfFreezeFrameRecordNumerationEnum.CALCULATED,
                DiagnosticTypeOfFreezeFrameRecordNumerationEnum.CONFIGURED,
            ]
        )


class DiagnosticUdsSeverityEnum(AREnum):
    """
    Severity types for a DTC according to ISO 14229-1.
    """

    # DiagnosticUdsSeverityEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.177, p.187
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Check at next halt. Tags: atp.EnumerationLiteralIndex=0
    CHECK_AT_NEXT_HALT = "CHECK-AT-NEXT-HALT"

    # Check immediately. Tags: atp.EnumerationLiteralIndex=1
    IMMEDIATELY = "IMMEDIATELY"

    # Maintenance required. Tags: atp.EnumerationLiteralIndex=2
    MAINTENANCE_ONLY = "MAINTENANCE-ONLY"

    # No severity information available. Tags: atp.EnumerationLiteralIndex=3
    NO_SEVERITY = "NO-SEVERITY"

    def __init__(self):
        super().__init__(
            [
                DiagnosticUdsSeverityEnum.CHECK_AT_NEXT_HALT,
                DiagnosticUdsSeverityEnum.IMMEDIATELY,
                DiagnosticUdsSeverityEnum.MAINTENANCE_ONLY,
                DiagnosticUdsSeverityEnum.NO_SEVERITY,
            ]
        )


class DiagnosticWwhObdDtcClassEnum(AREnum):
    """
    This meta-class represents the ability to model severity classes of an WWH-OBD DTC.
    """

    # DiagnosticWwhObdDtcClassEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.179, p.188
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # This attribute represents the severity class A. Tags: atp.EnumerationLiteralIndex=0
    DEM_DTC_WWH_OBD_CLASS_A = "DEM-DTC-WWH-OBD-CLASS-A"

    # This attribute represents the severity class B1. Tags: atp.EnumerationLiteralIndex=1
    DEM_DTC_WWH_OBD_CLASS_B1 = "DEM-DTC-WWH-OBD-CLASS-B-1"

    # This attribute represents the severity class B2. Tags: atp.EnumerationLiteralIndex=2
    DEM_DTC_WWH_OBD_CLASS_B2 = "DEM-DTC-WWH-OBD-CLASS-B-2"

    # This attribute represents the severity class C. Tags: atp.EnumerationLiteralIndex=3
    DEM_DTC_WWH_OBD_CLASS_C = "DEM-DTC-WWH-OBD-CLASS-C"

    # This attribute represents the option to intentionally not describe a dedicated severity class of an WWH-OBD DTC. Tags: atp.EnumerationLiteralIndex=4
    DEM_DTC_WWH_OBD_CLASS_NO_INFORMATION = "DEM-DTC-WWH-OBD-CLASS-NO-INFORMATION"

    def __init__(self):
        super().__init__(
            [
                DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_A,
                DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_B1,
                DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_B2,
                DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_C,
                DiagnosticWwhObdDtcClassEnum.DEM_DTC_WWH_OBD_CLASS_NO_INFORMATION,
            ]
        )


class EthGlobalTimeMessageFormatEnum(AREnum):
    """
    Specifies which message formats are available to for the Ethernet time sync protocol.

    # EthGlobalTimeMessageFormatEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.16, p.868
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods; serialized as an enumeration literal on the consuming attribute messageCompliance)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    """

    # Message format according to IEEE 802.1AS standard. Tags: atp.EnumerationLiteralIndex=0 xml.name=IEEE802-1AS
    IEEE802_1AS = "IEEE802-1AS"

    # Message format according to IEEE 802.1AS standard with AUTOSAR extensions. Tags: atp.EnumerationLiteralIndex=1 xml.name=IEEE802-1AS-AUTOSAR
    IEEE802_1AS_AUTOSAR = "IEEE802-1AS-AUTOSAR"

    def __init__(self):
        super().__init__(
            [
                EthGlobalTimeMessageFormatEnum.IEEE802_1AS,
                EthGlobalTimeMessageFormatEnum.IEEE802_1AS_AUTOSAR,
            ]
        )


class SeverityEnum(AREnum):
    """
    This enumeration represents the severity levels of a restriction. Tags: atp.Recommendation=FOR_STANDARDIZATION
    """

    # SeverityEnum method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.7, p.87
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on the consuming class attribute
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The severity level error.
    ERROR = "ERROR"

    # The severity level info.
    INFO = "INFO"

    # The severity level warning.
    WARNING = "WARNING"

    def __init__(self):
        super().__init__(
            [
                SeverityEnum.ERROR,
                SeverityEnum.INFO,
                SeverityEnum.WARNING,
            ]
        )


class DataExchangePointKind(AREnum):
    """
    This enumeration represents the kind of a DataExchangePoint.
    """

    # DataExchangePointKind method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.3, p.79
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on the consuming class attribute
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The DataExchangePoint represents the agreed content between producer and consumer.
    AGREED = "AGREED"

    # The DataExchangePoint represents the view of a consumer.
    CONSUMER = "CONSUMER"

    # The DataExchangePoint represents the view of a producer.
    PRODUCER = "PRODUCER"

    def __init__(self):
        super().__init__(
            [
                DataExchangePointKind.AGREED,
                DataExchangePointKind.CONSUMER,
                DataExchangePointKind.PRODUCER,
            ]
        )


class DefaultValueApplicationStrategyEnum(AREnum):
    """
    This enumeration specifies how to handle AUTOSAR defined default values.
    """

    # DefaultValueApplicationStrategyEnum method parity checklist:
    # Spec: AUTOSAR_FO_TPS_StandardizationTemplate.pdf, Table 6.33, p.112
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on the consuming class attribute
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The default value shall be applied if the revision is updated.
    DEFAULT_IF_REVISION_UPDATE = "DEFAULT-IF-REVISION-UPDATE"

    # The default value shall be applied if the value is undefined.
    DEFAULT_IF_UNDEFINED = "DEFAULT-IF-UNDEFINED"

    # No default value shall be applied.
    NO_DEFAULT = "NO-DEFAULT"

    def __init__(self):
        super().__init__(
            [
                DefaultValueApplicationStrategyEnum.DEFAULT_IF_REVISION_UPDATE,
                DefaultValueApplicationStrategyEnum.DEFAULT_IF_UNDEFINED,
                DefaultValueApplicationStrategyEnum.NO_DEFAULT,
            ]
        )


class SecurityEventContextDataSourceEnum(AREnum):
    """
    This enumeration controls the elements used to creating the resulting qualified security event Tags: atp.Status=candidate
    """

    # SecurityEventContextDataSourceEnum method parity checklist:
    # Spec: AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf, Table 4.8, p.25
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on SecurityEventAggregationFilter.contextDataSource
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Context data of first received security event shall be used for resulting qualified security event. Tags: atp.EnumerationLiteralIndex=0 atp.Status=candidate
    USE_FIRST_CONTEXT_DATA = "USE-FIRST-CONTEXT-DATA"

    # Context data of last received security event shall be used for resulting qualified security event. Tags: atp.EnumerationLiteralIndex=1 atp.Status=candidate
    USE_LAST_CONTEXT_DATA = "USE-LAST-CONTEXT-DATA"

    def __init__(self):
        super().__init__(
            [
                SecurityEventContextDataSourceEnum.USE_FIRST_CONTEXT_DATA,
                SecurityEventContextDataSourceEnum.USE_LAST_CONTEXT_DATA,
            ]
        )


class SecurityEventReportingModeEnum(AREnum):
    """
    This enumeration controls the reporting mode of a security event. Tags: atp.Status=candidate
    """

    # SecurityEventReportingModeEnum method parity checklist:
    # Spec: AUTOSAR_FO_TPS_SecurityExtractTemplate.pdf, Table 4.14, p.36
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on SecurityEventContextProps.defaultReportingMode
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Only the main security event properties such as its ID are processed. Any additional context data (if existing) is discarded. Tags: atp.EnumerationLiteralIndex=1 atp.Status=candidate
    BRIEF = "BRIEF"

    # The reported security event without its context data (if existing) is processed further but the filter chain is bypassed. Tags: atp.EnumerationLiteralIndex=3 atp.Status=candidate
    BRIEF_BYPASSING_FILTERS = "BRIEF-BYPASSING-FILTERS"

    # The main properties and the context data (if existing) of the reported security event are processed further. Tags: atp.EnumerationLiteralIndex=2 atp.Status=candidate
    DETAILED = "DETAILED"

    # The reported security event including its context data (if existing) is processed further but the filter chain is bypassed. Tags: atp.EnumerationLiteralIndex=4 atp.Status=candidate
    DETAILED_BYPASSING_FILTERS = "DETAILED-BYPASSING-FILTERS"

    # The reported security event is not further processed by the IdsM and therefore discarded. Tags: atp.EnumerationLiteralIndex=0 atp.Status=candidate
    OFF = "OFF"

    def __init__(self):
        super().__init__(
            [
                SecurityEventReportingModeEnum.BRIEF,
                SecurityEventReportingModeEnum.BRIEF_BYPASSING_FILTERS,
                SecurityEventReportingModeEnum.DETAILED,
                SecurityEventReportingModeEnum.DETAILED_BYPASSING_FILTERS,
                SecurityEventReportingModeEnum.OFF,
            ]
        )


class FMFeatureSelectionState(AREnum):
    """
    Defines how a particular FMFeature contributes to a FMFSelectionSet.
    """

    # FMFeatureSelectionState method parity checklist:
    # Spec: AUTOSAR_FO_TPS_FeatureModelExchangeFormat.pdf, Table 5.3, p.41
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on FMFeatureSelection.state
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The feature is excluded from the selection. Tags: atp.EnumerationLiteralIndex=0
    DESELECTED = "DESELECTED"

    # The feature is included in the selection. Tags: atp.EnumerationLiteralIndex=1
    SELECTED = "SELECTED"

    # It is not yet decided whether the feature shall be included into or excluded from the selection. Tags: atp.EnumerationLiteralIndex=2
    UNDECIDED = "UNDECIDED"

    def __init__(self):
        super().__init__(
            [
                FMFeatureSelectionState.DESELECTED,
                FMFeatureSelectionState.SELECTED,
                FMFeatureSelectionState.UNDECIDED,
            ]
        )


class FrArTpAckType(AREnum):
    """Type of Acknowledgement."""

    # FrArTpAckType method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.249, p.604
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on FlexrayArTpChannel.ackType
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Acknowledgement with retry. Tags: atp.EnumerationLiteralIndex=1
    ENUM_ACK_WITH_RT = "ACK-WITH-RT"

    # Acknowledgement without retry. Tags: atp.EnumerationLiteralIndex=0
    ENUM_ACK_WITHOUT_RT = "ACK-WITHOUT-RT"

    # No acknowledgement. Tags: atp.EnumerationLiteralIndex=2
    ENUM_NO_ACK = "NO-ACK"

    def __init__(self):
        super().__init__(
            [
                FrArTpAckType.ENUM_ACK_WITH_RT,
                FrArTpAckType.ENUM_ACK_WITHOUT_RT,
                FrArTpAckType.ENUM_NO_ACK,
            ]
        )


class GlobalTimeCrcSupportEnum(AREnum):
    """
    This enumeration is used to define whether and how CRC on the TX side shall be utilized.

    # GlobalTimeCrcSupportEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.25, p.880
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods; serialized as an enumeration literal on the consuming attribute crcSecured)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    """

    # This indicates that CRC is not supported Tags: atp.EnumerationLiteralIndex=0
    CRC_NOT_SUPPORTED = "CRC-NOT-SUPPORTED"

    # This indicates that CRC is supported Tags: atp.EnumerationLiteralIndex=1
    CRC_SUPPORTED = "CRC-SUPPORTED"

    def __init__(self):
        super().__init__(
            [
                GlobalTimeCrcSupportEnum.CRC_NOT_SUPPORTED,
                GlobalTimeCrcSupportEnum.CRC_SUPPORTED,
            ]
        )


class GlobalTimeCrcValidationEnum(AREnum):
    """
    This enumeration provides values for the evaluation of the CRC

    # GlobalTimeCrcValidationEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.26, p.880
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods; serialized as an enumeration literal on the consuming attribute crcValidated)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    """

    # The CRC is supposed to be ignored Tags: atp.EnumerationLiteralIndex=0
    CRC_IGNORED = "CRC-IGNORED"

    # The CRC is not supposed to be present. If CRC is present the message is ignored. Tags: atp.EnumerationLiteralIndex=1
    CRC_NOT_VALIDATED = "CRC-NOT-VALIDATED"

    # Either the CRC is present and then shall be validated or the CRC is not present and no CRC check is done. Tags: atp.EnumerationLiteralIndex=3
    CRC_OPTIONAL = "CRC-OPTIONAL"

    # This CRC is supposed to be validated. Tags: atp.EnumerationLiteralIndex=2
    CRC_VALIDATED = "CRC-VALIDATED"

    def __init__(self):
        super().__init__(
            [
                GlobalTimeCrcValidationEnum.CRC_IGNORED,
                GlobalTimeCrcValidationEnum.CRC_NOT_VALIDATED,
                GlobalTimeCrcValidationEnum.CRC_OPTIONAL,
                GlobalTimeCrcValidationEnum.CRC_VALIDATED,
            ]
        )


class GlobalTimeIcvSupportEnum(AREnum):
    """
    Defines whether an Integrity Check Value (ICV) shall be added to the sent time sync messages. Tags: atp.Status=candidate

    # GlobalTimeIcvSupportEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.27, p.880
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods; serialized as an enumeration literal on the consuming attribute icvSecured)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    """

    # The ICV is not supported Tags: atp.EnumerationLiteralIndex=1
    ICV_NOT_SUPPORTED = "ICV-NOT-SUPPORTED"

    # The ICV is supported Tags: atp.EnumerationLiteralIndex=0
    ICV_SUPPORTED = "ICV-SUPPORTED"

    def __init__(self):
        super().__init__(
            [
                GlobalTimeIcvSupportEnum.ICV_NOT_SUPPORTED,
                GlobalTimeIcvSupportEnum.ICV_SUPPORTED,
            ]
        )


class GlobalTimeIcvVerificationEnum(AREnum):
    """
    This enumeration is used to define how an Integrity Check Value (ICV) shall be handled at the receiver. Tags: atp.Status=candidate

    # GlobalTimeIcvVerificationEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.28, p.881
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods; serialized as an enumeration literal on the consuming attribute icvVerification)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    """

    # If the ICV is present, then it is ignored Tags: atp.EnumerationLiteralIndex=2
    ICV_IGNORED = "ICV-IGNORED"

    # The ICV is not supposed to be present. If the ICV is present, then the message is ignored. Tags: atp.EnumerationLiteralIndex=1
    ICV_NOT_VERIFIED = "ICV-NOT-VERIFIED"

    # If the ICV is present, then it will be verified. If the ICV is not present, then this is also a valid reception (no verification required). Tags: atp.EnumerationLiteralIndex=3
    ICV_OPTIONAL = "ICV-OPTIONAL"

    # The ICV is required and will be verified. Tags: atp.EnumerationLiteralIndex=0
    ICV_VERIFIED = "ICV-VERIFIED"

    def __init__(self):
        super().__init__(
            [
                GlobalTimeIcvVerificationEnum.ICV_IGNORED,
                GlobalTimeIcvVerificationEnum.ICV_NOT_VERIFIED,
                GlobalTimeIcvVerificationEnum.ICV_OPTIONAL,
                GlobalTimeIcvVerificationEnum.ICV_VERIFIED,
            ]
        )


class GlobalTimePortRoleEnum(AREnum):
    """
    Selection of port behavior to Time Slave, Time Master or Dynamic (Time Slave or Time Master at runtime).

    # GlobalTimePortRoleEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 9.19, p.876
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods; serialized as an enumeration literal on the consuming attribute globalTimePortRole)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    """

    # Time Slave or Time Master port behavior at runtime. Tags: atp.EnumerationLiteralIndex=2
    DYNAMIC = "DYNAMIC"

    # timeMaster port behavior Tags: atp.EnumerationLiteralIndex=1
    TIME_MASTER = "TIME-MASTER"

    # TimeSlave port behavior Tags: atp.EnumerationLiteralIndex=0
    TIME_SLAVE = "TIME-SLAVE"

    def __init__(self):
        super().__init__(
            [
                GlobalTimePortRoleEnum.DYNAMIC,
                GlobalTimePortRoleEnum.TIME_MASTER,
                GlobalTimePortRoleEnum.TIME_SLAVE,
            ]
        )


class HandleTerminationAndRestartEnum(AREnum):
    """
    Controls whether an AtomicSwComponentType supports stopping and restarting.

    # HandleTerminationAndRestartEnum method parity checklist:
    # Spec: AUTOSAR_TPS_SoftwareComponentTemplate.pdf, Table 7.3, p.536 (R4.3.1)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods; serialized as an enumeration literal on the consuming attribute handleTerminationAndRestart)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1
    """

    # Supports termination. Tags: atp.EnumerationLiteralIndex=0
    CAN_BE_TERMINATED = "CAN-BE-TERMINATED"

    # Supports termination and restarting. Tags: atp.EnumerationLiteralIndex=1
    CAN_BE_TERMINATED_AND_RESTARTED = "CAN-BE-TERMINATED-AND-RESTARTED"

    # Stop and restart is not supported at all. Tags: atp.EnumerationLiteralIndex=2
    NO_SUPPORT = "NO-SUPPORT"

    def __init__(self):
        super().__init__(
            [
                HandleTerminationAndRestartEnum.CAN_BE_TERMINATED,
                HandleTerminationAndRestartEnum.CAN_BE_TERMINATED_AND_RESTARTED,
                HandleTerminationAndRestartEnum.NO_SUPPORT,
            ]
        )


class LinChecksumType(AREnum):
    """
    Use of classic or enhanced checksum is managed by the master node and it is determined per frame identifier;
    """

    # LinChecksumType method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.89, p.428
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on LinFrameTriggering.linChecksum
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Classic in communication with LIN 1.3 slave nodes Tags: atp.EnumerationLiteralIndex=0
    CLASSIC = "CLASSIC"

    # Enhanced in communication with LIN 2.0 slave nodes. Tags: atp.EnumerationLiteralIndex=1
    ENHANCED = "ENHANCED"

    def __init__(self):
        super().__init__(
            [
                LinChecksumType.CLASSIC,
                LinChecksumType.ENHANCED,
            ]
        )


class MaximumMessageLengthType(AREnum):
    """Type of Acknowledgement."""

    # MaximumMessageLengthType method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.250, p.604
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — serialized as value form on FlexrayArTpChannel.maximumMessageLength
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # SF-E allowed (SF of arbitrary length depending on FrTpPduLength), up to (2**32)-1 byte message length (all FF-x allowed). Tags: atp.EnumerationLiteralIndex=0
    ENUM_I4G = "I-4-G"

    # Up to (2**12)-1 Byte message length (No FF-Ex or SF-E or AF shall be used and recognized). Tags: atp.EnumerationLiteralIndex=1
    ENUM_ISO = "ISO"

    # As ISO, but the maximum payload length is limited to 6 byte (SF-I, FF-I, CF). This is necessary to route TP on CAN when using Extended Addressing or Mixed Addressing on CAN. Tags: atp.EnumerationLiteralIndex=2
    ENUM_ISO6 = "ISO-6"

    def __init__(self):
        super().__init__(
            [
                MaximumMessageLengthType.ENUM_I4G,
                MaximumMessageLengthType.ENUM_ISO,
                MaximumMessageLengthType.ENUM_ISO6,
            ]
        )


class SendIndicationEnum(AREnum):
    """
    This meta-class provides a way to specify in which way redundancy shall be applied on collection level.

    # SendIndicationEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 11.13, p.904
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods; serialized as an enumeration literal on the consuming attribute sendIndication)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    """

    # This value represents the requirement that any send operation of the Software Cluster is indicated. Tags: atp.EnumerationLiteralIndex=2
    ANY_SEND_OPERATION = "ANY-SEND-OPERATION"

    # This value represents the requirement that send operations of the Software Cluster are not indicated. Tags: atp.EnumerationLiteralIndex=1
    NONE = "NONE"

    def __init__(self):
        super().__init__(
            [
                SendIndicationEnum.ANY_SEND_OPERATION,
                SendIndicationEnum.NONE,
            ]
        )


class MetaClassName(ARLiteral):
    r"""
    Name of a class in the AUTOSAR Meta-Model. Tags: xml.xsd.customType=META-CLASS-NAME xml.xsd.pattern=[A-Z][a-zA-Z0-9_]* xml.xsd.type=string
    """

    # MetaClassName method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.36, p.102
    # Spec verified: R23-11 (2026-10-12, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"[A-Z][a-zA-Z0-9_]*"

    def __init__(self):
        super().__init__()


class CIdentifierWithIndex(ARLiteral):
    r"""
    This datatype represents a string, that follows the rules of C-identifiers with an index.

    Tags:

    * xml.xsd.customType=C-IDENTIFIER-WITH-INDEX
    * xml.xsd.pattern= ``[a-zA-Z_][a-zA-Z0-9_]*\[[0-9]+\]``
    * xml.xsd.type=string
    """

    # CIdentifierWithIndex method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.46, p.108
    # Spec verified: R23-11 (2026-10-12, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"[a-zA-Z_][a-zA-Z0-9_]*\[[0-9]+\]"

    def __init__(self):
        super().__init__()


class StrongRevisionLabelString(ARLiteral):
    r"""
    This primitive represents a revision label which identifies an object under version control. It represents a pattern which requires three integer numbers separated by a dot, representing from left to right MajorVersion, MinorVersion, PatchVersion and additional labels for pre-release version and build metadata.

    Legal patterns are for example:

    * 1.0.0-alpha+001
    * 1.0.0+20130313144700
    * 1.0.0-beta+exp.sha.5114f85

    Tags:

    * xml.xsd.customType=STRONG-REVISION-LABEL-STRING
    * xml.xsd.pattern= ``(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(-((0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)(\.(0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?(\+([0-9a-zA-Z-]+(\.[0-9a-zA-Z-]+)*))?
    * xml.xsd.type=string
    """

    # StrongRevisionLabelString method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 4.64, p.114
    # Spec verified: R23-11 (2026-10-14, user 9b confirmation)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    PATTERN = r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(-((0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)(\.(0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?(\+([0-9a-zA-Z-]+(\.[0-9a-zA-Z-]+)*))?"

    def __init__(self):
        super().__init__()
