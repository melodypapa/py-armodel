"""Writer tests for ApplicationDataPrototypeInSystemInstanceRef (legacy; R4.3.1
AUTOSAR_TPS_SystemTemplate.pdf Table B.6, p.613; R23-11 XSD
APPLICATION-DATA-PROTOTYPE-IN-SYSTEM-INSTANCE-REF, atp.Status="removed").

Elements are emitted in XSD group sequenceOffset order. Validation is ON for
both save and load. BASE-REF is atpDerived and is never emitted or read.
"""

import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer.InstanceRef import ApplicationDataPrototypeInSystemInstanceRef
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def _ref(dest: str, value: str) -> RefType:
    ref = RefType()
    ref.setDest(dest)
    ref.setValue(value)
    return ref


def _populated_iref() -> ApplicationDataPrototypeInSystemInstanceRef:
    iref = ApplicationDataPrototypeInSystemInstanceRef()
    iref.setBaseRef(_ref("SYSTEM", "/AUTOSAR/System/MySystem"))
    iref.setContextCompositionRef(_ref("ROOT-SW-COMPOSITION-PROTOTYPE", "/AUTOSAR/System/RootSwComposition"))
    iref.addContextComponentRef(_ref("SW-COMPONENT-PROTOTYPE", "/AUTOSAR/System/Comp1"))
    iref.addContextComponentRef(_ref("SW-COMPONENT-PROTOTYPE", "/AUTOSAR/System/Comp1/Sw1/InnerComp"))
    iref.setContextPortRef(_ref("P-PORT-PROTOTYPE", "/AUTOSAR/System/Comp1/Sw1/dataPort"))
    iref.setRootDataPrototypeRef(_ref("VARIABLE-DATA-PROTOTYPE", "/AUTOSAR/System/RootSwComposition/Comp1/RootVdp"))
    iref.addContextDataPrototypeRef(_ref("APPLICATION-ARRAY-ELEMENT", "/AUTOSAR/System/Comp1/Sw1/InnerComp/Ade1"))
    iref.addContextDataPrototypeRef(_ref("APPLICATION-ARRAY-ELEMENT", "/AUTOSAR/System/Comp1/Sw1/InnerComp/Part1/Ade2"))
    iref.setTargetDataPrototypeRef(_ref("VARIABLE-DATA-PROTOTYPE", "/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1"))
    return iref


class TestWriteApplicationDataPrototypeInSystemInstanceRef:
    """Field-value tests for writeApplicationDataPrototypeInSystemInstanceRef."""

    def test_validation_is_on(self):
        assert ARXMLWriterR4_0_3().options["validate"] is not False
        assert ARXMLParser().options["validate"] is not False

    def test_write_field_values_in_xsd_order(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeApplicationDataPrototypeInSystemInstanceRef(parent, "APPLICATION-DATA-PROTOTYPE-IREF", _populated_iref())

        iref_element = parent.find("APPLICATION-DATA-PROTOTYPE-IREF")
        assert iref_element is not None
        assert [child.tag for child in iref_element] == [
            "CONTEXT-COMPOSITION-REF",
            "CONTEXT-COMPONENT-REF",
            "CONTEXT-COMPONENT-REF",
            "CONTEXT-PORT-REF",
            "ROOT-DATA-PROTOTYPE-REF",
            "CONTEXT-DATA-PROTOTYPE-REF",
            "CONTEXT-DATA-PROTOTYPE-REF",
            "TARGET-DATA-PROTOTYPE-REF",
        ]
        assert iref_element.find("CONTEXT-COMPOSITION-REF").attrib["DEST"] == "ROOT-SW-COMPOSITION-PROTOTYPE"
        assert iref_element.find("CONTEXT-COMPOSITION-REF").text == "/AUTOSAR/System/RootSwComposition"
        assert [r.text for r in iref_element.findall("CONTEXT-COMPONENT-REF")] == ["/AUTOSAR/System/Comp1", "/AUTOSAR/System/Comp1/Sw1/InnerComp"]
        assert iref_element.find("CONTEXT-PORT-REF").text == "/AUTOSAR/System/Comp1/Sw1/dataPort"
        assert iref_element.find("ROOT-DATA-PROTOTYPE-REF").text == "/AUTOSAR/System/RootSwComposition/Comp1/RootVdp"
        assert [r.text for r in iref_element.findall("CONTEXT-DATA-PROTOTYPE-REF")] == ["/AUTOSAR/System/Comp1/Sw1/InnerComp/Ade1", "/AUTOSAR/System/Comp1/Sw1/InnerComp/Part1/Ade2"]
        assert iref_element.find("TARGET-DATA-PROTOTYPE-REF").text == "/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1"
        assert iref_element.find("BASE-REF") is None

    def test_write_unset_fields_omits_tags(self):
        parent = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeApplicationDataPrototypeInSystemInstanceRef(parent, "APPLICATION-DATA-PROTOTYPE-IREF", ApplicationDataPrototypeInSystemInstanceRef())
        iref_element = parent.find("APPLICATION-DATA-PROTOTYPE-IREF")
        assert iref_element is not None
        assert len(list(iref_element)) == 0

    def test_write_then_read_preserves_field_values(self):
        ns = "http://autosar.org/schema/r4.0"
        parent = ET.Element("PARENT", {"xmlns": ns})
        ARXMLWriterR4_0_3().writeApplicationDataPrototypeInSystemInstanceRef(parent, "APPLICATION-DATA-PROTOTYPE-IREF", _populated_iref())
        reparsed = ET.fromstring(ET.tostring(parent, encoding="unicode"))
        iref = ARXMLParser().readApplicationDataPrototypeInSystemInstanceRef(reparsed.find("{%s}APPLICATION-DATA-PROTOTYPE-IREF" % ns))
        assert iref.getContextCompositionRef().getValue() == "/AUTOSAR/System/RootSwComposition"
        assert [r.getValue() for r in iref.getContextComponentRefs()] == ["/AUTOSAR/System/Comp1", "/AUTOSAR/System/Comp1/Sw1/InnerComp"]
        assert iref.getContextPortRef().getValue() == "/AUTOSAR/System/Comp1/Sw1/dataPort"
        assert iref.getRootDataPrototypeRef().getValue() == "/AUTOSAR/System/RootSwComposition/Comp1/RootVdp"
        assert [r.getValue() for r in iref.getContextDataPrototypeRefs()] == ["/AUTOSAR/System/Comp1/Sw1/InnerComp/Ade1", "/AUTOSAR/System/Comp1/Sw1/InnerComp/Part1/Ade2"]
        assert iref.getTargetDataPrototypeRef().getValue() == "/AUTOSAR/System/Comp1/Sw1/InnerComp/Vdp1"
        assert iref.getBaseRef() is None
