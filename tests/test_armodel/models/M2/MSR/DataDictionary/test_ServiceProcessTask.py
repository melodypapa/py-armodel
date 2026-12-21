"""
This module contains tests for the ServiceProcessTask module in MSR.DataDictionary.
"""

import inspect
from typing import Optional, get_type_hints

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARPackage
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import ArgumentDirectionEnum
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps, ValueList
from armodel.models.M2.MSR.DataDictionary.ServiceProcessTask import SwServiceArg


class TestSwServiceArg:
    """Test class for SwServiceArg class."""

    def test_sw_service_arg_initialization(self):
        """Test that a SwServiceArg object can be initialized with default values."""
        parent_obj = ARPackage(AUTOSAR.getInstance(), "parent_test")  # Using ARPackage as a concrete ARObject subclass
        sw_service_arg = SwServiceArg(parent_obj, "test_name")
        assert sw_service_arg.direction is None
        assert sw_service_arg.swArraysize is None
        assert sw_service_arg.swDataDefProps is None

    def test_sw_service_arg_direction_methods(self):
        """Test the direction getter and setter."""
        parent_obj = ARPackage(AUTOSAR.getInstance(), "parent_test")  # Using ARPackage as a concrete ARObject subclass
        sw_service_arg = SwServiceArg(parent_obj, "test_name")
        direction = ArgumentDirectionEnum()

        result = sw_service_arg.setDirection(direction)
        assert sw_service_arg.getDirection() == direction
        assert result == sw_service_arg

        sw_service_arg.setDirection(None)
        assert sw_service_arg.getDirection() == direction

    def test_sw_service_arg_sw_array_size_methods(self):
        """Test the swArraysize getter and setter."""
        parent_obj = ARPackage(AUTOSAR.getInstance(), "parent_test")  # Using ARPackage as a concrete ARObject subclass
        sw_service_arg = SwServiceArg(parent_obj, "test_name")
        array_size = ValueList()

        result = sw_service_arg.setSwArraysize(array_size)
        assert sw_service_arg.getSwArraysize() == array_size
        assert result == sw_service_arg

        sw_service_arg.setSwArraysize(None)
        assert sw_service_arg.getSwArraysize() == array_size

    def test_sw_service_arg_sw_data_def_props_methods(self):
        """Test the swDataDefProps getter and setter."""
        parent_obj = ARPackage(AUTOSAR.getInstance(), "parent_test")  # Using ARPackage as a concrete ARObject subclass
        sw_service_arg = SwServiceArg(parent_obj, "test_name")
        data_def_props = SwDataDefProps()

        result = sw_service_arg.setSwDataDefProps(data_def_props)
        assert sw_service_arg.getSwDataDefProps() == data_def_props
        assert result == sw_service_arg

        sw_service_arg.setSwDataDefProps(None)
        assert sw_service_arg.getSwDataDefProps() == data_def_props

    def test_member_annotations(self):
        """Rule 0003/0022: every accessor annotation must resolve at runtime and carry the spec quota shape."""
        assert get_type_hints(SwServiceArg.getDirection)["return"] == Optional[ArgumentDirectionEnum]
        assert get_type_hints(SwServiceArg.setDirection)["value"] == Optional[ArgumentDirectionEnum]
        assert get_type_hints(SwServiceArg.getSwArraysize)["return"] == Optional[ValueList]
        assert get_type_hints(SwServiceArg.setSwArraysize)["value"] == Optional[ValueList]
        assert get_type_hints(SwServiceArg.getSwDataDefProps)["return"] == Optional[SwDataDefProps]
        assert get_type_hints(SwServiceArg.setSwDataDefProps)["value"] == Optional[SwDataDefProps]

    def test_notes_are_verbatim_with_tags_tails(self):
        """Table 4.6 Notes carry Tags/Stereotypes tails that are part of the verbatim Note and must reach the
        inline comment and both accessor docstrings at every level (Rules 0001.4 / 0012.2.5.3)."""
        notes = {
            "direction": (
                "Specifies the direction of the data transfer. The direction shall indicate the direction of the "
                "actual information that is being consumed by the caller and/or the callee, not the direction of "
                "formal arguments in C. The attribute is optional for backwards compatibility reasons. For example, "
                'if a pointer is used to pass a memory address for the expected result, the direction shall be "out". '
                "If a pointer is used to pass a memory address with content to be read by the callee, its direction "
                'shall be "in". Tags: xml.sequenceOffset=10'
            ),
            "swArraysize": "This turns the argument of the service to an array. Tags: xml.sequenceOffset=20",
            "swDataDefProps": "Data properties of this SwServiceArg. Stereotypes: atpSplitable Tags: atp.Splitkey=swDataDefProps xml.sequenceOffset=30",
        }

        source = inspect.getsource(SwServiceArg)
        for name, note in notes.items():
            inline = [line.strip()[2:] for line in source.splitlines() if line.strip().startswith("# ")]
            assert any(note in comment for comment in inline), f"inline comment for {name} dropped the tail"

            getter = getattr(SwServiceArg, "get" + name[0].upper() + name[1:])
            setter = getattr(SwServiceArg, "set" + name[0].upper() + name[1:])
            assert getter.__doc__ is not None and note in getter.__doc__, f"getter docstring for {name} dropped the tail"
            assert setter.__doc__ is not None and note in setter.__doc__, f"setter docstring for {name} dropped the tail"
