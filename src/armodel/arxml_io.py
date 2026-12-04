"""Release-aware factory and facade for ARXML reading and writing."""

import xml.etree.ElementTree as ET
from typing import Dict, Optional, Type

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.parser.arxml_parser_r431 import ARXMLParserR431
from armodel.parser.arxml_parser_r2311 import ARXMLParserR2311
from armodel.release import release_from_schema_location
from armodel.writer.arxml_writer import ARXMLWriter
from armodel.writer.arxml_writer_r431 import ARXMLWriterR431
from armodel.writer.arxml_writer_r2311 import ARXMLWriterR2311

XSI_SCHEMA_LOCATION = "{http://www.w3.org/2001/XMLSchema-instance}schemaLocation"

_PARSERS: Dict[str, Type[ARXMLParser]] = {
    "4.3.1": ARXMLParserR431,
    "R23-11": ARXMLParserR2311,
}

_WRITERS: Dict[str, Type[ARXMLWriter]] = {
    "4.3.1": ARXMLWriterR431,
    "R23-11": ARXMLWriterR2311,
}


def sniff_release(filename: str) -> Optional[str]:
    """Reads the release from the document's own xsi:schemaLocation."""
    for _, element in ET.iterparse(filename, events=("start",)):
        local_name = element.tag.rsplit("}", 1)[-1]
        if local_name != "AUTOSAR":
            break
        return release_from_schema_location(element.get(XSI_SCHEMA_LOCATION))
    return None


class ARXMLParserFactory(object):
    """Simple factory: release -> reader class, base class as fallback."""

    @classmethod
    def create(cls, release: Optional[str], options: Optional[Dict] = None) -> ARXMLParser:
        parser_class = _PARSERS.get(release or "", ARXMLParser)
        return parser_class(options)

    @classmethod
    def create_from_file(cls, filename: str, options: Optional[Dict] = None) -> ARXMLParser:
        return cls.create(sniff_release(filename), options)


class ARXMLWriterFactory(object):
    """Simple factory: document release -> writer class, base class as fallback."""

    @classmethod
    def create(cls, release: Optional[str], options: Optional[Dict] = None) -> ARXMLWriter:
        writer_class = _WRITERS.get(release or "", ARXMLWriter)
        return writer_class(options)

    @classmethod
    def create_for_document(cls, document: AUTOSAR, options: Optional[Dict] = None) -> ARXMLWriter:
        release = document.getARRelease() or release_from_schema_location(document.schema_location)
        return cls.create(release, options)


def load(filename: str, document: Optional[AUTOSAR] = None, options: Optional[Dict] = None) -> AUTOSAR:
    """Loads an ARXML with the reader matching the version declared in the file."""
    target = document if document is not None else AUTOSAR.getInstance()
    ARXMLParserFactory.create_from_file(filename, options).load(filename, target)
    return target


def save(filename: str, document: AUTOSAR, options: Optional[Dict] = None) -> None:
    """Writes an ARXML with the writer matching the document release."""
    ARXMLWriterFactory.create_for_document(document, options).save(filename, document)
