"""Unsupported tag paths in polymorphic parser dispatch must be reported, not silently skipped."""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.BlueprintMapping import BlueprintMappingSet
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwPinGroupContent
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import AggregationTailoring, ClassContentConditional
from armodel.parser.arxml_parser import ARXMLParser

NS = "http://autosar.org/schema/r4.0"


def _element(xml):
    return ET.fromstring(xml.replace("<ROOT", '<ROOT xmlns="%s"' % NS, 1))


def _parent():
    return AUTOSAR.getInstance().createARPackage("Pkg")


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    yield
    AUTOSAR.getInstance().new()


class TestUnsupportedDispatch:
    @pytest.mark.parametrize(
        "method,xml,member,message",
        [
            (
                "readAggregationTailoring",
                "<ROOT><TYPE-TAILORINGS><NO-SUCH/></TYPE-TAILORINGS></ROOT>",
                lambda: AggregationTailoring(_parent(), "T"),
                "Unsupported ClassTailoring <NO-SUCH>",
            ),
            (
                "readClassContentConditional",
                "<ROOT><ATTRIBUTE-TAILORINGS><NO-SUCH/></ATTRIBUTE-TAILORINGS></ROOT>",
                lambda: ClassContentConditional(_parent(), "C"),
                "Unsupported AttributeTailoring <NO-SUCH>",
            ),
            (
                "readHwPinGroupContent",
                "<ROOT><NO-SUCH/></ROOT>",
                HwPinGroupContent,
                "Unsupported HwPinGroupContent <NO-SUCH>",
            ),
            (
                "readBlueprintMappingSet",
                "<ROOT><BLUEPRINT-MAPS><NO-SUCH/></BLUEPRINT-MAPS></ROOT>",
                lambda: BlueprintMappingSet(_parent(), "B"),
                "Unsupported BlueprintMap <NO-SUCH>",
            ),
        ],
    )
    def test_unsupported_tag_raises(self, method, xml, member, message):
        element = _element(xml)
        with pytest.raises(NotImplementedError, match=message):
            getattr(ARXMLParser(), method)(element, member())

    def test_unsupported_condition_raises(self):
        with pytest.raises(NotImplementedError, match="Unsupported Condition <NO-SUCH>"):
            ARXMLParser().readConditionByTag(_element("<ROOT><NO-SUCH/></ROOT>")[0])

    def test_unsupported_proxy_group_instance_raises(self):
        with pytest.raises(NotImplementedError, match="Unsupported SwVariableRefProxyGroupInstance <NO-SUCH>"):
            ARXMLParser().readSwVariableRefProxyGroupInstances(_element("<ROOT><NO-SUCH/></ROOT>"))

    def test_warning_mode_logs_instead_of_raising(self, caplog):
        parser = ARXMLParser(options={"warning": True})
        parser.readHwPinGroupContent(_element("<ROOT><NO-SUCH/></ROOT>"), HwPinGroupContent())
        assert "Unsupported HwPinGroupContent <NO-SUCH>" in caplog.text
