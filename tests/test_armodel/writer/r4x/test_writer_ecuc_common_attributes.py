"""
Tests for writing ECUC-COMMON-ATTRIBUTES content —
EcucCommonAttributes, Table 2.8 (p.49, R23-11).

XSD group ECUC-COMMON-ATTRIBUTES (AUTOSAR_00052.xsd) element order:
CONFIGURATION-CLASS-AFFECTION, IMPLEMENTATION-CONFIG-CLASSES,
MULTIPLICITY-CONFIG-CLASSES, ORIGIN, POST-BUILD-VARIANT-MULTIPLICITY,
POST-BUILD-VARIANT-VALUE, REQUIRES-INDEX, VALUE-CONFIG-CLASSES.
(CONFIGURATION-CLASS-AFFECTION and IMPLEMENTATION-CONFIG-CLASSES carry
atp.Status="removed" and are modeled as Rule 0019 legacy members — the release
XSD still declares them.)

Round-trip counterpart: tests/test_armodel/parser/test_ecuc_common_attributes.py
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
    EcucAffectionEnum,
    EcucCommonAttributes,
    EcucConfigurationClassAffection,
    EcucConfigurationClassEnum,
    EcucConfigurationVariantEnum,
    EcucImplementationConfigurationClass,
    EcucMultiplicityConfigurationClass,
    EcucValueConfigurationClass,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, RefType, String
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


class _Concrete(EcucCommonAttributes):
    pass


NS = "http://autosar.org/schema/r4.0"


def _ns(element: ET.Element) -> ET.Element:
    return ET.fromstring("<AUTOSAR xmlns='%s'>%s</AUTOSAR>" % (NS, ET.tostring(element).decode("utf-8")))[0]


@pytest.fixture(autouse=True)
def reset_autosar():
    """Reset AUTOSAR singleton before each test."""
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


class TestWriteEcucCommonAttributes:
    """Tests for writeEcucCommonAttributes — own element field values (Table 2.8)."""

    def _make(self):
        return _Concrete(AUTOSAR.getInstance().createARPackage("Pkg_W"), "Holder")

    def test_write_empty(self):
        """Test that an EcucCommonAttributes without own attributes emits only the inherited content."""
        element = ET.Element("ECUC-INTEGER-PARAM-DEF")
        ARXMLWriterR4_0_3().writeEcucCommonAttributes(element, self._make())

        assert element.find("CONFIGURATION-CLASS-AFFECTION") is None
        assert element.find("IMPLEMENTATION-CONFIG-CLASSES") is None
        assert element.find("MULTIPLICITY-CONFIG-CLASSES") is None
        assert element.find("ORIGIN") is None
        assert element.find("POST-BUILD-VARIANT-MULTIPLICITY") is None
        assert element.find("POST-BUILD-VARIANT-VALUE") is None
        assert element.find("REQUIRES-INDEX") is None
        assert element.find("VALUE-CONFIG-CLASSES") is None

    def test_write_fields_in_xsd_order(self):
        """Test that all attributes are emitted in XSD group order with the spec values."""
        holder = self._make()
        affection = EcucConfigurationClassAffection()
        affected_ref = RefType()
        affected_ref.setValue("/Pkg/Cfg/Param1")
        affected_ref.setDest("ECUC-INTEGER-PARAM-DEF")
        affection.addAffectedRef(affected_ref)
        affection.setAffectionKind(EcucAffectionEnum().setValue(EcucAffectionEnum.PC_AFFECTS_PB))
        holder.setConfigurationClassAffection(affection)
        impl_cfg_class = EcucImplementationConfigurationClass()
        impl_cfg_class.setConfigClass(EcucConfigurationClassEnum().setValue(EcucConfigurationClassEnum.PRE_COMPILE))
        impl_cfg_class.setConfigVariant(EcucConfigurationVariantEnum().setValue(EcucConfigurationVariantEnum.VARIANT_PRE_COMPILE))
        holder.addImplementationConfigClass(impl_cfg_class)
        holder.addMultiplicityConfigClass(EcucMultiplicityConfigurationClass())
        origin = String()
        origin.setValue("VENDOR")
        holder.setOrigin(origin)
        pbvm = Boolean()
        pbvm.setValue(True)
        holder.setPostBuildVariantMultiplicity(pbvm)
        pbvv = Boolean()
        pbvv.setValue(False)
        holder.setPostBuildVariantValue(pbvv)
        ri = Boolean()
        ri.setValue(True)
        holder.setRequiresIndex(ri)
        holder.addValueConfigClass(EcucValueConfigurationClass())

        element = ET.Element("ECUC-INTEGER-PARAM-DEF")
        ARXMLWriterR4_0_3().writeEcucCommonAttributes(element, holder)

        tags = [c.tag for c in element]
        assert tags == [
            "SHORT-NAME",
            "CONFIGURATION-CLASS-AFFECTION",
            "IMPLEMENTATION-CONFIG-CLASSES",
            "MULTIPLICITY-CONFIG-CLASSES",
            "ORIGIN",
            "POST-BUILD-VARIANT-MULTIPLICITY",
            "POST-BUILD-VARIANT-VALUE",
            "REQUIRES-INDEX",
            "VALUE-CONFIG-CLASSES",
        ]
        affection_element = element.find("CONFIGURATION-CLASS-AFFECTION")
        affected_ref_element = affection_element.find("AFFECTED-REFS/AFFECTED-REF")
        assert affected_ref_element.text == "/Pkg/Cfg/Param1"
        assert affected_ref_element.attrib["DEST"] == "ECUC-INTEGER-PARAM-DEF"
        assert affection_element.find("AFFECTION-KIND").text == "PC-AFFECTS-PB"
        impl_element = element.find("IMPLEMENTATION-CONFIG-CLASSES/ECUC-IMPLEMENTATION-CONFIGURATION-CLASS")
        assert impl_element.find("CONFIG-CLASS").text == "PRE-COMPILE"
        assert impl_element.find("CONFIG-VARIANT").text == "VARIANT-PRE-COMPILE"
        assert element.find("ORIGIN").text == "VENDOR"
        assert element.find("POST-BUILD-VARIANT-MULTIPLICITY").text == "true"
        assert element.find("POST-BUILD-VARIANT-VALUE").text == "false"
        assert element.find("REQUIRES-INDEX").text == "true"
        assert element.find("MULTIPLICITY-CONFIG-CLASSES/ECUC-MULTIPLICITY-CONFIGURATION-CLASS") is not None
        assert element.find("VALUE-CONFIG-CLASSES/ECUC-VALUE-CONFIGURATION-CLASS") is not None

    def test_round_trip_legacy_members(self):
        """Test that the two Rule 0019 legacy members survive write → parse → write unchanged."""
        holder = self._make()
        affection = EcucConfigurationClassAffection()
        affected_ref = RefType()
        affected_ref.setValue("/Pkg/Cfg/Param1")
        affected_ref.setDest("ECUC-INTEGER-PARAM-DEF")
        affection.addAffectedRef(affected_ref)
        affection.setAffectionKind(EcucAffectionEnum().setValue(EcucAffectionEnum.NO_AFFECT))
        holder.setConfigurationClassAffection(affection)
        impl_cfg_class = EcucImplementationConfigurationClass()
        impl_cfg_class.setConfigClass(EcucConfigurationClassEnum().setValue(EcucConfigurationClassEnum.LINK))
        impl_cfg_class.setConfigVariant(EcucConfigurationVariantEnum().setValue(EcucConfigurationVariantEnum.VARIANT_LINK_TIME))
        holder.addImplementationConfigClass(impl_cfg_class)

        element = ET.Element("ECUC-INTEGER-PARAM-DEF")
        ARXMLWriterR4_0_3().writeEcucCommonAttributes(element, holder)
        tags = [c.tag for c in element]

        reloaded = _Concrete(AUTOSAR.getInstance(), "Holder")
        ARXMLParser().readEcucCommonAttributes(_ns(element), reloaded)

        reloaded_affection = reloaded.getConfigurationClassAffection()
        assert reloaded_affection is not None
        assert [r.getValue() for r in reloaded_affection.getAffectedRefs()] == ["/Pkg/Cfg/Param1"]
        assert reloaded_affection.getAffectedRefs()[0].getDest() == "ECUC-INTEGER-PARAM-DEF"
        assert reloaded_affection.getAffectionKind().getValue() == "NO-AFFECT"
        assert len(reloaded.getImplementationConfigClasses()) == 1
        assert reloaded.getImplementationConfigClasses()[0].getConfigClass().getValue() == "LINK"
        assert reloaded.getImplementationConfigClasses()[0].getConfigVariant().getValue() == "VARIANT-LINK-TIME"

        rewritten = ET.Element("ECUC-INTEGER-PARAM-DEF")
        ARXMLWriterR4_0_3().writeEcucCommonAttributes(rewritten, reloaded)
        assert [c.tag for c in rewritten] == tags
