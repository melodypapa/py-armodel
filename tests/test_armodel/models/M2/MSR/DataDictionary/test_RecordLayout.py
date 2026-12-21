"""
This module contains tests for the RecordLayout module in MSR.DataDictionary.
"""

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARPackage
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ARLiteral, Identifier, Integer, NameToken, NameTokens, RefType
from armodel.models.M2.MSR.DataDictionary.RecordLayout import (
    AsamRecordLayoutSemantics,
    AxisIndexType,
    RecordLayoutIteratorPoint,
    SwRecordLayout,
    SwRecordLayoutGroup,
    SwRecordLayoutGroupContent,
    SwRecordLayoutV,
)
from armodel.models.M2.MSR.Documentation.TextModel.MultilanguageData import MultiLanguageOverviewParagraph


class TestAxisIndexType:
    """Test class for AxisIndexType primitive (spec FO GST Table 4.43: xml.xsd.pattern=[0-9]+|STRING|ARRAY)."""

    def test_axis_index_type_initialization(self):
        """Test that an AxisIndexType object can be instantiated and defaults to an empty value."""
        axis_index_type = AxisIndexType()
        assert axis_index_type.getValue() == ""

    def test_axis_index_type_numeric_value(self):
        """Test that an AxisIndexType carries a numeric axis index (e.g. "1" for the X input axis of a CURVE)."""
        axis_index_type = AxisIndexType()
        axis_index_type.setValue("1")
        assert axis_index_type.getValue() == "1"

    def test_axis_index_type_string_array_values(self):
        """Test that an AxisIndexType carries the STRING and ARRAY iteration values."""
        axis_index_type = AxisIndexType()
        axis_index_type.setValue("STRING")
        assert axis_index_type.getValue() == "STRING"
        axis_index_type.setValue("ARRAY")
        assert axis_index_type.getValue() == "ARRAY"


class TestAsamRecordLayoutSemantics:
    """Test class for AsamRecordLayoutSemantics primitive (spec CP SWCT Table 5.103, p.427: NMTOKEN A2L-keyword semantics for SwRecordLayoutGroup.category)."""

    def test_asam_record_layout_semantics_initialization(self):
        """Test that an AsamRecordLayoutSemantics object can be instantiated as an ARLiteral and defaults to an empty value."""
        semantics = AsamRecordLayoutSemantics()
        assert isinstance(semantics, ARLiteral)
        assert semantics.getValue() == ""

    def test_asam_record_layout_semantics_a2l_keyword_value(self):
        """Test that an AsamRecordLayoutSemantics carries an A2L keyword value and setValue returns self for chaining."""
        semantics = AsamRecordLayoutSemantics()
        result = semantics.setValue("INDEX_INCR")
        assert result is semantics
        assert semantics.getValue() == "INDEX_INCR"

    def test_asam_record_layout_semantics_example_values(self):
        """Test the example A2L keyword values listed in the spec (INDEX_INCR, INDEX_DECR, COLUMN_DIR, ROW_DIR, ALTERNATE_WITH_X)."""
        for keyword in ("INDEX_INCR", "INDEX_DECR", "COLUMN_DIR", "ROW_DIR", "ALTERNATE_WITH_X"):
            semantics = AsamRecordLayoutSemantics()
            semantics.setValue(keyword)
            assert semantics.getValue() == keyword

    def test_asam_record_layout_semantics_none_no_op(self):
        """Test that setValue(None) is a no-op and does not overwrite an existing value."""
        semantics = AsamRecordLayoutSemantics()
        semantics.setValue("ROW_DIR")
        semantics.setValue(None)
        assert semantics.getValue() == "ROW_DIR"


class TestRecordLayoutIteratorPoint:
    """Test class for RecordLayoutIteratorPoint primitive (spec CP SWCT Table 5.102, p.425: integer or MAX-TEXT-SIZE/ARRAY-SIZE keyword iteration endpoint for SwRecordLayoutGroup)."""

    def test_record_layout_iterator_point_initialization(self):
        """Test that a RecordLayoutIteratorPoint object can be instantiated as an ARLiteral and defaults to an empty value."""
        point = RecordLayoutIteratorPoint()
        assert isinstance(point, ARLiteral)
        assert point.getValue() == ""

    def test_record_layout_iterator_point_integer_value(self):
        """Test that a RecordLayoutIteratorPoint carries an integer value and setValue returns self for chaining."""
        point = RecordLayoutIteratorPoint()
        result = point.setValue("3")
        assert result is point
        assert point.getValue() == "3"

    def test_record_layout_iterator_point_negative_value(self):
        """Test that a RecordLayoutIteratorPoint carries a negative value (-1 denotes the last value, counted backwards)."""
        point = RecordLayoutIteratorPoint()
        point.setValue("-1")
        assert point.getValue() == "-1"

    def test_record_layout_iterator_point_keywords(self):
        """Test the standardized MAX-TEXT-SIZE and ARRAY-SIZE keywords from the spec pattern."""
        for keyword in ("MAX-TEXT-SIZE", "ARRAY-SIZE"):
            point = RecordLayoutIteratorPoint()
            point.setValue(keyword)
            assert point.getValue() == keyword

    def test_record_layout_iterator_point_none_no_op(self):
        """Test that setValue(None) is a no-op and does not overwrite an existing value."""
        point = RecordLayoutIteratorPoint()
        point.setValue("ARRAY-SIZE")
        point.setValue(None)
        assert point.getValue() == "ARRAY-SIZE"


class TestSwRecordLayoutV:
    """Test class for SwRecordLayoutV class."""

    def test_sw_record_layout_v_initialization(self):
        """Test that a SwRecordLayoutV object can be initialized with default values."""
        sw_record_layout_v = SwRecordLayoutV()
        assert sw_record_layout_v.baseTypeRef is None
        assert sw_record_layout_v.category is None
        assert sw_record_layout_v.desc is None
        assert sw_record_layout_v.shortLabel is None
        assert sw_record_layout_v.swGenericAxisParamTypeRef is None
        assert sw_record_layout_v.swRecordLayoutVAxis is None
        assert sw_record_layout_v.swRecordLayoutVFixValue is None
        assert sw_record_layout_v.swRecordLayoutVIndex is None
        assert sw_record_layout_v.swRecordLayoutVProp is None

    def test_sw_record_layout_v_base_type_ref_methods(self):
        """Test the baseTypeRef getter and setter."""
        sw_record_layout_v = SwRecordLayoutV()
        ref = RefType()

        result = sw_record_layout_v.setBaseTypeRef(ref)
        assert sw_record_layout_v.getBaseTypeRef() == ref
        assert result == sw_record_layout_v

    def test_sw_record_layout_v_category_methods(self):
        """Test the category getter and setter (legacy R4.3.1 member)."""
        sw_record_layout_v = SwRecordLayoutV()
        category = AsamRecordLayoutSemantics()
        category.setValue("INDEX_INCR")

        result = sw_record_layout_v.setCategory(category)
        assert sw_record_layout_v.getCategory() == category
        assert sw_record_layout_v.getCategory().getValue() == "INDEX_INCR"
        assert result == sw_record_layout_v

    def test_sw_record_layout_v_desc_methods(self):
        """Test the desc getter and setter."""
        sw_record_layout_v = SwRecordLayoutV()
        desc = MultiLanguageOverviewParagraph()

        result = sw_record_layout_v.setDesc(desc)
        assert sw_record_layout_v.getDesc() == desc
        assert result == sw_record_layout_v

    def test_sw_record_layout_v_short_label_methods(self):
        """Test the shortLabel getter and setter."""
        sw_record_layout_v = SwRecordLayoutV()
        label = Identifier().setValue("label")

        result = sw_record_layout_v.setShortLabel(label)
        assert sw_record_layout_v.getShortLabel() == label
        assert result == sw_record_layout_v

    def test_sw_record_layout_v_sw_generic_axis_param_type_ref_methods(self):
        """Test the swGenericAxisParamTypeRef getter and setter."""
        sw_record_layout_v = SwRecordLayoutV()
        ref = RefType()

        result = sw_record_layout_v.setSwGenericAxisParamTypeRef(ref)
        assert sw_record_layout_v.getSwGenericAxisParamTypeRef() == ref
        assert result == sw_record_layout_v

    def test_sw_record_layout_v_sw_record_layout_v_axis_methods(self):
        """Test the swRecordLayoutVAxis getter and setter."""
        sw_record_layout_v = SwRecordLayoutV()
        axis = AxisIndexType().setValue("1")

        result = sw_record_layout_v.setSwRecordLayoutVAxis(axis)
        assert sw_record_layout_v.getSwRecordLayoutVAxis() == axis
        assert result == sw_record_layout_v

    def test_sw_record_layout_v_sw_record_layout_v_fix_value_methods(self):
        """Test the swRecordLayoutVFixValue getter and setter."""
        sw_record_layout_v = SwRecordLayoutV()
        fix_value = Integer().setValue("255")

        result = sw_record_layout_v.setSwRecordLayoutVFixValue(fix_value)
        assert sw_record_layout_v.getSwRecordLayoutVFixValue() == fix_value
        assert result == sw_record_layout_v

    def test_sw_record_layout_v_sw_record_layout_v_index_methods(self):
        """Test the swRecordLayoutVIndex getter and setter."""
        sw_record_layout_v = SwRecordLayoutV()
        index = NameTokens().setValue("idx")

        result = sw_record_layout_v.setSwRecordLayoutVIndex(index)
        assert sw_record_layout_v.getSwRecordLayoutVIndex() == index
        assert result == sw_record_layout_v

    def test_sw_record_layout_v_sw_record_layout_v_prop_methods(self):
        """Test the swRecordLayoutVProp getter and setter."""
        sw_record_layout_v = SwRecordLayoutV()
        prop = NameToken().setValue("VALUE")

        result = sw_record_layout_v.setSwRecordLayoutVProp(prop)
        assert sw_record_layout_v.getSwRecordLayoutVProp() == prop
        assert result == sw_record_layout_v

    def test_sw_record_layout_v_setters_are_none_safe(self):
        sw_record_layout_v = SwRecordLayoutV()
        values = {
            "setBaseTypeRef": RefType().setValue("/base"),
            "setCategory": AsamRecordLayoutSemantics().setValue("ROW_DIR"),
            "setDesc": MultiLanguageOverviewParagraph(),
            "setShortLabel": Identifier().setValue("label"),
            "setSwGenericAxisParamTypeRef": RefType().setValue("/axis"),
            "setSwRecordLayoutVAxis": AxisIndexType().setValue("1"),
            "setSwRecordLayoutVFixValue": Integer().setValue("255"),
            "setSwRecordLayoutVIndex": NameTokens().setValue("idx"),
            "setSwRecordLayoutVProp": NameToken().setValue("VALUE"),
        }

        for setter, value in values.items():
            getattr(sw_record_layout_v, setter)(value)
            getattr(sw_record_layout_v, setter)(None)

        assert sw_record_layout_v.getBaseTypeRef() is values["setBaseTypeRef"]
        assert sw_record_layout_v.getCategory() is values["setCategory"]
        assert sw_record_layout_v.getDesc() is values["setDesc"]
        assert sw_record_layout_v.getShortLabel() is values["setShortLabel"]
        assert sw_record_layout_v.getSwGenericAxisParamTypeRef() is values["setSwGenericAxisParamTypeRef"]
        assert sw_record_layout_v.getSwRecordLayoutVAxis() is values["setSwRecordLayoutVAxis"]
        assert sw_record_layout_v.getSwRecordLayoutVFixValue() is values["setSwRecordLayoutVFixValue"]
        assert sw_record_layout_v.getSwRecordLayoutVIndex() is values["setSwRecordLayoutVIndex"]
        assert sw_record_layout_v.getSwRecordLayoutVProp() is values["setSwRecordLayoutVProp"]


class TestSwRecordLayoutGroupContent:
    """Test class for SwRecordLayoutGroupContent class."""

    def test_sw_record_layout_group_content_initialization(self):
        """Test that a SwRecordLayoutGroupContent object can be initialized with default values."""
        sw_record_layout_group_content = SwRecordLayoutGroupContent()
        assert sw_record_layout_group_content.swRecordLayoutRef is None
        assert sw_record_layout_group_content.swRecordLayoutGroup is None
        assert sw_record_layout_group_content.swRecordLayoutV is None

    def test_sw_record_layout_group_content_sw_record_layout_ref_methods(self):
        """Test the swRecordLayoutRef getter and setter."""
        sw_record_layout_group_content = SwRecordLayoutGroupContent()
        ref = RefType()

        result = sw_record_layout_group_content.setSwRecordLayoutRef(ref)
        assert sw_record_layout_group_content.getSwRecordLayoutRef() == ref
        assert result == sw_record_layout_group_content

    def test_sw_record_layout_group_content_sw_record_layout_group_methods(self):
        """Test the swRecordLayoutGroup getter and setter."""
        sw_record_layout_group_content = SwRecordLayoutGroupContent()
        group = SwRecordLayoutGroup()

        result = sw_record_layout_group_content.setSwRecordLayoutGroup(group)
        assert sw_record_layout_group_content.getSwRecordLayoutGroup() == group
        assert result == sw_record_layout_group_content

    def test_sw_record_layout_group_content_sw_record_layout_v_methods(self):
        """Test the swRecordLayoutV getter and setter."""
        sw_record_layout_group_content = SwRecordLayoutGroupContent()
        layout_v = SwRecordLayoutV()

        result = sw_record_layout_group_content.setSwRecordLayoutV(layout_v)
        assert sw_record_layout_group_content.getSwRecordLayoutV() == layout_v
        assert result == sw_record_layout_group_content

    def test_sw_record_layout_group_content_setters_are_none_safe(self):
        content = SwRecordLayoutGroupContent()
        ref = RefType().setValue("/layouts/base")
        group = SwRecordLayoutGroup()

        content.setSwRecordLayoutRef(ref)
        content.setSwRecordLayoutGroup(group)
        content.setSwRecordLayoutRef(None)
        content.setSwRecordLayoutGroup(None)

        assert content.getSwRecordLayoutRef() is ref
        assert content.getSwRecordLayoutGroup() is group


class TestSwRecordLayoutGroup:
    """Test class for SwRecordLayoutGroup class."""

    def test_sw_record_layout_group_spec_shape(self):
        """Test the Table 5.99 class note and ARObject base shape."""
        assert SwRecordLayoutGroup.__doc__.strip() == (
            "Specifies how a record layout is set up. Using SwRecordLayoutGroup it recursively models iterations through axis values. "
            "The subelement swRecordLayoutGroupContentType may reference other Sw RecordLayouts, SwRecordLayoutVs and SwRecordLayoutGroups "
            "for the modeled record layout."
        )
        assert isinstance(SwRecordLayoutGroup(), ARObject)

    def test_sw_record_layout_group_setters_ignore_none(self):
        """Test that optional Table 5.99 members retain values when set to None."""
        group = SwRecordLayoutGroup()
        values = {
            "Category": AsamRecordLayoutSemantics(),
            "Desc": MultiLanguageOverviewParagraph(),
            "ShortLabel": Identifier(),
            "SwGenericAxisParamTypeRef": RefType(),
            "SwRecordLayoutComponent": ARLiteral(),
            "SwRecordLayoutGroupAxis": AxisIndexType(),
            "SwRecordLayoutGroupContentType": SwRecordLayoutGroupContent(),
            "SwRecordLayoutGroupFrom": RecordLayoutIteratorPoint(),
            "SwRecordLayoutGroupIndex": NameToken(),
            "SwRecordLayoutGroupStep": Integer(),
            "SwRecordLayoutGroupTo": RecordLayoutIteratorPoint(),
        }
        for name, value in values.items():
            setter = getattr(group, "set" + name)
            getter = getattr(group, "get" + name)
            setter(value)
            assert setter(None) is group
            assert getter() is value

    def test_sw_record_layout_group_initialization(self):
        """Test that a SwRecordLayoutGroup object can be initialized with default values."""
        sw_record_layout_group = SwRecordLayoutGroup()
        assert sw_record_layout_group.category is None
        assert sw_record_layout_group.desc is None
        assert sw_record_layout_group.shortLabel is None
        assert sw_record_layout_group.swGenericAxisParamTypeRef is None
        assert sw_record_layout_group.swRecordLayoutComponent is None
        assert sw_record_layout_group.swRecordLayoutGroupAxis is None
        assert sw_record_layout_group.swRecordLayoutGroupContentType is None
        assert sw_record_layout_group.swRecordLayoutGroupFrom is None
        assert sw_record_layout_group.swRecordLayoutGroupIndex is None
        assert sw_record_layout_group.swRecordLayoutGroupStep is None
        assert sw_record_layout_group.swRecordLayoutGroupTo is None

    def test_sw_record_layout_group_category_methods(self):
        """Test the category getter and setter (spec type AsamRecordLayoutSemantics, CP SWCT Table 5.99)."""
        sw_record_layout_group = SwRecordLayoutGroup()
        category = AsamRecordLayoutSemantics()

        result = sw_record_layout_group.setCategory(category)
        assert sw_record_layout_group.getCategory() == category
        assert result == sw_record_layout_group

    def test_sw_record_layout_group_desc_methods(self):
        """Test the desc getter and setter."""
        sw_record_layout_group = SwRecordLayoutGroup()
        desc = MultiLanguageOverviewParagraph()

        result = sw_record_layout_group.setDesc(desc)
        assert sw_record_layout_group.getDesc() == desc
        assert result == sw_record_layout_group

    def test_sw_record_layout_group_short_label_methods(self):
        """Test the shortLabel getter and setter (spec type Identifier, CP SWCT Table 5.99)."""
        sw_record_layout_group = SwRecordLayoutGroup()
        label = Identifier()

        result = sw_record_layout_group.setShortLabel(label)
        assert sw_record_layout_group.getShortLabel() == label
        assert result == sw_record_layout_group

    def test_sw_record_layout_group_sw_generic_axis_param_type_ref_methods(self):
        """Test the swGenericAxisParamTypeRef getter and setter."""
        sw_record_layout_group = SwRecordLayoutGroup()
        ref = RefType()

        result = sw_record_layout_group.setSwGenericAxisParamTypeRef(ref)
        assert sw_record_layout_group.getSwGenericAxisParamTypeRef() == ref
        assert result == sw_record_layout_group

    def test_sw_record_layout_group_sw_record_layout_component_methods(self):
        """Test the swRecordLayoutComponent getter and setter."""
        sw_record_layout_group = SwRecordLayoutGroup()
        component = ARLiteral()

        result = sw_record_layout_group.setSwRecordLayoutComponent(component)
        assert sw_record_layout_group.getSwRecordLayoutComponent() == component
        assert result == sw_record_layout_group

    def test_sw_record_layout_group_sw_record_layout_group_axis_methods(self):
        """Test the swRecordLayoutGroupAxis getter and setter (spec type AxisIndexType, CP SWCT Table 5.99)."""
        sw_record_layout_group = SwRecordLayoutGroup()
        axis = AxisIndexType()

        result = sw_record_layout_group.setSwRecordLayoutGroupAxis(axis)
        assert sw_record_layout_group.getSwRecordLayoutGroupAxis() == axis
        assert result == sw_record_layout_group

    def test_sw_record_layout_group_sw_record_layout_group_content_type_methods(self):
        """Test the swRecordLayoutGroupContentType getter and setter."""
        sw_record_layout_group = SwRecordLayoutGroup()
        content_type = SwRecordLayoutGroupContent()

        result = sw_record_layout_group.setSwRecordLayoutGroupContentType(content_type)
        assert sw_record_layout_group.getSwRecordLayoutGroupContentType() == content_type
        assert result == sw_record_layout_group

    def test_sw_record_layout_group_sw_record_layout_group_from_methods(self):
        """Test the swRecordLayoutGroupFrom getter and setter (spec type RecordLayoutIteratorPoint, CP SWCT Table 5.99)."""
        sw_record_layout_group = SwRecordLayoutGroup()
        from_val = RecordLayoutIteratorPoint()

        result = sw_record_layout_group.setSwRecordLayoutGroupFrom(from_val)
        assert sw_record_layout_group.getSwRecordLayoutGroupFrom() == from_val
        assert result == sw_record_layout_group

    def test_sw_record_layout_group_sw_record_layout_group_index_methods(self):
        """Test the swRecordLayoutGroupIndex getter and setter (spec type NameToken, CP SWCT Table 5.99)."""
        sw_record_layout_group = SwRecordLayoutGroup()
        index = NameToken()

        result = sw_record_layout_group.setSwRecordLayoutGroupIndex(index)
        assert sw_record_layout_group.getSwRecordLayoutGroupIndex() == index
        assert result == sw_record_layout_group

    def test_sw_record_layout_group_sw_record_layout_group_step_methods(self):
        """Test the swRecordLayoutGroupStep getter and setter."""
        sw_record_layout_group = SwRecordLayoutGroup()
        step = Integer()

        result = sw_record_layout_group.setSwRecordLayoutGroupStep(step)
        assert sw_record_layout_group.getSwRecordLayoutGroupStep() == step
        assert result == sw_record_layout_group

    def test_sw_record_layout_group_sw_record_layout_group_to_methods(self):
        """Test the swRecordLayoutGroupTo getter and setter (spec type RecordLayoutIteratorPoint, CP SWCT Table 5.99)."""
        sw_record_layout_group = SwRecordLayoutGroup()
        to_val = RecordLayoutIteratorPoint()

        result = sw_record_layout_group.setSwRecordLayoutGroupTo(to_val)
        assert sw_record_layout_group.getSwRecordLayoutGroupTo() == to_val
        assert result == sw_record_layout_group


class TestSwRecordLayout:
    """Test class for SwRecordLayout class."""

    def test_sw_record_layout_initialization(self):
        """Test that a SwRecordLayout object can be initialized with default values."""
        parent_obj = ARPackage(AUTOSAR.getInstance(), "parent_test")  # Using ARPackage as a concrete ARObject subclass
        sw_record_layout = SwRecordLayout(parent_obj, "test_name")
        assert sw_record_layout.swRecordLayoutGroup is None

    def test_sw_record_layout_group_methods(self):
        """Test the swRecordLayoutGroup getter and setter."""
        parent_obj = ARPackage(AUTOSAR.getInstance(), "parent_test")  # Using ARPackage as a concrete ARObject subclass
        sw_record_layout = SwRecordLayout(parent_obj, "test_name")
        group = SwRecordLayoutGroup()

        result = sw_record_layout.setSwRecordLayoutGroup(group)
        assert sw_record_layout.getSwRecordLayoutGroup() == group
        assert result == sw_record_layout
        assert sw_record_layout.setSwRecordLayoutGroup(None) is sw_record_layout
        assert sw_record_layout.getSwRecordLayoutGroup() == group
