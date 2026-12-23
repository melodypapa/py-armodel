"""Parser tests for ComFindServiceGrantDesign and its RPortPrototype IRef
(XSD-only legacy; last live release R22-11, removed in R23-11).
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
        assert ref.getContextRootSwComponentPrototype().getValue() == "/A/Root"
        assert ref.getContextComponentPrototypes()[0].getValue() == "/A/Comp"
        assert ref.getTargetRPortPrototype().getValue() == "/A/Port"


class TestReadComFindServiceGrantDesign:
    def test_reads_design_with_iref(self, parser):

        d = AUTOSAR.getInstance()
        d.clear()
        d.setARRelease("R23-11")
        root = d.createARPackage("AUTOSAR")
        inner = (
            "<SHORT-NAME>Design</SHORT-NAME>"
            "<REQUIRED-SERVICE-PORT-IREF>"
            '<TARGET-R-PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/A/Port</TARGET-R-PORT-PROTOTYPE-REF>'
            "</REQUIRED-SERVICE-PORT-IREF>"
        )
        from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.GrantDesign import ComFindServiceGrantDesign

        design = ComFindServiceGrantDesign(root, "Design")
        parser.readComFindServiceGrantDesign(_snip(inner, root_tag="COM-FIND-SERVICE-GRANT-DESIGN"), design)
        assert design.getRequiredServicePort() is not None
        assert design.getRequiredServicePort().getTargetRPortPrototype().getValue() == "/A/Port"

    def test_empty_leaves_unset(self, parser):

        d = AUTOSAR.getInstance()
        d.clear()
        d.setARRelease("R23-11")
        root = d.createARPackage("AUTOSAR")
        from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.GrantDesign import ComFindServiceGrantDesign

        design = ComFindServiceGrantDesign(root, "Design")
        parser.readComFindServiceGrantDesign(_snip("", root_tag="COM-FIND-SERVICE-GRANT-DESIGN"), design)
        assert design.getRequiredServicePort() is None
