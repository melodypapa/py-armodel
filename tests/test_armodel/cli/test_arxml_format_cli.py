from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


class TestArxmlFormatCli:
    """Test the arxml-format CLI functionality for --unescape-entities parameter"""

    def test_unescape_entities_flag_default_disabled(self):
        """Test that without --unescape-entities option, entities in attributes remain escaped"""
        # The XML parser unescapes during parsing, but minidom re-escapes quotes in attributes
        # Test verifies that the patch_xml doesn't unescape them when flag is False
        writer = ARXMLWriterR4_0_3(options={"unescape_entities": False})
        xml_input = '<ELEMENT ATTR="test&quot;value"/>'
        result = writer.patch_xml(xml_input)
        # Without flag, quote entities in attributes should remain escaped
        assert "&quot;" in result

    def test_unescape_entities_in_attributes(self):
        """Test that unescape_entities keeps quote entities escaped in attribute values"""
        writer = ARXMLWriterR4_0_3(options={"unescape_entities": True})
        xml_input = '<ELEMENT ATTR="test&quot;value&quot;">Text&quot;quoted&quot;</ELEMENT>'
        result = writer.patch_xml(xml_input)
        assert 'ATTR="test&quot;value&quot;"' in result
        assert 'Text"quoted"' in result

    def test_unescape_entities_flag_enabled(self):
        """Test that with unescape_entities option, text entities are unescaped"""
        writer = ARXMLWriterR4_0_3(options={"unescape_entities": True})
        xml_input = '<ELEMENT ATTR="test&quot;value&apos;123&apos;end">Body&quot;1&apos;2&quot;</ELEMENT>'
        result = writer.patch_xml(xml_input)
        assert 'ATTR="test&quot;value&apos;123&apos;end"' in result
        assert 'Body"1\'2"' in result

    def test_unescape_entities_both_types(self):
        """Test that both quote entity types are unescaped in text only"""
        writer = ARXMLWriterR4_0_3(options={"unescape_entities": True})
        xml_input = '<ELEMENT NAME="Test&quot;Both&apos;Quotes&quot;">Text&quot;Both&apos;Quotes&quot;</ELEMENT>'
        result = writer.patch_xml(xml_input)
        assert 'NAME="Test&quot;Both&apos;Quotes&quot;"' in result
        assert 'Text"Both\'Quotes"' in result

    def test_unescape_entities_with_warning_mode(self):
        """Test that unescape_entities works with warning mode"""
        writer = ARXMLWriterR4_0_3(options={"unescape_entities": True, "warning": True})
        xml_input = '<ELEMENT ATTR="test&quot;value">Text&quot;value&quot;</ELEMENT>'
        result = writer.patch_xml(xml_input)
        assert 'ATTR="test&quot;value"' in result
        assert 'Text"value"' in result
