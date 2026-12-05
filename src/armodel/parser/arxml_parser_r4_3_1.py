"""AUTOSAR R4.3.1 reader."""

from armodel.parser.arxml_parser import ARXMLParser


class ARXMLParserR4_3_1(ARXMLParser):
    """Reader for AUTOSAR R4.3.1.

    The base class reads the union of all supported releases (tags a release does
    not define are simply absent), so this class hosts no overrides; it exists so
    the factory can select the release explicitly.
    """
