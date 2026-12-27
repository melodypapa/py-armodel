"""Parser tests for RPortPrototypeInExecutableInstanceRef (R26-11
AUTOSAR_AP_TPS_ManifestSpecification Table D.12, p.1036).
"""

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.General import RPortPrototypeInExecutableInstanceRef
from tests.test_armodel.parser._helpers import _snip


class TestReadRPortPrototypeInExecutableInstanceRef:
    def test_reads_all_refs(self, parser):
        inner = (
            '<CONTEXT-ROOT-SW-COMPONENT-PROTOTYPE-REF DEST="SW-COMPONENT-PROTOTYPE">/A/Root</CONTEXT-ROOT-SW-COMPONENT-PROTOTYPE-REF>'
            '<CONTEXT-COMPONENT-PROTOTYPE-REF DEST="SW-COMPONENT-PROTOTYPE">/A/Comp1</CONTEXT-COMPONENT-PROTOTYPE-REF>'
            '<CONTEXT-COMPONENT-PROTOTYPE-REF DEST="SW-COMPONENT-PROTOTYPE">/A/Comp2</CONTEXT-COMPONENT-PROTOTYPE-REF>'
            '<TARGET-R-PORT-PROTOTYPE-REF DEST="R-PORT-PROTOTYPE">/A/Port</TARGET-R-PORT-PROTOTYPE-REF>'
        )
        ref = RPortPrototypeInExecutableInstanceRef()
        parser.readRPortPrototypeInExecutableInstanceRef(_snip(inner, root_tag="REQUIRED-SERVICE-PORT-IREF"), ref)
        assert ref.getContextRootSwComponentPrototypeRef().getValue() == "/A/Root"
        assert [c.getValue() for c in ref.getContextComponentPrototypeRefs()] == ["/A/Comp1", "/A/Comp2"]
        assert ref.getTargetRPortPrototypeRef().getValue() == "/A/Port"

    def test_empty_leaves_defaults(self, parser):
        ref = RPortPrototypeInExecutableInstanceRef()
        parser.readRPortPrototypeInExecutableInstanceRef(_snip("", root_tag="REQUIRED-SERVICE-PORT-IREF"), ref)
        assert ref.getContextRootSwComponentPrototypeRef() is None
        assert ref.getContextComponentPrototypeRefs() == []
        assert ref.getTargetRPortPrototypeRef() is None
