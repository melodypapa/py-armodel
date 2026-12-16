"""Model tests for RPortPrototypeInExecutableInstanceRef (XSD-only helper,
last live release R22-11; removed in R23-11). Concrete IRef with 3 ref members.
"""

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.General import RPortPrototypeInExecutableInstanceRef
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType


def _ref(value):
    r = RefType()
    r.setValue(value)
    return r


class TestRPortPrototypeInExecutableInstanceRef:
    def test_initialization(self):
        r = RPortPrototypeInExecutableInstanceRef()
        assert r.getContextRootSwComponentPrototype() is None
        assert r.getContextComponentPrototypes() == []
        assert r.getTargetRPortPrototype() is None

    def test_get_set_members(self):
        r = RPortPrototypeInExecutableInstanceRef()
        root = _ref("/A/Root")
        comp = _ref("/A/Comp")
        target = _ref("/A/Port")
        assert r.setContextRootSwComponentPrototype(root) is r
        assert r.addContextComponentPrototype(comp) is r
        assert r.setTargetRPortPrototype(target) is r
        assert r.getContextRootSwComponentPrototype() is root
        assert r.getContextComponentPrototypes() == [comp]
        assert r.getTargetRPortPrototype() is target
        r.setContextRootSwComponentPrototype(None)
        r.addContextComponentPrototype(None)
        r.setTargetRPortPrototype(None)
        assert r.getContextRootSwComponentPrototype() is root
        assert r.getContextComponentPrototypes() == [comp]
        assert r.getTargetRPortPrototype() is target
