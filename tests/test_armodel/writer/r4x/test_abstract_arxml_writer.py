import os
import tempfile
import xml.etree.cElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    ARLiteral,
    Boolean,
    DateTime,
    Float,
    Integer,
    Numerical,
    PositiveInteger,
    RefType,
    RevisionLabelString,
    TimeValue,
)
from armodel.models.M2.MSR.DataDictionary.CalibrationParameter import SwCalprmAxisSet
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps
from armodel.writer.base.abstract_arxml_writer import AbstractARXMLWriter
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


class ConcreteARXMLWriter(AbstractARXMLWriter):
    """Concrete implementation of AbstractARXMLWriter for testing"""

    def __init__(self, options=None):
        super().__init__(options)


class ConcreteTestARObject(Identifiable):
    """Concrete implementation of Identifiable for testing ARObject attributes"""

    def __init__(self, parent, short_name):
        super().__init__(parent, short_name)
        self.timestamp = None
        self.uuid = None


class TestAbstractARXMLWriter:
    def test_abstract_class_cannot_be_instantiated(self):
        """Test that AbstractARXMLWriter abstract class cannot be instantiated directly"""
        with pytest.raises(TypeError, match="AbstractARXMLWriter is an abstract class."):
            AbstractARXMLWriter()

    def test_concrete_class_initialization_default_options(self):
        """Test concrete class initialization with default options"""
        writer = ConcreteARXMLWriter()
        assert writer.options["warning"] is False
        assert writer.nsmap == {"xmlns": "http://autosar.org/schema/r4.0"}

    def test_concrete_class_initialization_with_warning_option(self):
        """Test concrete class initialization with warning option"""
        writer = ConcreteARXMLWriter(options={"warning": True})
        assert writer.options["warning"] is True

    def test_raise_error_without_warning_mode(self):
        """Test _raiseError raises ValueError when warning mode is False"""
        writer = ConcreteARXMLWriter(options={"warning": False})
        with pytest.raises(ValueError, match="Test error message"):
            writer._raiseError("Test error message")

    def test_raise_error_with_warning_mode(self, caplog):
        """Test _raiseError logs error when warning mode is True"""
        import logging

        writer = ConcreteARXMLWriter(options={"warning": True})
        with caplog.at_level(logging.ERROR):
            writer._raiseError("Test error message")
        assert "Test error message" in caplog.text

    def test_not_implemented_without_warning_mode(self):
        """Test notImplemented raises NotImplementedError when warning mode is False"""
        writer = ConcreteARXMLWriter(options={"warning": False})
        with pytest.raises(NotImplementedError, match="Not implemented feature"):
            writer.notImplemented("Not implemented feature")

    def test_not_implemented_with_warning_mode(self, caplog):
        """Test notImplemented logs error when warning mode is True"""
        import logging

        writer = ConcreteARXMLWriter(options={"warning": True})
        with caplog.at_level(logging.ERROR):
            writer.notImplemented("Not implemented feature")
        assert "Not implemented feature" in caplog.text

    def test_write_ar_object_attributes_with_timestamp(self):
        """Test writeARObjectAttributes with timestamp"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        ar_obj = ConcreteTestARObject(AUTOSAR.getInstance(), "TestObj")
        timestamp = DateTime()
        timestamp.setValue("2024-01-01T00:00:00Z")
        ar_obj.setTimestamp(timestamp)

        writer.writeARObject(parent, ar_obj)
        assert parent.attrib["T"] == "2024-01-01T00:00:00Z"

    def test_write_ar_object_attributes_with_uuid(self):
        """Test writeARObjectAttributes does not emit UUID (owned by Identifiable).

        Since the uuid move (Group1.md work order), the UUID attribute is emitted
        by writeIdentifiable, not writeARObjectAttributes.
        """
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        ar_obj = ConcreteTestARObject(AUTOSAR.getInstance(), "TestObj")
        ar_obj.setUuid("12345678-1234-1234-1234-123456789012")

        writer.writeARObject(parent, ar_obj)
        assert "UUID" not in parent.attrib

    def test_write_ar_object_attributes_with_both(self):
        """Test writeARObjectAttributes with timestamp; UUID stays out (Identifiable-owned)."""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        ar_obj = ConcreteTestARObject(AUTOSAR.getInstance(), "TestObj")
        timestamp = DateTime()
        timestamp.setValue("2024-01-01T00:00:00Z")
        ar_obj.setTimestamp(timestamp)
        ar_obj.setUuid("12345678-1234-1234-1234-123456789012")

        writer.writeARObject(parent, ar_obj)
        assert parent.attrib["T"] == "2024-01-01T00:00:00Z"
        assert "UUID" not in parent.attrib

    def test_write_ar_object_attributes_without_attributes(self):
        """Test writeARObjectAttributes without timestamp or UUID"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        ar_obj = ConcreteTestARObject(AUTOSAR.getInstance(), "TestObj")

        writer.writeARObject(parent, ar_obj)
        assert "T" not in parent.attrib
        assert "UUID" not in parent.attrib

    def test_set_child_element_optional_numerical_value(self):
        """Test setChildElementOptionalNumericalValue"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        numerical = Numerical()
        numerical._text = "123"
        numerical.setValue(123)

        writer.setChildElementOptionalNumericalValue(parent, "test-num", numerical)
        assert len(parent) == 1
        child = parent.find("test-num")
        assert child.text == "123"

    def test_set_child_element_optional_numerical_value_with_short_label(self):
        """Test setChildElementOptionalNumericalValue with short label"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        numerical = Numerical()
        numerical._text = "456"
        numerical.setValue(456)
        numerical.shortLabel = "test"

        writer.setChildElementOptionalNumericalValue(parent, "test-num", numerical)
        child = parent.find("test-num")
        assert child.attrib["SHORT-LABEL"] == "test"
        assert child.text == "456"

    def test_set_child_element_optional_numerical_value_none(self):
        """Test setChildElementOptionalNumericalValue with None"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")

        writer.setChildElementOptionalNumericalValue(parent, "test-num", None)
        assert len(parent) == 0

    def test_set_child_element_optional_integer_value(self):
        """Test setChildElementOptionalIntegerValue"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        integer = Integer()
        integer.setValue(42)
        integer._text = "42"  # Set the text attribute used by writer

        writer.setChildElementOptionalIntegerValue(parent, "test-int", integer)
        assert len(parent) == 1
        child = parent.find("test-int")
        assert child.text == "42"

    def test_set_child_element_optional_positive_integer(self):
        """Test setChildElementOptionalPositiveInteger"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        pos_int = PositiveInteger()
        pos_int.setValue(100)
        pos_int._text = "100"  # Set the text attribute used by writer

        writer.setChildElementOptionalPositiveInteger(parent, "test-pos-int", pos_int)
        assert len(parent) == 1
        child = parent.find("test-pos-int")
        assert child.text == "100"

    def test_set_child_element_optional_revision_label_string(self):
        """Test setChildElementOptionalRevisionLabelString"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        revision = RevisionLabelString()
        revision.setValue("1.0.0")

        writer.setChildElementOptionalRevisionLabelString(parent, "test-revision", revision)
        assert len(parent) == 1
        child = parent.find("test-revision")
        assert child.text == "1.0.0"

    def test_set_child_element_optional_date_time(self):
        """Test setChildElementOptionalDateTime"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        datetime = DateTime()
        datetime.setValue("2024-01-01T00:00:00Z")

        writer.setChildElementOptionalDateTime(parent, "test-datetime", datetime)
        assert len(parent) == 1
        child = parent.find("test-datetime")
        assert child.text == "2024-01-01T00:00:00Z"

    def test_set_child_element_optional_ref_type_with_base(self):
        """Test setChildElementOptionalRefType with BASE attribute"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        ref = RefType()
        ref.setBase("SwComponentType")
        ref.setValue("/AUTOSAR/MyComponent")

        writer.setChildElementOptionalRefType(parent, "test-ref", ref)
        assert len(parent) == 1
        child = parent.find("test-ref")
        assert child.attrib["BASE"] == "SwComponentType"
        assert child.text == "/AUTOSAR/MyComponent"

    def test_set_child_element_optional_ref_type_with_dest(self):
        """Test setChildElementOptionalRefType with DEST attribute"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        ref = RefType()
        ref.setDest("SenderReceiverInterface")
        ref.setValue("/AUTOSAR/MyInterface")

        writer.setChildElementOptionalRefType(parent, "test-ref", ref)
        assert len(parent) == 1
        child = parent.find("test-ref")
        assert child.attrib["DEST"] == "SenderReceiverInterface"
        assert child.text == "/AUTOSAR/MyInterface"

    def test_set_child_element_optional_ref_type_with_both_base_and_dest(self):
        """Test setChildElementOptionalRefType with both BASE and DEST"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        ref = RefType()
        ref.setBase("SwComponentType")
        ref.setDest("SenderReceiverInterface")
        ref.setValue("/AUTOSAR/MyComponent")

        writer.setChildElementOptionalRefType(parent, "test-ref", ref)
        assert len(parent) == 1
        child = parent.find("test-ref")
        assert child.attrib["BASE"] == "SwComponentType"
        assert child.attrib["DEST"] == "SenderReceiverInterface"
        assert child.text == "/AUTOSAR/MyComponent"

    def test_set_child_element_optional_ref_type_none(self):
        """Test setChildElementOptionalRefType with None"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")

        writer.setChildElementOptionalRefType(parent, "test-ref", None)
        assert len(parent) == 0

    def test_set_child_element_optional_float_value(self):
        """Test setChildElementOptionalFloatValue"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        float_val = Float()
        float_val.setValue(3.14)

        writer.setChildElementOptionalFloatValue(parent, "test-float", float_val)
        assert len(parent) == 1
        child = parent.find("test-float")
        assert child.text == "3.14"

    def test_set_child_element_optional_time_value(self):
        """Test setChildElementOptionalTimeValue"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        time_val = TimeValue()
        time_val.setValue(0.001)

        writer.setChildElementOptionalTimeValue(parent, "test-time", time_val)
        assert len(parent) == 1
        child = parent.find("test-time")
        assert child.text == "0.001"

    def test_set_child_element_optional_boolean_value_true(self):
        """Test setChildElementOptionalBooleanValue with True"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        bool_val = Boolean()
        bool_val.setValue(True)

        result = writer.setChildElementOptionalBooleanValue(parent, "test-bool", bool_val)
        assert result is parent
        assert len(parent) == 1
        child = parent.find("test-bool")
        assert child.text == "true"

    def test_set_child_element_optional_boolean_value_false(self):
        """Test setChildElementOptionalBooleanValue with False"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        bool_val = Boolean()
        bool_val.setValue(False)

        writer.setChildElementOptionalBooleanValue(parent, "test-bool", bool_val)
        assert len(parent) == 1
        child = parent.find("test-bool")
        assert child.text == "false"

    def test_set_child_element_optional_literal(self):
        """Test setChildElementOptionalLiteral"""
        writer = ConcreteARXMLWriter()
        parent = ET.Element("parent")
        literal = ARLiteral()
        literal.setValue("test-value")

        result = writer.setChildElementOptionalLiteral(parent, "test-literal", literal)
        assert result is parent
        assert len(parent) == 1
        child = parent.find("test-literal")
        assert child.text == "test-value"

    def test_patch_xml_self_closing_tags(self):
        """Test patch_xml converts self-closing tags to open/close format"""
        writer = ConcreteARXMLWriter()
        xml = "<root><empty-tag/><another-empty/></root>"
        result = writer.patch_xml(xml)
        assert "<empty-tag></empty-tag>" in result
        assert "<another-empty></another-empty>" in result

    def test_patch_xml_normal_tags(self):
        """Test patch_xml leaves normal tags unchanged"""
        writer = ConcreteARXMLWriter()
        xml = "<root><tag>content</tag></root>"
        result = writer.patch_xml(xml)
        assert result == xml

    def test_save_to_file(self):
        """Test saveToFile creates XML file"""
        writer = ConcreteARXMLWriter()
        root = ET.Element("AUTOSAR")
        child = ET.SubElement(root, "AR-PACKAGES")
        ET.SubElement(child, "AR-PACKAGE", {"UUID": "test-uuid"})

        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".arxml") as tmp:
            tmp_path = tmp.name

        try:
            writer.saveToFile(tmp_path, root)
            assert os.path.exists(tmp_path)

            with open(tmp_path, "r", encoding="utf-8") as f:
                content = f.read()
            assert "<?xml version" in content
            assert "<AUTOSAR>" in content
            assert "<AR-PACKAGES>" in content
            assert "<AR-PACKAGE" in content
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)

    def test_save_to_file_with_nested_elements(self):
        """Test saveToFile with nested elements"""
        writer = ConcreteARXMLWriter()
        root = ET.Element("AUTOSAR")
        packages = ET.SubElement(root, "AR-PACKAGES")
        pkg = ET.SubElement(packages, "AR-PACKAGE", {"UUID": "pkg-uuid"})
        ET.SubElement(pkg, "SHORT-NAME").text = "TestPackage"

        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".arxml") as tmp:
            tmp_path = tmp.name

        try:
            writer.saveToFile(tmp_path, root)

            with open(tmp_path, "r", encoding="utf-8") as f:
                content = f.read()
            assert "TestPackage" in content
            assert "pkg-uuid" in content
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)

    def test_patch_xml_without_unescape_entities(self):
        """Test patch_xml without unescape_entities option (entities preserved)"""
        writer = ConcreteARXMLWriter(options={"unescape_entities": False})
        xml_input = "<SHORT-NAME>Test&quot;Entity&quot;</SHORT-NAME>\n"
        result = writer.patch_xml(xml_input)
        assert "&quot;" in result
        assert 'Test"Entity"' not in result

    def test_patch_xml_with_unescape_entities(self):
        """Test patch_xml with unescape_entities option (entities unescaped)"""
        writer = ConcreteARXMLWriter(options={"unescape_entities": True})
        xml_input = "<SHORT-NAME>Test&quot;Entity&quot;</SHORT-NAME>\n"
        result = writer.patch_xml(xml_input)
        assert 'Test"Entity"' in result
        # After patching, entities should be unescaped
        assert result.count("&quot;") == 0

    def test_patch_xml_unescape_both_entity_types(self):
        """Test that both quote entity types are unescaped correctly"""
        writer = ConcreteARXMLWriter(options={"unescape_entities": True})
        xml_input = "<SHORT-NAME>Test&quot;Both&apos;Quotes&quot;</SHORT-NAME>\n"
        result = writer.patch_xml(xml_input)
        assert 'Test"Both\'Quotes"' in result
        # Both entity types should be unescaped
        assert "&quot;" not in result
        assert "&apos;" not in result

    def test_patch_xml_self_closing_still_works(self):
        """Test that self-closing tag patching still works with unescape_entities"""
        # Test with unescape_entities enabled
        writer = ConcreteARXMLWriter(options={"unescape_entities": True})
        xml_input = "<SHORT-NAME>Test&quot;Name&quot;</SHORT-NAME>\n<ELEMENT/>\n"
        result = writer.patch_xml(xml_input)
        # Self-closing tag should be expanded
        assert "<ELEMENT></ELEMENT>" in result
        # Entities should be unescaped
        assert 'Test"Name"' in result

    def test_patch_xml_unescape_entities_default_option(self):
        """Test that unescape_entities defaults to False"""
        writer = ConcreteARXMLWriter()
        xml_input = "<SHORT-NAME>Test&quot;Entity&quot;</SHORT-NAME>\n"
        result = writer.patch_xml(xml_input)
        # By default, entities should NOT be unescaped
        assert "&quot;" in result


class TestARXMLWriterIntegration:
    """Integration tests using the actual ARXMLWriterR4_0_3 implementation"""

    def test_arxml_writer_initialization(self):
        """Test ARXMLWriterR4_0_3 initialization"""
        writer = ARXMLWriterR4_0_3()
        assert writer.options["warning"] is False

    def test_arxml_writer_with_warning_option(self):
        """Test ARXMLWriterR4_0_3 with warning option"""
        writer = ARXMLWriterR4_0_3(options={"warning": True})
        assert writer.options["warning"] is True

    def test_arxml_writer_write_to_file(self):
        """Test ARXMLWriterR4_0_3 writes valid ARXML file"""
        autosar = AUTOSAR.getInstance()
        autosar.clear()

        pkg = autosar.createARPackage("TestPackage")
        pkg.createApplicationPrimitiveDataType("TestType")

        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".arxml") as tmp:
            tmp_path = tmp.name

        try:
            writer = ARXMLWriterR4_0_3()
            writer.save(tmp_path, autosar)

            assert os.path.exists(tmp_path)

            with open(tmp_path, "r", encoding="utf-8") as f:
                content = f.read()
            assert "<?xml version" in content
            assert "AUTOSAR" in content
            assert "TestPackage" in content
            assert "TestType" in content
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            autosar.clear()

    def test_arxml_writer_write_sw_systemconst_to_file(self):
        """Test ARXMLWriterR4_0_3 serializes SW-SYSTEMCONST content."""
        autosar = AUTOSAR.getInstance()
        autosar.clear()

        pkg = autosar.createARPackage("Constants")
        system_const = pkg.createSwSystemConst("EncodedValue")

        props = SwDataDefProps()
        base_type_ref = RefType()
        base_type_ref.setDest("SW-BASE-TYPE")
        base_type_ref.setValue("/BaseTypes/uint8")
        compu_method_ref = RefType()
        compu_method_ref.setDest("COMPU-METHOD")
        compu_method_ref.setValue("/Application/CompuMethods/StatusEncoding")
        props.setBaseTypeRef(base_type_ref)
        props.setCompuMethodRef(compu_method_ref)
        props.setSwCalprmAxisSet(SwCalprmAxisSet())
        system_const.setSwDataDefProps(props)

        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".arxml") as tmp:
            tmp_path = tmp.name

        try:
            writer = ARXMLWriterR4_0_3()
            writer.save(tmp_path, autosar)

            with open(tmp_path, "r", encoding="utf-8") as f:
                content = f.read()

            assert "<SW-SYSTEMCONST>" in content
            assert "<SHORT-NAME>EncodedValue</SHORT-NAME>" in content
            assert "<SW-DATA-DEF-PROPS>" in content
            assert "<SW-DATA-DEF-PROPS-VARIANTS>" in content
            assert "<SW-DATA-DEF-PROPS-CONDITIONAL>" in content
            assert '<BASE-TYPE-REF DEST="SW-BASE-TYPE">' "/BaseTypes/uint8</BASE-TYPE-REF>" in content
            assert '<COMPU-METHOD-REF DEST="COMPU-METHOD">' "/Application/CompuMethods/StatusEncoding" "</COMPU-METHOD-REF>" in content
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            autosar.clear()

    def test_unknown_option_warns(self, caplog):
        with caplog.at_level("WARNING"):
            ConcreteARXMLWriter(options={"warn": True})
        assert any("Unknown writer option <warn>" in record.getMessage() for record in caplog.records)
