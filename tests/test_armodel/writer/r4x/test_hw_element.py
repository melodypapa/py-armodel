"""Writer round-trip regression for HwElement (AUTOSAR_CP_TPS_ECUResourceTemplate Table 2.4).

Table 2.4's Base row is a diamond: ARElement and HwDescriptionEntity. The R23-11
complexType HW-ELEMENT (AUTOSAR_00052.xsd L65883) sequences the AR-ELEMENT and
HW-DESCRIPTION-ENTITY parent groups before its own group (L65836: NESTED-ELEMENTS,
HW-PIN-GROUPS, HW-ELEMENT-CONNECTIONS). Re-parenting must not drop any inherited
IDENTIFIABLE / HwDescriptionEntity values or any of the three own aggregations on a
schema-validated write -> re-parse cycle.
"""

import inspect
import os
import tempfile

from armodel.factory import ARXMLWriterFactory
from armodel.models import AUTOSAR, HwElement
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate import HwElementConnector, HwPinGroupContent
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType, String
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.legacy.base_arxml_writer_legacy import BaseARXMLWriterLegacy
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def _ref(value, dest):
    ref = RefType()
    ref.setValue(value)
    ref.setDest(dest)
    return ref


def _build_document(element):
    document = AUTOSAR.getInstance()
    document.clear()
    document.setARRelease("R23-11")
    ar_root = document.createARPackage("AUTOSAR")
    ar_root.addReferrableElement(element)
    return document


class TestWriteHwElement:
    def test_inherited_and_own_members_round_trip(self):
        element = HwElement(AUTOSAR.getInstance(), "DemoECU")
        element.setUuid(String().setValue("DCE:9cbf9b19-2b21-4e71-b42a-0050d0871226"))
        element.setCategory("ECU")
        element.setHwTypeRef(_ref("/HwTypes/AnalogInType", "HW-TYPE"))
        element.addHwCategoryRef(_ref("/HwCategories/Cat1", "HW-CATEGORY"))
        element.addNestedElementRef(_ref("/Elements/OtherECU", "HW-ELEMENT"))

        pin_group = element.createHwPinGroup("PG1")
        content = HwPinGroupContent()
        content.createHwPin("P1").addFunctionName("CLK")
        pin_group.setHwPinGroupContent(content)

        connector = HwElementConnector()
        connector.addHwElementRef(_ref("/Elements/KL15", "HW-ELEMENT"))
        element.addHwElementConnection(connector)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, _build_document(element))

            reloaded_document = AUTOSAR.getInstance()
            reloaded_document.clear()
            reloaded_document.setARRelease("R23-11")
            ARXMLParser().load(file_path, reloaded_document)
            reloaded = next(e for e in reloaded_document.getARPackages()[0].referrableElements if isinstance(e, HwElement))

            assert reloaded.getShortName() == "DemoECU"
            assert reloaded.getUuid().getValue() == "DCE:9cbf9b19-2b21-4e71-b42a-0050d0871226"
            assert reloaded.getCategory().getValue() == "ECU"
            assert reloaded.getHwTypeRef().getValue() == "/HwTypes/AnalogInType"
            assert [ref.getValue() for ref in reloaded.getHwCategoryRefs()] == ["/HwCategories/Cat1"]
            assert [ref.getValue() for ref in reloaded.getNestedElementRefs()] == ["/Elements/OtherECU"]
            assert reloaded.getHwPinGroups()[0].getShortName() == "PG1"
            assert reloaded.getHwPinGroups()[0].getHwPinGroupContent().getHwPin().getShortName() == "P1"
            assert reloaded.getHwElementConnections()[0].getHwElementRefs()[0].getValue() == "/Elements/KL15"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestWriteHwElementActivation:
    def test_release_family_bodies_match_xsd_groups(self):
        """R2.0-R3.2.3 HW-ELEMENT has a disjoint legacy group; R4.0.3+ emits the R26-11 group."""
        legacy = inspect.getsource(BaseARXMLWriterLegacy.writeHwElement)
        assert "HW-ELEMENT" in legacy
        assert "NESTED-ELEMENTS" not in legacy
        assert "HW-PIN-GROUPS" not in legacy
        assert "HW-ELEMENT-CONNECTIONS" not in legacy
        base_class = next(k for k in BaseARXMLWriterLegacy.__mro__ if k.__name__ == "ARXMLWriter")
        r4x = inspect.getsource(base_class.writeHwElement)
        assert "NESTED-ELEMENTS" in r4x and "HW-PIN-GROUPS" in r4x and "HW-ELEMENT-CONNECTIONS" in r4x
        assert ARXMLWriterFactory._WRITERS["2.0"].writeHwElement is BaseARXMLWriterLegacy.writeHwElement
        assert ARXMLWriterFactory._WRITERS["4.0.3"].writeHwElement is base_class.writeHwElement
