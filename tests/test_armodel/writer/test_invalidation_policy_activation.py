"""Reader/writer round-trip and release-activation tests for InvalidationPolicy (R26-11 Table 4.5, p.97)."""

import inspect
import os
import tempfile
import xml.etree.ElementTree as ET

import pytest

from armodel.factory import ARXMLWriterFactory
from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, RefType, String
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Communication import HandleInvalidEnum
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import InvalidationPolicy, SenderReceiverInterface
from armodel.parser.arxml_parser import ARXMLParser

ACTIVE_RELEASES = ["4.0.3", "4.2.2", "R23-11", "R26-11"]
INACTIVE_RELEASES = ["2.0", "2.1.18", "2.1.20", "3.0.1", "3.2.1", "3.2.2", "3.2.3"]
ALL_ACTIVE_RELEASES = "R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11"


def _policy():
    policy = InvalidationPolicy()
    ref = RefType()
    ref.setDest("VARIABLE-DATA-PROTOTYPE")
    ref.setValue("/Pkg/SR/de1")
    policy.setDataElementRef(ref)
    policy.setHandleInvalid(HandleInvalidEnum().setValue(HandleInvalidEnum.DONT_INVALIDATE))
    policy.setChecksum(String().setValue("ABCDEF"))
    policy.setTimestamp(DateTime().setValue("2009-07-23T13:38:00Z"))
    return policy


def test_write_invalidation_policy_release_docstring():
    """Rule 0030.6: the single real body lists every release whose XSD declares the class."""
    writer = ARXMLWriterFactory.create("4.0.3")
    assert inspect.cleandoc(writer.writeInvalidationPolicy.__doc__ or "") == "Writer for AUTOSAR versions:\n  - " + ALL_ACTIVE_RELEASES
    for release in ACTIVE_RELEASES:
        assert ARXMLWriterFactory.create(release).writeInvalidationPolicy.__func__ is writer.writeInvalidationPolicy.__func__


@pytest.mark.parametrize("release", INACTIVE_RELEASES)
def test_invalidation_policy_writer_stub_in_inactive_releases(release):
    """Rule 0039.3: inactive releases inherit only the raising contract stub."""
    writer = ARXMLWriterFactory.create(release)
    with pytest.raises(NotImplementedError, match="Unsupported InvalidationPolicy"):
        writer.writeInvalidationPolicy(ET.Element("INVALIDATION-POLICYS"), _policy())


def test_arxml_writer_declares_only_contract_stub():
    src = inspect.getsource(ARXMLWriterFactory.create("2.0").writeInvalidationPolicy)
    assert "self.notImplemented(" in src
    assert "INVALIDATION-POLICY" not in src


@pytest.mark.parametrize("release", ACTIVE_RELEASES)
def test_invalidation_policy_round_trip(release):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease(release)
    pkg = document.createARPackage("Pkg")
    sr = pkg.createSenderReceiverInterface("SR")
    sr.createDataElement("de1")
    sr.addInvalidationPolicy(_policy())

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)
        xml = open(file_path, encoding="utf-8").read()
        assert "<INVALIDATION-POLICYS>" in xml
        assert "<INVALIDATION-POLICY" in xml
        assert '<DATA-ELEMENT-REF DEST="VARIABLE-DATA-PROTOTYPE">/Pkg/SR/de1</DATA-ELEMENT-REF>' in xml
        assert "<HANDLE-INVALID>DONT-INVALIDATE</HANDLE-INVALID>" in xml
        assert 'S="ABCDEF"' in xml
        assert 'T="2009-07-23T13:38:00Z"' in xml
        assert xml.index("<DATA-ELEMENT-REF") < xml.index("<HANDLE-INVALID>")

        document_2 = AUTOSAR.getInstance()
        document_2.clear()
        document_2.setARRelease(release)
        ARXMLParser().load(file_path, document_2)
        sr_2 = document_2.getARPackages()[0].getReferrableElement("SR", SenderReceiverInterface)
        policies = sr_2.getInvalidationPolicies()
        assert len(policies) == 1
        policy = policies[0]
        assert policy.getDataElementRef().getDest() == "VARIABLE-DATA-PROTOTYPE"
        assert policy.getDataElementRef().getValue() == "/Pkg/SR/de1"
        assert policy.getHandleInvalid().getValue() == HandleInvalidEnum.DONT_INVALIDATE
        assert policy.getChecksum().getValue() == "ABCDEF"
        assert policy.getTimestamp().getValue() == "2009-07-23T13:38:00Z"
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)


def test_empty_invalidation_policies_no_wrapper():
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R26-11")
    document.createARPackage("Pkg").createSenderReceiverInterface("SR")

    file_path = tempfile.mktemp(suffix=".arxml")
    try:
        ARXMLWriterFactory.save(file_path, document)
        assert "<INVALIDATION-POLICYS>" not in open(file_path, encoding="utf-8").read()

        document_2 = AUTOSAR.getInstance()
        document_2.clear()
        document_2.setARRelease("R26-11")
        ARXMLParser().load(file_path, document_2)
        sr_2 = document_2.getARPackages()[0].getReferrableElement("SR", SenderReceiverInterface)
        assert sr_2.getInvalidationPolicies() == []
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)
