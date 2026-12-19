"""Model tests for RemotingTechnology (legacy; R4.2.1 AUTOSAR_TPS_SystemTemplate.pdf Table 6.153, p.296; R23-11 XSD REMOTING-TECHNOLOGY, atp.Status="removed")."""

import inspect
import typing

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology import RemotingTechnology, RemotingTechnologyEnum, String

CLASS_NOTE = "Defines the used remoting Technology."
NAME_NOTE = "Remoting technology used."
VERSION_NOTE = "Version of the used remoting Technology."


class TestRemotingTechnology:
    def test_inheritance(self):
        assert issubclass(RemotingTechnology, ARObject)

    def test_class_docstring_note(self):
        assert inspect.cleandoc(RemotingTechnology.__doc__) == CLASS_NOTE

    def test_initialization_defaults(self):
        obj = RemotingTechnology()
        assert obj.getName() is None
        assert obj.getVersion() is None

    def test_member_annotations(self):
        import ast

        import armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.Fibex4Ethernet.EthernetTopology as ethernet_topology_module

        module_source = open(ethernet_topology_module.__file__, encoding="utf-8").read()
        tree = ast.parse(module_source)
        cls = next(n for n in ast.walk(tree) if isinstance(n, ast.ClassDef) and n.name == "RemotingTechnology")
        init = next(n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == "__init__")
        annotations = {st.target.attr: ast.get_source_segment(module_source, st.annotation) for st in ast.walk(init) if isinstance(st, ast.AnnAssign)}

        assert annotations["name"] == "Optional[RemotingTechnologyEnum]"
        assert annotations["version"] == "Optional[String]"

        assert typing.get_type_hints(RemotingTechnology.getName).get("return") == typing.Optional[RemotingTechnologyEnum]
        assert typing.get_type_hints(RemotingTechnology.setName).get("return") is RemotingTechnology
        assert typing.get_type_hints(RemotingTechnology.getVersion).get("return") == typing.Optional[String]
        assert typing.get_type_hints(RemotingTechnology.setVersion).get("return") is RemotingTechnology

    def test_member_order(self):
        obj = RemotingTechnology()
        members = [k for k in vars(obj) if k in {"name", "version"}]
        assert members == ["name", "version"]

    def test_get_set_name(self):
        obj = RemotingTechnology()
        value = RemotingTechnologyEnum()
        value.setValue(RemotingTechnologyEnum.SOMEIP)

        result = obj.setName(value)
        assert result is obj
        assert obj.getName() is value

        obj.setName(None)
        assert obj.getName() is value

    def test_get_set_version(self):
        obj = RemotingTechnology()
        value = String()
        value.setValue("1.0")

        result = obj.setVersion(value)
        assert result is obj
        assert obj.getVersion() is value

        obj.setVersion(None)
        assert obj.getVersion() is value

    def test_accessor_docstrings(self):
        assert inspect.cleandoc(RemotingTechnology.getName.__doc__) == NAME_NOTE
        assert inspect.cleandoc(RemotingTechnology.setName.__doc__) == (NAME_NOTE + "\n\nA None value is a no-op and does not overwrite an existing name.")
        assert inspect.cleandoc(RemotingTechnology.getVersion.__doc__) == VERSION_NOTE
        assert inspect.cleandoc(RemotingTechnology.setVersion.__doc__) == (VERSION_NOTE + "\n\nA None value is a no-op and does not overwrite an existing version.")
