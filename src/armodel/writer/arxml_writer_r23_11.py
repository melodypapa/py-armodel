"""AUTOSAR R23-11 writer."""

from armodel.writer.arxml_writer import ARXMLWriter


class ARXMLWriterR23_11(ARXMLWriter):
    """Writer for AUTOSAR R23-11.

    The base class already implements the R23-11 behaviour; this class exists so the
    factory can select the release explicitly and host future R23-11-only overrides.
    """
