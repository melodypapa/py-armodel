"""
Tests for writing ARObject XML attributes (S checksum, T timestamp) — Table 6.1.
The uuid attribute (Table 4.4) is owned by Identifiable and is emitted by
writeIdentifiable — covered in tests/test_armodel/writer/test_identifiable.py.
"""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import (
    ARObject,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    Boolean,
    DateTime,
    Integer,
    Numerical,
    String,
)
from armodel.writer.base.abstract_arxml_writer import AbstractARXMLWriter


class ConcreteARObject(ARObject):
    pass


def _make_writer():
    return AbstractARXMLWriter.__new__(AbstractARXMLWriter)


class TestWriteARObjectAttributes:
    def test_write_checksum_timestamp(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")

        obj = ConcreteARObject()
        checksum = String()
        checksum.setValue("checksum-1")
        timestamp = DateTime()
        timestamp.setValue("2009-07-23T13:38:00Z")
        obj.setChecksum(checksum)
        obj.setTimestamp(timestamp)

        writer.writeARObject(element, obj)

        assert element.attrib["S"] == "checksum-1"
        assert element.attrib["T"] == "2009-07-23T13:38:00Z"
        assert "UUID" not in element.attrib

    def test_write_identifiable_emits_no_uuid(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")

        obj = ConcreteARObject()
        writer.writeARObject(element, obj)

        assert "S" not in element.attrib
        assert "T" not in element.attrib
        assert "UUID" not in element.attrib

    def test_write_attributes_absent(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")

        writer.writeARObject(element, ConcreteARObject())

        assert "S" not in element.attrib
        assert "T" not in element.attrib
        assert "UUID" not in element.attrib

    def test_write_timestamp_only(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")

        obj = ConcreteARObject()
        timestamp = DateTime()
        timestamp.setValue("2009-07-23")
        obj.setTimestamp(timestamp)

        writer.writeARObject(element, obj)

        assert element.attrib["T"] == "2009-07-23"
        assert "S" not in element.attrib


class TestSetElementOptionalAttrib:
    def test_sets_attribute_when_value_present(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")
        value = String()
        value.setValue("checksum-1")

        writer.setElementOptionalAttrib(element, "S", value)

        assert element.attrib["S"] == "checksum-1"

    def test_ignores_none_value(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")

        writer.setElementOptionalAttrib(element, "S", None)

        assert "S" not in element.attrib

    def test_ignores_literal_without_value(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")

        writer.setElementOptionalAttrib(element, "S", String())

        assert "S" not in element.attrib

    def test_sets_boolean_and_numerical_attrib(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")
        flag = Boolean()
        flag.setValue("true")
        limit = Numerical()
        limit.setValue("1.5")

        writer.setElementOptionalBooleanAttrib(element, "FLAG", flag)
        writer.setElementOptionalNumericalAttrib(element, "LIMIT", limit)

        assert element.attrib["FLAG"] == "true"
        assert element.attrib["LIMIT"] == "1.5"

    def test_ignores_unset_boolean_and_numerical_attrib(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")

        writer.setElementOptionalBooleanAttrib(element, "FLAG", Boolean())
        writer.setElementOptionalNumericalAttrib(element, "LIMIT", Numerical())

        assert "FLAG" not in element.attrib
        assert "LIMIT" not in element.attrib

    def test_sets_string_attrib(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")
        value = String()
        value.setValue("text")

        writer.setElementOptionalStringAttrib(element, "NAME", value)

        assert element.attrib["NAME"] == "text"

    def test_sets_str_attrib(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")

        writer.setElementOptionalStrAttrib(element, "BASE", "pkg/type")
        writer.setElementOptionalStrAttrib(element, "DEST", None)
        writer.setElementOptionalStrAttrib(element, "EMPTY", "")

        assert element.attrib["BASE"] == "pkg/type"
        assert "DEST" not in element.attrib
        assert "EMPTY" not in element.attrib

    def test_sets_boolean_attrib(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")
        value = Boolean()
        value.setValue("true")

        writer.setElementOptionalBooleanAttrib(element, "FLAG", value)

        assert element.attrib["FLAG"] == "true"

    def test_ignores_unset_boolean_attrib(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")

        writer.setElementOptionalBooleanAttrib(element, "FLAG", Boolean())

        assert "FLAG" not in element.attrib

    def test_sets_integer_attrib(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")
        value = Integer()
        value.setValue("3")

        writer.setElementOptionalIntegerAttrib(element, "COLS", value)

        assert element.attrib["COLS"] == "3"

    def test_sets_numerical_attrib(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")
        value = Numerical()
        value.setValue("1.5")

        writer.setElementOptionalNumericalAttrib(element, "LIMIT", value)

        assert element.attrib["LIMIT"] == "1.5"

    def test_ignores_unset_numerical_attrib(self):
        writer = _make_writer()
        element = ET.Element("SHORT-NAME")

        writer.setElementOptionalNumericalAttrib(element, "LIMIT", Numerical())

        assert "LIMIT" not in element.attrib

    def test_sets_enum_attrib(self):
        from armodel.models.M2.MSR.Documentation.TextModel.InlineAttributeEnums import ResolutionPolicyEnum

        writer = _make_writer()
        element = ET.Element("XREF")
        value = ResolutionPolicyEnum().setValue("SLOPPY")

        writer.setElementOptionalEnumAttrib(element, "RESOLUTION-POLICY", value)

        assert element.attrib["RESOLUTION-POLICY"] == "SLOPPY"

    def test_ignores_unset_enum_attrib(self):
        from armodel.models.M2.MSR.Documentation.TextModel.InlineAttributeEnums import ResolutionPolicyEnum

        writer = _make_writer()
        element = ET.Element("XREF")

        writer.setElementOptionalEnumAttrib(element, "RESOLUTION-POLICY", ResolutionPolicyEnum())
        writer.setElementOptionalEnumAttrib(element, "RESOLUTION-POLICY", None)

        assert "RESOLUTION-POLICY" not in element.attrib

    def test_sets_enum_attrib_from_raw_str(self):
        writer = _make_writer()
        element = ET.Element("LIST")

        writer.setElementOptionalEnumAttrib(element, "TYPE", "number")

        assert element.attrib["TYPE"] == "number"
