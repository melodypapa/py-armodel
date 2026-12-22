"""Model tests for SerializationTechnology (legacy; R4.2.1 AUTOSAR_TPS_SystemTemplate.pdf
Table 6.143, p.292; R23-11 XSD SERIALIZATION-TECHNOLOGY, atp.Status="removed")."""

import inspect
import typing

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import String
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import SerializationTechnology

CLASS_NOTE = (
    "Identifies the used serialization technology. The corresponding serialization plugin has to be provided on each "
    "affected ECU by the integrator. Tags: atp.Status=draft; atp.recommendedPackage=SerializationTechnologies"
)
PROTOCOL_NOTE = "Payload serialization technology."
VERSION_NOTE = "Version of the used serialization technology."


def _string(value: str) -> String:
    s = String()
    s.setValue(value)
    return s


class TestSerializationTechnology:
    def test_class_docstring_note(self):
        assert inspect.cleandoc(SerializationTechnology.__doc__) == CLASS_NOTE

    def test_init_has_no_docstring(self):
        assert SerializationTechnology.__init__.__doc__ is None

    def test_member_docstrings_verbatim(self):
        for name, note in (
            ("getProtocol", PROTOCOL_NOTE),
            ("setProtocol", PROTOCOL_NOTE),
            ("getVersion", VERSION_NOTE),
            ("setVersion", VERSION_NOTE),
        ):
            doc = inspect.cleandoc(getattr(SerializationTechnology, name).__doc__)
            assert doc.splitlines()[0] == note, name

    def test_inheritance(self):
        assert issubclass(SerializationTechnology, ARElement)

    def test_initialization(self):
        tech = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        assert tech.getShortName() == "Tech1"
        assert tech.getProtocol() is None
        assert tech.getVersion() is None

    def test_get_set_protocol(self):
        tech = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        value = _string("SOMEIP")
        assert tech.setProtocol(value) is tech
        assert tech.getProtocol() is value
        assert tech.getProtocol().getValue() == "SOMEIP"
        tech.setProtocol(None)
        assert tech.getProtocol() is value

    def test_get_set_version(self):
        tech = SerializationTechnology(AUTOSAR.getInstance(), "Tech1")
        value = _string("1.0")
        assert tech.setVersion(value) is tech
        assert tech.getVersion() is value
        assert tech.getVersion().getValue() == "1.0"
        tech.setVersion(None)
        assert tech.getVersion() is value

    def test_annotations(self):
        cls = SerializationTechnology
        assert typing.get_type_hints(cls.getProtocol).get("return") == typing.Optional[String]
        assert typing.get_type_hints(cls.getVersion).get("return") == typing.Optional[String]
