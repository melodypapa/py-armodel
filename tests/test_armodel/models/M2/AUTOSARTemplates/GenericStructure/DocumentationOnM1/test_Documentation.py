"""
Tests for the DocumentationOnM1 package classes (Documentation and
DocumentationContext).
"""

from armodel.models.M2.AUTOSARTemplates.AutosarTopLevelStructure import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.DocumentationOnM1 import (
    Documentation,
    DocumentationContext,
    StandardNameEnum,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.AnyInstanceRef import (
    AnyInstanceRef,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import (
    RefType,
)
from armodel.models.M2.MSR.Documentation.Chapters import PredefinedChapter


def _parent():
    document = AUTOSAR.getInstance()
    return document.createARPackage("AUTOSAR")


class TestStandardNameEnum:
    """Test class for the StandardNameEnum class (R26-11 Table 4.157)."""

    def test_initialization(self):
        standard_name = StandardNameEnum()

        assert standard_name.getValue() == ""
        assert standard_name.getEnumValues() == (StandardNameEnum.AP, StandardNameEnum.CP, StandardNameEnum.FO)

    def test_literals(self):
        standard_name = StandardNameEnum()

        assert standard_name.setValue(StandardNameEnum.AP) == standard_name
        assert standard_name.getValue() == StandardNameEnum.AP

        for literal in (StandardNameEnum.CP, StandardNameEnum.FO):
            assert standard_name.setValue(literal) == standard_name
            assert standard_name.getValue() == literal

    def test_removed_xsd_tokens_compatibility_path(self):
        """TA/TC removed in R24-11-R26-11 XSD: excluded from active list but accepted for R23-11 round-trip."""
        standard_name = StandardNameEnum()
        for literal in (StandardNameEnum.TA, StandardNameEnum.TC):
            assert literal not in standard_name.getEnumValues()
            assert standard_name.validateEnumValue(literal) is True
            assert standard_name.setValue(literal) == standard_name
            assert standard_name.getValue() == literal

    def test_each_literal_has_autosar_release_comment(self):
        import inspect

        source_lines = inspect.getsource(StandardNameEnum).splitlines()
        expected_comments = {
            "AP": "# AUTOSAR releases: R22-11, R23-11, R26-11 (active PDF literal); R4.3.0-R26-11 XSD (active).",
            "CP": "# AUTOSAR releases: R22-11, R23-11, R26-11 (active PDF literal); R4.3.0-R26-11 XSD (active).",
            "FO": "# AUTOSAR releases: R22-11, R23-11, R26-11 (active PDF literal); R4.3.0-R26-11 XSD (active).",
            "TA": "# AUTOSAR releases: R22-11, R23-11 (active PDF literal); R4.3.0-R23-11 XSD (active), R24-11-R26-11 XSD (atp.Status=removed; compatibility path).",
            "TC": "# AUTOSAR releases: R22-11, R23-11 (active PDF literal); R4.3.0-R23-11 XSD (active), R24-11-R26-11 XSD (atp.Status=removed; compatibility path).",
        }
        for member, expected_comment in expected_comments.items():
            member_index = next(index for index, line in enumerate(source_lines) if line.strip().startswith(f"{member} ="))
            release_comment = next(line.strip() for line in reversed(source_lines[:member_index]) if "AUTOSAR releases:" in line)
            assert release_comment == expected_comment


class TestDocumentation:
    """Test class for the Documentation class."""

    def test_initialization(self):
        parent = _parent()
        documentation = Documentation(parent, "MyDoc")
        assert documentation.getShortName() == "MyDoc"
        assert documentation.getContexts() == []
        assert documentation.getDocumentationContent() is None

    def test_add_get_context(self):
        parent = _parent()
        documentation = Documentation(parent, "MyDoc")
        context = documentation.createContext("Context1")
        assert isinstance(context, DocumentationContext)
        assert documentation.getContexts() == [context]
        assert documentation.createContext("Context1") is context

    def test_set_get_documentation_content(self):
        parent = _parent()
        documentation = Documentation(parent, "MyDoc")
        predefined = PredefinedChapter()
        assert documentation.setDocumentationContent(predefined) is documentation
        assert documentation.getDocumentationContent() is predefined
        documentation.setDocumentationContent(None)
        assert documentation.getDocumentationContent() is predefined


class TestDocumentationContext:
    """Test class for the DocumentationContext class."""

    def test_initialization(self):
        parent = _parent()
        context = DocumentationContext(parent, "Context1")
        assert context.getShortName() == "Context1"
        assert context.getFeatureIRef() is None
        assert context.getIdentifiableRef() is None

    def test_set_get_feature_iref(self):
        parent = _parent()
        context = DocumentationContext(parent, "Context1")
        iref = AnyInstanceRef()
        assert context.setFeatureIRef(iref) is context
        assert context.getFeatureIRef() is iref
        context.setFeatureIRef(None)
        assert context.getFeatureIRef() is iref

    def test_set_get_identifiable_ref(self):
        parent = _parent()
        context = DocumentationContext(parent, "Context1")
        ref = RefType()
        ref.setValue("/Some/Path")
        assert context.setIdentifiableRef(ref) is context
        assert context.getIdentifiableRef() is ref
        context.setIdentifiableRef(None)
        assert context.getIdentifiableRef() is ref
