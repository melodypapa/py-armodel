"""
Regression tests for BlueprintPolicy (R26-11 AUTOSAR_FO_TPS_StandardizationTemplate,
Table 5.1, p.46) reader/writer coverage.

BlueprintPolicy is abstract (Base = ARObject only) and owns one attribute
attributeName (String, 0..1, attr) serialized as ATTRIBUTE-NAME. Its XSD group
BLUEPRINT-POLICY is active from R4.2.1 through R26-11 and is inlined into the
concrete subclasses (BLUEPRINT-POLICY-LIST / -NOT-MODIFIABLE / -SINGLE), so the
abstract class exposes content helpers readBlueprintPolicy/writeBlueprintPolicy:
the real writer body lives in the earliest active release leaf (R4.2.1) and the
earlier releases resolve to the raising contract stub (Rule 0039.3).
"""

import xml.etree.ElementTree as ET
from abc import ABC

import pytest

from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import (
    BlueprintPolicy,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import String
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_2_1 import ARXMLWriterR4_2_1


class ConcreteBlueprintPolicy(BlueprintPolicy):
    def __init__(self):
        super().__init__()


class TestBlueprintPolicyReaderWriter:
    """Reader/writer content helpers for the abstract BLUEPRINT-POLICY group."""

    def test_dedicated_reader_writer_methods(self):
        assert hasattr(ARXMLParser, "readBlueprintPolicy")
        assert hasattr(ARXMLWriterR4_2_1, "writeBlueprintPolicy")
        assert hasattr(ARXMLWriterR4_0_3, "writeBlueprintPolicy")

    def test_abstract_class(self):
        """Table 5.1: BlueprintPolicy is abstract (Base = ARObject only)."""
        assert issubclass(BlueprintPolicy, ABC)
        try:
            _obj = BlueprintPolicy()
            assert False, "BlueprintPolicy should not be instantiable"
        except TypeError as e:
            assert "abstract" in str(e).lower()

    def test_attribute_name_field(self):
        """The single spec attribute attributeName (String, 0..1, attr) is modeled and defaults to None."""
        obj = ConcreteBlueprintPolicy()
        assert obj.getAttributeName() is None

    def test_read_blueprint_policy_reads_attribute_name(self):
        obj = ConcreteBlueprintPolicy()
        element = ET.fromstring('<BLUEPRINT-POLICY-LIST xmlns="http://autosar.org/schema/r4.0"><ATTRIBUTE-NAME>LOWER-LIMIT</ATTRIBUTE-NAME></BLUEPRINT-POLICY-LIST>')
        ARXMLParser(options={"warning": True}).readBlueprintPolicy(element, obj)
        assert obj.getAttributeName() is not None
        assert obj.getAttributeName().getValue() == "LOWER-LIMIT"

    def test_write_blueprint_policy_writes_attribute_name(self):
        obj = ConcreteBlueprintPolicy()
        obj.setAttributeName(String().setValue("LOWER-LIMIT"))
        element = ET.Element("BLUEPRINT-POLICY-LIST")
        ARXMLWriterR4_2_1().writeBlueprintPolicy(element, obj)
        assert element.find("ATTRIBUTE-NAME").text == "LOWER-LIMIT"

    def test_early_release_writer_is_contract_stub(self):
        obj = ConcreteBlueprintPolicy()
        with pytest.raises(NotImplementedError):
            ARXMLWriterR4_0_3().writeBlueprintPolicy(ET.Element("BLUEPRINT-POLICY-LIST"), obj)
