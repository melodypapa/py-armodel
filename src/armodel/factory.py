"""Release-aware factories for ARXML reading and writing."""

import logging
import xml.etree.ElementTree as ET
from typing import Dict, Optional, Type

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.parser import ARXMLParser, ARXMLParserR4_3_1, ARXMLParserR23_11
from armodel.release import AUTOSARRelease
from armodel.writer.base import ARXMLWriter
from armodel.writer.legacy import (
    ARXMLWriterR2_0,
    ARXMLWriterR2_1_18,
    ARXMLWriterR2_1_20,
    ARXMLWriterR3_0_0,
    ARXMLWriterR3_0_1,
    ARXMLWriterR3_0_2,
    ARXMLWriterR3_0_3,
    ARXMLWriterR3_0_4,
    ARXMLWriterR3_0_5,
    ARXMLWriterR3_0_6,
    ARXMLWriterR3_0_7,
    ARXMLWriterR3_1_1,
    ARXMLWriterR3_1_2,
    ARXMLWriterR3_1_3,
    ARXMLWriterR3_1_4,
    ARXMLWriterR3_1_5,
    ARXMLWriterR3_2_1,
    ARXMLWriterR3_2_2,
    ARXMLWriterR3_2_3,
)
from armodel.writer.r4x import (
    ARXMLWriterR4_0_3,
    ARXMLWriterR4_1_0,
    ARXMLWriterR4_1_1,
    ARXMLWriterR4_1_2,
    ARXMLWriterR4_1_3,
    ARXMLWriterR4_2_1,
    ARXMLWriterR4_2_2,
    ARXMLWriterR4_3_0,
    ARXMLWriterR4_3_1,
    ARXMLWriterR4_4_0,
    ARXMLWriterR19_03,
    ARXMLWriterR19_11,
    ARXMLWriterR20_11,
    ARXMLWriterR21_11,
    ARXMLWriterR22_11,
    ARXMLWriterR23_11,
    ARXMLWriterR24_11,
    ARXMLWriterR25_11,
    ARXMLWriterR26_11,
)

logger = logging.getLogger(__name__)


class ARXMLParserFactory:
    """Simple factory: release -> reader class, base class as fallback."""

    XSI_SCHEMA_LOCATION = "{http://www.w3.org/2001/XMLSchema-instance}schemaLocation"
    _PARSERS: Dict[str, Type[ARXMLParser]] = {
        "4.3.1": ARXMLParserR4_3_1,
        "R23-11": ARXMLParserR23_11,
    }

    @classmethod
    def sniff_release(cls, filename: str) -> Optional[str]:
        """Reads the release from the document's own xsi:schemaLocation."""
        for _, element in ET.iterparse(filename, events=("start",)):
            local_name = element.tag.rsplit("}", 1)[-1]
            if local_name != "AUTOSAR":
                logger.debug("No AUTOSAR root element found in <%s>" % filename)
                break
            release = AUTOSARRelease.release_from_schema_location(element.get(cls.XSI_SCHEMA_LOCATION))
            if release is None:
                logger.debug("No known AUTOSAR release declared in <%s>" % filename)
            return release
        return None

    @classmethod
    def create(cls, release: Optional[str], options: Optional[Dict] = None) -> ARXMLParser:
        parser_class = cls._PARSERS.get(release or "", ARXMLParser)
        if release is not None and parser_class is ARXMLParser:
            logger.warning("No dedicated ARXML parser for release <%s>; using the base parser (%s behaviour)" % (release, AUTOSARRelease.DEFAULT_RELEASE))
        parser = parser_class(options)
        parser.release = release
        return parser

    @classmethod
    def create_from_file(cls, filename: str, options: Optional[Dict] = None) -> ARXMLParser:
        return cls.create(cls.sniff_release(filename), options)

    @classmethod
    def load(cls, filename: str, document: Optional[AUTOSAR] = None, options: Optional[Dict] = None) -> AUTOSAR:
        """Loads an ARXML with the reader matching the version declared in the file."""
        target = document if document is not None else AUTOSAR.getInstance()
        cls.create_from_file(filename, options).load(filename, target)
        return target


class ARXMLWriterFactory:
    """Simple factory: document release -> writer class, base class as fallback."""

    _WRITERS: Dict[str, Type[ARXMLWriter]] = {
        "2.0": ARXMLWriterR2_0,
        "2.1.18": ARXMLWriterR2_1_18,
        "2.1.20": ARXMLWriterR2_1_20,
        "3.0.0": ARXMLWriterR3_0_0,
        "3.0.1": ARXMLWriterR3_0_1,
        "3.0.2": ARXMLWriterR3_0_2,
        "3.0.3": ARXMLWriterR3_0_3,
        "3.0.4": ARXMLWriterR3_0_4,
        "3.0.5": ARXMLWriterR3_0_5,
        "3.0.6": ARXMLWriterR3_0_6,
        "3.0.7": ARXMLWriterR3_0_7,
        "3.1.1": ARXMLWriterR3_1_1,
        "3.1.2": ARXMLWriterR3_1_2,
        "3.1.3": ARXMLWriterR3_1_3,
        "3.1.4": ARXMLWriterR3_1_4,
        "3.1.5": ARXMLWriterR3_1_5,
        "3.2.1": ARXMLWriterR3_2_1,
        "3.2.2": ARXMLWriterR3_2_2,
        "3.2.3": ARXMLWriterR3_2_3,
        "4.0.3": ARXMLWriterR4_0_3,
        "4.1.0": ARXMLWriterR4_1_0,
        "4.1.1": ARXMLWriterR4_1_1,
        "4.1.2": ARXMLWriterR4_1_2,
        "4.1.3": ARXMLWriterR4_1_3,
        "4.2.1": ARXMLWriterR4_2_1,
        "4.2.2": ARXMLWriterR4_2_2,
        "4.3.0": ARXMLWriterR4_3_0,
        "4.3.1": ARXMLWriterR4_3_1,
        "4.4.0": ARXMLWriterR4_4_0,
        "R19-03": ARXMLWriterR19_03,
        "R19-11": ARXMLWriterR19_11,
        "R20-11": ARXMLWriterR20_11,
        "R21-11": ARXMLWriterR21_11,
        "R22-11": ARXMLWriterR22_11,
        "R23-11": ARXMLWriterR23_11,
        "R24-11": ARXMLWriterR24_11,
        "R25-11": ARXMLWriterR25_11,
        "R26-11": ARXMLWriterR26_11,
    }

    @classmethod
    def create(cls, release: Optional[str], options: Optional[Dict] = None) -> ARXMLWriter:
        writer_class = cls._WRITERS.get(release, ARXMLWriterR4_0_3)
        if release is not None and release not in cls._WRITERS:
            logger.warning("No dedicated ARXML writer for release <%s>; using %s" % (release, writer_class.__name__))
        writer = writer_class(options)
        writer.release = release
        return writer

    @classmethod
    def create_for_document(cls, document: AUTOSAR, options: Optional[Dict] = None) -> ARXMLWriter:
        release = document.getARRelease() or AUTOSARRelease.release_from_schema_location(document.schema_location)
        return cls.create(release, options)

    @classmethod
    def save(cls, filename: str, document: AUTOSAR, options: Optional[Dict] = None) -> None:
        """Writes an ARXML with the writer matching the document release."""
        cls.create_for_document(document, options).save(filename, document)
