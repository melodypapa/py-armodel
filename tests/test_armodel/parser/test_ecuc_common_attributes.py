"""Parser tests for EcucCommonAttributes (Table 2.8, p.49).

XSD group ECUC-COMMON-ATTRIBUTES (AUTOSAR_00052.xsd) element order:
CONFIGURATION-CLASS-AFFECTION, IMPLEMENTATION-CONFIG-CLASSES,
MULTIPLICITY-CONFIG-CLASSES, ORIGIN, POST-BUILD-VARIANT-MULTIPLICITY,
POST-BUILD-VARIANT-VALUE, REQUIRES-INDEX, VALUE-CONFIG-CLASSES.
(CONFIGURATION-CLASS-AFFECTION and IMPLEMENTATION-CONFIG-CLASSES carry
atp.Status="removed" and are modeled as Rule 0019 legacy members — the release
XSD still declares them.)
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucAffectionEnum, EcucCommonAttributes, EcucConfigurationClassEnum, EcucConfigurationVariantEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import String

NS = "http://autosar.org/schema/r4.0"


class _Concrete(EcucCommonAttributes):
    pass


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


def _snip(inner: str, root_tag: str = "ECUC-INTEGER-PARAM-DEF") -> ET.Element:
    return ET.fromstring(f"<{root_tag} xmlns='{NS}'>{inner}</{root_tag}>")


class TestReadEcucCommonAttributes:
    def test_read_sets_all_fields(self, parser):
        holder = _Concrete(AUTOSAR.getInstance(), "Holder")
        element = _snip(
            "<CONFIGURATION-CLASS-AFFECTION>"
            "<AFFECTED-REFS>"
            "<AFFECTED-REF DEST='ECUC-INTEGER-PARAM-DEF'>/Pkg/Cfg/Param1</AFFECTED-REF>"
            "</AFFECTED-REFS>"
            "<AFFECTION-KIND>PC-AFFECTS-PB</AFFECTION-KIND>"
            "</CONFIGURATION-CLASS-AFFECTION>"
            "<IMPLEMENTATION-CONFIG-CLASSES>"
            "<ECUC-IMPLEMENTATION-CONFIGURATION-CLASS>"
            "<CONFIG-CLASS>PRE-COMPILE</CONFIG-CLASS>"
            "<CONFIG-VARIANT>VARIANT-PRE-COMPILE</CONFIG-VARIANT>"
            "</ECUC-IMPLEMENTATION-CONFIGURATION-CLASS>"
            "</IMPLEMENTATION-CONFIG-CLASSES>"
            "<MULTIPLICITY-CONFIG-CLASSES>"
            "<ECUC-MULTIPLICITY-CONFIGURATION-CLASS>"
            "<CONFIG-CLASS>POST-BUILD</CONFIG-CLASS>"
            "</ECUC-MULTIPLICITY-CONFIGURATION-CLASS>"
            "</MULTIPLICITY-CONFIG-CLASSES>"
            "<ORIGIN>VENDOR</ORIGIN>"
            "<POST-BUILD-VARIANT-MULTIPLICITY>true</POST-BUILD-VARIANT-MULTIPLICITY>"
            "<POST-BUILD-VARIANT-VALUE>false</POST-BUILD-VARIANT-VALUE>"
            "<REQUIRES-INDEX>true</REQUIRES-INDEX>"
            "<VALUE-CONFIG-CLASSES>"
            "<ECUC-VALUE-CONFIGURATION-CLASS>"
            "<CONFIG-CLASS>POST-BUILD</CONFIG-CLASS>"
            "</ECUC-VALUE-CONFIGURATION-CLASS>"
            "</VALUE-CONFIG-CLASSES>"
        )
        parser.readEcucCommonAttributes(element, holder)
        affection = holder.getConfigurationClassAffection()
        assert affection is not None
        affected_refs = affection.getAffectedRefs()
        assert len(affected_refs) == 1
        assert affected_refs[0].getValue() == "/Pkg/Cfg/Param1"
        assert affected_refs[0].getDest() == "ECUC-INTEGER-PARAM-DEF"
        assert affection.getAffectionKind().getValue() == "PC-AFFECTS-PB"
        assert isinstance(affection.getAffectionKind(), EcucAffectionEnum)
        implementation_config_classes = holder.getImplementationConfigClasses()
        assert len(implementation_config_classes) == 1
        assert implementation_config_classes[0].getConfigClass().getValue() == "PRE-COMPILE"
        assert implementation_config_classes[0].getConfigVariant().getValue() == "VARIANT-PRE-COMPILE"
        assert isinstance(implementation_config_classes[0].getConfigClass(), EcucConfigurationClassEnum)
        assert isinstance(implementation_config_classes[0].getConfigVariant(), EcucConfigurationVariantEnum)
        assert len(holder.getMultiplicityConfigClasses()) == 1
        assert isinstance(holder.getMultiplicityConfigClasses()[0].getConfigClass(), EcucConfigurationClassEnum)
        assert isinstance(holder.getOrigin(), String)
        assert holder.getOrigin().getValue() == "VENDOR"
        assert holder.getPostBuildVariantMultiplicity().getValue() is True
        assert holder.getPostBuildVariantValue().getValue() is False
        assert holder.getRequiresIndex().getValue() is True
        assert len(holder.getValueConfigClasses()) == 1
        assert isinstance(holder.getValueConfigClasses()[0].getConfigClass(), EcucConfigurationClassEnum)

    def test_read_empty(self, parser):
        holder = _Concrete(AUTOSAR.getInstance(), "Holder")
        element = _snip("")
        parser.readEcucCommonAttributes(element, holder)
        assert holder.getConfigurationClassAffection() is None
        assert holder.getImplementationConfigClasses() == []
        assert holder.getMultiplicityConfigClasses() == []
        assert holder.getOrigin() is None
        assert holder.getPostBuildVariantMultiplicity() is None
        assert holder.getPostBuildVariantValue() is None
        assert holder.getRequiresIndex() is None
        assert holder.getValueConfigClasses() == []
