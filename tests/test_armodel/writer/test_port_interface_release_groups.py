"""Release-group writer activation and round-trip tests for PortInterface (R26-11 CP Table 4.1, p.88; AP Table 4.7, p.164)."""

import inspect
import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ServiceNeeds import ServiceProviderEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, CIdentifier, String
from armodel.parser.arxml_parser import ARXMLParser

LEGACY_RELEASES = ["2.0", "2.1.20", "3.0.7", "3.2.3"]
R4X_EARLY_RELEASES = ["4.0.3", "4.3.0"]
R4X_LATE_RELEASES = ["4.3.1", "R19-11", "R26-11"]


def test_write_port_interface_release_docstrings():
    """Rule 0030.6: each definition documents the releases whose XSD activates it."""
    assert inspect.cleandoc(ARXMLWriterFactory.create("2.0").writePortInterface.__doc__ or "") == "Writer for AUTOSAR versions:\n  - R2.0 - R3.2.3"
    assert inspect.cleandoc(ARXMLWriterFactory.create("4.0.3").writePortInterface.__doc__ or "") == "Writer for AUTOSAR versions:\n  - R4.0.3 - R4.3.0"
    assert inspect.cleandoc(ARXMLWriterFactory.create("4.3.1").writePortInterface.__doc__ or "") == "Writer for AUTOSAR versions:\n  - R4.3.1 - R26-11"


@pytest.mark.parametrize("release", LEGACY_RELEASES + R4X_EARLY_RELEASES + R4X_LATE_RELEASES)
def test_port_interface_emits_only_active_group_members(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    interface = document.createARPackage("AUTOSAR").createClientServerInterface("CS")
    interface.setIsService(Boolean().setValue("true"))
    interface.setServiceKind(ServiceProviderEnum().setValue(ServiceProviderEnum.COM_MANAGER))
    interface.createNamespace("ns1").setSymbol(CIdentifier().setValue("NS_SYMBOL"))

    parent = ET.Element("INTERFACES")
    ARXMLWriterFactory.create(release).writePortInterface(parent, interface)
    tags = [child.tag for child in parent]
    assert "IS-SERVICE" in tags
    if release in LEGACY_RELEASES:
        assert "SERVICE-KIND" not in tags
        assert "NAMESPACES" not in tags
    elif release in R4X_EARLY_RELEASES:
        assert "SERVICE-KIND" in tags
        assert "NAMESPACES" not in tags
    else:
        assert tags == ["SHORT-NAME", "IS-SERVICE", "NAMESPACES", "SERVICE-KIND"]
        namespace_tag = parent.find("NAMESPACES/SYMBOL-PROPS")
        assert namespace_tag is not None
        assert namespace_tag.find("SHORT-NAME").text == "ns1"
        assert namespace_tag.find("SYMBOL").text == "NS_SYMBOL"


@pytest.mark.parametrize("release", ["2.0", "3.2.3", "4.0.3", "4.3.0", "4.3.1", "R26-11"])
def test_port_interface_round_trip(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    pkg = document.createARPackage("AUTOSAR")
    interface = pkg.createClientServerInterface("CS")
    interface.setUuid(String().setValue("11111111-2222-3333-4444-555555555555"))
    interface.setIsService(Boolean().setValue("true"))
    interface.setServiceKind(ServiceProviderEnum().setValue(ServiceProviderEnum.ANY_STANDARDIZED))
    interface.createNamespace("ns1").setSymbol(CIdentifier().setValue("NS_SYMBOL"))

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)
        xml = open(file_path, encoding="utf-8").read()
        assert "<CLIENT-SERVER-INTERFACE" in xml
        assert 'UUID="11111111-2222-3333-4444-555555555555"' in xml
        assert "<IS-SERVICE>true</IS-SERVICE>" in xml
        if release in LEGACY_RELEASES:
            assert "<SERVICE-KIND>" not in xml
        else:
            assert "<SERVICE-KIND>ANY-STANDARDIZED</SERVICE-KIND>" in xml
        if release in R4X_LATE_RELEASES:
            assert "<NAMESPACES>" in xml
            assert "<SYMBOL-PROPS>" in xml
        else:
            assert "<NAMESPACES>" not in xml

        document_2 = AUTOSAR.getInstance()
        document_2.clear()
        document_2.setARRelease(release)
        ARXMLParser().load(file_path, document_2)
        interface_2 = document_2.getARPackages()[0].getClientServerInterfaces()[0]
        assert interface_2.getShortName() == "CS"
        assert interface_2.getUuid().getValue() == "11111111-2222-3333-4444-555555555555"
        assert interface_2.getIsService().getValue() is True
        if release in LEGACY_RELEASES:
            assert interface_2.getServiceKind() is None
        else:
            assert interface_2.getServiceKind().getValue() == ServiceProviderEnum.ANY_STANDARDIZED
        if release in R4X_LATE_RELEASES:
            namespaces = interface_2.getNamespaces()
            assert [ns.getShortName() for ns in namespaces] == ["ns1"]
            assert namespaces[0].getSymbol().getValue() == "NS_SYMBOL"
        else:
            assert interface_2.getNamespaces() == []
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)
