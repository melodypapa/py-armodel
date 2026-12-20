"""Writer tests for SwcServiceDependencyInCompositionInstanceRef (R4.2.1 AUTOSAR_TPS_DiagnosticExtractTemplate.pdf Table D.2, p.206; R23-11 XSD SWC-SERVICE-DEPENDENCY-IN-COMPOSITION-INSTANCE-REF, atp.Status="removed").

Elements are emitted in XSD group sequence order (AUTOSAR_00052.xsd l.117624):
BASE-REF (10), ROOT-CONTEXT-REF (20), CONTEXT-SW-COMPONENT-PROTOTYPE-REF (30, 0..*),
TARGET-SWC-SERVICE-DEPENDENCY-REF (40) — NOT the PDF table's displayed order.
Validation is ON for both save and load.
"""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.DiagnosticExtract.InstanceRefs import SwcServiceDependencyInCompositionInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _populated_iref() -> SwcServiceDependencyInCompositionInstanceRef:
    iref = SwcServiceDependencyInCompositionInstanceRef()
    iref.setBaseRef(_ref("COMPOSITION-SW-COMPONENT-TYPE", "/AUTOSAR/TopLevelComposition"))
    iref.setRootContextRef(_ref("ROOT-SW-COMPOSITION-PROTOTYPE", "/AUTOSAR/System/RootSwComposition"))
    iref.addContextSwComponentPrototypeRef(_ref("SW-COMPONENT-PROTOTYPE", "/AUTOSAR/TopLevelComposition/Comp1"))
    iref.addContextSwComponentPrototypeRef(_ref("SW-COMPONENT-PROTOTYPE", "/AUTOSAR/TopLevelComposition/Comp2"))
    iref.setTargetSwcServiceDependencyRef(_ref("SWC-SERVICE-DEPENDENCY", "/AUTOSAR/TopLevelComposition/SwcServiceDependency"))
    return iref


class TestWriteSwcServiceDependencyInCompositionInstanceRef:
    """Field-value tests for writeSwcServiceDependencyInCompositionInstanceRef."""

    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_field_values_in_xsd_order(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeSwcServiceDependencyInCompositionInstanceRef(parent, "SWC-SERVICE-DEPENDENCY-IREF", _populated_iref())

        iref_element = parent.find("SWC-SERVICE-DEPENDENCY-IREF")
        assert iref_element is not None
        assert [child.tag for child in iref_element] == [
            "BASE-REF",
            "ROOT-CONTEXT-REF",
            "CONTEXT-SW-COMPONENT-PROTOTYPE-REF",
            "CONTEXT-SW-COMPONENT-PROTOTYPE-REF",
            "TARGET-SWC-SERVICE-DEPENDENCY-REF",
        ]
        assert iref_element.find("BASE-REF").attrib["DEST"] == "COMPOSITION-SW-COMPONENT-TYPE"
        assert iref_element.find("BASE-REF").text == "/AUTOSAR/TopLevelComposition"
        assert iref_element.find("ROOT-CONTEXT-REF").text == "/AUTOSAR/System/RootSwComposition"
        assert [r.text for r in iref_element.findall("CONTEXT-SW-COMPONENT-PROTOTYPE-REF")] == [
            "/AUTOSAR/TopLevelComposition/Comp1",
            "/AUTOSAR/TopLevelComposition/Comp2",
        ]
        assert iref_element.find("TARGET-SWC-SERVICE-DEPENDENCY-REF").attrib["DEST"] == "SWC-SERVICE-DEPENDENCY"
        assert iref_element.find("TARGET-SWC-SERVICE-DEPENDENCY-REF").text == "/AUTOSAR/TopLevelComposition/SwcServiceDependency"

    def test_write_unset_fields_omits_tags(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeSwcServiceDependencyInCompositionInstanceRef(parent, "SWC-SERVICE-DEPENDENCY-IREF", SwcServiceDependencyInCompositionInstanceRef())
        iref_element = parent.find("SWC-SERVICE-DEPENDENCY-IREF")
        assert iref_element is not None
        assert len(list(iref_element)) == 0

    def test_write_then_read_preserves_field_values(self):
        ns = "http://autosar.org/schema/r4.0"
        parent = ET.Element("PARENT", {"xmlns": ns})
        ARXMLWriterR4_0_3().writeSwcServiceDependencyInCompositionInstanceRef(parent, "SWC-SERVICE-DEPENDENCY-IREF", _populated_iref())
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        iref = ARXMLParser().readSwcServiceDependencyInCompositionInstanceRef(reparsed.find("{%s}SWC-SERVICE-DEPENDENCY-IREF" % ns))
        assert iref.getBaseRef().getDest() == "COMPOSITION-SW-COMPONENT-TYPE"
        assert iref.getBaseRef().getValue() == "/AUTOSAR/TopLevelComposition"
        assert iref.getRootContextRef().getValue() == "/AUTOSAR/System/RootSwComposition"
        assert [r.getValue() for r in iref.getContextSwComponentPrototypeRefs()] == [
            "/AUTOSAR/TopLevelComposition/Comp1",
            "/AUTOSAR/TopLevelComposition/Comp2",
        ]
        assert iref.getTargetSwcServiceDependencyRef().getDest() == "SWC-SERVICE-DEPENDENCY"
        assert iref.getTargetSwcServiceDependencyRef().getValue() == "/AUTOSAR/TopLevelComposition/SwcServiceDependency"
