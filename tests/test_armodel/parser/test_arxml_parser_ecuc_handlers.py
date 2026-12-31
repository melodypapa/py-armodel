"""Tests for ECUC (ECU Configuration) parsing handlers."""

import logging
import xml.etree.ElementTree as ET
from unittest.mock import MagicMock

import pytest

from armodel.models import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import (
    BooleanValue,
    ConfigReferenceValue,
    Container,
    EcucAddInfoParamValue,
    EcucInstanceReferenceValue,
    EcucNumericalParamValue,
    EcucReferenceValue,
    EcucTextualParamValue,
    EnumerationValue,
    FloatValue,
    FunctionNameValue,
    InstanceReferenceValue,
    IntegerValue,
    LinkerSymbolValue,
    ModuleConfiguration,
    ParameterValue,
    ReferenceValue,
    StringValue,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.AnyInstanceRef import AnyInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, Float, RevisionLabelString, String, UnlimitedInteger
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


@pytest.fixture
def parser():
    AUTOSAR.getInstance().new()
    return ARXMLParser()


@pytest.fixture
def warning_parser():
    AUTOSAR.getInstance().new()
    return ARXMLParser(options={"warning": True})


def _snip(inner: str, root_tag: str = "ROOT") -> ET.Element:
    return ET.fromstring(f"<{root_tag} xmlns='{NS}'>{inner}</{root_tag}>")


def _autosar_root():
    return AUTOSAR.getInstance()


class TestEcucContainerDefParameters:
    """Tests for readEcucContainerDefParameters handler."""

    def test_readEcucBooleanParamDef_with_value(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-BOOLEAN-PARAM-DEF>
                    <SHORT-NAME>EnableFeature</SHORT-NAME>
                    <DEFAULT-VALUE>true</DEFAULT-VALUE>
                </ECUC-BOOLEAN-PARAM-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert params[0].getShortName() == "EnableFeature"
        assert params[0].getDefaultValue() is not None
        assert params[0].getDefaultValue().getValue()

    def test_readEcucBooleanParamDef_without_value(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-BOOLEAN-PARAM-DEF>
                    <SHORT-NAME>EnableFeature</SHORT-NAME>
                </ECUC-BOOLEAN-PARAM-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert params[0].getShortName() == "EnableFeature"
        assert params[0].getDefaultValue() is None

    def test_readEcucStringParamDef_with_default(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-STRING-PARAM-DEF>
                    <SHORT-NAME>ConfigString</SHORT-NAME>
                    <ECUC-STRING-PARAM-DEF-VARIANTS>
                        <ECUC-STRING-PARAM-DEF-CONDITIONAL>
                            <DEFAULT-VALUE>default_value</DEFAULT-VALUE>
                            <MAX-LENGTH>100</MAX-LENGTH>
                            <MIN-LENGTH>1</MIN-LENGTH>
                            <REGULAR-EXPRESSION>[a-zA-Z]*</REGULAR-EXPRESSION>
                        </ECUC-STRING-PARAM-DEF-CONDITIONAL>
                    </ECUC-STRING-PARAM-DEF-VARIANTS>
                </ECUC-STRING-PARAM-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert params[0].getShortName() == "ConfigString"
        assert params[0].getDefaultValue() is not None
        assert params[0].getMaxLength().getValue() == 100
        assert params[0].getMinLength().getValue() == 1
        assert params[0].getRegularExpression() is not None

    def test_readEcucStringParamDef_without_default(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-STRING-PARAM-DEF>
                    <SHORT-NAME>ConfigString</SHORT-NAME>
                </ECUC-STRING-PARAM-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert params[0].getShortName() == "ConfigString"
        assert params[0].getDefaultValue() is None

    def test_readEcucMultilineStringParamDef_with_default(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-MULTILINE-STRING-PARAM-DEF>
                    <SHORT-NAME>ConfigMulti</SHORT-NAME>
                    <ECUC-MULTILINE-STRING-PARAM-DEF-VARIANTS>
                        <ECUC-MULTILINE-STRING-PARAM-DEF-CONDITIONAL>
                            <DEFAULT-VALUE>line1
line2</DEFAULT-VALUE>
                            <MAX-LENGTH>200</MAX-LENGTH>
                            <MIN-LENGTH>2</MIN-LENGTH>
                        </ECUC-MULTILINE-STRING-PARAM-DEF-CONDITIONAL>
                    </ECUC-MULTILINE-STRING-PARAM-DEF-VARIANTS>
                </ECUC-MULTILINE-STRING-PARAM-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert params[0].getShortName() == "ConfigMulti"
        assert params[0].getDefaultValue() is not None
        assert params[0].getMaxLength().getValue() == 200
        assert params[0].getMinLength().getValue() == 2

    def test_readEcucIntegerParamDef_with_limits(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-INTEGER-PARAM-DEF>
                    <SHORT-NAME>MaxRetries</SHORT-NAME>
                    <DEFAULT-VALUE>10</DEFAULT-VALUE>
                    <MAX>100</MAX>
                    <MIN>0</MIN>
                </ECUC-INTEGER-PARAM-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert params[0].getShortName() == "MaxRetries"
        assert params[0].getDefaultValue().getValue() == 10
        assert params[0].getMax().getValue() == 100
        assert params[0].getMin().getValue() == 0

    def test_readEcucIntegerParamDef_without_limits(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-INTEGER-PARAM-DEF>
                    <SHORT-NAME>Counter</SHORT-NAME>
                </ECUC-INTEGER-PARAM-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert params[0].getShortName() == "Counter"
        assert params[0].getDefaultValue() is None
        assert params[0].getMax() is None
        assert params[0].getMin() is None

    def test_readEcucFloatParamDef_with_limits(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-FLOAT-PARAM-DEF>
                    <SHORT-NAME>Tolerance</SHORT-NAME>
                    <DEFAULT-VALUE>0.5</DEFAULT-VALUE>
                    <MAX>
                        <VALUE>10.0</VALUE>
                        <INTERVAL-TYPE>CLOSED</INTERVAL-TYPE>
                    </MAX>
                    <MIN>
                        <VALUE>0.0</VALUE>
                        <INTERVAL-TYPE>CLOSED</INTERVAL-TYPE>
                    </MIN>
                </ECUC-FLOAT-PARAM-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert params[0].getShortName() == "Tolerance"
        assert params[0].getDefaultValue() is not None

    def test_readEcucFloatParamDef_without_limits(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-FLOAT-PARAM-DEF>
                    <SHORT-NAME>Ratio</SHORT-NAME>
                </ECUC-FLOAT-PARAM-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert params[0].getShortName() == "Ratio"
        assert params[0].getDefaultValue() is None

    def test_readEcucEnumerationParamDef_with_literals(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-ENUMERATION-PARAM-DEF>
                    <SHORT-NAME>Mode</SHORT-NAME>
                    <DEFAULT-VALUE>STANDARD</DEFAULT-VALUE>
                    <LITERALS>
                        <ECUC-ENUMERATION-LITERAL-DEF>
                            <SHORT-NAME>STANDARD</SHORT-NAME>
                        </ECUC-ENUMERATION-LITERAL-DEF>
                        <ECUC-ENUMERATION-LITERAL-DEF>
                            <SHORT-NAME>ADVANCED</SHORT-NAME>
                        </ECUC-ENUMERATION-LITERAL-DEF>
                    </LITERALS>
                </ECUC-ENUMERATION-PARAM-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert params[0].getShortName() == "Mode"
        assert params[0].getDefaultValue() is not None
        literals = params[0].getLiterals()
        assert len(literals) == 2

    def test_readEcucEnumerationParamDef_without_literals(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-ENUMERATION-PARAM-DEF>
                    <SHORT-NAME>EmptyMode</SHORT-NAME>
                </ECUC-ENUMERATION-PARAM-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert params[0].getShortName() == "EmptyMode"
        assert params[0].getDefaultValue() is None

    def test_readEcucFunctionNameDef_with_value(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-FUNCTION-NAME-DEF>
                    <SHORT-NAME>InitFunction</SHORT-NAME>
                    <ECUC-FUNCTION-NAME-DEF-VARIANTS>
                        <ECUC-FUNCTION-NAME-DEF-CONDITIONAL>
                            <DEFAULT-VALUE>Init_MyModule</DEFAULT-VALUE>
                            <MIN-LENGTH>1</MIN-LENGTH>
                            <MAX-LENGTH>50</MAX-LENGTH>
                            <REGULAR-EXPRESSION>[a-zA-Z_][a-zA-Z0-9_]*</REGULAR-EXPRESSION>
                        </ECUC-FUNCTION-NAME-DEF-CONDITIONAL>
                    </ECUC-FUNCTION-NAME-DEF-VARIANTS>
                </ECUC-FUNCTION-NAME-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert params[0].getShortName() == "InitFunction"
        assert params[0].getDefaultValue() is not None
        assert params[0].getMinLength().getValue() == 1
        assert params[0].getMaxLength().getValue() == 50
        assert params[0].getRegularExpression() is not None

    def test_readEcucFunctionNameDef_without_value(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-FUNCTION-NAME-DEF>
                    <SHORT-NAME>CallbackFunc</SHORT-NAME>
                </ECUC-FUNCTION-NAME-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert params[0].getShortName() == "CallbackFunc"

    def test_readEcucContainerDefParameters_multiple_types(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-BOOLEAN-PARAM-DEF>
                    <SHORT-NAME>Enable</SHORT-NAME>
                    <DEFAULT-VALUE>true</DEFAULT-VALUE>
                </ECUC-BOOLEAN-PARAM-DEF>
                <ECUC-STRING-PARAM-DEF>
                    <SHORT-NAME>Name</SHORT-NAME>
                    <ECUC-STRING-PARAM-DEF-VARIANTS>
                        <ECUC-STRING-PARAM-DEF-CONDITIONAL>
                            <DEFAULT-VALUE>default</DEFAULT-VALUE>
                        </ECUC-STRING-PARAM-DEF-CONDITIONAL>
                    </ECUC-STRING-PARAM-DEF-VARIANTS>
                </ECUC-STRING-PARAM-DEF>
                <ECUC-INTEGER-PARAM-DEF>
                    <SHORT-NAME>Count</SHORT-NAME>
                    <DEFAULT-VALUE>5</DEFAULT-VALUE>
                </ECUC-INTEGER-PARAM-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 3
        assert params[0].getShortName() == "Enable"
        assert params[1].getShortName() == "Name"
        assert params[2].getShortName() == "Count"

    def test_readEcucContainerDefParameters_unsupported_type_warning(self, warning_parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-UNKNOWN-PARAM-DEF>
                    <SHORT-NAME>Unknown</SHORT-NAME>
                </ECUC-UNKNOWN-PARAM-DEF>
                <ECUC-BOOLEAN-PARAM-DEF>
                    <SHORT-NAME>Enable</SHORT-NAME>
                </ECUC-BOOLEAN-PARAM-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        warning_parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert params[0].getShortName() == "Enable"


class TestEcucCommonAttributes:
    """Tests for readEcucCommonAttributes handler."""

    def test_readEcucCommonAttributes_with_multiplicity(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucBooleanParamDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        param = EcucBooleanParamDef(_autosar_root(), "ParamDef")
        element = _snip(
            """
            <SHORT-NAME>ParamDef</SHORT-NAME>
            <LOWER-MULTIPLICITY>1</LOWER-MULTIPLICITY>
            <UPPER-MULTIPLICITY>10</UPPER-MULTIPLICITY>
            """,
            root_tag="ECUC-BOOLEAN-PARAM-DEF",
        )
        parser.readEcucCommonAttributes(element, param)
        assert param.getLowerMultiplicity().getValue() == 1
        assert param.getUpperMultiplicity().getValue() == 10

    def test_readEcucCommonAttributes_with_origin(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucBooleanParamDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        param = EcucBooleanParamDef(_autosar_root(), "ParamDef")
        element = _snip(
            """
            <SHORT-NAME>ParamDef</SHORT-NAME>
            <ORIGIN>MANUFACTURER</ORIGIN>
            """,
            root_tag="ECUC-BOOLEAN-PARAM-DEF",
        )
        parser.readEcucCommonAttributes(element, param)
        assert param.getOrigin() is not None

    def test_readEcucCommonAttributes_with_multiplicity_config_classes(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucBooleanParamDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        param = EcucBooleanParamDef(_autosar_root(), "ParamDef")
        element = _snip(
            """
            <SHORT-NAME>ParamDef</SHORT-NAME>
            <MULTIPLICITY-CONFIG-CLASSES>
                <ECUC-MULTIPLICITY-CONFIGURATION-CLASS>
                    <CONFIG-CLASS>PRE-COMPILE</CONFIG-CLASS>
                    <CONFIG-VARIANT>VARIANT-PRE-COMPILE</CONFIG-VARIANT>
                </ECUC-MULTIPLICITY-CONFIGURATION-CLASS>
            </MULTIPLICITY-CONFIG-CLASSES>
            """,
            root_tag="ECUC-BOOLEAN-PARAM-DEF",
        )
        parser.readEcucCommonAttributes(element, param)
        cfg_classes = param.getMultiplicityConfigClasses()
        assert len(cfg_classes) == 1
        assert cfg_classes[0].getConfigClass() is not None
        assert cfg_classes[0].getConfigVariant() is not None
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucConfigurationClassEnum, EcucConfigurationVariantEnum

        assert isinstance(cfg_classes[0].getConfigClass(), EcucConfigurationClassEnum)
        assert isinstance(cfg_classes[0].getConfigVariant(), EcucConfigurationVariantEnum)

    def test_readEcucCommonAttributes_with_value_config_classes(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucBooleanParamDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        param = EcucBooleanParamDef(_autosar_root(), "ParamDef")
        element = _snip(
            """
            <SHORT-NAME>ParamDef</SHORT-NAME>
            <VALUE-CONFIG-CLASSES>
                <ECUC-VALUE-CONFIGURATION-CLASS>
                    <CONFIG-CLASS>POST-BUILD</CONFIG-CLASS>
                    <CONFIG-VARIANT>VARIANT-POST-BUILD</CONFIG-VARIANT>
                </ECUC-VALUE-CONFIGURATION-CLASS>
            </VALUE-CONFIG-CLASSES>
            """,
            root_tag="ECUC-BOOLEAN-PARAM-DEF",
        )
        parser.readEcucCommonAttributes(element, param)
        cfg_classes = param.getValueConfigClasses()
        assert len(cfg_classes) == 1
        assert cfg_classes[0].getConfigClass() is not None
        assert cfg_classes[0].getConfigVariant() is not None
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucConfigurationClassEnum, EcucConfigurationVariantEnum

        assert isinstance(cfg_classes[0].getConfigClass(), EcucConfigurationClassEnum)
        assert isinstance(cfg_classes[0].getConfigVariant(), EcucConfigurationVariantEnum)

    def test_readEcucCommonAttributes_with_post_build_variants(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucBooleanParamDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        param = EcucBooleanParamDef(_autosar_root(), "ParamDef")
        element = _snip(
            """
            <SHORT-NAME>ParamDef</SHORT-NAME>
            <POST-BUILD-VARIANT-MULTIPLICITY>true</POST-BUILD-VARIANT-MULTIPLICITY>
            <POST-BUILD-VARIANT-VALUE>false</POST-BUILD-VARIANT-VALUE>
            <REQUIRES-INDEX>true</REQUIRES-INDEX>
            """,
            root_tag="ECUC-BOOLEAN-PARAM-DEF",
        )
        parser.readEcucCommonAttributes(element, param)
        assert param.getPostBuildVariantMultiplicity() is not None
        assert param.getPostBuildVariantMultiplicity().getValue()
        assert param.getPostBuildVariantValue() is not None
        assert not param.getPostBuildVariantValue().getValue()
        assert param.getRequiresIndex() is not None
        assert param.getRequiresIndex().getValue()


class TestEcucContainerDefReferences:
    """Tests for readEcucContainerDefReferences handler."""

    def test_readEcucSymbolicNameReferenceDef_with_destination(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <REFERENCES>
                <ECUC-SYMBOLIC-NAME-REFERENCE-DEF>
                    <SHORT-NAME>TargetRef</SHORT-NAME>
                    <DESTINATION-REF DESTINATION="SomeType">/Path/To/Target</DESTINATION-REF>
                </ECUC-SYMBOLIC-NAME-REFERENCE-DEF>
            </REFERENCES>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefReferences(element, container)
        refs = container.getReferences()
        assert len(refs) == 1
        assert refs[0].getShortName() == "TargetRef"
        assert refs[0].getDestinationRef() is not None

    def test_readEcucSymbolicNameReferenceDef_without_destination(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <REFERENCES>
                <ECUC-SYMBOLIC-NAME-REFERENCE-DEF>
                    <SHORT-NAME>EmptyRef</SHORT-NAME>
                </ECUC-SYMBOLIC-NAME-REFERENCE-DEF>
            </REFERENCES>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefReferences(element, container)
        refs = container.getReferences()
        assert len(refs) == 1
        assert refs[0].getShortName() == "EmptyRef"
        assert refs[0].getDestinationRef() is None

    def test_readEcucReferenceDef_with_destination(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <REFERENCES>
                <ECUC-REFERENCE-DEF>
                    <SHORT-NAME>ComponentRef</SHORT-NAME>
                    <DESTINATION-REF DESTINATION="SwComponentType">/Components/MyComponent</DESTINATION-REF>
                </ECUC-REFERENCE-DEF>
            </REFERENCES>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefReferences(element, container)
        refs = container.getReferences()
        assert len(refs) == 1
        assert refs[0].getShortName() == "ComponentRef"

    def test_readEcucReferenceDef_without_destination(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <REFERENCES>
                <ECUC-REFERENCE-DEF>
                    <SHORT-NAME>OptionalRef</SHORT-NAME>
                </ECUC-REFERENCE-DEF>
            </REFERENCES>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefReferences(element, container)
        refs = container.getReferences()
        assert len(refs) == 1
        assert refs[0].getShortName() == "OptionalRef"
        assert refs[0].getDestinationRef() is None

    def test_readEcucReferenceDef_with_requires_symbolic_name_value(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <REFERENCES>
                <ECUC-REFERENCE-DEF>
                    <SHORT-NAME>SymbolicRef</SHORT-NAME>
                    <REQUIRES-SYMBOLIC-NAME-VALUE>true</REQUIRES-SYMBOLIC-NAME-VALUE>
                </ECUC-REFERENCE-DEF>
            </REFERENCES>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefReferences(element, container)
        refs = container.getReferences()
        assert len(refs) == 1
        assert refs[0].getShortName() == "SymbolicRef"
        assert refs[0].getRequiresSymbolicNameValue() is not None
        assert refs[0].getRequiresSymbolicNameValue().getValue() is True

    def test_readEcucReferenceDef_with_with_auto(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <REFERENCES>
                <ECUC-REFERENCE-DEF>
                    <SHORT-NAME>AutoRef</SHORT-NAME>
                    <WITH-AUTO>true</WITH-AUTO>
                </ECUC-REFERENCE-DEF>
            </REFERENCES>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefReferences(element, container)
        refs = container.getReferences()
        assert len(refs) == 1
        assert refs[0].getShortName() == "AutoRef"
        assert refs[0].getWithAuto() is not None
        assert refs[0].getWithAuto().getValue() is True

    def test_readEcucReferenceDef_without_requires_symbolic_name_value(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <REFERENCES>
                <ECUC-REFERENCE-DEF>
                    <SHORT-NAME>PlainRef</SHORT-NAME>
                </ECUC-REFERENCE-DEF>
            </REFERENCES>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefReferences(element, container)
        refs = container.getReferences()
        assert len(refs) == 1
        assert refs[0].getShortName() == "PlainRef"
        assert refs[0].getRequiresSymbolicNameValue() is None

    def test_readEcucChoiceReferenceDef(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <REFERENCES>
                <ECUC-CHOICE-REFERENCE-DEF>
                    <SHORT-NAME>ChoiceRef</SHORT-NAME>
                    <DESTINATION-REFS>
                        <DESTINATION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/A/B</DESTINATION-REF>
                        <DESTINATION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/A/C</DESTINATION-REF>
                    </DESTINATION-REFS>
                </ECUC-CHOICE-REFERENCE-DEF>
            </REFERENCES>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefReferences(element, container)
        refs = container.getReferences()
        assert len(refs) == 1
        assert refs[0].getShortName() == "ChoiceRef"
        assert refs[0].getDestinationRefs() is not None
        dests = refs[0].getDestinationRefs()
        assert len(dests) == 2
        assert dests[0].getValue() == "/A/B"
        assert dests[0].getDest() == "ECUC-PARAM-CONF-CONTAINER-DEF"
        assert dests[1].getValue() == "/A/C"

    def test_readEcucInstanceReferenceDef(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <REFERENCES>
                <ECUC-INSTANCE-REFERENCE-DEF>
                    <SHORT-NAME>InstanceRef</SHORT-NAME>
                    <DESTINATION-CONTEXT>SW-COMPONENT-PROTOTYPE R-PORT-PROTOTYPE</DESTINATION-CONTEXT>
                    <DESTINATION-TYPE>VARIABLE-DATA-PROTOTYPE</DESTINATION-TYPE>
                </ECUC-INSTANCE-REFERENCE-DEF>
            </REFERENCES>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefReferences(element, container)
        refs = container.getReferences()
        assert len(refs) == 1
        assert refs[0].getShortName() == "InstanceRef"
        assert refs[0].getDestinationContext() is not None
        assert refs[0].getDestinationContext().getValue() == "SW-COMPONENT-PROTOTYPE R-PORT-PROTOTYPE"
        assert refs[0].getDestinationType() is not None
        assert refs[0].getDestinationType().getValue() == "VARIABLE-DATA-PROTOTYPE"

    def test_readEcucForeignReferenceDef(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <REFERENCES>
                <ECUC-FOREIGN-REFERENCE-DEF>
                    <SHORT-NAME>ForeignRef</SHORT-NAME>
                    <DESTINATION-TYPE>Frame</DESTINATION-TYPE>
                </ECUC-FOREIGN-REFERENCE-DEF>
            </REFERENCES>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefReferences(element, container)
        refs = container.getReferences()
        assert len(refs) == 1
        assert refs[0].getShortName() == "ForeignRef"
        assert refs[0].getDestinationType() is not None
        assert refs[0].getDestinationType().getValue() == "Frame"

    def test_readEcucContainerDefReferences_unsupported_type_warning(self, warning_parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <REFERENCES>
                <ECUC-UNKNOWN-REF-DEF>
                    <SHORT-NAME>Unknown</SHORT-NAME>
                </ECUC-UNKNOWN-REF-DEF>
                <ECUC-SYMBOLIC-NAME-REFERENCE-DEF>
                    <SHORT-NAME>ValidRef</SHORT-NAME>
                </ECUC-SYMBOLIC-NAME-REFERENCE-DEF>
            </REFERENCES>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        warning_parser.readEcucContainerDefReferences(element, container)
        refs = container.getReferences()
        assert len(refs) == 1
        assert refs[0].getShortName() == "ValidRef"


# ===========================================================================
# Merged from test_arxml_parser_ecuc_values_gaps.py
# Tests for ECUC Module Configuration Values handlers (L5127-5184).
# ===========================================================================


def _make_pkg():
    return _autosar_root().createARPackage("Pkg")


def _make_container_value(short_name="ContainerValue"):
    from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import (
        EcucContainerValue,
    )

    pkg = _make_pkg()
    return EcucContainerValue(pkg, short_name)


def _make_module_configuration_values(short_name="ModuleValues"):
    pkg = _make_pkg()
    return pkg.createEcucModuleConfigurationValues(short_name)


class TestGetEcucInstanceReferenceValue:
    """Tests for readEcucInstanceReferenceValue (L5127-5131)."""

    def test_with_value_iref_and_definition_ref(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <DEFINITION-REF DEST="ECUC-REFERENCE-DEF">/Path/To/Def</DEFINITION-REF>
            <INDEX>9</INDEX>
            <VALUE-IREF>
                <BASE-REF DEST="SW-COMPONENT-TYPE">/Base/Path</BASE-REF>
                <CONTEXT-ELEMENT-REF DEST="R-PORT-PROTOTYPE">/Context/El1</CONTEXT-ELEMENT-REF>
                <TARGET-REF DEST="VARIABLE-DATA-PROTOTYPE">/Target/Path</TARGET-REF>
            </VALUE-IREF>
            """,
            root_tag="ECUC-INSTANCE-REFERENCE-VALUE",
        )
        value = EcucInstanceReferenceValue()
        parser.readEcucInstanceReferenceValue(element, value)
        assert value is not None
        assert value.getDefinitionRef() is not None
        assert value.getIndex() is not None
        assert value.getIndex().getValue() == 9
        iref = value.getValueIRef()
        assert iref is not None
        assert iref.getBaseRef() is not None
        assert iref.getTargetRef() is not None
        assert len(iref.getContextElementRefs()) == 1

    def test_without_value_iref(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <DEFINITION-REF DEST="ECUC-REFERENCE-DEF">/Path/To/Def</DEFINITION-REF>
            """,
            root_tag="ECUC-INSTANCE-REFERENCE-VALUE",
        )
        value = EcucInstanceReferenceValue()
        parser.readEcucInstanceReferenceValue(element, value)
        assert value is not None
        assert value.getDefinitionRef() is not None
        assert value.getValueIRef() is None

    def test_with_annotations(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <DEFINITION-REF DEST="ECUC-REFERENCE-DEF">/Path/To/Def</DEFINITION-REF>
            <ANNOTATIONS>
                <ANNOTATION>
                    <LABEL>
                        <L-4 L="EN">Note</L-4>
                    </LABEL>
                </ANNOTATION>
            </ANNOTATIONS>
            """,
            root_tag="ECUC-INSTANCE-REFERENCE-VALUE",
        )
        value = EcucInstanceReferenceValue()
        parser.readEcucInstanceReferenceValue(element, value)
        assert value is not None
        assert len(value.getAnnotations()) == 1


class TestGetEcucReferenceValue:
    """Tests for readEcucReferenceValue covering the Table 2.53 fields of EcucAbstractReferenceValue."""

    def test_reads_all_ecuc_abstract_reference_value_fields(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <DEFINITION-REF DEST="ECUC-REFERENCE-DEF">/Path/To/Def</DEFINITION-REF>
            <INDEX>3</INDEX>
            <ANNOTATIONS>
                <ANNOTATION>
                    <LABEL>
                        <L-4 L="EN">Design note</L-4>
                    </LABEL>
                </ANNOTATION>
            </ANNOTATIONS>
            <IS-AUTO-VALUE>true</IS-AUTO-VALUE>
            <VALUE-REF DEST="ECUC-CONTAINER-VALUE">/Module/Container</VALUE-REF>
            """,
            root_tag="ECUC-REFERENCE-VALUE",
        )
        value = EcucReferenceValue()
        parser.readEcucReferenceValue(element, value)
        assert value is not None
        assert value.getDefinitionRef() is not None
        assert value.getDefinitionRef().getValue() == "/Path/To/Def"
        assert value.getIndex() is not None
        assert value.getIndex().getValue() == 3
        assert len(value.getAnnotations()) == 1
        assert value.getIsAutoValue() is not None
        assert value.getIsAutoValue().getValue() is True
        assert value.getValueRef() is not None
        assert value.getValueRef().getValue() == "/Module/Container"
        assert value.getValueRef().getDest() == "ECUC-CONTAINER-VALUE"

    def test_reads_minimal_reference_value(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <VALUE-REF DEST="ECUC-CONTAINER-VALUE">/Module/Container</VALUE-REF>
            """,
            root_tag="ECUC-REFERENCE-VALUE",
        )
        value = EcucReferenceValue()
        parser.readEcucReferenceValue(element, value)
        assert value is not None
        assert value.getDefinitionRef() is None
        assert value.getIndex() is None
        assert value.getAnnotations() == []
        assert value.getIsAutoValue() is None
        assert value.getValueRef() is not None


class TestReadEcucParameterValue:
    """Tests for readEcucParameterValue handler."""

    def test_reads_definition_index_annotations_and_is_auto_value(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import (
            EcucTextualParamValue,
        )

        AUTOSAR.getInstance().setARRelease("R23-11")
        param_value = EcucTextualParamValue()
        element = _snip(
            """
            <DEFINITION-REF DEST="ECUC-STRING-PARAM-DEF">/EcucDefs/Rte/Param</DEFINITION-REF>
            <INDEX>2</INDEX>
            <ANNOTATIONS>
                <ANNOTATION>
                    <LABEL>
                        <L-4 L="EN">Design note</L-4>
                    </LABEL>
                </ANNOTATION>
            </ANNOTATIONS>
            <IS-AUTO-VALUE>true</IS-AUTO-VALUE>
            """,
            root_tag="ECUC-TEXTUAL-PARAM-VALUE",
        )
        parser.readEcucParameterValue(element, param_value)
        assert param_value.getDefinitionRef() is not None
        assert param_value.getDefinitionRef().getValue() == "/EcucDefs/Rte/Param"
        assert param_value.getIndex().getValue() == 2
        annotations = param_value.getAnnotations()
        assert len(annotations) == 1
        l4s = annotations[0].getLabel().getL4s()
        assert len(l4s) == 1
        assert l4s[0].getValue() == "Design note"
        assert param_value.getIsAutoValue() is not None
        assert param_value.getIsAutoValue().getValue() is True

    def test_minimal_element_leaves_optional_fields_unset(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import (
            EcucTextualParamValue,
        )

        AUTOSAR.getInstance().setARRelease("R23-11")
        param_value = EcucTextualParamValue()
        element = _snip("", root_tag="ECUC-TEXTUAL-PARAM-VALUE")
        parser.readEcucParameterValue(element, param_value)
        assert param_value.getDefinitionRef() is None
        assert param_value.getAnnotations() == []
        assert param_value.getIsAutoValue() is None


class TestGetEcucTextualParamValue:
    """Tests for readEcucTextualParamValue handler (Table 2.50)."""

    def test_reads_value_as_verbatim_string(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import (
            EcucTextualParamValue,
        )
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import VerbatimString

        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <DEFINITION-REF DEST="ECUC-STRING-PARAM-DEF">/EcucDefs/Rte/Param</DEFINITION-REF>
            <VALUE>NVM_BLOCK_NATIVE</VALUE>
            """,
            root_tag="ECUC-TEXTUAL-PARAM-VALUE",
        )
        param_value = EcucTextualParamValue()
        parser.readEcucTextualParamValue(element, param_value)
        assert isinstance(param_value, EcucTextualParamValue)
        assert param_value.getDefinitionRef() is not None
        assert param_value.getDefinitionRef().getValue() == "/EcucDefs/Rte/Param"
        assert isinstance(param_value.getValue(), VerbatimString)
        assert param_value.getValue().getValue() == "NVM_BLOCK_NATIVE"

    def test_empty_element_leaves_value_unset(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip("", root_tag="ECUC-TEXTUAL-PARAM-VALUE")
        param_value = EcucTextualParamValue()
        parser.readEcucTextualParamValue(element, param_value)
        assert param_value.getValue() is None


class TestGetEcucNumericalParamValue:
    """Tests for readEcucNumericalParamValue handler (Table 2.51)."""

    def test_reads_value_as_numerical(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import (
            EcucNumericalParamValue,
        )
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Numerical

        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <DEFINITION-REF DEST="ECUC-FLOAT-PARAM-DEF">/EcucDefs/Rte/SchedulingPeriod</DEFINITION-REF>
            <VALUE>74.8</VALUE>
            """,
            root_tag="ECUC-NUMERICAL-PARAM-VALUE",
        )
        param_value = EcucNumericalParamValue()
        parser.readEcucNumericalParamValue(element, param_value)
        assert isinstance(param_value, EcucNumericalParamValue)
        assert param_value.getDefinitionRef() is not None
        assert param_value.getDefinitionRef().getValue() == "/EcucDefs/Rte/SchedulingPeriod"
        assert isinstance(param_value.getValue(), Numerical)
        assert param_value.getValue().getValue() == 74.8

    def test_empty_element_leaves_value_unset(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip("", root_tag="ECUC-NUMERICAL-PARAM-VALUE")
        param_value = EcucNumericalParamValue()
        parser.readEcucNumericalParamValue(element, param_value)
        assert param_value.getValue() is None


class TestGetEcucAddInfoParamValue:
    """Tests for readEcucAddInfoParamValue handler (Table 2.52)."""

    def test_reads_value_as_documentation_block(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import (
            EcucAddInfoParamValue,
        )
        from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock

        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip(
            """
            <DEFINITION-REF DEST="ECUC-ADD-INFO-PARAM-DEF">/EcucDefs/Dcm/Dtc</DEFINITION-REF>
            <VALUE>
                <P>
                    <L-1 L="EN">Description of the Dtc 0815.</L-1>
                </P>
            </VALUE>
            """,
            root_tag="ECUC-ADD-INFO-PARAM-VALUE",
        )
        param_value = EcucAddInfoParamValue()
        parser.readEcucAddInfoParamValue(element, param_value)
        assert isinstance(param_value, EcucAddInfoParamValue)
        assert param_value.getDefinitionRef() is not None
        assert param_value.getDefinitionRef().getValue() == "/EcucDefs/Dcm/Dtc"
        assert isinstance(param_value.getValue(), DocumentationBlock)
        ps = param_value.getValue().getPs()
        assert len(ps) == 1
        l1s = ps[0].getL1s()
        assert len(l1s) == 1
        assert l1s[0].getValue() == "Description of the Dtc 0815."

    def test_empty_element_leaves_value_unset(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        element = _snip("", root_tag="ECUC-ADD-INFO-PARAM-VALUE")
        param_value = EcucAddInfoParamValue()
        parser.readEcucAddInfoParamValue(element, param_value)
        assert param_value.getValue() is None


class TestReadEcucContainerValueParameterValues:
    """Tests for readEcucContainerValueParameterValues dispatch (Table 2.48 parameterValue)."""

    def test_dispatches_add_info_param_value(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCDescriptionTemplate import (
            EcucAddInfoParamValue,
        )
        from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = _make_container_value("MyContainer")
        element = _snip(
            """
            <PARAMETER-VALUES>
                <ECUC-ADD-INFO-PARAM-VALUE>
                    <DEFINITION-REF DEST="ECUC-ADD-INFO-PARAM-DEF">/Path/ToAddInfoDef</DEFINITION-REF>
                    <VALUE>
                        <P>
                            <L-1 L="EN">Formatted text content.</L-1>
                        </P>
                    </VALUE>
                </ECUC-ADD-INFO-PARAM-VALUE>
            </PARAMETER-VALUES>
            """,
            root_tag="ECUC-CONTAINER-VALUE",
        )
        parser.readEcucContainerValueParameterValues(element, container)
        params = container.getParameterValues()
        assert len(params) == 1
        assert isinstance(params[0], EcucAddInfoParamValue)
        assert params[0].getDefinitionRef().getValue() == "/Path/ToAddInfoDef"
        assert isinstance(params[0].getValue(), DocumentationBlock)
        ps = params[0].getValue().getPs()
        assert len(ps) == 1
        assert ps[0].getL1s()[0].getValue() == "Formatted text content."


class TestReadEcucContainerValueReferenceValues:
    """Tests for readEcucContainerValueReferenceValues (L5133-5141)."""

    def test_reads_ecuc_reference_value(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        container = _make_container_value()
        element = _snip(
            """
            <REFERENCE-VALUES>
                <ECUC-REFERENCE-VALUE>
                    <DEFINITION-REF DEST="ECUC-REFERENCE-DEF">/Path/To/RefDef</DEFINITION-REF>
                    <VALUE-REF DEST="SOME-ELEMENT">/Path/To/Target</VALUE-REF>
                </ECUC-REFERENCE-VALUE>
            </REFERENCE-VALUES>
            """,
            root_tag="ECUC-CONTAINER-VALUE",
        )
        parser.readEcucContainerValueReferenceValues(element, container)
        refs = container.getReferenceValues()
        assert len(refs) == 1

    def test_reads_ecuc_instance_reference_value(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        container = _make_container_value()
        element = _snip(
            """
            <REFERENCE-VALUES>
                <ECUC-INSTANCE-REFERENCE-VALUE>
                    <DEFINITION-REF DEST="ECUC-REFERENCE-DEF">/Path/To/RefDef</DEFINITION-REF>
                    <VALUE-IREF>
                        <BASE-REF DEST="SW-COMPONENT-TYPE">/Base/Path</BASE-REF>
                        <TARGET-REF DEST="VARIABLE-DATA-PROTOTYPE">/Target/Path</TARGET-REF>
                    </VALUE-IREF>
                </ECUC-INSTANCE-REFERENCE-VALUE>
            </REFERENCE-VALUES>
            """,
            root_tag="ECUC-CONTAINER-VALUE",
        )
        parser.readEcucContainerValueReferenceValues(element, container)
        refs = container.getReferenceValues()
        assert len(refs) == 1

    def test_reads_multiple_reference_values(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        container = _make_container_value()
        element = _snip(
            """
            <REFERENCE-VALUES>
                <ECUC-REFERENCE-VALUE>
                    <DEFINITION-REF DEST="ECUC-REFERENCE-DEF">/Path/To/RefDef1</DEFINITION-REF>
                    <VALUE-REF DEST="SOME-ELEMENT">/Path/To/Target1</VALUE-REF>
                </ECUC-REFERENCE-VALUE>
                <ECUC-INSTANCE-REFERENCE-VALUE>
                    <DEFINITION-REF DEST="ECUC-REFERENCE-DEF">/Path/To/RefDef2</DEFINITION-REF>
                    <VALUE-IREF>
                        <BASE-REF DEST="SW-COMPONENT-TYPE">/Base/Path</BASE-REF>
                        <TARGET-REF DEST="VARIABLE-DATA-PROTOTYPE">/Target/Path</TARGET-REF>
                    </VALUE-IREF>
                </ECUC-INSTANCE-REFERENCE-VALUE>
            </REFERENCE-VALUES>
            """,
            root_tag="ECUC-CONTAINER-VALUE",
        )
        parser.readEcucContainerValueReferenceValues(element, container)
        refs = container.getReferenceValues()
        assert len(refs) == 2

    def test_empty_reference_values(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        container = _make_container_value()
        element = _snip(
            """
            <REFERENCE-VALUES>
            </REFERENCE-VALUES>
            """,
            root_tag="ECUC-CONTAINER-VALUE",
        )
        parser.readEcucContainerValueReferenceValues(element, container)
        assert len(container.getReferenceValues()) == 0

    def test_unsupported_type_warning(self, warning_parser, caplog):
        AUTOSAR.getInstance().setARRelease("R23-11")
        container = _make_container_value()
        element = _snip(
            """
            <REFERENCE-VALUES>
                <ECUC-UNKNOWN-REF-VALUE>
                    <SHORT-NAME>Unknown</SHORT-NAME>
                </ECUC-UNKNOWN-REF-VALUE>
                <ECUC-REFERENCE-VALUE>
                    <DEFINITION-REF DEST="ECUC-REFERENCE-DEF">/Path/To/RefDef</DEFINITION-REF>
                    <VALUE-REF DEST="SOME-ELEMENT">/Path/To/Target</VALUE-REF>
                </ECUC-REFERENCE-VALUE>
            </REFERENCE-VALUES>
            """,
            root_tag="ECUC-CONTAINER-VALUE",
        )
        import logging

        with caplog.at_level(logging.ERROR):
            warning_parser.readEcucContainerValueReferenceValues(element, container)
        assert any("Unsupported EcucParameterValue" in rec.getMessage() for rec in caplog.records)
        assert len(container.getReferenceValues()) == 1


class TestReadEcucContainerValue:
    """Tests for readEcucContainerValue (L5143-5145)."""

    def test_full_handler_with_all_sections(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        container = _make_container_value("MyContainer")
        element = _snip(
            """
            <SHORT-NAME>MyContainer</SHORT-NAME>
            <DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/Path/To/ContainerDef</DEFINITION-REF>
            <INDEX>7</INDEX>
            <PARAMETER-VALUES>
                <ECUC-TEXTUAL-PARAM-VALUE>
                    <DEFINITION-REF DEST="ECUC-STRING-PARAM-DEF">/Path/To/StringDef</DEFINITION-REF>
                    <VALUE>hello</VALUE>
                </ECUC-TEXTUAL-PARAM-VALUE>
            </PARAMETER-VALUES>
            <REFERENCE-VALUES>
                <ECUC-REFERENCE-VALUE>
                    <DEFINITION-REF DEST="ECUC-REFERENCE-DEF">/Path/To/RefDef</DEFINITION-REF>
                    <VALUE-REF DEST="SOME-ELEMENT">/Path/To/Target</VALUE-REF>
                </ECUC-REFERENCE-VALUE>
            </REFERENCE-VALUES>
            <SUB-CONTAINERS>
                <ECUC-CONTAINER-VALUE>
                    <SHORT-NAME>SubContainer</SHORT-NAME>
                </ECUC-CONTAINER-VALUE>
            </SUB-CONTAINERS>
            """,
            root_tag="ECUC-CONTAINER-VALUE",
        )
        parser.readEcucContainerValue(element, container)
        assert container.getDefinitionRef() is not None
        assert container.getIndex() is not None
        assert container.getIndex().getValue() == 7
        assert len(container.getParameterValues()) == 1
        assert len(container.getReferenceValues()) == 1
        assert len(container.getSubContainers()) == 1

    def test_minimal_handler_only_short_name(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        container = _make_container_value("MinimalContainer")
        element = _snip(
            """
            <SHORT-NAME>MinimalContainer</SHORT-NAME>
            """,
            root_tag="ECUC-CONTAINER-VALUE",
        )
        parser.readEcucContainerValue(element, container)
        assert container.getDefinitionRef() is None
        assert container.getIndex() is None
        assert len(container.getParameterValues()) == 0
        assert len(container.getReferenceValues()) == 0
        assert len(container.getSubContainers()) == 0


class TestReadEcucContainerValueEcucContainerValue:
    """Tests for readEcucContainerValueEcucContainerValue (L5147-5148)."""

    def test_creates_sub_container_on_parent(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        parent = _make_container_value("ParentContainer")
        element = _snip(
            """
            <SHORT-NAME>ChildContainer</SHORT-NAME>
            <DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/Path/To/ChildDef</DEFINITION-REF>
            """,
            root_tag="ECUC-CONTAINER-VALUE",
        )
        parser.readEcucContainerValueEcucContainerValue(element, parent)
        sub_containers = parent.getSubContainers()
        assert len(sub_containers) == 1
        assert sub_containers[0].getShortName() == "ChildContainer"
        assert sub_containers[0].getDefinitionRef() is not None


class TestReadEcucContainerValueSubContainers:
    """Tests for readEcucContainerValueSubContainers (L5150-5162)."""

    def test_reads_ecuc_container_value(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        parent = _make_container_value("ParentContainer")
        element = _snip(
            """
            <SUB-CONTAINERS>
                <ECUC-CONTAINER-VALUE>
                    <SHORT-NAME>SubContainer1</SHORT-NAME>
                </ECUC-CONTAINER-VALUE>
                <ECUC-CONTAINER-VALUE>
                    <SHORT-NAME>SubContainer2</SHORT-NAME>
                </ECUC-CONTAINER-VALUE>
            </SUB-CONTAINERS>
            """,
            root_tag="ECUC-CONTAINER-VALUE",
        )
        parser.readEcucContainerValueSubContainers(element, parent)
        sub_containers = parent.getSubContainers()
        assert len(sub_containers) == 2
        assert sub_containers[0].getShortName() == "SubContainer1"
        assert sub_containers[1].getShortName() == "SubContainer2"

    def test_empty_sub_containers(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        parent = _make_container_value("ParentContainer")
        element = _snip(
            """
            <SUB-CONTAINERS>
            </SUB-CONTAINERS>
            """,
            root_tag="ECUC-CONTAINER-VALUE",
        )
        parser.readEcucContainerValueSubContainers(element, parent)
        assert len(parent.getSubContainers()) == 0

    def test_unsupported_type_warning(self, warning_parser, caplog):
        AUTOSAR.getInstance().setARRelease("R23-11")
        parent = _make_container_value("ParentContainer")
        element = _snip(
            """
            <SUB-CONTAINERS>
                <ECUC-UNKNOWN-CONTAINER>
                    <SHORT-NAME>Unknown</SHORT-NAME>
                </ECUC-UNKNOWN-CONTAINER>
                <ECUC-CONTAINER-VALUE>
                    <SHORT-NAME>ValidSub</SHORT-NAME>
                </ECUC-CONTAINER-VALUE>
            </SUB-CONTAINERS>
            """,
            root_tag="ECUC-CONTAINER-VALUE",
        )
        import logging

        with caplog.at_level(logging.ERROR):
            warning_parser.readEcucContainerValueSubContainers(element, parent)
        assert any("Unsupported Sub Container" in rec.getMessage() for rec in caplog.records)
        assert len(parent.getSubContainers()) == 1


class TestReadEcucModuleConfigurationValuesEcucContainerValue:
    """Tests for readEcucModuleConfigurationValuesEcucContainerValue (L5164-5170)."""

    def test_creates_container_on_parent(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        values = _make_module_configuration_values("ModuleValues")
        element = _snip(
            """
            <SHORT-NAME>TopContainer</SHORT-NAME>
            <DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/Path/To/ContainerDef</DEFINITION-REF>
            """,
            root_tag="ECUC-CONTAINER-VALUE",
        )
        parser.readEcucModuleConfigurationValuesEcucContainerValue(element, values)
        containers = values.getContainers()
        assert len(containers) == 1
        assert containers[0].getShortName() == "TopContainer"
        assert containers[0].getDefinitionRef() is not None


class TestReadEcucModuleConfigurationValuesContainers:
    """Tests for readEcucModuleConfigurationValuesContainers (L5172-5184)."""

    def test_reads_ecuc_container_value(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        values = _make_module_configuration_values("ModuleValues")
        element = _snip(
            """
            <CONTAINERS>
                <ECUC-CONTAINER-VALUE>
                    <SHORT-NAME>Container1</SHORT-NAME>
                </ECUC-CONTAINER-VALUE>
                <ECUC-CONTAINER-VALUE>
                    <SHORT-NAME>Container2</SHORT-NAME>
                </ECUC-CONTAINER-VALUE>
            </CONTAINERS>
            """,
            root_tag="ECUC-MODULE-CONFIGURATION-VALUES",
        )
        parser.readEcucModuleConfigurationValuesContainers(element, values)
        containers = values.getContainers()
        assert len(containers) == 2

    def test_empty_containers(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        values = _make_module_configuration_values("ModuleValues")
        element = _snip(
            """
            <CONTAINERS>
            </CONTAINERS>
            """,
            root_tag="ECUC-MODULE-CONFIGURATION-VALUES",
        )
        parser.readEcucModuleConfigurationValuesContainers(element, values)
        assert len(values.getContainers()) == 0

    def test_unsupported_type_warning(self, warning_parser, caplog):
        AUTOSAR.getInstance().setARRelease("R23-11")
        values = _make_module_configuration_values("ModuleValues")
        element = _snip(
            """
            <CONTAINERS>
                <ECUC-UNKNOWN-CONTAINER>
                    <SHORT-NAME>Unknown</SHORT-NAME>
                </ECUC-UNKNOWN-CONTAINER>
                <ECUC-CONTAINER-VALUE>
                    <SHORT-NAME>ValidContainer</SHORT-NAME>
                </ECUC-CONTAINER-VALUE>
            </CONTAINERS>
            """,
            root_tag="ECUC-MODULE-CONFIGURATION-VALUES",
        )
        import logging

        with caplog.at_level(logging.ERROR):
            warning_parser.readEcucModuleConfigurationValuesContainers(element, values)
        assert any("Unsupported Container" in rec.getMessage() for rec in caplog.records)
        assert len(values.getContainers()) == 1


class TestReadEcucModuleConfigurationValues:
    """Tests for readEcucModuleConfigurationValues (L5164-5184)."""

    def test_full_handler_with_all_fields(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        values = _make_module_configuration_values("ModuleValues")
        element = _snip(
            """
            <SHORT-NAME>ModuleValues</SHORT-NAME>
            <DEFINITION-REF DEST="ECUC-MODULE-DEF">/Path/To/ModuleDef</DEFINITION-REF>
            <IMPLEMENTATION-CONFIG-VARIANT>VARIANT-PRE-COMPILE</IMPLEMENTATION-CONFIG-VARIANT>
            <MODULE-DESCRIPTION-REF DEST="ECUC-MODULE-DEF">/Path/To/ModuleDesc</MODULE-DESCRIPTION-REF>
            <CONTAINERS>
                <ECUC-CONTAINER-VALUE>
                    <SHORT-NAME>TopContainer</SHORT-NAME>
                </ECUC-CONTAINER-VALUE>
            </CONTAINERS>
            """,
            root_tag="ECUC-MODULE-CONFIGURATION-VALUES",
        )
        parser.readEcucModuleConfigurationValues(element, values)
        assert values.getDefinitionRef() is not None
        assert values.getDefinitionRef().getValue() == "/Path/To/ModuleDef"
        assert values.getImplementationConfigVariant().getValue() == "VARIANT-PRE-COMPILE"
        assert values.getModuleDescriptionRef() is not None
        assert values.getModuleDescriptionRef().getValue() == "/Path/To/ModuleDesc"
        assert len(values.getContainers()) == 1

    def test_minimal_handler_only_short_name(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        values = _make_module_configuration_values("MinimalModule")
        element = _snip(
            """
            <SHORT-NAME>MinimalModule</SHORT-NAME>
            """,
            root_tag="ECUC-MODULE-CONFIGURATION-VALUES",
        )
        parser.readEcucModuleConfigurationValues(element, values)
        assert values.getDefinitionRef() is None
        assert values.getImplementationConfigVariant() is None
        assert values.getModuleDescriptionRef() is None
        assert values.getEcucDefEdition() is None
        assert values.getPostBuildVariantUsed() is None
        assert len(values.getContainers()) == 0

    def test_handler_reads_ecuc_def_edition_and_post_build_variant_used(self, parser):
        AUTOSAR.getInstance().setARRelease("R23-11")
        values = _make_module_configuration_values("EditionModule")
        element = _snip(
            """
            <SHORT-NAME>EditionModule</SHORT-NAME>
            <ECUC-DEF-EDITION>1.0.0</ECUC-DEF-EDITION>
            <POST-BUILD-VARIANT-USED>true</POST-BUILD-VARIANT-USED>
            """,
            root_tag="ECUC-MODULE-CONFIGURATION-VALUES",
        )
        parser.readEcucModuleConfigurationValues(element, values)
        assert isinstance(values.getEcucDefEdition(), RevisionLabelString)
        assert values.getEcucDefEdition().getValue() == "1.0.0"
        assert isinstance(values.getPostBuildVariantUsed(), Boolean)
        assert values.getPostBuildVariantUsed().getValue() is True


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestEcucContainerAndModuleDef:
    def _make_module_def(self):
        from armodel.models import EcucModuleDef

        return EcucModuleDef(parent=_autosar_root(), short_name="Md")

    def test_readEcucModuleDefSupportedConfigVariants_adds(self, parser):
        module_def = self._make_module_def()
        element = _snip(
            "<SUPPORTED-CONFIG-VARIANTS>"
            "<SUPPORTED-CONFIG-VARIANT>VARIANT-PRE-COMPILE</SUPPORTED-CONFIG-VARIANT>"
            "<SUPPORTED-CONFIG-VARIANT>VARIANT-POST-BUILD</SUPPORTED-CONFIG-VARIANT>"
            "</SUPPORTED-CONFIG-VARIANTS>"
        )
        parser.readEcucModuleDefSupportedConfigVariants(element, module_def)
        variants = module_def.getSupportedConfigVariants()
        assert len(variants) == 2
        assert [variant.getValue() for variant in variants] == ["VARIANT-PRE-COMPILE", "VARIANT-POST-BUILD"]

    def test_getEcucMultiplicityConfigurationClasses_unsupported_warns(self, warning_parser, caplog):
        element = _snip("<MULTIPLICITY-CONFIG-CLASSES><BAD/></MULTIPLICITY-CONFIG-CLASSES>")
        with caplog.at_level(logging.ERROR):
            result = warning_parser.getEcucMultiplicityConfigurationClasses(element, "MULTIPLICITY-CONFIG-CLASSES")
        assert result == []
        assert any("Unsupported MultiplicityConfigClass" in r.getMessage() for r in caplog.records)

    def test_readEcucContainerDef_sets_attrs(self, parser):
        from armodel.models import EcucParamConfContainerDef

        container = EcucParamConfContainerDef(_autosar_root(), "Cd")
        element = _snip(
            "<MULTIPLICITY-CONFIG-CLASSES>"
            "<ECUC-MULTIPLICITY-CONFIGURATION-CLASS>"
            "<CONFIG-CLASS>PRE-COMPILE</CONFIG-CLASS>"
            "<CONFIG-VARIANT>VARIANT-POST-BUILD</CONFIG-VARIANT>"
            "</ECUC-MULTIPLICITY-CONFIGURATION-CLASS>"
            "</MULTIPLICITY-CONFIG-CLASSES>"
            "<ORIGIN>MANUFACTURER</ORIGIN>"
            "<POST-BUILD-VARIANT-MULTIPLICITY>true</POST-BUILD-VARIANT-MULTIPLICITY>"
            "<REQUIRES-INDEX>true</REQUIRES-INDEX>"
        )
        parser.readEcucContainerDef(element, container)
        assert len(container.getMultiplicityConfigClasses()) == 1
        assert container.getOrigin().getValue() == "MANUFACTURER"
        assert container.getPostBuildVariantMultiplicity().getValue() is True

    def test_readEcucContainerDef_destination_uri_refs(self, parser):
        from armodel.models import EcucParamConfContainerDef

        container = EcucParamConfContainerDef(_autosar_root(), "Cd")
        element = _snip("<DESTINATION-URI-REFS>" '<DESTINATION-URI-REF DEST="ECUC-DESTINATION-URI-DEF">/Dest/Uri</DESTINATION-URI-REF>' "</DESTINATION-URI-REFS>")
        parser.readEcucContainerDef(element, container)
        uri_refs = container.getDestinationUriRefs()
        assert len(uri_refs) == 1
        assert uri_refs[0].getValue() == "/Dest/Uri"
        assert uri_refs[0].getDest() == "ECUC-DESTINATION-URI-DEF"

    def test_getEcucDestinationUriRefs_unsupported_warns(self, warning_parser, caplog):
        element = _snip("<DESTINATION-URI-REFS><BAD/></DESTINATION-URI-REFS>")
        with caplog.at_level(logging.ERROR):
            result = warning_parser.getEcucDestinationUriRefs(element, "DESTINATION-URI-REFS")
        assert result == []
        assert any("Unsupported DestinationUriRef" in r.getMessage() for r in caplog.records)

    def test_getEcucValueConfigurationClasses_unsupported_warns(self, warning_parser, caplog):
        element = _snip("<VALUE-CONFIG-CLASSES><BAD/></VALUE-CONFIG-CLASSES>")
        with caplog.at_level(logging.ERROR):
            result = warning_parser.getEcucValueConfigurationClasses(element, "VALUE-CONFIG-CLASSES")
        assert result == []
        assert any("Unsupported ValueConfigClass" in r.getMessage() for r in caplog.records)

    def test_readEcucEnumerationParamDefLiterals_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import EcucEnumerationParamDef

        param_def = EcucEnumerationParamDef(_autosar_root(), "Enum")
        element = _snip("<LITERALS><BAD/></LITERALS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readEcucEnumerationParamDefLiterals(element, param_def)
        assert any("Unsupported EnumerationLiteral" in r.getMessage() for r in caplog.records)

    def test_readEcucContainerDefSubContainers_creates_sub(self, parser):
        from armodel.models import EcucParamConfContainerDef

        container = EcucParamConfContainerDef(_autosar_root(), "Cd")
        element = _snip("<SUB-CONTAINERS>" "<ECUC-PARAM-CONF-CONTAINER-DEF>" "<SHORT-NAME>Sub</SHORT-NAME>" "</ECUC-PARAM-CONF-CONTAINER-DEF>" "</SUB-CONTAINERS>")
        parser.readEcucContainerDefSubContainers(element, container)
        assert len(container.getSubContainers()) == 1

    def test_readEcucContainerDefSubContainers_choice(self, parser):
        from armodel.models import EcucParamConfContainerDef

        container = EcucParamConfContainerDef(_autosar_root(), "Cd")
        element = _snip("<SUB-CONTAINERS>" "<ECUC-CHOICE-CONTAINER-DEF>" "<SHORT-NAME>Ch</SHORT-NAME>" "</ECUC-CHOICE-CONTAINER-DEF>" "</SUB-CONTAINERS>")
        parser.readEcucContainerDefSubContainers(element, container)
        assert len(container.getSubContainers()) == 1

    def test_readEcucContainerDefSubContainers_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import EcucParamConfContainerDef

        container = EcucParamConfContainerDef(_autosar_root(), "Cd")
        element = _snip("<SUB-CONTAINERS><BAD/></SUB-CONTAINERS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readEcucContainerDefSubContainers(element, container)
        assert any("Unsupported SubContainer" in r.getMessage() for r in caplog.records)

    def test_readEcucParamConfContainerDef_full(self, parser):
        from armodel.models import EcucParamConfContainerDef

        container = EcucParamConfContainerDef(_autosar_root(), "Cd")
        element = _snip("<SHORT-NAME>Cd</SHORT-NAME>")
        parser.readEcucParamConfContainerDef(element, container)

    def test_readEcucChoiceContainerDefChoices_creates(self, parser):
        from armodel.models import EcucChoiceContainerDef

        container = EcucChoiceContainerDef(_autosar_root(), "Ch")
        element = _snip("<CHOICES>" "<ECUC-PARAM-CONF-CONTAINER-DEF>" "<SHORT-NAME>C1</SHORT-NAME>" "</ECUC-PARAM-CONF-CONTAINER-DEF>" "</CHOICES>")
        parser.readEcucChoiceContainerDefChoices(element, container)
        assert len(container.getChoices()) == 1

    def test_readEcucChoiceContainerDefChoices_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import EcucChoiceContainerDef

        container = EcucChoiceContainerDef(_autosar_root(), "Ch")
        element = _snip("<CHOICES><BAD/></CHOICES>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readEcucChoiceContainerDefChoices(element, container)
        assert any("Unsupported Choice" in r.getMessage() for r in caplog.records)

    def test_readEcucChoiceContainerDef_full(self, parser):
        from armodel.models import EcucChoiceContainerDef

        container = EcucChoiceContainerDef(_autosar_root(), "Ch")
        element = _snip("<SHORT-NAME>Ch</SHORT-NAME>")
        parser.readEcucChoiceContainerDef(element, container)

    def test_readEcucModuleDefContainers_creates_param_conf(self, parser):
        module_def = self._make_module_def()
        element = _snip("<CONTAINERS>" "<ECUC-PARAM-CONF-CONTAINER-DEF>" "<SHORT-NAME>C1</SHORT-NAME>" "</ECUC-PARAM-CONF-CONTAINER-DEF>" "</CONTAINERS>")
        parser.readEcucModuleDefContainers(element, module_def)
        assert len(module_def.getContainers()) == 1

    def test_readEcucModuleDefContainers_creates_choice(self, parser):
        module_def = self._make_module_def()
        element = _snip("<CONTAINERS>" "<ECUC-CHOICE-CONTAINER-DEF>" "<SHORT-NAME>C2</SHORT-NAME>" "</ECUC-CHOICE-CONTAINER-DEF>" "</CONTAINERS>")
        parser.readEcucModuleDefContainers(element, module_def)
        assert len(module_def.getContainers()) == 1

    def test_readEcucModuleDefContainers_unsupported_warns(self, warning_parser, caplog):
        module_def = self._make_module_def()
        element = _snip("<CONTAINERS><BAD/></CONTAINERS>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readEcucModuleDefContainers(element, module_def)
        assert any("Unsupported Container" in r.getMessage() for r in caplog.records)


# ==================== SwSystemconstantValueSet (L4695) ====================


# === Migrated from test_arxml_parser_remaining_gaps.py ===


class TestEcucParameterValue:
    def test_readEcucParameterValue_adds_annotation(self, parser):
        from armodel.models import EcucTextualParamValue

        param_value = EcucTextualParamValue()
        element = _snip('<DEFINITION-REF DEST="ECUC-STRING-PARAM-DEF">/d</DEFINITION-REF>' "<ANNOTATIONS>" "<ANNOTATION>" "<SHORT-NAME>a</SHORT-NAME>" "</ANNOTATION>" "</ANNOTATIONS>")
        parser.readEcucParameterValue(element, param_value)
        assert param_value.getDefinitionRef() is not None
        assert len(param_value.getAnnotations()) == 1

    def test_readEcucParameterValue_reads_index(self, parser):
        from armodel.models import EcucTextualParamValue

        param_value = EcucTextualParamValue()
        element = _snip("<INDEX>4</INDEX>")
        parser.readEcucParameterValue(element, param_value)
        assert param_value.getIndex() is not None
        assert param_value.getIndex().getValue() == 4

    def test_readEcucParameterValue_without_index(self, parser):
        from armodel.models import EcucTextualParamValue

        param_value = EcucTextualParamValue()
        element = _snip("")
        parser.readEcucParameterValue(element, param_value)
        assert param_value.getIndex() is None

    def test_readEcucContainerValueParameterValues_unsupported_warns(self, warning_parser, caplog):
        from armodel.models import EcucContainerValue

        container = EcucContainerValue(parent=MagicMock(), short_name="Cv")
        element = _snip("<PARAMETER-VALUES><BAD/></PARAMETER-VALUES>")
        with caplog.at_level(logging.ERROR):
            warning_parser.readEcucContainerValueParameterValues(element, container)
        assert any("Unsupported EcucParameterValue" in r.getMessage() for r in caplog.records)


# ==================== EcucModuleDef apiServicePrefix / refinedModuleDef ====================


class TestEcucModuleDefApiAndRefined:
    def test_readEcucModuleDef_reads_api_and_refined(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucModuleDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        module_def = EcucModuleDef(parent=_autosar_root(), short_name="Md")
        element = _snip(
            "<API-SERVICE-PREFIX>Cdd</API-SERVICE-PREFIX>" '<REFINED-MODULE-DEF-REF DEST="ECUC-MODULE-DEF">/Pkg/StMd</REFINED-MODULE-DEF-REF>',
            root_tag="ECUC-MODULE-DEF",
        )
        parser.readEcucModuleDef(element, module_def)
        assert module_def.getApiServicePrefix() is not None
        assert module_def.getApiServicePrefix().getValue() == "Cdd"
        assert module_def.getRefinedModuleDefRef() is not None
        assert module_def.getRefinedModuleDefRef().getValue() == "/Pkg/StMd"
        assert module_def.getRefinedModuleDefRef().getDest() == "ECUC-MODULE-DEF"

    def test_readEcucModuleDef_without_api_and_refined(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucModuleDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        module_def = EcucModuleDef(parent=_autosar_root(), short_name="Md")
        element = _snip("", root_tag="ECUC-MODULE-DEF")
        parser.readEcucModuleDef(element, module_def)
        assert module_def.getApiServicePrefix() is None
        assert module_def.getRefinedModuleDefRef() is None


# ==================== EcucDefinitionCollection (Table 2.1) ====================


class TestEcucDefinitionCollection:
    def test_readEcucDefinitionCollection(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucDefinitionCollection

        AUTOSAR.getInstance().setARRelease("R23-11")
        collection = EcucDefinitionCollection(parent=_autosar_root(), short_name="Coll")
        element = _snip(
            "<MODULE-REFS>" '<MODULE-REF DEST="ECUC-MODULE-DEF">/Pkg/Mod</MODULE-REF>' "</MODULE-REFS>",
            root_tag="ECUC-DEFINITION-COLLECTION",
        )
        parser.readEcucDefinitionCollection(element, collection)
        assert len(collection.getModuleRefs()) == 1
        assert collection.getModuleRefs()[0].getValue() == "/Pkg/Mod"
        assert collection.getModuleRefs()[0].getDest() == "ECUC-MODULE-DEF"

    def test_readEcucDefinitionCollection_empty(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucDefinitionCollection

        AUTOSAR.getInstance().setARRelease("R23-11")
        collection = EcucDefinitionCollection(parent=_autosar_root(), short_name="Coll")
        element = _snip("", root_tag="ECUC-DEFINITION-COLLECTION")
        parser.readEcucDefinitionCollection(element, collection)
        assert collection.getModuleRefs() == []


# ==================== SystemSignalGroup (L5249) ====================


# ==================== EcucDestinationUriPolicy (Table 2.36) ====================


class TestEcucDestinationUriPolicyRoundTrip:
    """Tests for readEcucDestinationUriDefSet / Def / Policy handlers (Tables 2.34-2.36)."""

    def _load(self, parser, inner):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucDestinationUriDefSet

        AUTOSAR.getInstance().setARRelease("R23-11")
        arxml = (
            '<AR-PACKAGE xmlns="%s"><SHORT-NAME>UriDefSetPkg</SHORT-NAME>' % NS + "<ELEMENTS>"
            "<ECUC-DESTINATION-URI-DEF-SET><SHORT-NAME>UriDefSet</SHORT-NAME>" + inner + "</ECUC-DESTINATION-URI-DEF-SET>"
            "</ELEMENTS></AR-PACKAGE>"
        )
        pkg_element = ET.fromstring(arxml)
        pkg = AUTOSAR.getInstance().createARPackage("UriDefSetPkg")
        parser.readARPackage(pkg_element, pkg)
        return pkg.getReferrableElement("UriDefSet", EcucDestinationUriDefSet)

    def test_read_full_policy(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
            EcucBooleanParamDef,
            EcucDestinationUriNestingContractEnum,
            EcucParamConfContainerDef,
            EcucReferenceDef,
        )

        inner = (
            "<DESTINATION-URI-DEFS>"
            "<ECUC-DESTINATION-URI-DEF><SHORT-NAME>Uri1</SHORT-NAME>"
            "<DESTINATION-URI-POLICY><SHORT-NAME>Policy1</SHORT-NAME>"
            "<CONTAINERS>"
            "<ECUC-PARAM-CONF-CONTAINER-DEF><SHORT-NAME>TargetContainer</SHORT-NAME></ECUC-PARAM-CONF-CONTAINER-DEF>"
            "</CONTAINERS>"
            "<DESTINATION-URI-NESTING-CONTRACT>TARGET-CONTAINER</DESTINATION-URI-NESTING-CONTRACT>"
            "<PARAMETERS>"
            "<ECUC-BOOLEAN-PARAM-DEF><SHORT-NAME>InterestingParam1</SHORT-NAME><DEFAULT-VALUE>true</DEFAULT-VALUE></ECUC-BOOLEAN-PARAM-DEF>"
            "</PARAMETERS>"
            "<REFERENCES>"
            "<ECUC-REFERENCE-DEF><SHORT-NAME>Ref1</SHORT-NAME></ECUC-REFERENCE-DEF>"
            "</REFERENCES>"
            "</DESTINATION-URI-POLICY>"
            "</ECUC-DESTINATION-URI-DEF>"
            "</DESTINATION-URI-DEFS>"
        )
        uri_def_set = self._load(parser, inner)
        assert uri_def_set is not None
        uri_defs = uri_def_set.getDestinationUriDefs()
        assert len(uri_defs) == 1
        uri_def = uri_defs[0]
        assert uri_def.getShortName() == "Uri1"
        policy = uri_def.getDestinationUriPolicy()
        assert policy is not None
        containers = policy.getContainers()
        assert len(containers) == 1
        assert isinstance(containers[0], EcucParamConfContainerDef)
        assert containers[0].getShortName() == "TargetContainer"
        assert policy.getDestinationUriNestingContract().getValue() == EcucDestinationUriNestingContractEnum.TARGET_CONTAINER
        parameters = policy.getParameters()
        assert len(parameters) == 1
        assert isinstance(parameters[0], EcucBooleanParamDef)
        assert parameters[0].getShortName() == "InterestingParam1"
        references = policy.getReferences()
        assert len(references) == 1
        assert isinstance(references[0], EcucReferenceDef)
        assert references[0].getShortName() == "Ref1"

    def test_read_empty_policy(self, parser):
        inner = (
            "<DESTINATION-URI-DEFS>"
            "<ECUC-DESTINATION-URI-DEF><SHORT-NAME>Uri2</SHORT-NAME>"
            "<DESTINATION-URI-POLICY><SHORT-NAME>Policy2</SHORT-NAME></DESTINATION-URI-POLICY>"
            "</ECUC-DESTINATION-URI-DEF>"
            "</DESTINATION-URI-DEFS>"
        )
        uri_def_set = self._load(parser, inner)
        uri_def = uri_def_set.getDestinationUriDefs()[0]
        policy = uri_def.getDestinationUriPolicy()
        assert policy is not None
        assert policy.getContainers() == []
        assert policy.getParameters() == []
        assert policy.getReferences() == []
        assert policy.getDestinationUriNestingContract() is None

    def test_read_no_policy(self, parser):
        inner = "<DESTINATION-URI-DEFS>" "<ECUC-DESTINATION-URI-DEF><SHORT-NAME>Uri3</SHORT-NAME></ECUC-DESTINATION-URI-DEF>" "</DESTINATION-URI-DEFS>"
        uri_def_set = self._load(parser, inner)
        uri_def = uri_def_set.getDestinationUriDefs()[0]
        assert uri_def.getDestinationUriPolicy() is None


class TestEcucDerivationSpecification:
    """Tests for reading the DERIVATION element into an EcucDerivationSpecification."""

    def _load_derivation(self, parser, inner):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
            EcucParamConfContainerDef,
        )

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        param = container.createEcucBooleanParamDef("P")
        element = _snip(
            f"""
            <PARAMETERS>
                <ECUC-BOOLEAN-PARAM-DEF>
                    <SHORT-NAME>P</SHORT-NAME>
                    <DERIVATION>{inner}</DERIVATION>
                </ECUC-BOOLEAN-PARAM-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        params_element = element.find("{%s}PARAMETERS" % NS)
        param_element = params_element.find("{%s}ECUC-BOOLEAN-PARAM-DEF" % NS)
        parser.readEcucParameterDef(param_element, param)
        return param.getDerivation()

    def test_no_derivation(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
            EcucParamConfContainerDef,
        )

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        param = container.createEcucBooleanParamDef("P")
        element = _snip(
            "<PARAMETERS><ECUC-BOOLEAN-PARAM-DEF><SHORT-NAME>P</SHORT-NAME></ECUC-BOOLEAN-PARAM-DEF></PARAMETERS>",
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        param_element = element.find("{%s}PARAMETERS" % NS).find("{%s}ECUC-BOOLEAN-PARAM-DEF" % NS)
        parser.readEcucParameterDef(param_element, param)
        assert param.getDerivation() is None

    def test_read_calculation_formula_refs(self, parser):
        derivation = self._load_derivation(
            parser,
            """
            <CALCULATION-FORMULA>
                <ECUC-QUERY-REF DEST="ECUC-QUERY">/Ref/Query1</ECUC-QUERY-REF>
                <ECUC-QUERY-STRING-REF DEST="ECUC-QUERY">/Ref/Query2</ECUC-QUERY-STRING-REF>
            </CALCULATION-FORMULA>
            """,
        )
        assert derivation is not None
        calc = derivation.getCalculationFormula()
        assert calc is not None
        assert calc.getEcucQueryRef() is not None
        assert calc.getEcucQueryRef().getValue() == "/Ref/Query1"
        assert calc.getEcucQueryStringRef() is not None
        assert calc.getEcucQueryStringRef().getValue() == "/Ref/Query2"

    def test_read_calculation_formula_checksum_and_timestamp(self, parser):
        derivation = self._load_derivation(
            parser,
            """
            <CALCULATION-FORMULA S="ABCD1234" T="2024-01-01T00:00:00Z">
                <ECUC-QUERY-REF DEST="ECUC-QUERY">/Ref/Query1</ECUC-QUERY-REF>
            </CALCULATION-FORMULA>
            """,
        )
        calc = derivation.getCalculationFormula()
        assert calc.getChecksum().getValue() == "ABCD1234"
        assert calc.getTimestamp().getValue() == "2024-01-01T00:00:00Z"

    def test_read_ecuc_queries(self, parser):
        derivation = self._load_derivation(
            parser,
            """
            <ECUC-QUERYS>
                <ECUC-QUERY>
                    <SHORT-NAME>Q1</SHORT-NAME>
                    <ECUC-QUERY-EXPRESSION>
                        <CONFIG-ELEMENT-DEF-GLOBAL-REF DEST="ECUC-DEFINITION-ELEMENT">/Def/Global</CONFIG-ELEMENT-DEF-GLOBAL-REF>
                    </ECUC-QUERY-EXPRESSION>
                </ECUC-QUERY>
            </ECUC-QUERYS>
            """,
        )
        assert derivation is not None
        queries = derivation.getEcucQueries()
        assert len(queries) == 1
        assert queries[0].getShortName() == "Q1"
        expr = queries[0].getEcucQueryExpression()
        assert expr is not None
        assert expr.getConfigElementDefGlobalRef().getValue() == "/Def/Global"

    def test_read_informal_formula(self, parser):
        derivation = self._load_derivation(
            parser,
            "<INFORMAL-FORMULA><FORDOC>Fx</FORDOC></INFORMAL-FORMULA>",
        )
        assert derivation is not None
        assert derivation.getInformalFormula() is not None


class TestEcucConditionSpecification:
    """Tests for reading the ECUC-COND element into an EcucConditionSpecification."""

    def _load_cond(self, parser, inner):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
            EcucParamConfContainerDef,
        )

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            f"<ECUC-COND>{inner}</ECUC-COND>",
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDef(element, container)
        return container.getEcucCond()

    def test_no_cond(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
            EcucParamConfContainerDef,
        )

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip("", root_tag="ECUC-PARAM-CONF-CONTAINER-DEF")
        parser.readEcucContainerDef(element, container)
        assert container.getEcucCond() is None

    def test_read_condition_formula_refs(self, parser):
        cond = self._load_cond(
            parser,
            """
            <CONDITION-FORMULA>
                <ECUC-QUERY-REF DEST="ECUC-QUERY">/Ref/Query1</ECUC-QUERY-REF>
                <ECUC-QUERY-STRING-REF DEST="ECUC-QUERY">/Ref/Query2</ECUC-QUERY-STRING-REF>
            </CONDITION-FORMULA>
            """,
        )
        assert cond is not None
        formula = cond.getConditionFormula()
        assert formula is not None
        assert formula.getEcucQueryRef() is not None
        assert formula.getEcucQueryRef().getValue() == "/Ref/Query1"
        assert formula.getEcucQueryStringRef() is not None
        assert formula.getEcucQueryStringRef().getValue() == "/Ref/Query2"

    def test_read_condition_formula_checksum_and_timestamp(self, parser):
        cond = self._load_cond(
            parser,
            """
            <CONDITION-FORMULA S="ABCD1234" T="2024-01-01T00:00:00Z">
                <ECUC-QUERY-REF DEST="ECUC-QUERY">/Ref/Query1</ECUC-QUERY-REF>
            </CONDITION-FORMULA>
            """,
        )
        formula = cond.getConditionFormula()
        assert formula.getChecksum().getValue() == "ABCD1234"
        assert formula.getTimestamp().getValue() == "2024-01-01T00:00:00Z"

    def test_read_ecuc_queries(self, parser):
        cond = self._load_cond(
            parser,
            """
            <ECUC-QUERYS>
                <ECUC-QUERY>
                    <SHORT-NAME>Q1</SHORT-NAME>
                    <ECUC-QUERY-EXPRESSION>
                        <CONFIG-ELEMENT-DEF-GLOBAL-REF DEST="ECUC-DEFINITION-ELEMENT">/Def/Global</CONFIG-ELEMENT-DEF-GLOBAL-REF>
                    </ECUC-QUERY-EXPRESSION>
                </ECUC-QUERY>
            </ECUC-QUERYS>
            """,
        )
        assert cond is not None
        queries = cond.getEcucQueries()
        assert len(queries) == 1
        assert queries[0].getShortName() == "Q1"
        assert queries[0].getEcucQueryExpression().getConfigElementDefGlobalRef().getValue() == "/Def/Global"

    def test_read_query_expression_checksum_and_timestamp(self, parser):
        cond = self._load_cond(
            parser,
            """
            <ECUC-QUERYS>
                <ECUC-QUERY>
                    <SHORT-NAME>Q1</SHORT-NAME>
                    <ECUC-QUERY-EXPRESSION S="ABCD1234" T="2024-01-01T00:00:00Z">
                        <CONFIG-ELEMENT-DEF-GLOBAL-REF DEST="ECUC-DEFINITION-ELEMENT">/Def/Global</CONFIG-ELEMENT-DEF-GLOBAL-REF>
                    </ECUC-QUERY-EXPRESSION>
                </ECUC-QUERY>
            </ECUC-QUERYS>
            """,
        )
        expr = cond.getEcucQueries()[0].getEcucQueryExpression()
        assert expr.getChecksum().getValue() == "ABCD1234"
        assert expr.getTimestamp().getValue() == "2024-01-01T00:00:00Z"

    def test_read_informal_formula(self, parser):
        cond = self._load_cond(parser, "<INFORMAL-FORMULA><FORDOC>Fx</FORDOC></INFORMAL-FORMULA>")
        assert cond is not None
        assert cond.getInformalFormula() is not None


class TestEcucValidationCondition:
    """Tests for reading the ECUC-VALIDATION-CONDS element."""

    def _load_conds(self, parser, inner):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
            EcucParamConfContainerDef,
        )

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            f"<ECUC-VALIDATION-CONDS>{inner}</ECUC-VALIDATION-CONDS>",
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDef(element, container)
        return container.getEcucValidationConds()

    def test_no_validation_conds(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import (
            EcucParamConfContainerDef,
        )

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip("", root_tag="ECUC-PARAM-CONF-CONTAINER-DEF")
        parser.readEcucContainerDef(element, container)
        assert container.getEcucValidationConds() == []

    def test_read_validation_condition(self, parser):
        conds = self._load_conds(
            parser,
            """
            <ECUC-VALIDATION-CONDITION>
                <SHORT-NAME>VC1</SHORT-NAME>
                <ECUC-QUERYS>
                    <ECUC-QUERY>
                        <SHORT-NAME>Q1</SHORT-NAME>
                    </ECUC-QUERY>
                </ECUC-QUERYS>
                <VALIDATION-FORMULA>
                    <ECUC-QUERY-REF DEST="ECUC-QUERY">/Ref/Query1</ECUC-QUERY-REF>
                </VALIDATION-FORMULA>
            </ECUC-VALIDATION-CONDITION>
            """,
        )
        assert len(conds) == 1
        vc = conds[0]
        assert vc.getShortName() == "VC1"
        assert len(vc.getEcucQueries()) == 1
        assert vc.getEcucQueries()[0].getShortName() == "Q1"
        assert vc.getValidationFormula() is not None
        assert vc.getValidationFormula().getEcucQueryRef().getValue() == "/Ref/Query1"


class _R3ParameterValueStub(ParameterValue):
    """Minimal concrete subclass of the abstract R3.2.3 ParameterValue."""

    pass


class _R3ConfigReferenceValueStub(ConfigReferenceValue):
    """Minimal concrete subclass of the abstract R3.2.3 ConfigReferenceValue."""

    pass


class TestParameterValue:
    """Tests for readParameterValue handler (R3.2.3 abstract ParameterValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.32, p.97 (R3.2 Rev 3)
    """

    def test_read_definition_ref_without_dest(self, parser):
        param_value = _R3ParameterValueStub()
        element = _snip("<DEFINITION-REF>/TS_T19D1M6I1R0_AS403/Os/Param</DEFINITION-REF>")
        parser.readParameterValue(element, param_value)
        ref = param_value.getDefinitionRef()
        assert ref is not None
        assert ref.getValue() == "/TS_T19D1M6I1R0_AS403/Os/Param"
        assert ref.getDest() is None

    def test_read_definition_ref_with_dest(self, parser):
        param_value = _R3ParameterValueStub()
        element = _snip('<DEFINITION-REF DEST="BOOLEAN-PARAM-DEF">/Defs/Flag</DEFINITION-REF>')
        parser.readParameterValue(element, param_value)
        ref = param_value.getDefinitionRef()
        assert ref is not None
        assert ref.getValue() == "/Defs/Flag"
        assert ref.getDest() == "BOOLEAN-PARAM-DEF"

    def test_read_missing_definition_ref(self, parser):
        param_value = _R3ParameterValueStub()
        element = _snip("")
        parser.readParameterValue(element, param_value)
        assert param_value.getDefinitionRef() is None


class TestIntegerValue:
    """Tests for readIntegerValue handler (R3.2.3 IntegerValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.34, p.98 (R3.2 Rev 3)
    """

    def test_get_integer_value_without_dest(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/TS_T19D1M6I1R0_AS403/Os/ArMajorVersion</DEFINITION-REF>
                <VALUE>5</VALUE>
            """,
            root_tag="INTEGER-VALUE",
        )
        integer_value = IntegerValue()
        parser.readIntegerValue(element, integer_value)
        assert isinstance(integer_value, IntegerValue)
        assert integer_value.getDefinitionRef().getValue() == "/TS_T19D1M6I1R0_AS403/Os/ArMajorVersion"
        assert integer_value.getDefinitionRef().getDest() is None
        assert isinstance(integer_value.getValue(), UnlimitedInteger)
        assert integer_value.getValue().getValue() == 5

    def test_get_integer_value_with_dest(self, parser):
        element = _snip(
            """
                <DEFINITION-REF DEST="INTEGER-PARAM-DEF">/AUTOSAR/Rte/PositionInTask</DEFINITION-REF>
                <VALUE>5</VALUE>
            """,
            root_tag="INTEGER-VALUE",
        )
        integer_value = IntegerValue()
        parser.readIntegerValue(element, integer_value)
        assert integer_value.getDefinitionRef().getDest() == "INTEGER-PARAM-DEF"
        assert integer_value.getValue().getValue() == 5

    def test_get_integer_value_missing_value(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Defs/Param</DEFINITION-REF>
            """,
            root_tag="INTEGER-VALUE",
        )
        integer_value = IntegerValue()
        parser.readIntegerValue(element, integer_value)
        assert integer_value.getDefinitionRef().getValue() == "/Defs/Param"
        assert integer_value.getValue() is None

    def test_get_integer_value_missing_definition_ref(self, parser):
        element = _snip(
            """
                <VALUE>42</VALUE>
            """,
            root_tag="INTEGER-VALUE",
        )
        integer_value = IntegerValue()
        parser.readIntegerValue(element, integer_value)
        assert integer_value.getDefinitionRef() is None
        assert integer_value.getValue().getValue() == 42


class TestBooleanValue:
    """Tests for readBooleanValue handler (R3.2.3 BooleanValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.33, p.97 (R3.2 Rev 3)
    """

    def test_get_boolean_value_without_dest(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/TS_T19D1M6I1R0_AS403/Os/OsStackMonitoring</DEFINITION-REF>
                <VALUE>false</VALUE>
            """,
            root_tag="BOOLEAN-VALUE",
        )
        boolean_value = BooleanValue()
        parser.readBooleanValue(element, boolean_value)
        assert isinstance(boolean_value, BooleanValue)
        assert boolean_value.getDefinitionRef().getValue() == "/TS_T19D1M6I1R0_AS403/Os/OsStackMonitoring"
        assert boolean_value.getDefinitionRef().getDest() is None
        assert isinstance(boolean_value.getValue(), Boolean)
        assert boolean_value.getValue().getValue() is False

    def test_get_boolean_value_with_dest(self, parser):
        element = _snip(
            """
                <DEFINITION-REF DEST="BOOLEAN-PARAM-DEF">/Defs/Flag</DEFINITION-REF>
                <VALUE>true</VALUE>
            """,
            root_tag="BOOLEAN-VALUE",
        )
        boolean_value = BooleanValue()
        parser.readBooleanValue(element, boolean_value)
        assert boolean_value.getDefinitionRef().getDest() == "BOOLEAN-PARAM-DEF"
        assert boolean_value.getValue().getValue() is True

    def test_get_boolean_value_missing_value(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Defs/Param</DEFINITION-REF>
            """,
            root_tag="BOOLEAN-VALUE",
        )
        boolean_value = BooleanValue()
        parser.readBooleanValue(element, boolean_value)
        assert boolean_value.getDefinitionRef().getValue() == "/Defs/Param"
        assert boolean_value.getValue() is None

    def test_get_boolean_value_missing_definition_ref(self, parser):
        element = _snip(
            """
                <VALUE>true</VALUE>
            """,
            root_tag="BOOLEAN-VALUE",
        )
        boolean_value = BooleanValue()
        parser.readBooleanValue(element, boolean_value)
        assert boolean_value.getDefinitionRef() is None
        assert boolean_value.getValue().getValue() is True


class TestFloatValue:
    """Tests for readFloatValue handler (R3.2.3 FloatValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.35, p.99 (R3.2 Rev 3)
    """

    def test_get_float_value_without_dest(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Rte/SchedulingPeriod</DEFINITION-REF>
                <VALUE>0.005</VALUE>
            """,
            root_tag="FLOAT-VALUE",
        )
        float_value = FloatValue()
        parser.readFloatValue(element, float_value)
        assert isinstance(float_value, FloatValue)
        assert float_value.getDefinitionRef().getValue() == "/Rte/SchedulingPeriod"
        assert float_value.getDefinitionRef().getDest() is None
        assert isinstance(float_value.getValue(), Float)
        assert float_value.getValue().getValue() == 0.005

    def test_get_float_value_with_dest(self, parser):
        element = _snip(
            """
                <DEFINITION-REF DEST="FLOAT-PARAM-DEF">/Defs/Period</DEFINITION-REF>
                <VALUE>74.8</VALUE>
            """,
            root_tag="FLOAT-VALUE",
        )
        float_value = FloatValue()
        parser.readFloatValue(element, float_value)
        assert float_value.getDefinitionRef().getDest() == "FLOAT-PARAM-DEF"
        assert float_value.getValue().getValue() == 74.8

    def test_get_float_value_missing_value(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Defs/Param</DEFINITION-REF>
            """,
            root_tag="FLOAT-VALUE",
        )
        float_value = FloatValue()
        parser.readFloatValue(element, float_value)
        assert float_value.getDefinitionRef().getValue() == "/Defs/Param"
        assert float_value.getValue() is None

    def test_get_float_value_missing_definition_ref(self, parser):
        element = _snip(
            """
                <VALUE>1.5</VALUE>
            """,
            root_tag="FLOAT-VALUE",
        )
        float_value = FloatValue()
        parser.readFloatValue(element, float_value)
        assert float_value.getDefinitionRef() is None
        assert float_value.getValue().getValue() == 1.5


class TestStringValue:
    """Tests for readStringValue handler (R3.2.3 StringValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.36, p.99 (R3.2 Rev 3)
    """

    def test_get_string_value(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Os/Release</DEFINITION-REF>
                <VALUE>1.0.0</VALUE>
            """,
            root_tag="STRING-VALUE",
        )
        string_value = StringValue()
        parser.readStringValue(element, string_value)
        assert isinstance(string_value, StringValue)
        assert string_value.getDefinitionRef().getValue() == "/Os/Release"
        assert string_value.getDefinitionRef().getDest() is None
        assert isinstance(string_value.getValue(), String)
        assert string_value.getValue().getValue() == "1.0.0"

    def test_get_string_value_empty(self, parser):
        element = _snip(
            """
                <DEFINITION-REF DEST="STRING-PARAM-DEF">/Os/Release</DEFINITION-REF>
                <VALUE></VALUE>
            """,
            root_tag="STRING-VALUE",
        )
        string_value = StringValue()
        parser.readStringValue(element, string_value)
        assert string_value.getDefinitionRef().getDest() == "STRING-PARAM-DEF"
        assert isinstance(string_value.getValue(), String)
        assert string_value.getValue().getValue() == ""

    def test_get_string_value_missing_value(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Defs/Param</DEFINITION-REF>
            """,
            root_tag="STRING-VALUE",
        )
        string_value = StringValue()
        parser.readStringValue(element, string_value)
        assert string_value.getDefinitionRef().getValue() == "/Defs/Param"
        assert string_value.getValue() is None

    def test_get_string_value_missing_definition_ref(self, parser):
        element = _snip(
            """
                <VALUE>text</VALUE>
            """,
            root_tag="STRING-VALUE",
        )
        string_value = StringValue()
        parser.readStringValue(element, string_value)
        assert string_value.getDefinitionRef() is None
        assert string_value.getValue().getValue() == "text"


class TestLinkerSymbolValue:
    """Tests for readLinkerSymbolValue handler (R3.2.3 LinkerSymbolValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.37, p.100 (R3.2 Rev 3)
    """

    def test_get_linker_symbol_value_without_dest(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Rte/Resource/Pim/RtePimInitializationSymbol</DEFINITION-REF>
                <VALUE>RtePimInit</VALUE>
            """,
            root_tag="LINKER-SYMBOL-VALUE",
        )
        linker_symbol_value = LinkerSymbolValue()
        parser.readLinkerSymbolValue(element, linker_symbol_value)
        assert isinstance(linker_symbol_value, LinkerSymbolValue)
        assert linker_symbol_value.getDefinitionRef().getValue() == "/Rte/Resource/Pim/RtePimInitializationSymbol"
        assert linker_symbol_value.getDefinitionRef().getDest() is None
        assert linker_symbol_value.getValue().getValue() == "RtePimInit"

    def test_get_linker_symbol_value_with_dest(self, parser):
        element = _snip(
            """
                <DEFINITION-REF DEST="LINKER-SYMBOL-DEF">/Rte/Resource/Pim/RtePimInitializationSymbol</DEFINITION-REF>
                <VALUE>RtePimInit</VALUE>
            """,
            root_tag="LINKER-SYMBOL-VALUE",
        )
        linker_symbol_value = LinkerSymbolValue()
        parser.readLinkerSymbolValue(element, linker_symbol_value)
        assert linker_symbol_value.getDefinitionRef().getDest() == "LINKER-SYMBOL-DEF"
        assert linker_symbol_value.getValue().getValue() == "RtePimInit"

    def test_get_linker_symbol_value_missing_value(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Defs/Symbol</DEFINITION-REF>
            """,
            root_tag="LINKER-SYMBOL-VALUE",
        )
        linker_symbol_value = LinkerSymbolValue()
        parser.readLinkerSymbolValue(element, linker_symbol_value)
        assert linker_symbol_value.getDefinitionRef().getValue() == "/Defs/Symbol"
        assert linker_symbol_value.getValue() is None

    def test_get_linker_symbol_value_missing_definition_ref(self, parser):
        element = _snip(
            """
                <VALUE>RtePimInit</VALUE>
            """,
            root_tag="LINKER-SYMBOL-VALUE",
        )
        linker_symbol_value = LinkerSymbolValue()
        parser.readLinkerSymbolValue(element, linker_symbol_value)
        assert linker_symbol_value.getDefinitionRef() is None
        assert linker_symbol_value.getValue().getValue() == "RtePimInit"


class TestFunctionNameValue:
    """Tests for readFunctionNameValue handler (R3.2.3 FunctionNameValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.38, p.100 (R3.2 Rev 3)
    """

    def test_get_function_name_value_without_dest(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Os/OsTask/OsTaskActivation</DEFINITION-REF>
                <VALUE>OsTaskActivation</VALUE>
            """,
            root_tag="FUNCTION-NAME-VALUE",
        )
        function_name_value = FunctionNameValue()
        parser.readFunctionNameValue(element, function_name_value)
        assert isinstance(function_name_value, FunctionNameValue)
        assert function_name_value.getDefinitionRef().getValue() == "/Os/OsTask/OsTaskActivation"
        assert function_name_value.getDefinitionRef().getDest() is None
        assert function_name_value.getValue().getValue() == "OsTaskActivation"

    def test_get_function_name_value_with_dest(self, parser):
        element = _snip(
            """
                <DEFINITION-REF DEST="FUNCTION-NAME-DEF">/Os/OsTask/OsTaskActivation</DEFINITION-REF>
                <VALUE>OsTaskActivation</VALUE>
            """,
            root_tag="FUNCTION-NAME-VALUE",
        )
        function_name_value = FunctionNameValue()
        parser.readFunctionNameValue(element, function_name_value)
        assert function_name_value.getDefinitionRef().getDest() == "FUNCTION-NAME-DEF"
        assert function_name_value.getValue().getValue() == "OsTaskActivation"

    def test_get_function_name_value_missing_value(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Defs/Function</DEFINITION-REF>
            """,
            root_tag="FUNCTION-NAME-VALUE",
        )
        function_name_value = FunctionNameValue()
        parser.readFunctionNameValue(element, function_name_value)
        assert function_name_value.getDefinitionRef().getValue() == "/Defs/Function"
        assert function_name_value.getValue() is None

    def test_get_function_name_value_missing_definition_ref(self, parser):
        element = _snip(
            """
                <VALUE>OsTaskActivation</VALUE>
            """,
            root_tag="FUNCTION-NAME-VALUE",
        )
        function_name_value = FunctionNameValue()
        parser.readFunctionNameValue(element, function_name_value)
        assert function_name_value.getDefinitionRef() is None
        assert function_name_value.getValue().getValue() == "OsTaskActivation"


class TestEnumerationValue:
    """Tests for readEnumerationValue handler (R3.2.3 EnumerationValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.39, p.101 (R3.2 Rev 3)
    """

    def test_get_enumeration_value_without_dest(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/TS_T19D1M6I1R0_AS403/Os/OsOS/OsStatus</DEFINITION-REF>
                <VALUE>EXTENDED</VALUE>
            """,
            root_tag="ENUMERATION-VALUE",
        )
        enumeration_value = EnumerationValue()
        parser.readEnumerationValue(element, enumeration_value)
        assert isinstance(enumeration_value, EnumerationValue)
        assert enumeration_value.getDefinitionRef().getValue() == "/TS_T19D1M6I1R0_AS403/Os/OsOS/OsStatus"
        assert enumeration_value.getDefinitionRef().getDest() is None
        assert enumeration_value.getValue().getValue() == "EXTENDED"

    def test_get_enumeration_value_with_dest(self, parser):
        element = _snip(
            """
                <DEFINITION-REF DEST="ENUMERATION-PARAM-DEF">/AUTOSAR/Rte/RteGeneration/RteGenerationMode</DEFINITION-REF>
                <VALUE>CompatibilityMode</VALUE>
            """,
            root_tag="ENUMERATION-VALUE",
        )
        enumeration_value = EnumerationValue()
        parser.readEnumerationValue(element, enumeration_value)
        assert enumeration_value.getDefinitionRef().getDest() == "ENUMERATION-PARAM-DEF"
        assert enumeration_value.getValue().getValue() == "CompatibilityMode"

    def test_get_enumeration_value_missing_value(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Defs/Literal</DEFINITION-REF>
            """,
            root_tag="ENUMERATION-VALUE",
        )
        enumeration_value = EnumerationValue()
        parser.readEnumerationValue(element, enumeration_value)
        assert enumeration_value.getDefinitionRef().getValue() == "/Defs/Literal"
        assert enumeration_value.getValue() is None

    def test_get_enumeration_value_missing_definition_ref(self, parser):
        element = _snip(
            """
                <VALUE>EXTENDED</VALUE>
            """,
            root_tag="ENUMERATION-VALUE",
        )
        enumeration_value = EnumerationValue()
        parser.readEnumerationValue(element, enumeration_value)
        assert enumeration_value.getDefinitionRef() is None
        assert enumeration_value.getValue().getValue() == "EXTENDED"


class TestConfigReferenceValue:
    """Tests for readConfigReferenceValue handler (R3.2.3 abstract ConfigReferenceValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.40, p.103 (R3.2 Rev 3)
    """

    def test_read_definition_ref_without_dest(self, parser):
        obj = _R3ConfigReferenceValueStub()
        element = _snip("<DEFINITION-REF>/TS_T19D1M6I1R0_AS403/Os/OsOS/OsTask</DEFINITION-REF>")
        parser.readConfigReferenceValue(element, obj)
        ref = obj.getDefinitionRef()
        assert ref is not None
        assert ref.getValue() == "/TS_T19D1M6I1R0_AS403/Os/OsOS/OsTask"
        assert ref.getDest() is None

    def test_read_definition_ref_with_dest(self, parser):
        obj = _R3ConfigReferenceValueStub()
        element = _snip('<DEFINITION-REF DEST="CONTAINER-DEF">/Defs/Task</DEFINITION-REF>')
        parser.readConfigReferenceValue(element, obj)
        ref = obj.getDefinitionRef()
        assert ref is not None
        assert ref.getValue() == "/Defs/Task"
        assert ref.getDest() == "CONTAINER-DEF"

    def test_read_missing_definition_ref(self, parser):
        obj = _R3ConfigReferenceValueStub()
        element = _snip("")
        parser.readConfigReferenceValue(element, obj)
        assert obj.getDefinitionRef() is None

    def test_read_checksum_and_timestamp(self, parser):
        obj = _R3ConfigReferenceValueStub()
        element = _snip("<DEFINITION-REF>/Defs/Task</DEFINITION-REF>")
        element.attrib["S"] = "ABCD"
        element.attrib["T"] = "2026-10-05T00:00:00Z"
        parser.readConfigReferenceValue(element, obj)
        assert obj.getChecksum().getValue() == "ABCD"
        assert obj.getTimestamp().getValue() == "2026-10-05T00:00:00Z"


class TestReferenceValue:
    """Tests for readReferenceValue handler (R3.2.3 ReferenceValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.41, p.103 (R3.2 Rev 3)
    """

    def test_get_reference_value_full(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/TS_T19D1M6I1R0_AS403/Os/OsApplication/OsAppAlarmRef</DEFINITION-REF>
                <VALUE-REF>/Os/Os/AlarmIncrementRteCounter</VALUE-REF>
            """,
            root_tag="REFERENCE-VALUE",
        )
        reference_value = ReferenceValue()
        parser.readReferenceValue(element, reference_value)
        assert isinstance(reference_value, ReferenceValue)
        assert reference_value.getDefinitionRef().getValue() == "/TS_T19D1M6I1R0_AS403/Os/OsApplication/OsAppAlarmRef"
        assert reference_value.getDefinitionRef().getDest() is None
        assert reference_value.getValueRef().getValue() == "/Os/Os/AlarmIncrementRteCounter"
        assert reference_value.getValueRef().getDest() is None

    def test_get_reference_value_with_dest(self, parser):
        element = _snip(
            """
                <DEFINITION-REF DEST="REFERENCE-PARAM-DEF">/Defs/AlarmRef</DEFINITION-REF>
                <VALUE-REF DEST="COUNTER">/Os/Os/HwCounter</VALUE-REF>
            """,
            root_tag="REFERENCE-VALUE",
        )
        reference_value = ReferenceValue()
        parser.readReferenceValue(element, reference_value)
        assert reference_value.getDefinitionRef().getDest() == "REFERENCE-PARAM-DEF"
        assert reference_value.getValueRef().getDest() == "COUNTER"

    def test_get_reference_value_missing_value_ref(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Defs/Ref</DEFINITION-REF>
            """,
            root_tag="REFERENCE-VALUE",
        )
        reference_value = ReferenceValue()
        parser.readReferenceValue(element, reference_value)
        assert reference_value.getDefinitionRef().getValue() == "/Defs/Ref"
        assert reference_value.getValueRef() is None

    def test_get_reference_value_missing_definition_ref(self, parser):
        element = _snip(
            """
                <VALUE-REF>/Os/Os/Rte_Counter</VALUE-REF>
            """,
            root_tag="REFERENCE-VALUE",
        )
        reference_value = ReferenceValue()
        parser.readReferenceValue(element, reference_value)
        assert reference_value.getDefinitionRef() is None
        assert reference_value.getValueRef().getValue() == "/Os/Os/Rte_Counter"


class TestInstanceReferenceValue:
    """Tests for readInstanceReferenceValue handler (R3.2.3 InstanceReferenceValue).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.42, p.106 (R3.2 Rev 3)
    """

    def test_get_instance_reference_value_full(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Defs/InstanceRefParam</DEFINITION-REF>
                <VALUE-IREF>
                    <CONTEXT-REF>/Os/Os/OsApplication1</CONTEXT-REF>
                    <VALUE-REF>/Os/Os/OsTask1</VALUE-REF>
                </VALUE-IREF>
            """,
            root_tag="INSTANCE-REFERENCE-VALUE",
        )
        instance_reference_value = InstanceReferenceValue()
        parser.readInstanceReferenceValue(element, instance_reference_value)
        assert isinstance(instance_reference_value, InstanceReferenceValue)
        assert instance_reference_value.getDefinitionRef().getValue() == "/Defs/InstanceRefParam"
        iref = instance_reference_value.getValueIRef()
        assert iref is not None
        assert isinstance(iref, AnyInstanceRef)
        assert len(iref.getContextElementRefs()) == 1
        assert iref.getContextElementRefs()[0].getValue() == "/Os/Os/OsApplication1"
        assert iref.getTargetRef().getValue() == "/Os/Os/OsTask1"

    def test_get_instance_reference_value_multiple_contexts(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Defs/InstanceRefParam</DEFINITION-REF>
                <VALUE-IREF>
                    <CONTEXT-REF>/Ecu/EcuA</CONTEXT-REF>
                    <CONTEXT-REF>/Ecu/EcuA/Comp1</CONTEXT-REF>
                    <VALUE-REF>/Ecu/EcuA/Comp1/Port1</VALUE-REF>
                </VALUE-IREF>
            """,
            root_tag="INSTANCE-REFERENCE-VALUE",
        )
        instance_reference_value = InstanceReferenceValue()
        parser.readInstanceReferenceValue(element, instance_reference_value)
        iref = instance_reference_value.getValueIRef()
        assert len(iref.getContextElementRefs()) == 2
        assert iref.getTargetRef().getValue() == "/Ecu/EcuA/Comp1/Port1"

    def test_get_instance_reference_value_missing_value_iref(self, parser):
        element = _snip(
            """
                <DEFINITION-REF>/Defs/InstanceRefParam</DEFINITION-REF>
            """,
            root_tag="INSTANCE-REFERENCE-VALUE",
        )
        instance_reference_value = InstanceReferenceValue()
        parser.readInstanceReferenceValue(element, instance_reference_value)
        assert instance_reference_value.getDefinitionRef().getValue() == "/Defs/InstanceRefParam"
        assert instance_reference_value.getValueIRef() is None


class TestContainer:
    """Tests for readContainer handler (R3.2.3 Container).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.31, p.93 (R3.2 Rev 3)
    """

    def test_get_container_full(self, parser):
        element = _snip(
            """
                <SHORT-NAME>OsOS</SHORT-NAME>
                <DEFINITION-REF>/TS_T19D1M6I1R0_AS403/Os/OsOS</DEFINITION-REF>
                <PARAMETER-VALUES>
                    <INTEGER-VALUE>
                        <DEFINITION-REF>/Os/OsOS/OsNumberOfCores</DEFINITION-REF>
                        <VALUE>1</VALUE>
                    </INTEGER-VALUE>
                    <BOOLEAN-VALUE>
                        <DEFINITION-REF>/Os/OsOS/OsStackMonitoring</DEFINITION-REF>
                        <VALUE>false</VALUE>
                    </BOOLEAN-VALUE>
                    <ENUMERATION-VALUE>
                        <DEFINITION-REF>/Os/OsOS/OsStatus</DEFINITION-REF>
                        <VALUE>EXTENDED</VALUE>
                    </ENUMERATION-VALUE>
                </PARAMETER-VALUES>
                <REFERENCE-VALUES>
                    <REFERENCE-VALUE>
                        <DEFINITION-REF>/Os/OsApplication/OsAppAlarmRef</DEFINITION-REF>
                        <VALUE-REF>/Os/Os/AlarmIncrementRteCounter</VALUE-REF>
                    </REFERENCE-VALUE>
                    <INSTANCE-REFERENCE-VALUE>
                        <DEFINITION-REF>/Defs/InstanceRefParam</DEFINITION-REF>
                        <VALUE-IREF>
                            <CONTEXT-REF>/Os/Os/OsApplication1</CONTEXT-REF>
                            <VALUE-REF>/Os/Os/OsTask1</VALUE-REF>
                        </VALUE-IREF>
                    </INSTANCE-REFERENCE-VALUE>
                </REFERENCE-VALUES>
                <SUB-CONTAINERS>
                    <CONTAINER>
                        <SHORT-NAME>OsScalabilityClass</SHORT-NAME>
                        <DEFINITION-REF>/Os/OsOS/OsScalabilityClass</DEFINITION-REF>
                        <PARAMETER-VALUES>
                            <INTEGER-VALUE>
                                <DEFINITION-REF>/Os/OsOS/OsScalabilityClass/OsSc</DEFINITION-REF>
                                <VALUE>2</VALUE>
                            </INTEGER-VALUE>
                        </PARAMETER-VALUES>
                    </CONTAINER>
                </SUB-CONTAINERS>
            """,
            root_tag="CONTAINER",
        )
        pkg = AUTOSAR.getInstance().createARPackage("R3Pkg")
        container = Container(pkg, "OsOS")
        parser.readContainer(element, container)
        assert container.getShortName() == "OsOS"
        assert container.getDefinitionRef().getValue() == "/TS_T19D1M6I1R0_AS403/Os/OsOS"
        param_values = container.getParameterValues()
        assert len(param_values) == 3
        assert isinstance(param_values[0], IntegerValue)
        assert param_values[0].getValue().getValue() == 1
        assert isinstance(param_values[1], BooleanValue)
        assert param_values[1].getValue().getValue() is False
        assert isinstance(param_values[2], EnumerationValue)
        assert param_values[2].getValue().getValue() == "EXTENDED"
        ref_values = container.getReferenceValues()
        assert len(ref_values) == 2
        assert isinstance(ref_values[0], ReferenceValue)
        assert ref_values[0].getValueRef().getValue() == "/Os/Os/AlarmIncrementRteCounter"
        assert isinstance(ref_values[1], InstanceReferenceValue)
        assert ref_values[1].getValueIRef().getTargetRef().getValue() == "/Os/Os/OsTask1"
        sub_containers = container.getSubContainers()
        assert len(sub_containers) == 1
        assert sub_containers[0].getShortName() == "OsScalabilityClass"
        assert len(sub_containers[0].getParameterValues()) == 1
        assert sub_containers[0].getParameterValues()[0].getValue().getValue() == 2

    def test_get_container_empty(self, parser):
        element = _snip(
            """
                <SHORT-NAME>EmptyContainer</SHORT-NAME>
            """,
            root_tag="CONTAINER",
        )
        pkg = AUTOSAR.getInstance().createARPackage("R3Pkg")
        container = Container(pkg, "EmptyContainer")
        parser.readContainer(element, container)
        assert container.getDefinitionRef() is None
        assert container.getParameterValues() == []
        assert container.getReferenceValues() == []
        assert container.getSubContainers() == []


class TestModuleConfiguration:
    """Tests for readModuleConfiguration handler (R3.2.3 ModuleConfiguration).

    Spec: R3.2.3/AUTOSAR_ECU_Configuration.pdf, Table 3.30, p.86 (R3.2 Rev 3)
    """

    def test_get_module_configuration_full(self, parser):
        element = _snip(
            """
                <SHORT-NAME>Os</SHORT-NAME>
                <DEFINITION-REF>/TS_T19D1M6I1R0_AS403/Os</DEFINITION-REF>
                <IMPLEMENTATION-CONFIG-VARIANT>VARIANT-PRE-COMPILE</IMPLEMENTATION-CONFIG-VARIANT>
                <MODULE-DESCRIPTION-REF>/Vendor/OsImplementation</MODULE-DESCRIPTION-REF>
                <CONTAINERS>
                    <CONTAINER>
                        <SHORT-NAME>OsOS</SHORT-NAME>
                        <DEFINITION-REF>/Os/OsOS</DEFINITION-REF>
                        <PARAMETER-VALUES>
                            <INTEGER-VALUE>
                                <DEFINITION-REF>/Os/OsOS/OsNumberOfCores</DEFINITION-REF>
                                <VALUE>1</VALUE>
                            </INTEGER-VALUE>
                        </PARAMETER-VALUES>
                    </CONTAINER>
                </CONTAINERS>
            """,
            root_tag="MODULE-CONFIGURATION",
        )
        pkg = AUTOSAR.getInstance().createARPackage("R3Pkg")
        module_configuration = ModuleConfiguration(pkg, "Os")
        parser.readModuleConfiguration(element, module_configuration)
        assert module_configuration.getShortName() == "Os"
        assert module_configuration.getDefinitionRef().getValue() == "/TS_T19D1M6I1R0_AS403/Os"
        assert module_configuration.getImplementationConfigVariant().getValue() == "VARIANT-PRE-COMPILE"
        assert module_configuration.getModuleDescriptionRef().getValue() == "/Vendor/OsImplementation"
        containers = module_configuration.getContainers()
        assert len(containers) == 1
        assert containers[0].getShortName() == "OsOS"
        assert containers[0].getParameterValues()[0].getValue().getValue() == 1

    def test_get_module_configuration_minimal(self, parser):
        element = _snip(
            """
                <SHORT-NAME>Os</SHORT-NAME>
            """,
            root_tag="MODULE-CONFIGURATION",
        )
        pkg = AUTOSAR.getInstance().createARPackage("R3Pkg")
        module_configuration = ModuleConfiguration(pkg, "Os")
        parser.readModuleConfiguration(element, module_configuration)
        assert module_configuration.getDefinitionRef() is None
        assert module_configuration.getImplementationConfigVariant() is None
        assert module_configuration.getModuleDescriptionRef() is None
        assert module_configuration.getContainers() == []


class TestEcucLinkerSymbolDefParameters:
    """Tests for ECUC-LINKER-SYMBOL-DEF parameter handling (Group19: EcucLinkerSymbolDef)."""

    def test_readEcucLinkerSymbolDef_with_value(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucLinkerSymbolDef, EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-LINKER-SYMBOL-DEF>
                    <SHORT-NAME>OsLinkSymbol</SHORT-NAME>
                    <ECUC-LINKER-SYMBOL-DEF-VARIANTS>
                        <ECUC-LINKER-SYMBOL-DEF-CONDITIONAL>
                            <DEFAULT-VALUE>Os_LinkSymbol</DEFAULT-VALUE>
                            <MAX-LENGTH>32</MAX-LENGTH>
                            <MIN-LENGTH>1</MIN-LENGTH>
                        </ECUC-LINKER-SYMBOL-DEF-CONDITIONAL>
                    </ECUC-LINKER-SYMBOL-DEF-VARIANTS>
                </ECUC-LINKER-SYMBOL-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert isinstance(params[0], EcucLinkerSymbolDef)
        assert params[0].getShortName() == "OsLinkSymbol"
        assert params[0].getDefaultValue() is not None
        assert params[0].getDefaultValue().getValue() == "Os_LinkSymbol"
        assert params[0].getMaxLength().getValue() == 32
        assert params[0].getMinLength().getValue() == 1

    def test_readEcucLinkerSymbolDef_without_value(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucLinkerSymbolDef, EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-LINKER-SYMBOL-DEF>
                    <SHORT-NAME>OsLinkSymbol</SHORT-NAME>
                </ECUC-LINKER-SYMBOL-DEF>
            </PARAMETERS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDefParameters(element, container)
        params = container.getParameters()
        assert len(params) == 1
        assert isinstance(params[0], EcucLinkerSymbolDef)
        assert params[0].getDefaultValue() is None
        assert params[0].getMaxLength() is None

    def test_readEcucLinkerSymbolDef_in_destination_uri_policy(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucDestinationUriPolicy, EcucLinkerSymbolDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        policy = EcucDestinationUriPolicy()
        element = _snip(
            """
            <PARAMETERS>
                <ECUC-LINKER-SYMBOL-DEF>
                    <SHORT-NAME>OsLinkSymbol</SHORT-NAME>
                    <ECUC-LINKER-SYMBOL-DEF-VARIANTS>
                        <ECUC-LINKER-SYMBOL-DEF-CONDITIONAL>
                            <DEFAULT-VALUE>Os_LinkSymbol</DEFAULT-VALUE>
                        </ECUC-LINKER-SYMBOL-DEF-CONDITIONAL>
                    </ECUC-LINKER-SYMBOL-DEF-VARIANTS>
                </ECUC-LINKER-SYMBOL-DEF>
            </PARAMETERS>
            """,
            root_tag="DESTINATION-URI-POLICY",
        )
        parser.readEcucDestinationUriPolicyParameters(element, policy)
        params = policy.getParameters()
        assert len(params) == 1
        assert isinstance(params[0], EcucLinkerSymbolDef)
        assert params[0].getDefaultValue().getValue() == "Os_LinkSymbol"


class TestEcucContainerDefDestinationUriRefs:
    """Tests for DESTINATION-URI-REFS parsing on EcucContainerDef (EcucDestinationUriDefRefType)."""

    def test_read_destination_uri_refs_full(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucDestinationUriDefRefType, EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <DESTINATION-URI-REFS>
                <DESTINATION-URI-REF DEST="ECUC-DESTINATION-URI-DEF" BASE="BASE1">/Mod/UriDef1</DESTINATION-URI-REF>
                <DESTINATION-URI-REF DEST="ECUC-DESTINATION-URI-DEF">/Mod/UriDef2</DESTINATION-URI-REF>
            </DESTINATION-URI-REFS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDef(element, container)
        refs = container.getDestinationUriRefs()
        assert len(refs) == 2
        assert isinstance(refs[0], EcucDestinationUriDefRefType)
        assert isinstance(refs[1], EcucDestinationUriDefRefType)
        assert refs[0].getValue() == "/Mod/UriDef1"
        assert refs[0].getDest() == "ECUC-DESTINATION-URI-DEF"
        assert refs[0].getBase() == "BASE1"
        assert refs[1].getValue() == "/Mod/UriDef2"
        assert refs[1].getDest() == "ECUC-DESTINATION-URI-DEF"
        assert refs[1].getBase() is None

    def test_read_destination_uri_refs_absent(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip("", root_tag="ECUC-PARAM-CONF-CONTAINER-DEF")
        parser.readEcucContainerDef(element, container)
        assert container.getDestinationUriRefs() == []

    def test_read_destination_uri_ref_checksum_and_timestamp(self, parser):
        from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucParamConfContainerDef

        AUTOSAR.getInstance().setARRelease("R23-11")
        container = EcucParamConfContainerDef(_autosar_root(), "ContainerDef")
        element = _snip(
            """
            <DESTINATION-URI-REFS>
                <DESTINATION-URI-REF DEST="ECUC-DESTINATION-URI-DEF" S="ABCD" T="2026-10-05T00:00:00Z">/Mod/UriDef1</DESTINATION-URI-REF>
            </DESTINATION-URI-REFS>
            """,
            root_tag="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        parser.readEcucContainerDef(element, container)
        refs = container.getDestinationUriRefs()
        assert len(refs) == 1
        assert refs[0].getChecksum().getValue() == "ABCD"
        assert refs[0].getTimestamp().getValue() == "2026-10-05T00:00:00Z"
