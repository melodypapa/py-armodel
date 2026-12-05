"""AUTOSAR R23-11 reader."""

from armodel.parser.arxml_parser import ARXMLParser


class ARXMLParserR23_11(ARXMLParser):
    """Reader for AUTOSAR R23-11.

    The base class already implements the R23-11 behaviour; this class exists so the
    factory can select the release explicitly and host future R23-11-only overrides.
    """
