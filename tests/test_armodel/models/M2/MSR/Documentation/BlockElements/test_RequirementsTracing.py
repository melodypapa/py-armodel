"""This module contains tests for the RequirementsTracing module."""

import re

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.DocumentationOnM1 import StandardNameEnum
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import DateTime, RefType, String
from armodel.models.M2.AUTOSARTemplates.GenericStructure.VariantHandling import VariationPoint
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock
from armodel.models.M2.MSR.Documentation.BlockElements.OasisExchangeTable import Table
from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import Paginateable
from armodel.models.M2.MSR.Documentation.BlockElements.RequirementsTracing import StructuredReq, Traceable, TraceableTable, TraceableText


class TestTraceableText:
    """Test class for TraceableText class."""

    def test_traceable_text_matches_r26_11_spec_note(self):
        assert TraceableText.__doc__.strip() == (
            "Represents a paragraph level text which can be referenced in order to establish tracing. "
            "It supports specific tracing of document items as specified in [TPS_STDT_00098]. "
            "The following approach applies: • shortName : represents the tag for tracing • longName : represents the headline "
            "• category : represents the kind of the tagged text"
        )
        assert TraceableText.__init__.__doc__ is None

    def test_traceable_text_member_docstrings_verbatim_r26_11(self):
        """R26-11 Table 9.30 text Note + Tags tail verbatim on inline comment and accessors (Rule 0012.2.5.3)."""
        note = "This represents the text to which the tag applies. Tags: xml.roleElement=false xml.roleWrapperElement=false xml.sequenceOffset=30 xml.typeElement=false xml.typeWrapperElement=false"
        assert " ".join(TraceableText.getText.__doc__.split()).startswith(note)
        assert " ".join(TraceableText.setText.__doc__.split()).startswith(note)
        from pathlib import Path

        source_path = Path(__import__("armodel").__file__).resolve().parent.joinpath("models/M2/MSR/Documentation/BlockElements/RequirementsTracing.py")
        lines = source_path.read_text(encoding="utf-8").splitlines()
        start = next(i for i, line in enumerate(lines) if line.startswith("class TraceableText("))
        init_line = next(i for i in range(start, len(lines)) if lines[i].strip().startswith("def __init__"))
        end = next(i for i in range(init_line + 1, len(lines)) if re.match(r"^\s{4}def\s", lines[i]))
        found = None
        for i in range(start, end):
            m = re.match(r"^\s+self\.(\w+)\s*[:=]", lines[i])
            if m and m.group(1) == "text":
                comment = ""
                j = i - 1
                while j > start and lines[j].strip().startswith("#"):
                    comment = lines[j].strip().lstrip("#").strip() + " " + comment
                    j -= 1
                found = comment.strip()
        assert found == note

    def test_traceable_text_initialization(self):
        """Test that a TraceableText object can be initialized with default values."""
        traceable_text = TraceableText(AUTOSAR.getInstance(), "TraceableText")
        assert traceable_text.text is None
        assert traceable_text.traceRefs == []

    def test_traceable_text_text_methods(self):
        """Test the text getter and setter."""
        traceable_text = TraceableText(AUTOSAR.getInstance(), "TraceableText")
        text = DocumentationBlock()

        result = traceable_text.setText(text)
        assert traceable_text.getText() == text
        assert result == traceable_text

        traceable_text.setText(None)
        assert traceable_text.getText() == text

    def test_traceable_text_trace_refs_methods(self):
        """Test the traceRefs getter and addTraceRef."""
        traceable_text = TraceableText(AUTOSAR.getInstance(), "TraceableText")
        trace_ref = RefType()

        result = traceable_text.addTraceRef(trace_ref)
        assert trace_ref in traceable_text.getTraceRefs()
        assert result == traceable_text

        traceable_text.addTraceRef(None)
        assert traceable_text.getTraceRefs() == [trace_ref]


class TestStructuredReq:
    """Test class for StructuredReq class (R26-11 CP DiagnosticExtractTemplate Table 4.156, p.172)."""

    EXPECTED_NOTES = {
        "appliesTos": ("getAppliesTos", "addAppliesTo", "This attribute represents the platform the requirement is assigned to. Tags: xml.namePlural=APPLIES-TO-DEPENDENCIES xml.sequenceOffset=25"),
        "conflicts": ("getConflicts", "setConflicts", "This represents an informal specification of conflicts. Tags: atp.Splitkey=conflicts xml.sequenceOffset=40"),
        "date": ("getDate", "setDate", "This represents the date when the requirement was initiated."),
        "dependencies": (
            "getDependencies",
            "setDependencies",
            "This represents an informal specification of dependencies. Note that upstream tracing should be formalized in the property trace provided by the superclass Traceable. Tags: atp.Splitkey=dependencies xml.sequenceOffset=30",
        ),
        "description": ("getDescription", "setDescription", "This represents the general description of the requirement. Tags: atp.Splitkey=description xml.sequenceOffset=10"),
        "importance": ("getImportance", "setImportance", "This allows to represent the importance of the requirement. Tags: xml.sequenceOffset=8"),
        "issuedBy": ("getIssuedBy", "setIssuedBy", "This represents the person, organization or authority which issued the requirement. Tags: xml.sequenceOffset=6"),
        "rationale": ("getRationale", "setRationale", "This represents the rationale of the requirement. Tags: atp.Splitkey=rationale xml.sequenceOffset=20"),
        "remark": (
            "getRemark",
            "setRemark",
            "This represents an informal remark. Note that this is not modeled as annotation, since these remark is still essential part of the requirement. Tags: atp.Splitkey=remark xml.sequenceOffset=60",
        ),
        "supportingMaterial": (
            "getSupportingMaterial",
            "setSupportingMaterial",
            "This represents an informal specification of the supporting material. Tags: atp.Splitkey=supportingMaterial xml.sequenceOffset=50",
        ),
        "testedItemRefs": (
            "getTestedItemRefs",
            "addTestedItemRef",
            "This association represents the ability to trace on the same specification level. This supports for example the of acceptance tests. Tags: atp.Splitkey=testedItem xml.sequenceOffset=70",
        ),
        "type": ("getType", "setType", 'This attribute allows to denote the type of requirement to denote for example is it an "enhancement", "new feature" etc. Tags: xml.sequenceOffset=7'),
        "useCase": (
            "getUseCase",
            "setUseCase",
            "This describes the relevant use cases. Note that formal references to use cases should be done in the trace relation. Tags: atp.Splitkey=useCase xml.sequenceOffset=35",
        ),
    }

    def test_structured_req_matches_r26_11_spec_note(self):
        assert StructuredReq.__doc__.strip() == (
            "This represents a structured requirement. This is intended for a case where specific requirements for features are collected. " "Note that this can be rendered as a labeled list."
        )
        assert StructuredReq.__init__.__doc__ is None

    def test_structured_req_member_docstrings_verbatim_r26_11(self):
        """Table 4.156 Notes + Tags tails verbatim on inline comments and every accessor (Rule 0012.2.5.3)."""
        for field, (getter, mutator, note) in self.EXPECTED_NOTES.items():
            assert " ".join(getattr(StructuredReq, getter).__doc__.split()).startswith(note), getter
            assert " ".join(getattr(StructuredReq, mutator).__doc__.split()).startswith(note), mutator
        from pathlib import Path

        source_path = Path(__import__("armodel").__file__).resolve().parent.joinpath("models/M2/MSR/Documentation/BlockElements/RequirementsTracing.py")
        lines = source_path.read_text(encoding="utf-8").splitlines()
        start = next(i for i, line in enumerate(lines) if line.startswith("class StructuredReq("))
        init_line = next(i for i in range(start, len(lines)) if lines[i].strip().startswith("def __init__"))
        end = next(i for i in range(init_line + 1, len(lines)) if re.match(r"^\s{4}def\s", lines[i]))
        found = {}
        for i in range(start, end):
            m = re.match(r"^\s+self\.(\w+)\s*[:=]", lines[i])
            if m and m.group(1) in self.EXPECTED_NOTES:
                comment = ""
                j = i - 1
                while j > start and lines[j].strip().startswith("#"):
                    comment = lines[j].strip().lstrip("#").strip() + " " + comment
                    j -= 1
                found[m.group(1)] = comment.strip()
        assert set(found) == set(self.EXPECTED_NOTES)
        for field, (_, _, note) in self.EXPECTED_NOTES.items():
            assert found[field] == note, field

    def test_structured_req_initialization(self):
        """Test that a StructuredReq object can be initialized with default values."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        assert structured_req.date is None
        assert structured_req.appliesTos == []
        assert structured_req.importance is None
        assert structured_req.issuedBy is None
        assert structured_req.type is None
        assert structured_req.description is None
        assert structured_req.rationale is None
        assert structured_req.dependencies is None
        assert structured_req.useCase is None
        assert structured_req.conflicts is None
        assert structured_req.supportingMaterial is None
        assert structured_req.remark is None
        assert structured_req.testedItemRefs == []

    def test_structured_req_date_methods(self):
        """Test the date getter and setter."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        date = DateTime().setValue("2023-11-01")

        result = structured_req.setDate(date)
        assert structured_req.getDate() == date
        assert result == structured_req

        structured_req.setDate(None)
        assert structured_req.getDate() == date

    def test_structured_req_applies_to_methods(self):
        """Test the appliesTo getter and addAppliesTo."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        applies_to = StandardNameEnum().setValue("AP")

        result = structured_req.addAppliesTo(applies_to)
        assert structured_req.getAppliesTos() == [applies_to]
        assert result == structured_req

        structured_req.addAppliesTo(None)
        assert structured_req.getAppliesTos() == [applies_to]

    def test_structured_req_description_methods(self):
        """Test the description getter and setter."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        description = DocumentationBlock()

        result = structured_req.setDescription(description)
        assert structured_req.getDescription() == description
        assert result == structured_req

        structured_req.setDescription(None)
        assert structured_req.getDescription() == description

    def test_structured_req_importance_methods(self):
        """Test the importance getter and setter."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        importance = String().setValue("HIGH")

        result = structured_req.setImportance(importance)
        assert structured_req.getImportance() == importance
        assert result == structured_req

        structured_req.setImportance(None)
        assert structured_req.getImportance() == importance

    def test_structured_req_issued_by_methods(self):
        """Test the issuedBy getter and setter."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        issued_by = String().setValue("AUTOSAR")

        result = structured_req.setIssuedBy(issued_by)
        assert structured_req.getIssuedBy() == issued_by
        assert result == structured_req

        structured_req.setIssuedBy(None)
        assert structured_req.getIssuedBy() == issued_by

    def test_structured_req_type_methods(self):
        """Test the type getter and setter."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        req_type = String().setValue("enhancement")

        result = structured_req.setType(req_type)
        assert structured_req.getType() == req_type
        assert result == structured_req

        structured_req.setType(None)
        assert structured_req.getType() == req_type

    def test_structured_req_rationale_methods(self):
        """Test the rationale getter and setter."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        rationale = DocumentationBlock()

        result = structured_req.setRationale(rationale)
        assert structured_req.getRationale() == rationale
        assert result == structured_req

        structured_req.setRationale(None)
        assert structured_req.getRationale() == rationale

    def test_structured_req_dependencies_methods(self):
        """Test the dependencies getter and setter."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        dependencies = DocumentationBlock()

        result = structured_req.setDependencies(dependencies)
        assert structured_req.getDependencies() == dependencies
        assert result == structured_req

        structured_req.setDependencies(None)
        assert structured_req.getDependencies() == dependencies

    def test_structured_req_use_case_methods(self):
        """Test the useCase getter and setter."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        use_case = DocumentationBlock()

        result = structured_req.setUseCase(use_case)
        assert structured_req.getUseCase() == use_case
        assert result == structured_req

        structured_req.setUseCase(None)
        assert structured_req.getUseCase() == use_case

    def test_structured_req_conflicts_methods(self):
        """Test the conflicts getter and setter."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        conflicts = DocumentationBlock()

        result = structured_req.setConflicts(conflicts)
        assert structured_req.getConflicts() == conflicts
        assert result == structured_req

        structured_req.setConflicts(None)
        assert structured_req.getConflicts() == conflicts

    def test_structured_req_supporting_material_methods(self):
        """Test the supportingMaterial getter and setter."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        supporting_material = DocumentationBlock()

        result = structured_req.setSupportingMaterial(supporting_material)
        assert structured_req.getSupportingMaterial() == supporting_material
        assert result == structured_req

        structured_req.setSupportingMaterial(None)
        assert structured_req.getSupportingMaterial() == supporting_material

    def test_structured_req_remark_methods(self):
        """Test the remark getter and setter."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        remark = DocumentationBlock()

        result = structured_req.setRemark(remark)
        assert structured_req.getRemark() == remark
        assert result == structured_req

        structured_req.setRemark(None)
        assert structured_req.getRemark() == remark

    def test_structured_req_tested_item_refs_methods(self):
        """Test the testedItemRefs getter and addTestedItemRef."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        tested_item_ref = RefType()

        result = structured_req.addTestedItemRef(tested_item_ref)
        assert tested_item_ref in structured_req.getTestedItemRefs()
        assert result == structured_req

        structured_req.addTestedItemRef(None)
        assert structured_req.getTestedItemRefs() == [tested_item_ref]

    def test_structured_req_inherited_variation_point(self):
        """Test the inherited variationPoint member declared by the StructuredReq XSD group."""
        structured_req = StructuredReq(AUTOSAR.getInstance(), "StructuredReq")
        variation_point = VariationPoint()

        result = structured_req.setVariationPoint(variation_point)
        assert structured_req.getVariationPoint() is variation_point
        assert result is structured_req

        structured_req.setVariationPoint(None)
        assert structured_req.getVariationPoint() is variation_point


class TestTraceableTable:
    """Test class for TraceableTable (R26-11 AUTOSAR_FO_TPS_GenericStructureTemplate Table 9.31, p.334)."""

    def test_traceable_table_matches_spec_note(self):
        assert TraceableTable.__doc__.strip() == (
            "This meta-class represents a table which can be referenced in order to establish requirements tracing. "
            "It supports specific kinds of tracing such as requirements / constraints. The following approach applies: "
            "• shortName : represents the tag for tracing • longName : represents the headline • category : represents the kind of the tagged table"
        )
        assert TraceableTable.__init__.__doc__ is None

    def test_traceable_table_member_docstrings_verbatim(self):
        """Table 9.31 Note + Tags tail, verbatim at every level (Rule 0012.2.5.3)."""
        note = "This represents a table with a traceable table. Tags: atp.Splitkey=table"
        assert " ".join(TraceableTable.getTable.__doc__.split()) == note
        assert " ".join(TraceableTable.setTable.__doc__.split()) == note + " A None value is a no-op and does not overwrite an existing table."

    def test_traceable_table_base_chain(self):
        """Table 9.31 Base closure: Traceable (schema parent) + Identifiable + Paginateable."""
        assert issubclass(TraceableTable, Traceable)
        assert issubclass(TraceableTable, Identifiable)
        assert issubclass(TraceableTable, Paginateable)
        assert TraceableTable.__bases__[0] is Traceable

    def test_traceable_table_initialization(self):
        """Test that a TraceableTable object can be initialized with default values."""
        traceable_table = TraceableTable(AUTOSAR.getInstance(), "TraceableTable")
        assert traceable_table.parent is AUTOSAR.getInstance()
        assert traceable_table.shortName == "TraceableTable"
        assert traceable_table.table is None
        assert traceable_table.traceRefs == []
        assert traceable_table.si is None
        assert traceable_table.view is None
        assert traceable_table.break_ is None
        assert traceable_table.keepWithPrevious is None

    def test_traceable_table_table_methods(self):
        """Test the table getter and setter."""
        traceable_table = TraceableTable(AUTOSAR.getInstance(), "TraceableTable")
        table = Table()

        result = traceable_table.setTable(table)
        assert traceable_table.getTable() is table
        assert result is traceable_table

        traceable_table.setTable(None)
        assert traceable_table.getTable() is table

    def test_traceable_table_inherited_trace_refs_methods(self):
        """Test the inherited traceRefs getter and addTraceRef from Traceable."""
        traceable_table = TraceableTable(AUTOSAR.getInstance(), "TraceableTable")
        trace_ref = RefType()

        result = traceable_table.addTraceRef(trace_ref)
        assert traceable_table.getTraceRefs() == [trace_ref]
        assert result is traceable_table

        traceable_table.addTraceRef(None)
        assert traceable_table.getTraceRefs() == [trace_ref]
