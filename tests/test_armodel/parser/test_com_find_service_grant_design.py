"""Parser tests for ComFindServiceGrantDesign and its RPortPrototype IRef
(R22-11 AUTOSAR_TPS_ManifestSpecification Table 3.175, p.236; removed in R23-11
via the COM-FIND-SERVICE-GRANT-DESIGN group atp.Status="removed").
"""

from armodel import AUTOSAR
from tests.test_armodel.parser._helpers import _snip


class TestReadRPortPrototypeInExecutableInstanceRef:
    def test_reads_iref_fields(self, parser):
        inner = (
            '<CONTEXT-ROOT-SW-COMPONENT-PROTOTYPE-REF DEST="SW-COMPONENT-PROTOTYPE">/A/Root</CONTEXT-ROOT-SW-COMPONENT-PROTOTYPE-REF>'
            '<CONTEXT-COMPONENT-PROTOTYPE-REF DEST="SW-COMPONENT-PROTOTYPE">/A/Comp</CONTEXT-COMPONENT-PROTOTYPE-REF>'
            '<TARGET-R-PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/A/Port</TARGET-R-PORT-PROTOTYPE-REF>'
        )
        from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.General import RPortPrototypeInExecutableInstanceRef

        ref = RPortPrototypeInExecutableInstanceRef()
        parser.readRPortPrototypeInExecutableInstanceRef(_snip(inner, root_tag="REQUIRED-SERVICE-PORT-IREF"), ref)
        assert ref.getContextRootSwComponentPrototypeRef().getValue() == "/A/Root"
        assert ref.getContextComponentPrototypeRefs()[0].getValue() == "/A/Comp"
        assert ref.getTargetRPortPrototypeRef().getValue() == "/A/Port"


class TestReadComFindServiceGrantDesign:
    def test_reads_design_with_iref(self, parser):

        d = AUTOSAR.getInstance()
        d.clear()
        d.setARRelease("R22-11")
        root = d.createARPackage("AUTOSAR")
        inner = (
            "<SHORT-NAME>Design</SHORT-NAME>"
            "<REQUIRED-SERVICE-PORT-IREF>"
            '<TARGET-R-PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/A/Port</TARGET-R-PORT-PROTOTYPE-REF>'
            "</REQUIRED-SERVICE-PORT-IREF>"
        )
        from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.GrantDesign.ComGrant import ComFindServiceGrantDesign

        design = ComFindServiceGrantDesign(root, "Design")
        parser.readComFindServiceGrantDesign(_snip(inner, root_tag="COM-FIND-SERVICE-GRANT-DESIGN"), design)
        assert design.getRequiredServicePortIRef() is not None
        assert design.getRequiredServicePortIRef().getTargetRPortPrototypeRef().getValue() == "/A/Port"

    def test_empty_leaves_unset(self, parser):

        d = AUTOSAR.getInstance()
        d.clear()
        d.setARRelease("R22-11")
        root = d.createARPackage("AUTOSAR")
        from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.GrantDesign.ComGrant import ComFindServiceGrantDesign

        design = ComFindServiceGrantDesign(root, "Design")
        parser.readComFindServiceGrantDesign(_snip("", root_tag="COM-FIND-SERVICE-GRANT-DESIGN"), design)
        assert design.getRequiredServicePortIRef() is None
