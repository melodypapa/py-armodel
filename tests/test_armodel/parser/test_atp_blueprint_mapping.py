"""
N/A-confirmation tests for AtpBlueprintMapping (R26-11 Table B.14, p.101).

AtpBlueprintMapping is an abstract shell: Base = ARObject, no own XML element
(the R26-11 atpBlueprint / atpBlueprintedElement refs are atpAbstract derived
association ends serialized only on the concrete BlueprintMapping subclass as
BLUEPRINT-REF / DERIVED-OBJECT-REF). The only handlers are read/writeAtpBlueprintMapping,
which delegate to the ARObject base chain; the concrete BlueprintMapping is round-tripped
through BlueprintMappingSet (see tests/test_armodel/parser/test_blueprint_mapping_set.py).
"""

from armodel.models.M2.AUTOSARTemplates.CommonStructure.StandardizationTemplate.AbstractBlueprintStructure import (
    AtpBlueprintMapping,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


class TestAtpBlueprintMappingReaderWriter:
    """
    N/A contract: AtpBlueprintMapping has no own XML element, so there is no
    dedicated attribute read/write method -- only the base-delegating handlers.
    """

    def test_base_is_arobject_no_own_attributes(self):
        """Rule 0001.1/0001.3: abstract ARObject shell; no own attribute accessors."""
        assert AtpBlueprintMapping.__bases__[0] is ARObject
        # no own attribute accessors modeled on the abstract base
        assert not hasattr(AtpBlueprintMapping, "getBlueprint")
        assert not hasattr(AtpBlueprintMapping, "setBlueprint")

    def test_base_delegating_handlers_exist(self):
        """read/writeAtpBlueprintMapping exist and delegate to the ARObject base chain."""
        assert hasattr(ARXMLParser, "readAtpBlueprintMapping")
        assert hasattr(ARXMLWriterR4_0_3, "writeAtpBlueprintMapping")

    def test_write_atp_blueprint_mapping_release_docstring(self):
        """Rule 0030.2: the shared R4x writer carries the full R4.0.3 - R26-11 release list."""
        import inspect

        expected = "Writer for AUTOSAR versions:\n  - R4.0.3, R4.1.1, R4.1.2, R4.1.3, R4.2.1, R4.2.2, R4.3.0, R4.3.1, R4.4.0, R19-03, R19-11, R20-11, R21-11, R22-11, R23-11, R24-11, R25-11, R26-11"
        assert inspect.cleandoc(ARXMLWriterR4_0_3.writeAtpBlueprintMapping.__doc__ or "") == expected
