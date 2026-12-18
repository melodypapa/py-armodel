"""Release-aware factory and facade for ARXML reading and writing."""

import logging  # noqa: I001  (generated writer imports between markers)
import xml.etree.ElementTree as ET
from typing import Dict, Optional, Type

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.parser.arxml_parser import ARXMLParser
from armodel.release import DEFAULT_RELEASE, R4_NAMESPACE, release_from_schema_location, releases_for_namespace
from armodel.writer.arxml_writer import ARXMLWriter

# BEGIN GENERATED WRITER IMPORTS
from armodel.writer.arxml_writer_r19_11 import ARXMLWriterR19_11
from armodel.writer.arxml_writer_r20_11 import ARXMLWriterR20_11
from armodel.writer.arxml_writer_r21_11 import ARXMLWriterR21_11
from armodel.writer.arxml_writer_r22_11 import ARXMLWriterR22_11
from armodel.writer.arxml_writer_r23_11 import ARXMLWriterR23_11
from armodel.writer.arxml_writer_r24_11 import ARXMLWriterR24_11
from armodel.writer.arxml_writer_r25_11 import ARXMLWriterR25_11
from armodel.writer.arxml_writer_r26_11 import ARXMLWriterR26_11
from armodel.writer.arxml_writer_r3_0_1 import ARXMLWriterR3_0_1
from armodel.writer.arxml_writer_r3_0_2 import ARXMLWriterR3_0_2
from armodel.writer.arxml_writer_r3_0_3 import ARXMLWriterR3_0_3
from armodel.writer.arxml_writer_r3_0_6 import ARXMLWriterR3_0_6
from armodel.writer.arxml_writer_r3_2_1 import ARXMLWriterR3_2_1
from armodel.writer.arxml_writer_r3_2_2 import ARXMLWriterR3_2_2
from armodel.writer.arxml_writer_r3_2_3 import ARXMLWriterR3_2_3
from armodel.writer.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.arxml_writer_r4_1_1 import ARXMLWriterR4_1_1
from armodel.writer.arxml_writer_r4_2_1 import ARXMLWriterR4_2_1
from armodel.writer.arxml_writer_r4_2_2 import ARXMLWriterR4_2_2
from armodel.writer.arxml_writer_r4_3_0 import ARXMLWriterR4_3_0
from armodel.writer.arxml_writer_r4_3_1 import ARXMLWriterR4_3_1
from armodel.writer.arxml_writer_r4_4_0 import ARXMLWriterR4_4_0
# END GENERATED WRITER IMPORTS
logger = logging.getLogger(__name__)

XSI_SCHEMA_LOCATION = "{http://www.w3.org/2001/XMLSchema-instance}schemaLocation"

# BEGIN GENERATED RELEASE WRITERS
_WRITERS: Dict[str, Type[ARXMLWriter]] = {
    "3.0.1": ARXMLWriterR3_0_1,
    "3.0.2": ARXMLWriterR3_0_2,
    "3.0.3": ARXMLWriterR3_0_3,
    "3.0.4": ARXMLWriterR3_0_3,
    "3.0.5": ARXMLWriterR3_0_3,
    "3.0.6": ARXMLWriterR3_0_6,
    "3.0.7": ARXMLWriterR3_0_6,
    "3.1.1": ARXMLWriterR3_0_3,
    "3.1.2": ARXMLWriterR3_0_3,
    "3.1.3": ARXMLWriterR3_0_3,
    "3.1.4": ARXMLWriterR3_0_6,
    "3.1.5": ARXMLWriterR3_0_6,
    "3.2.1": ARXMLWriterR3_2_1,
    "3.2.2": ARXMLWriterR3_2_2,
    "3.2.3": ARXMLWriterR3_2_3,
    "4.0.3": ARXMLWriterR4_0_3,
    "4.1.1": ARXMLWriterR4_1_1,
    "4.1.2": ARXMLWriterR4_1_1,
    "4.1.3": ARXMLWriterR4_1_1,
    "4.2.1": ARXMLWriterR4_2_1,
    "4.2.2": ARXMLWriterR4_2_2,
    "4.3.0": ARXMLWriterR4_3_0,
    "4.3.1": ARXMLWriterR4_3_1,
    "4.4.0": ARXMLWriterR4_4_0,
    "R19-03": ARXMLWriterR4_4_0,
    "R19-11": ARXMLWriterR19_11,
    "R20-11": ARXMLWriterR20_11,
    "R21-11": ARXMLWriterR21_11,
    "R22-11": ARXMLWriterR22_11,
    "R23-11": ARXMLWriterR23_11,
    "R24-11": ARXMLWriterR24_11,
    "R25-11": ARXMLWriterR25_11,
    "R26-11": ARXMLWriterR26_11,
}
# END GENERATED RELEASE WRITERS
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
    """Factory for the release-agnostic union reader."""

    @classmethod
    def create(cls, release: Optional[str], options: Optional[Dict] = None) -> ARXMLParser:
        parser = ARXMLParser(options)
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
