"""
Regression tests for AtpBlueprint (R23-11 AUTOSAR_CP_TPS_BSWModuleDescriptionTemplate,
Table D.11, p.305) reader/writer coverage.

AtpBlueprint is abstract and its only own Table D.11 attribute blueprintPolicy
(BlueprintPolicy, *) is aggregated. BlueprintPolicy itself is implemented (R23-11
Table C.18, attributeName modeled), but its concrete XML-bearing subclasses
(BlueprintPolicyList/-NotModifiable/-Single -- they own the BLUEPRINT-POLICY-* elements,
XSD 00052 group ATP-BLUEPRINT) are not yet synced, so the blueprintPolicy aggregation's
serialization stays deferred until those types land (Rule 0001.10 blocker owned by the
subclasses).

The legacy shortNamePattern member (Rule 0019 -- R4.1.3 Table 4.1, p.32; atp.Status=obsolete
and dropped in R4.2.1, but the R23-11 XSD group ATP-BLUEPRINT still declares
SHORT-NAME-PATTERN with atp.Status="removed") IS serialized: the XSD inlines the
ATP-BLUEPRINT group into every concrete complexType, so the concrete in-model
AtpBlueprint subclasses (LifeCycleState, ConsistencyNeeds) read/write it in their own
readers/writers. The abstract class keeps no readAtpBlueprint/writeAtpBlueprint of its
own -- an entry point there would also have to dispatch the unsynced BLUEPRINT-POLICYS
aggregation, which is still deferred to the BlueprintPolicy subclasses.
"""

import logging
import xml.etree.ElementTree as ET

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import (
    AtpBlueprint,
    BlueprintPolicy,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import (
    Identifiable,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    String,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.LifeCycles import LifeCycleState
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.ImplicitCommunicationBehavior import (
    ConsistencyNeeds,
)
from armodel.models.M2.MSR.AsamHdo.AdminData import AdminData
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.base.arxml_writer import ARXMLWriter
from armodel.writer.legacy.arxml_writer_r2_0 import ARXMLWriterR2_0
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3
from armodel.writer.r4x.arxml_writer_r4_2_1 import ARXMLWriterR4_2_1


class ConcreteAtpBlueprint(AtpBlueprint):
    def __init__(self, parent, short_name):
        super().__init__(parent, short_name)


def _make_writer() -> ARXMLWriter:
    writer = ARXMLWriterR4_0_3.__new__(ARXMLWriterR4_0_3)
    writer.logger = logging.getLogger("test.writer")
    writer.nsmap = {"xmlns": "http://autosar.org/schema/r4.0"}
    return writer


def _make_parser() -> ARXMLParser:
    return ARXMLParser(options={"warning": True})


class TestAtpBlueprintReaderWriter:
    """AtpBlueprint base-member serialization (Rule 0019 legacy shortNamePattern)."""

    def test_dedicated_reader_writer_methods(self):
        """
        R26-11 ST Table B.13, p.101: AtpBlueprint is an abstract group-only class whose
        XSD group ATP-BLUEPRINT is inlined into concrete complexTypes. writeAtpBlueprint
        covers IDENTIFIABLE followed by the ATP-BLUEPRINT group (R4.0.3 leaf for
        R4.0.3-R4.1.3, R4.2.1 leaf for R4.2.1-R26-11, raising stub in ARXMLWriter for
        legacy releases). readAtpBlueprint stays deferred because the concrete
        BlueprintPolicy subtypes (BlueprintPolicyList/-NotModifiable/-Single) are not
        modeled (Rule 0016.4 deviation reported at 9b).
        """
        assert not hasattr(ARXMLParser, "readAtpBlueprint")
        assert hasattr(ARXMLWriterR4_0_3, "writeAtpBlueprint")
        assert hasattr(ARXMLWriterR4_2_1, "writeAtpBlueprint")
        assert hasattr(ARXMLWriterR2_0, "writeAtpBlueprint")

    def test_identifiable_in_heritage(self):
        """Table C.12 Base closure includes Identifiable (most-derived base)."""
        assert Identifiable in AtpBlueprint.__mro__

    def test_short_name_pattern_round_trip(self):
        """
        Rule 0019: SHORT-NAME-PATTERN (R4.1.3 Table 4.1, p.32; atp.Status="removed" in the
        R23-11 XSD group ATP-BLUEPRINT) survives write -> parse on a LIFE-CYCLE-STATE
        element (XSD order: IDENTIFIABLE then ATP-BLUEPRINT).
        """
        AUTOSAR.getInstance().new()
        parent = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        src = LifeCycleState(parent, "run")
        pattern = String()
        pattern.setValue("{shortName}_v1")
        assert src.setShortNamePattern(pattern) is src

        root = ET.Element("LC-STATES")
        root.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
        _make_writer().writeLifeCycleState(root, src)
        payload = ET.fromstring(ET.tostring(root))
        child = payload[0]
        assert child.tag.endswith("LIFE-CYCLE-STATE")
        assert any(grand.tag.endswith("SHORT-NAME-PATTERN") for grand in child)

        dst = LifeCycleState(parent, "run")
        _make_parser().readLifeCycleState(child, dst)
        assert dst.getShortNamePattern() is not None
        assert dst.getShortNamePattern().getValue() == "{shortName}_v1"

    def test_absent_short_name_pattern_round_trip(self):
        """
        Rule 0019: the legacy member is optional -- unset emits nothing and an absent
        element reads back as None (no exception, no placeholder value).
        """
        AUTOSAR.getInstance().new()
        parent = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        src = LifeCycleState(parent, "run")

        root = ET.Element("LC-STATES")
        root.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
        _make_writer().writeLifeCycleState(root, src)
        payload = ET.fromstring(ET.tostring(root))
        child = payload[0]
        assert not any(grand.tag.endswith("SHORT-NAME-PATTERN") for grand in child)

        dst = LifeCycleState(parent, "run")
        _make_parser().readLifeCycleState(child, dst)
        assert dst.getShortNamePattern() is None

    def test_consistency_needs_round_trips_short_name_pattern(self):
        """
        Same serialization for the other in-model AtpBlueprint subclass
        (CONSISTENCY-NEEDS); the variation point stays last, after the class group
        elements.
        """
        AUTOSAR.getInstance().new()
        parent = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        src = ConsistencyNeeds(parent, "consistencyNeeds")
        pattern = String()
        pattern.setValue("{swcName}")
        src.setShortNamePattern(pattern)

        root = ET.Element("CONSISTENCY-NEEDS-CARRIER")
        root.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
        _make_writer().writeConsistencyNeeds(root, src)
        payload = ET.fromstring(ET.tostring(root))
        child = payload[0]
        assert child.tag.endswith("CONSISTENCY-NEEDS")
        assert any(grand.tag.endswith("SHORT-NAME-PATTERN") for grand in child)

        dst = ConsistencyNeeds(parent, "consistencyNeeds")
        _make_parser().readConsistencyNeeds(child, dst)
        assert dst.getShortNamePattern() is not None
        assert dst.getShortNamePattern().getValue() == "{swcName}"

    def test_round_trip_inherited_members_through_identifiable(self):
        """
        The inherited Identifiable members (shortName, adminData) round-trip through the
        shared readIdentifiable/writeIdentifiable helpers.
        """
        AUTOSAR.getInstance().new()
        parent = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        src = ConcreteAtpBlueprint(parent, "MyBlueprint")
        admin_data = AdminData()
        src.setAdminData(admin_data)

        writer = _make_writer()
        element = ET.Element("AR-ELEMENT")
        element.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
        writer.writeIdentifiable(element, src)

        reparsed = ET.fromstring(ET.tostring(element))
        dst = ConcreteAtpBlueprint(AUTOSAR.getInstance().getARPackages()[0], "MyBlueprint")
        _make_parser().readIdentifiable(reparsed, dst)

        assert dst.getShortName() == "MyBlueprint"
        assert dst.getAdminData() is not None
        assert dst.getAdminData() is not admin_data

    def test_blueprint_policy_aggregation_serialization(self):
        """
        R26-11 Table B.13: blueprintPolicy is typed BlueprintPolicy (*, aggr) and
        serialized through the BLUEPRINT-POLICYS wrapper from R4.2.1 onward. The
        concrete BlueprintPolicy subtypes (BlueprintPolicyList/-NotModifiable/-Single)
        are still unmodeled, so readAtpBlueprint looks up the wrapper without
        instantiating subtype objects.
        """
        AUTOSAR.getInstance().new()
        parent = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        src = ConcreteAtpBlueprint(parent, "MyBlueprint")
        assert src.blueprintPolicys == []
        assert src.getBlueprintPolicys() == []

        class LocalBlueprintPolicy(BlueprintPolicy):
            def __init__(self, attribute_name):
                super().__init__()
                self.setAttributeName(attribute_name)

        policy = LocalBlueprintPolicy(String().setValue("LOWER-LIMIT"))
        assert src.addBlueprintPolicy(policy) is src

        root = ET.Element("AR-PACKAGES")
        root.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
        ARXMLWriterR4_2_1().writeAtpBlueprint(root, src)
        payload = ET.fromstring(ET.tostring(root))
        wrapper = payload.find("{http://autosar.org/schema/r4.0}BLUEPRINT-POLICYS")
        assert wrapper is not None
        assert wrapper.find("{http://autosar.org/schema/r4.0}ATTRIBUTE-NAME").text == "LOWER-LIMIT"
        assert payload.find("{http://autosar.org/schema/r4.0}SHORT-NAME-PATTERN") is None

    def test_short_name_pattern_written_with_obsolete_warning_until_r4_1_3(self, caplog):
        """
        Rule 0044: SHORT-NAME-PATTERN is atp.Status="obsolete" in R4.0.3-R4.1.3, so
        writeAtpBlueprint writes it with one deduped release-bearing warning; from
        R4.2.1 onward it is atp.Status="removed" and must not be emitted.
        """
        AUTOSAR.getInstance().new()
        parent = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        src = ConcreteAtpBlueprint(parent, "MyBlueprint")
        src.setShortNamePattern(String().setValue("{shortName}_v1"))

        root = ET.Element("AR-PACKAGES")
        root.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
        writer_r4_0_3 = _make_writer()
        with caplog.at_level(logging.WARNING):
            writer_r4_0_3.writeAtpBlueprint(root, src)
            writer_r4_0_3.writeAtpBlueprint(root, src)
        assert root.find("SHORT-NAME").text == "MyBlueprint"
        assert root.find("SHORT-NAME-PATTERN").text == "{shortName}_v1"
        warnings = [record.message for record in caplog.records if "SHORT-NAME-PATTERN" in record.message]
        assert len(warnings) == 1
        assert 'atp.Status="obsolete"' in warnings[0]
        assert "4.0.3" in warnings[0]

        root_r4_2_1 = ET.Element("AR-PACKAGES")
        root_r4_2_1.attrib["xmlns"] = "http://autosar.org/schema/r4.0"
        ARXMLWriterR4_2_1().writeAtpBlueprint(root_r4_2_1, src)
        assert root_r4_2_1.find("{http://autosar.org/schema/r4.0}SHORT-NAME-PATTERN") is None
        assert root_r4_2_1.find("{http://autosar.org/schema/r4.0}BLUEPRINT-POLICYS") is None

    def test_legacy_release_writer_is_contract_stub(self):
        AUTOSAR.getInstance().new()
        parent = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        src = ConcreteAtpBlueprint(parent, "MyBlueprint")
        try:
            ARXMLWriterR2_0().writeAtpBlueprint(ET.Element("AR-PACKAGES"), src)
            assert False, "legacy releases must resolve to the raising stub"
        except NotImplementedError:
            pass
