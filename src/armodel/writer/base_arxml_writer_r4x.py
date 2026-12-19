"""Abstract base for the AUTOSAR 4.x ARXML writers."""

from armodel.writer.arxml_writer import ARXMLWriter


class BaseARXMLWriterR4x(ARXMLWriter):
    """Common base of the AUTOSAR 4.x writers."""

    def __init__(self, options=None) -> None:
        if type(self) is BaseARXMLWriterR4x:
            raise TypeError("BaseARXMLWriterR4x is an abstract class.")
        super().__init__(options)
