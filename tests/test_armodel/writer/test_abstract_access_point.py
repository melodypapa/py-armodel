"""Writer/parser tests for AbstractAccessPoint (Table 4.24, p.57).

The abstract XML group ABSTRACT-ACCESS-POINT carries RETURN-VALUE-PROVISION (0..1).
Coverage runs through the reusable readAbstractAccessPoint/writeAbstractAccessPoint
helpers and the concrete subclass entry points that must call them.
"""

import xml.etree.ElementTree as ET

import pytest

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior import RunnableEntity
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.AccessCount import RteApiReturnValueProvisionEnum
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.DataElements import ParameterAccess, VariableAccess
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.ModeDeclarationGroup import ModeSwitchPoint
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior.Trigger import InternalTriggeringPoint
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3

NS = "http://autosar.org/schema/r4.0"

CONCRETE = {
    InternalTriggeringPoint: ("writeInternalTriggeringPoint", "readInternalTriggeringPoint"),
    ModeSwitchPoint: ("writeModeSwitchPoint", "readModeSwitchPoint"),
    ParameterAccess: ("writeParameterAccess", "readParameterAccess"),
    VariableAccess: ("writeVariableAccess", "readVariableAccess"),
}


@pytest.fixture(autouse=True)
def reset_autosar():
    AUTOSAR.getInstance().new()
    AUTOSAR.getInstance().setARRelease("R23-11")
    yield
    AUTOSAR.getInstance().new()


def _provision(token):
    value = RteApiReturnValueProvisionEnum()
    value.setValue(token)
    return value


def _new_point(cls):
    package = AUTOSAR.getInstance().createARPackage("Pkg")
    return cls(package, "Point")


def _namespaced_first_child(parent):
    xml_text = ET.tostring(parent, encoding="unicode")
    namespaced = ET.fromstring(xml_text.replace(parent[0].tag, "%s xmlns='%s'" % (parent[0].tag, NS), 1))
    return namespaced[0]


class TestWriteAbstractAccessPoint:
    def test_helper_emits_return_value_provision(self):
        point = _new_point(InternalTriggeringPoint)
        point.setReturnValueProvision(_provision(RteApiReturnValueProvisionEnum.RETURN_VALUE_PROVIDED))
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeAbstractAccessPoint(parent, point)
        assert parent.find("RETURN-VALUE-PROVISION").text == "RETURN-VALUE-PROVIDED"

    def test_helper_emits_no_return_value_provision_for_bare_point(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeAbstractAccessPoint(parent, _new_point(InternalTriggeringPoint))
        assert parent.find("SHORT-NAME") is not None
        assert parent.find("RETURN-VALUE-PROVISION") is None


class TestReadAbstractAccessPoint:
    def test_helper_reads_return_value_provision(self):
        element = ET.fromstring('<POINT xmlns="%s"><RETURN-VALUE-PROVISION>RETURN-VALUE-PROVIDED</RETURN-VALUE-PROVISION></POINT>' % NS)
        point = _new_point(InternalTriggeringPoint)
        ARXMLParser().readAbstractAccessPoint(element, point)
        assert point.getReturnValueProvision().getValue() == RteApiReturnValueProvisionEnum.RETURN_VALUE_PROVIDED

    def test_helper_leaves_bare_point_unset(self):
        element = ET.fromstring('<POINT xmlns="%s"/>' % NS)
        point = _new_point(InternalTriggeringPoint)
        ARXMLParser().readAbstractAccessPoint(element, point)
        assert point.getReturnValueProvision() is None


class TestConcreteAccessPointRoundTrip:
    @pytest.mark.parametrize("cls", sorted(CONCRETE, key=lambda item: item.__name__))
    def test_entry_point_round_trips_return_value_provision(self, cls):
        write_method, read_method = CONCRETE[cls]
        point = _new_point(cls)
        point.setReturnValueProvision(_provision(RteApiReturnValueProvisionEnum.RETURN_VALUE_PROVIDED))

        parent = ET.Element("PARENT")
        getattr(ARXMLWriterR4_0_3(), write_method)(parent, point)
        written = parent[0]
        assert written.find("RETURN-VALUE-PROVISION").text == "RETURN-VALUE-PROVIDED"

        reloaded = _new_point(cls)
        getattr(ARXMLParser(), read_method)(_namespaced_first_child(parent), reloaded)
        assert reloaded.getReturnValueProvision().getValue() == RteApiReturnValueProvisionEnum.RETURN_VALUE_PROVIDED


class TestServerCallPointRoundTrip:
    @pytest.mark.parametrize(
        "creator,reader",
        [
            ("createSynchronousServerCallPoint", "readSynchronousServerCallPoint"),
            ("createAsynchronousServerCallPoint", "readAsynchronousServerCallPoint"),
        ],
    )
    def test_server_call_point_round_trips_return_value_provision(self, creator, reader):
        entity = RunnableEntity(AUTOSAR.getInstance().createARPackage("Pkg"), "Runnable")
        point = getattr(entity, creator)("Point")
        point.setReturnValueProvision(_provision(RteApiReturnValueProvisionEnum.RETURN_VALUE_PROVIDED))

        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeRunnableEntityServerCallPoints(parent, entity)
        wrapper = parent[0]
        assert any(child.find("RETURN-VALUE-PROVISION") is not None for child in wrapper)

        reloaded_entity = RunnableEntity(AUTOSAR.getInstance().createARPackage("Pkg"), "Runnable")
        namespaced = ET.fromstring(ET.tostring(parent, encoding="unicode").replace(wrapper.tag, "%s xmlns='%s'" % (wrapper.tag, NS), 1))
        getattr(ARXMLParser(), reader)(namespaced[0][0], reloaded_entity)
        reloaded = reloaded_entity.getServerCallPoints()[0]
        assert reloaded.getReturnValueProvision().getValue() == RteApiReturnValueProvisionEnum.RETURN_VALUE_PROVIDED

    def test_asynchronous_server_call_result_point_round_trips_return_value_provision(self):
        entity = RunnableEntity(AUTOSAR.getInstance().createARPackage("Pkg"), "Runnable")
        point = entity.createAsynchronousServerCallResultPoint("Point")
        point.setReturnValueProvision(_provision(RteApiReturnValueProvisionEnum.RETURN_VALUE_PROVIDED))

        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeRunnableEntityAsynchronousServerCallResultPoint(parent, entity)
        wrapper = parent[0]
        assert wrapper[0].find("RETURN-VALUE-PROVISION").text == "RETURN-VALUE-PROVIDED"

        reloaded_entity = RunnableEntity(AUTOSAR.getInstance().createARPackage("Pkg"), "Runnable")
        namespaced = ET.fromstring(ET.tostring(parent, encoding="unicode").replace(wrapper.tag, "%s xmlns='%s'" % (wrapper.tag, NS), 1))
        ARXMLParser().readRunnableEntityAsynchronousServerCallResultPoint(namespaced, reloaded_entity)
        reloaded = reloaded_entity.getAsynchronousServerCallResultPoints()[0]
        assert reloaded.getReturnValueProvision().getValue() == RteApiReturnValueProvisionEnum.RETURN_VALUE_PROVIDED
