"""Release-aware factory and facade for ARXML reading and writing."""

import logging
import xml.etree.ElementTree as ET
from typing import Dict, Optional, Type

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.parser.arxml_parser_r4_3_1 import ARXMLParserR4_3_1
from armodel.parser.arxml_parser_r23_11 import ARXMLParserR23_11
from armodel.release import DEFAULT_RELEASE, R4_NAMESPACE, release_from_schema_location, releases_for_namespace
from armodel.writer.arxml_writer import ARXMLWriter
from armodel.writer.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.arxml_writer_r23_11 import ARXMLWriterR23_11

logger = logging.getLogger(__name__)

XSI_SCHEMA_LOCATION = "{http://www.w3.org/2001/XMLSchema-instance}schemaLocation"

_PARSERS: Dict[str, Type[ARXMLParser]] = {
    "4.3.1": ARXMLParserR4_3_1,
    "R23-11": ARXMLParserR23_11,
}

_WRITERS: Dict[str, Type[ARXMLWriter]] = {
    "4.3.1": ARXMLWriterR4_3_1,
    "R23-11": ARXMLWriterR23_11,
}


def _release_from_root_namespace(element, filename: str) -> Optional[str]:
    if not isinstance(element.tag, str) or not element.tag.startswith("{"):
        return None
    namespace = element.tag[1 : element.tag.index("}")]
    candidates = releases_for_namespace(namespace)
    if not candidates:
        return None
    if len(candidates) == 1:
        return candidates[0]
    release = candidates[-1]
    if namespace != R4_NAMESPACE:
        logger.warning(
            "Root namespace <%s> matches the AUTOSAR releases <%s> in <%s>; assuming the latest <%s>",
            namespace,
            ", ".join(candidates),
            filename,
            release,
        )
    return release


def sniff_release(filename: str) -> Optional[str]:
    """Reads the release from the document's own xsi:schemaLocation or root namespace."""
    for _, element in ET.iterparse(filename, events=("start",)):
        local_name = element.tag.rsplit("}", 1)[-1]
        if local_name != "AUTOSAR":
            logger.debug("No AUTOSAR root element found in <%s>" % filename)
            break
        release = release_from_schema_location(element.get(XSI_SCHEMA_LOCATION))
        if release is None:
            release = _release_from_root_namespace(element, filename)
        if release is None:
            logger.debug("No known AUTOSAR release declared in <%s>" % filename)
        return release
    return None


class ARXMLParserFactory(object):
    """Simple factory: release -> reader class, base class as fallback."""

    @classmethod
    def create(cls, release: Optional[str], options: Optional[Dict] = None) -> ARXMLParser:
        parser_class = _PARSERS.get(release or "", ARXMLParser)
        if release is not None and parser_class is ARXMLParser:
            logger.warning("No dedicated ARXML parser for release <%s>; using the base parser (%s behaviour)" % (release, DEFAULT_RELEASE))
        parser = parser_class(options)
        parser.release = release
        return parser

    @classmethod
    def create_from_file(cls, filename: str, options: Optional[Dict] = None) -> ARXMLParser:
        release = (options or {}).get("release") or sniff_release(filename)
        return cls.create(release, options)


class ARXMLWriterFactory(object):
    """Simple factory: document release -> writer class, base class as fallback."""

    @classmethod
    def create(cls, release: Optional[str], options: Optional[Dict] = None) -> ARXMLWriter:
        writer_class = _WRITERS.get(release or "", ARXMLWriter)
        if release is not None and writer_class is ARXMLWriter:
            logger.warning("No dedicated ARXML writer for release <%s>; using the base writer (%s behaviour)" % (release, DEFAULT_RELEASE))
        writer = writer_class(options)
        writer.release = release
        return writer

    @classmethod
    def create_for_document(cls, document: AUTOSAR, options: Optional[Dict] = None) -> ARXMLWriter:
        release = (options or {}).get("release") or document.getARRelease() or release_from_schema_location(document.schema_location)
        return cls.create(release, options)


def load(filename: str, document: Optional[AUTOSAR] = None, options: Optional[Dict] = None) -> AUTOSAR:
    """Loads an ARXML with the reader matching the version declared in the file."""
    target = document if document is not None else AUTOSAR.getInstance()
    ARXMLParserFactory.create_from_file(filename, options).load(filename, target)
    return target


def save(filename: str, document: AUTOSAR, options: Optional[Dict] = None) -> None:
    """Writes an ARXML with the writer matching the document release."""
    ARXMLWriterFactory.create_for_document(document, options).save(filename, document)
