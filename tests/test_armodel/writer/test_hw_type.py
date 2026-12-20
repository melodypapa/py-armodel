"""Writer round-trip regression for HwType (AUTOSAR_CP_TPS_ECUResourceTemplate Table 2.3).

Table 2.3 has no own Attribute rows and XSD group HW-TYPE (AUTOSAR_00052.xsd
L66346) is an empty ``xsd:sequence``. HwType owns no XML elements; the IDENTIFIABLE,
AR-ELEMENT and HW-DESCRIPTION-ENTITY levels are reached through its two bases. The
re-parent that settles the XSD-BASE gate (schema parent group HW-DESCRIPTION-ENTITY
leads) must not drop any of those inherited values on a write -> re-parse cycle.
"""

import os
import tempfile

from armodel.models import AUTOSAR, HwType
from armodel.models.M2.AUTOSARTemplates.EcuResourceTemplate.HwElementCategory import HwAttributeValue
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType, String
from armodel.parser.arxml_parser import ARXMLParser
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


class TestWriteHwType:
    def test_inherited_members_round_trip(self):
        document = AUTOSAR.getInstance()
        document.clear()
        document.setARRelease("R23-11")
        package = document.createARPackage("AUTOSAR")
        hw_type = package.createHwType("AnalogInType")

        hw_type.setUuid(String().setValue("DCE:f73f677c-1389-4425-83f8-921d567b2ad4"))
        hw_type.setCategory("ANALOG_IN")
        hw_type.setHwTypeRef(_ref("/HwTypes/BaseType", "HW-TYPE"))
        hw_type.addHwCategoryRef(_ref("/HwCategories/AI", "HW-CATEGORY"))
        attribute_value = HwAttributeValue()
        attribute_value.setHwAttributeDefRef(_ref("/HwCategories/AI/AttrDef", "HW-ATTRIBUTE-DEF"))
        hw_type.addHwAttributeValue(attribute_value)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, _build_document(hw_type))

            reloaded_document = AUTOSAR.getInstance()
            reloaded_document.clear()
            reloaded_document.setARRelease("R23-11")
            ARXMLParser().load(file_path, reloaded_document)
            reloaded = next(element for element in reloaded_document.getARPackages()[0].referrableElements if isinstance(element, HwType))

            assert reloaded.getShortName() == "AnalogInType"
            assert reloaded.getUuid().getValue() == "DCE:f73f677c-1389-4425-83f8-921d567b2ad4"
            assert reloaded.getCategory().getValue() == "ANALOG_IN"
            assert reloaded.getHwTypeRef().getValue() == "/HwTypes/BaseType"
            assert reloaded.getHwTypeRef().getDest() == "HW-TYPE"
            assert [ref.getValue() for ref in reloaded.getHwCategoryRefs()] == ["/HwCategories/AI"]
            assert len(reloaded.getHwAttributeValues()) == 1
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
