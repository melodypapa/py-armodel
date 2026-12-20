"""Tests for reading and writing ConsistencyNeeds elements."""

import os
import tempfile
import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Identifier, RefType
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import ApplicationSwComponentType
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ImplicitCommunicationBehavior import (
    ConsistencyNeeds,
    DataPrototypeGroup,
    RunnableEntityGroup,
)
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ImplicitCommunicationBehavior.InstanceRef import (
    InnerRunnableEntityGroupInCompositionInstanceRef,
    RunnableEntityInCompositionInstanceRef,
    VariableDataPrototypeInCompositionInstanceRef,
)
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


def make_ref(value: str, dest: str = "DATA-PROTOTYPE-GROUP") -> RefType:
    ref = RefType()
    ref.setValue(value)
    ref.setDest(dest)
    return ref


def _build_document(consistency_needs: ConsistencyNeeds):
    """CONSISTENCY-NEEDS is only allowed inside SW-COMPONENT-TYPE (wrapper
    CONSISTENCY-NEEDSS) or CONSISTENCY-NEEDS-BLUEPRINT-SET, never directly in
    AR-PACKAGE (AUTOSAR_00052.xsd)."""
    AUTOSAR.getInstance().setARRelease("R23-11")
    document = AUTOSAR.getInstance()
    document.clear()
    ar_root = document.createARPackage("AUTOSAR")
    sw_component = ApplicationSwComponentType(ar_root, "Comp")
    ar_root.addReferrableElement(sw_component)
    sw_component.addReferrableElement(consistency_needs)
    sw_component.consistencyNeeds.append(consistency_needs)
    return document


def _reload(file_path):
    document_2 = AUTOSAR.getInstance()
    document_2.clear()
    ARXMLParser().load(file_path, document_2)
    package = document_2.getARPackages()[0]
    sw_component = next(element for element in package.referrableElements if isinstance(element, ApplicationSwComponentType))
    return next(element for element in sw_component.referrableElements if isinstance(element, ConsistencyNeeds))


class TestWriteConsistencyNeeds:
    def test_round_trip_populated(self):
        """Test parse -> write -> re-parse of populated aggregation lists."""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        consistency_needs = ConsistencyNeeds(ar_root, "ConsistencyNeeds")

        dpg_not_coherent = consistency_needs.createDpgDoesNotRequireCoherency("DpgNotCoherent")
        implicit_iref = VariableDataPrototypeInCompositionInstanceRef()
        implicit_iref.addContextSwComponentPrototypeRef(make_ref("/Comp/A", "SW-COMPONENT-PROTOTYPE"))
        implicit_iref.setContextPortPrototypeRef(make_ref("/Comp/A/PPort", "P-PORT-PROTOTYPE"))
        implicit_iref.setTargetVariableDataPrototypeRef(make_ref("/Comp/A/PPort/Data", "VARIABLE-DATA-PROTOTYPE"))
        dpg_not_coherent.addImplicitDataAccessIRef(implicit_iref)

        consistency_needs.createDpgRequiresCoherency("DpgCoherent")

        reg_not_stable = consistency_needs.createRegDoesNotRequireStability("RegNotStable")
        runnable_iref = RunnableEntityInCompositionInstanceRef()
        runnable_iref.addContextSwComponentPrototypeRef(make_ref("/Comp/A", "SW-COMPONENT-PROTOTYPE"))
        runnable_iref.setTargetRunnableEntityRef(make_ref("/Comp/A/Runnable", "RUNNABLE-ENTITY"))
        reg_not_stable.addRunnableEntityIRef(runnable_iref)

        reg_stable = consistency_needs.createRegRequiresStability("RegStable")
        inner_iref = InnerRunnableEntityGroupInCompositionInstanceRef()
        inner_iref.addContextSwComponentPrototypeRef(make_ref("/Comp/A", "SW-COMPONENT-PROTOTYPE"))
        inner_iref.setTargetRunnableEntityGroupRef(make_ref("/Comp/A/Group", "RUNNABLE-ENTITY-GROUP"))
        reg_stable.addRunnableEntityGroupIRef(inner_iref)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, _build_document(consistency_needs))
            consistency_needs_2 = _reload(file_path)
            assert consistency_needs_2.getShortName() == "ConsistencyNeeds"

            dpg_not_coherent_2 = consistency_needs_2.getDpgDoesNotRequireCoherencys()
            assert len(dpg_not_coherent_2) == 1
            assert isinstance(dpg_not_coherent_2[0], DataPrototypeGroup)
            assert dpg_not_coherent_2[0].getShortName() == "DpgNotCoherent"
            implicit_refs = dpg_not_coherent_2[0].getImplicitDataAccessIRefs()
            assert len(implicit_refs) == 1
            assert implicit_refs[0].getTargetVariableDataPrototypeRef().getValue() == "/Comp/A/PPort/Data"

            dpg_coherent_2 = consistency_needs_2.getDpgRequiresCoherencys()
            assert len(dpg_coherent_2) == 1
            assert isinstance(dpg_coherent_2[0], DataPrototypeGroup)
            assert dpg_coherent_2[0].getShortName() == "DpgCoherent"

            reg_not_stable_2 = consistency_needs_2.getRegDoesNotRequireStabilitys()
            assert len(reg_not_stable_2) == 1
            assert isinstance(reg_not_stable_2[0], RunnableEntityGroup)
            assert reg_not_stable_2[0].getShortName() == "RegNotStable"
            runnable_refs = reg_not_stable_2[0].getRunnableEntityIRefs()
            assert len(runnable_refs) == 1
            assert runnable_refs[0].getTargetRunnableEntityRef().getValue() == "/Comp/A/Runnable"

            reg_stable_2 = consistency_needs_2.getRegRequiresStabilitys()
            assert len(reg_stable_2) == 1
            assert isinstance(reg_stable_2[0], RunnableEntityGroup)
            assert reg_stable_2[0].getShortName() == "RegStable"
            inner_refs = reg_stable_2[0].getRunnableEntityGroupIRefs()
            assert len(inner_refs) == 1
            assert inner_refs[0].getTargetRunnableEntityGroupRef().getValue() == "/Comp/A/Group"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)

    def test_round_trip_unset_emits_no_wrappers(self):
        """Test empty aggregation lists round-trip to no wrapper elements."""
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        consistency_needs = ConsistencyNeeds(ar_root, "ConsistencyNeeds")

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, _build_document(consistency_needs))
            with open(file_path, "r", encoding="utf-8") as file_handle:
                content = file_handle.read()
            assert "DPG-DOES-NOT-REQUIRE-COHERENCYS" not in content
            assert "DPG-REQUIRES-COHERENCYS" not in content
            assert "REG-DOES-NOT-REQUIRE-STABILITYS" not in content
            assert "REG-REQUIRES-STABILITYS" not in content

            consistency_needs_2 = _reload(file_path)
            assert consistency_needs_2.getShortName() == "ConsistencyNeeds"
            assert consistency_needs_2.getDpgDoesNotRequireCoherencys() == []
            assert consistency_needs_2.getDpgRequiresCoherencys() == []
            assert consistency_needs_2.getRegDoesNotRequireStabilitys() == []
            assert consistency_needs_2.getRegRequiresStabilitys() == []
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)


class TestWriteConsistencyNeedsVariationPoint:
    """VARIATION-POINT is anchored in the XSD group CONSISTENCY-NEEDS with
    xml.sequenceOffset="10000" — it serializes last, after the four wrapper
    lists (AUTOSAR_00052.xsd)."""

    def test_write_variation_point_last(self):
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        consistency_needs = ConsistencyNeeds(ar_root, "ConsistencyNeeds")
        consistency_needs.createDpgRequiresCoherency("DpgCoherent")
        variation_point = VariationPoint()
        vp_label = Identifier()
        vp_label.setValue("VP1")
        variation_point.setShortLabel(vp_label)
        consistency_needs.setVariationPoint(variation_point)

        parent_element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeConsistencyNeeds(parent_element, consistency_needs)

        child = parent_element[0]
        assert child.tag == "CONSISTENCY-NEEDS"
        tags = [element.tag for element in child]
        assert tags.index("DPG-REQUIRES-COHERENCYS") < tags.index("VARIATION-POINT")
        assert tags[-1] == "VARIATION-POINT"
        assert child.find("DPG-REQUIRES-COHERENCYS/DATA-PROTOTYPE-GROUP/SHORT-NAME").text == "DpgCoherent"
        assert child.find("VARIATION-POINT/SHORT-LABEL").text == "VP1"

    def test_write_no_variation_point_omits_element(self):
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        consistency_needs = ConsistencyNeeds(ar_root, "ConsistencyNeeds")

        parent_element = ET.Element("PARENT")
        ARXMLWriterR4_0_3().writeConsistencyNeeds(parent_element, consistency_needs)

        child = parent_element[0]
        assert child.find("VARIATION-POINT") is None

    def test_round_trip_variation_point(self):
        parent = AUTOSAR.getInstance()
        ar_root = parent.createARPackage("AUTOSAR")
        consistency_needs = ConsistencyNeeds(ar_root, "ConsistencyNeeds")
        consistency_needs.createRegRequiresStability("RegStable")
        variation_point = VariationPoint()
        vp_label = Identifier()
        vp_label.setValue("VP2")
        variation_point.setShortLabel(vp_label)
        consistency_needs.setVariationPoint(variation_point)

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, _build_document(consistency_needs))
            consistency_needs_2 = _reload(file_path)
            assert consistency_needs_2.getVariationPoint() is not None
            assert consistency_needs_2.getVariationPoint().getShortLabel().getValue() == "VP2"
            assert consistency_needs_2.getRegRequiresStabilitys()[0].getShortName() == "RegStable"
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
