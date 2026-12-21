"""This module contains tests for the MlFormula module in MSR.Documentation.BlockElements."""

import inspect
import typing
from inspect import cleandoc

from armodel import AUTOSAR
from armodel.models.M2.MSR.Documentation.BlockElements import Caption
from armodel.models.M2.MSR.Documentation.BlockElements.Figure import LGraphic
from armodel.models.M2.MSR.Documentation.BlockElements.Formula import MlFormula
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import (
    MultiLanguagePlainText,
    MultiLanguageVerbatim,
)


class TestMlFormula:
    """Test class for MlFormula class (Table 9.26, AUTOSAR_FO_TPS_GenericStructureTemplate)."""

    FORMULA_CAPTION_NOTE = "This element specifies the identification or heading of a formula. Tags: xml.sequenceOffset=20"
    GENERIC_MATH_NOTE = "this rpresents the semantic and mathematical descriptions which are processed by a math-processor. Tags: xml.sequenceOffset=80"
    L_GRAPHIC_NOTE = "This represents a formula as an embedded figure. Tags: xml.roleWrapperElement=false xml.sequenceOffset=30"
    TEX_MATH_NOTE = "this is the TeX representation of TeX formula. A TeX formula can be processed by a TeX or a LaTeX processor. Tags: xml.sequenceOffset=60"
    VERBATIM_NOTE = (
        "this represents a formula using only text and white-space. It can be used to denote the formula in a kind of pseudo code or whatever appears approprate. Tags: xml.sequenceOffset=50"
    )

    def test_ml_formula_inheritance(self):
        """MlFormula derives from Paginateable (Table 9.26 Base row, most-derived; covers DocumentViewSelectable/ARObject) and carries the VariationPointCapable mixin (XSD 00052 group ML-FORMULA carries VARIATION-POINT, mmt.qualifiedName="MlFormula.variationPoint")."""
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
        from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import DocumentViewSelectable, Paginateable

        formula = MlFormula()
        assert isinstance(formula, Paginateable)
        assert isinstance(formula, DocumentViewSelectable)
        assert isinstance(formula, VariationPointCapable)

    def test_ml_formula_has_spec_note(self):
        """The class docstring carries the Table 9.26 Note verbatim."""
        assert (
            cleandoc(MlFormula.__doc__)
            == "This meta-class represents the ability to express a formula in a documentation. The formula can be expressed by various means. If more than one representation is available, they need to be consistent. The rendering system can use the representation which is most appropriate."
        )

    def test_ml_formula_init_has_no_docstring(self):
        """__init__ has no docstring (spec Notes live in inline member comments)."""
        assert MlFormula.__init__.__doc__ is None

    def test_ml_formula_initialization(self):
        """Test that an MlFormula object can be initialized with default values."""
        formula = MlFormula()
        assert formula.formulaCaption is None
        assert formula.genericMath is None
        assert formula.lGraphics == []
        assert formula.texMath is None
        assert formula.verbatim is None

    def test_ml_formula_create_formula_caption(self):
        """createFormulaCaption builds a Caption owned by the formula and reuses an existing short name."""
        formula = MlFormula()

        caption = formula.createFormulaCaption("cap")
        assert isinstance(caption, Caption)
        assert caption.getParent() is formula
        assert caption.getShortName() == "cap"
        assert formula.getFormulaCaption() is caption

        assert formula.createFormulaCaption("cap") is caption
        assert formula.createFormulaCaption("other") is not caption
        assert formula.getFormulaCaption().getShortName() == "other"

    def test_ml_formula_set_formula_caption_none_noop(self):
        """setFormulaCaption stores a Caption and ignores None (no overwrite)."""
        formula = MlFormula()
        caption = Caption(AUTOSAR.getInstance(), "cap")

        result = formula.setFormulaCaption(caption)
        assert formula.getFormulaCaption() is caption
        assert result is formula

        formula.setFormulaCaption(None)
        assert formula.getFormulaCaption() is caption

    def test_ml_formula_generic_math_methods(self):
        """Test the genericMath getter and setter with chaining and None no-op."""
        formula = MlFormula()
        generic_math = MultiLanguagePlainText()

        result = formula.setGenericMath(generic_math)
        assert formula.getGenericMath() is generic_math
        assert result is formula

        formula.setGenericMath(None)
        assert formula.getGenericMath() is generic_math

    def test_ml_formula_l_graphics_methods(self):
        """Test adding language-specific graphics with insertion order and None no-op."""
        formula = MlFormula()
        l_graphic1 = LGraphic()
        l_graphic2 = LGraphic()

        result = formula.addLGraphic(l_graphic1)
        formula.addLGraphic(l_graphic2)
        assert formula.getLGraphics() == [l_graphic1, l_graphic2]
        assert result is formula

        formula.addLGraphic(None)
        assert formula.getLGraphics() == [l_graphic1, l_graphic2]

    def test_ml_formula_tex_math_methods(self):
        """Test the texMath getter and setter with chaining and None no-op."""
        formula = MlFormula()
        tex_math = MultiLanguagePlainText()

        result = formula.setTexMath(tex_math)
        assert formula.getTexMath() is tex_math
        assert result is formula

        formula.setTexMath(None)
        assert formula.getTexMath() is tex_math

    def test_ml_formula_verbatim_methods(self):
        """Test the verbatim getter and setter with chaining and None no-op."""
        formula = MlFormula()
        verbatim = MultiLanguageVerbatim()

        result = formula.setVerbatim(verbatim)
        assert formula.getVerbatim() is verbatim
        assert result is formula

        formula.setVerbatim(None)
        assert formula.getVerbatim() is verbatim

    def test_formula_caption_annotation_is_optional_caption(self):
        """getFormulaCaption return and setFormulaCaption value shall be Optional[Caption] (Rule 0003, Table 9.26 Type Caption, Mult 0..1)."""
        assert typing.get_type_hints(MlFormula.getFormulaCaption)["return"] == typing.Optional[Caption]
        assert typing.get_type_hints(MlFormula.setFormulaCaption)["value"] == typing.Optional[Caption]

    def test_generic_math_annotation_is_optional_plain_text(self):
        """getGenericMath return and setGenericMath value shall be Optional[MultiLanguagePlainText] (Rule 0003, Table 9.26 Type MultiLanguagePlainText, Mult 0..1)."""
        assert typing.get_type_hints(MlFormula.getGenericMath)["return"] == typing.Optional[MultiLanguagePlainText]
        assert typing.get_type_hints(MlFormula.setGenericMath)["value"] == typing.Optional[MultiLanguagePlainText]

    def test_l_graphics_annotation_is_typed_list(self):
        """getLGraphics return shall be List[LGraphic] and addLGraphic value Optional[LGraphic] (Rule 0003, Table 9.26 Type LGraphic, Mult *)."""
        assert typing.get_type_hints(MlFormula.getLGraphics)["return"] == typing.List[LGraphic]
        assert typing.get_type_hints(MlFormula.addLGraphic)["value"] == typing.Optional[LGraphic]

    def test_tex_math_annotation_is_optional_plain_text(self):
        """getTexMath return and setTexMath value shall be Optional[MultiLanguagePlainText] (Rule 0003, Table 9.26 Type MultiLanguagePlainText, Mult 0..1)."""
        assert typing.get_type_hints(MlFormula.getTexMath)["return"] == typing.Optional[MultiLanguagePlainText]
        assert typing.get_type_hints(MlFormula.setTexMath)["value"] == typing.Optional[MultiLanguagePlainText]

    def test_verbatim_annotation_is_optional_verbatim(self):
        """getVerbatim return and setVerbatim value shall be Optional[MultiLanguageVerbatim] (Rule 0003, Table 9.26 Type MultiLanguageVerbatim, Mult 0..1)."""
        assert typing.get_type_hints(MlFormula.getVerbatim)["return"] == typing.Optional[MultiLanguageVerbatim]
        assert typing.get_type_hints(MlFormula.setVerbatim)["value"] == typing.Optional[MultiLanguageVerbatim]

    def test_ml_formula_member_order(self):
        """Field-to-spec cross-check: MlFormula adds exactly the 5 Table 9.26 attribute rows over its base, in displayed order (formulaCaption, genericMath, lGraphic, texMath, verbatim)."""
        from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
        from armodel.models.M2.MSR.Documentation.BlockElements.PaginationAndView import Paginateable

        class _ConcreteBase(Paginateable, VariationPointCapable):
            pass

        base_fields = set(vars(_ConcreteBase()).keys())
        own_fields = [key for key in vars(MlFormula()).keys() if key not in base_fields]
        assert own_fields == ["formulaCaption", "genericMath", "lGraphics", "texMath", "verbatim"]

    def test_ml_formula_accessor_order(self):
        """Accessor groups in spec row order (formulaCaption, genericMath, lGraphic, texMath, verbatim), Rule 0001.11."""
        methods = [name for name in vars(MlFormula) if not name.startswith("_")]
        assert methods == [
            "getFormulaCaption",
            "createFormulaCaption",
            "setFormulaCaption",
            "getGenericMath",
            "setGenericMath",
            "addLGraphic",
            "getLGraphics",
            "getTexMath",
            "setTexMath",
            "getVerbatim",
            "setVerbatim",
        ]

    def test_formula_caption_member_notes_verbatim(self):
        """The formulaCaption Note is verbatim (incl. the Tags: tail, Rule 0012.2.5.3) on the __init__ comment and every accessor."""
        assert self.FORMULA_CAPTION_NOTE in inspect.getsource(MlFormula.__init__)

        assert MlFormula.getFormulaCaption.__doc__.strip() == self.FORMULA_CAPTION_NOTE
        # The create* factory keeps its Args:/Returns: block (sibling convention:
        # DefList.createDefItem / DocumentationBlock.createTrace).
        assert MlFormula.createFormulaCaption.__doc__.strip().startswith(self.FORMULA_CAPTION_NOTE)
        assert MlFormula.setFormulaCaption.__doc__.strip() == self.FORMULA_CAPTION_NOTE + ". A None value is a no-op and does not overwrite an existing formulaCaption."

    def test_generic_math_member_notes_verbatim(self):
        """The genericMath Note is verbatim (incl. the Tags: tail, Rule 0012.2.5.3) on the __init__ comment and both accessors."""
        assert self.GENERIC_MATH_NOTE in inspect.getsource(MlFormula.__init__)

        assert MlFormula.getGenericMath.__doc__.strip() == self.GENERIC_MATH_NOTE
        assert MlFormula.setGenericMath.__doc__.strip() == self.GENERIC_MATH_NOTE + ". A None value is a no-op and does not overwrite an existing genericMath."

    def test_l_graphic_member_notes_verbatim(self):
        """The lGraphic Note is verbatim (incl. the Tags: tail, Rule 0012.2.5.3) on the __init__ comment and both accessors."""
        assert self.L_GRAPHIC_NOTE in inspect.getsource(MlFormula.__init__)

        assert MlFormula.getLGraphics.__doc__.strip() == self.L_GRAPHIC_NOTE
        assert MlFormula.addLGraphic.__doc__.strip() == self.L_GRAPHIC_NOTE + ". A None value is a no-op and is not appended."

    def test_tex_math_member_notes_verbatim(self):
        """The texMath Note is verbatim (incl. the Tags: tail, Rule 0012.2.5.3) on the __init__ comment and both accessors."""
        assert self.TEX_MATH_NOTE in inspect.getsource(MlFormula.__init__)

        assert MlFormula.getTexMath.__doc__.strip() == self.TEX_MATH_NOTE
        assert MlFormula.setTexMath.__doc__.strip() == self.TEX_MATH_NOTE + ". A None value is a no-op and does not overwrite an existing texMath."

    def test_verbatim_member_notes_verbatim(self):
        """The verbatim Note is verbatim (incl. the Tags: tail, Rule 0012.2.5.3) on the __init__ comment and both accessors."""
        assert self.VERBATIM_NOTE in inspect.getsource(MlFormula.__init__)

        assert MlFormula.getVerbatim.__doc__.strip() == self.VERBATIM_NOTE
        assert MlFormula.setVerbatim.__doc__.strip() == self.VERBATIM_NOTE + ". A None value is a no-op and does not overwrite an existing verbatim."
