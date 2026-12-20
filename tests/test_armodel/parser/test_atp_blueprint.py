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
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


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

    def test_no_dedicated_dispatch_on_the_abstract_class(self):
        """
        AtpBlueprint is abstract and owns no XML element: SHORT-NAME-PATTERN is serialized
        by the concrete subclass readers/writers (the XSD inlines the ATP-BLUEPRINT group
        into every concrete complexType), and BLUEPRINT-POLICYS stays deferred because the
        concrete BlueprintPolicy subtypes are unsynced.
        """
        assert not hasattr(ARXMLParser, "readAtpBlueprint")
        assert not hasattr(ARXMLWriterR4_0_3, "writeAtpBlueprint")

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

    def test_blueprint_policy_aggregation_deferred(self):
        """
        Rule 0001.10 deferral: the blueprintPolicy aggregation is typed with the
        implemented abstract BlueprintPolicy (List[BlueprintPolicy], R23-11 Table C.18)
        but the BLUEPRINT-POLICYS element is not serialized yet -- the concrete
        XML-bearing subclasses (BlueprintPolicyList/-NotModifiable/-Single) are still
        unsynced and own those elements.
        """
        AUTOSAR.getInstance().new()
        parent = AUTOSAR.getInstance().createARPackage("AUTOSAR")
        src = ConcreteAtpBlueprint(parent, "MyBlueprint")
        assert src.blueprintPolicys == []
        assert src.getBlueprintPolicys() == []
