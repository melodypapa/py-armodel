import warnings
from typing import Dict, List, Optional, cast

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType

from armodel.models.utils.uuid_mgr import UUIDMgr
from armodel.models.M2.MSR.AsamHdo.BaseTypes import SwBaseType
from armodel.models.M2.MSR.AsamHdo.AdminData import AdminData
from armodel.models.M2.MSR.AsamHdo.SpecialData import Sdg
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock as DocumentationBlock

from armodel.models.M2.AUTOSARTemplates.CommonStructure.InternalBehavior import InternalBehavior
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable, Referrable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARPackage
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.Datatypes import ApplicationDataType, DataTypeMap
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Components import AtomicSwComponentType, PortPrototype
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Composition import CompositionSwComponentType
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import VariableDataPrototype
from armodel.models.M2.AUTOSARTemplates.CommonStructure.ImplementationDataTypes import ImplementationDataType
from armodel.models.M2.AUTOSARTemplates.SystemTemplate import RootSwCompositionPrototype as RootSwCompositionPrototype, System
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.SwcInternalBehavior import RunnableEntity
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import SystemSignal, SystemSignalGroup
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswBehavior import BswSchedulableEntity, BswCalledEntity
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswInterfaces import BswModuleEntry
from armodel.release import AUTOSARRelease


class FileInfoComment(ARObject):
    """
    This class supports StructuredComment to provide auxiliary information with the goal to create a comment.
    """

    # FileInfoComment method parity checklist:
    # Spec: AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table 2.1, p.32
    # Spec verified: R26-11
    # Releases: R4.3.1 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] getSdgs      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setSdgs      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] addSdg       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11

    def __init__(self):
        super().__init__()

        # This property allows to keep special data which is not represented by the standard model. It can be utilized to keep e.g. tool specific data. Tags: atp.Splitkey=sdg, sdg.sdgCaption.shortName
        self.sdgs: List[Sdg] = []

    def getSdgs(self) -> List[Sdg]:
        """
        This property allows to keep special data which is not represented by the standard model. It can be utilized to keep e.g. tool specific data. Tags: atp.Splitkey=sdg, sdg.sdgCaption.shortName
        """
        return self.sdgs

    def setSdgs(self, value: Optional[List[Sdg]]) -> "FileInfoComment":
        """
        This property allows to keep special data which is not represented by the standard model. It can be utilized to keep e.g. tool specific data. Tags: atp.Splitkey=sdg, sdg.sdgCaption.shortName A None value is a no-op and does not overwrite an existing sdgs.
        """
        if value is not None:
            self.sdgs = value
        return self

    def addSdg(self, value: Optional[Sdg]) -> "FileInfoComment":
        """
        This property allows to keep special data which is not represented by the standard model. It can be utilized to keep e.g. tool specific data. Tags: atp.Splitkey=sdg, sdg.sdgCaption.shortName A None value is a no-op and is not appended.
        """
        if value is not None:
            self.sdgs.append(value)
        return self


class AbstractAUTOSAR(ARObject):
    """
    Abstract base class for the AUTOSAR top-level model providing package
    management, element lookup, data type conversion, and AR release
    versioning.
    """

    # AbstractAUTOSAR method parity checklist:
    # Framework: no own spec table in any corpus and no XSD group; holds the four
    # attributes of AUTOSAR (cf. R26-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.1, p.443
    # — not a defining table for this class). Accessors with verbatim Table E.1 Notes carry R26-11;
    # internal framework members carry `framework`.
    # Framework verified: no own spec table
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    #
    # Spec-backed accessors (from AUTOSAR, R26-11 Table E.1, p.443; readAUTOSAR/writeAUTOSAR):
    # [x] getAdminData                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setAdminData                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getARPackages                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] createARPackage              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getFileInfoComment           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setFileInfoComment           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    # [x] getIntroduction              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R26-11
    # [x] setIntroduction              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R26-11
    #
    # Internal members (no spec counterpart — root framework API: removeAdminData,
    # reload/fullName/clear, element-collection registry, schema/release management,
    # model lookup and UUID helpers; cf. the ARObject and Identifiable internal-member
    # sections):
    # [x] removeAdminData              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] reload                       [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] fullName                     [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] full_name                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] clear                        [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] getReferrableElement                   [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] addReferrableElement                   [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] removeReferrableElement                [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] getReferrableElements                  [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] getTotalReferrableElement              [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] IsReferrableElementExists              [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] find                         [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] getDestType                  [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] findAtomicSwComponentType    [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] findSystemSignal             [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] findSystemSignalGroup        [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] findPort                     [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] findVariableDataPrototype    [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] findImplementationDataType   [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] getDataType                  [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] addDataTypeMap               [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] convertToImplementationDataType [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] convertToApplicationDataType [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] getRootSwCompositionPrototype [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] setRootSwCompositionPrototype [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] addImplementationBehaviorMap [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] getBehavior                  [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] getImplementation            [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] addSystem                    [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] getSystems                   [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] getCompositionSwComponentTypes [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] getCompositionSwComponentType [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] addCompositionSwComponentType [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] getARObjectByUUID            [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] addARObject                  [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] getDuplicateUUIDs            [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] getARRelease                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] setARRelease                 [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework
    # [x] setSchemaLocation            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  framework
    # Heritage (Rule 0001.2): spec Base = ARObject (Table E.1). The code was
    # AbstractAUTOSAR(CollectableElement); restructured to ARObject and the
    # element-collection registry reimplemented on the root so the framework keeps
    # working without the CollectableElement base (documented deviation: framework
    # layer beyond the 4 spec attributes). arPackages is a List[ARPackage] with
    # _ar_package_index for O(1) short-name lookup (Rule 0001.5). Root-level
    # serialization: save()/load() delegate to writeAUTOSAR/readAUTOSAR with
    # version-static bodies for the four XSD AUTOSAR group generations
    # (R2.0; R2.1.18 - R3.2.3; R4.0.3 - R4.3.0; R4.3.1 - R26-11), so all four
    # spec attributes round-trip in XSD group order.

    def __init__(self):
        # Spec Base = ARObject (AUTOSAR_FO_TPS_GenericStructureTemplate, Table E.1, p.443, R26-11).
        # The element-collection registry (hierarchical `elements`/`referrableElementMappings`)
        # is reimplemented below because the root no longer derives from CollectableElement.
        super().__init__()

        self.release_xsd_mappings: Dict[str, str] = dict(AUTOSARRelease.RELEASE_XSD_MAPPINGS)

        self.clear()

    def getAdminData(self) -> Optional[AdminData]:
        """This represents the administrative data of an Autosar file. Tags: atp.Splitkey=adminData xml.sequenceOffset=10"""
        return self.adminData

    def setAdminData(self, value: Optional[AdminData]) -> "AbstractAUTOSAR":
        """This represents the administrative data of an Autosar file. Tags: atp.Splitkey=adminData xml.sequenceOffset=10"""
        if value is not None:
            self.adminData: Optional[AdminData] = value
        return self

    def getARPackages(self) -> List[ARPackage]:
        """This is the top level package in an AUTOSAR model. Stereotypes: atpVariation Tags: atp.Splitkey=arPackage, arPackage.shortName, ar Package.variationPoint.shortLabel vh.latestBindingTime=blueprintDerivationTime xml.sequenceOffset=30"""
        return list(self.arPackages)

    def createARPackage(self, short_name: str) -> ARPackage:
        """This is the top level package in an AUTOSAR model. Stereotypes: atpVariation Tags: atp.Splitkey=arPackage, arPackage.shortName, ar Package.variationPoint.shortLabel vh.latestBindingTime=blueprintDerivationTime xml.sequenceOffset=30"""
        if short_name not in self._ar_package_index:
            ar_package = ARPackage(self, short_name)
            self.arPackages.append(ar_package)
            self._ar_package_index[short_name] = ar_package
        return self._ar_package_index[short_name]

    def getFileInfoComment(self) -> Optional[FileInfoComment]:
        """This represents a possibility to provide a structured comment in an AUTOSAR file. Stereotypes: atpStructuredComment Tags: atp.Splitkey=fileInfoComment xml.roleElement=true xml.sequenceOffset=-10"""
        return self.fileInfoComment

    def setFileInfoComment(self, value: Optional[FileInfoComment]) -> "AbstractAUTOSAR":
        """This represents a possibility to provide a structured comment in an AUTOSAR file. Stereotypes: atpStructuredComment Tags: atp.Splitkey=fileInfoComment xml.roleElement=true xml.sequenceOffset=-10"""
        self.fileInfoComment = value
        return self

    def getIntroduction(self) -> Optional[DocumentationBlock]:
        """This represents an introduction on the Autosar file. It is intended for example to represent disclaimers and legal notes. Tags: atp.Splitkey=introduction xml.sequenceOffset=20"""
        return self.introduction

    def setIntroduction(self, value: Optional[DocumentationBlock]) -> "AbstractAUTOSAR":
        """This represents an introduction on the Autosar file. It is intended for example to represent disclaimers and legal notes. Tags: atp.Splitkey=introduction xml.sequenceOffset=20"""
        self.introduction = value
        return self

    def removeAdminData(self) -> None:
        """Removes the administrative data of an Autosar file."""
        self.adminData = None

    def reload(self):
        pass

    @property
    def fullName(self):
        return ""

    @property
    def full_name(self):
        """
        Deprecated alias for `fullName`.

        Use `fullName` instead; this alias is kept only for backward compatibility
        and will be removed.
        """
        warnings.warn("AUTOSAR.full_name is deprecated; use AUTOSAR.fullName instead.", DeprecationWarning, stacklevel=2)
        return self.fullName

    def clear(self):
        # The root has no parent and no short name (it is the singleton top-level element).
        self.parent: ARObject = cast(ARObject, None)
        self.short_name: str = ""

        self.schema_location: Optional[str] = None
        self.ar_release: Optional[str] = None
        self._appl_impl_type_maps: Dict[str, str] = {}
        self._impl_appl_type_maps: Dict[str, str] = {}

        self._behavior_impl_maps: Dict[str, str] = {}
        self._impl_behavior_maps: Dict[str, str] = {}

        self.uuid_mgr: UUIDMgr = UUIDMgr()

        self.systems: Dict[str, System] = {}
        self.compositionSwComponentTypes: Dict[str, CompositionSwComponentType] = {}

        self.rootSwCompositionPrototype: Optional[RootSwCompositionPrototype] = None

        # This represents the administrative data of an Autosar file. Tags: atp.Splitkey=adminData xml.sequenceOffset=10
        self.adminData: Optional[AdminData] = None

        # This is the top level package in an AUTOSAR model. Stereotypes: atpVariation Tags: atp.Splitkey=arPackage, arPackage.shortName, ar Package.variationPoint.shortLabel vh.latestBindingTime=blueprintDerivationTime xml.sequenceOffset=30
        self.arPackages: List[ARPackage] = []

        # Internal lookup index for O(1) short-name access into arPackages (performance).
        self._ar_package_index: Dict[str, ARPackage] = {}

        # This represents a possibility to provide a structured comment in an AUTOSAR file. Stereotypes: atpStructuredComment Tags: atp.Splitkey=fileInfoComment xml.roleElement=true xml.sequenceOffset=-10
        self.fileInfoComment: Optional[FileInfoComment] = None

        # This represents an introduction on the Autosar file. It is intended for example to represent disclaimers and legal notes. Tags: atp.Splitkey=introduction xml.sequenceOffset=20
        self.introduction: Optional[DocumentationBlock] = None

        # Reimplemented hierarchical element-collection registry (was provided by
        # CollectableElement before the restructure to ARObject).
        self.referrableElements: List[Referrable] = []
        self.referrableElementMappings: Dict[str, List[Referrable]] = {}

    def getReferrableElement(self, short_name: str, type=None) -> Optional[Referrable]:
        if (type is ARPackage or type is None) and short_name in self._ar_package_index:
            return self._ar_package_index[short_name]
        if short_name not in self.referrableElementMappings:
            return None
        if type is not None:
            result = [a for a in self.referrableElementMappings[short_name] if isinstance(a, type)]
            return result[0] if result else None
        return self.referrableElementMappings[short_name][0]

    def addReferrableElement(self, element: Referrable) -> None:
        short_name = element.getShortName()
        if not self.IsReferrableElementExists(short_name, type(element)):
            self.referrableElements.append(element)
            if short_name not in self.referrableElementMappings:
                self.referrableElementMappings[short_name] = []
            self.referrableElementMappings[short_name].append(element)

    def removeReferrableElement(self, short_name: str, type=None) -> None:
        if short_name not in self.referrableElementMappings:
            raise KeyError("Invalid key <%s> for removing element" % short_name)
        if type is None:
            item = self.referrableElementMappings[short_name][0]
        else:
            item = next(filter(lambda a: isinstance(a, type), self.referrableElementMappings[short_name]))
        if item is not None:
            self.referrableElements.remove(item)
            self.referrableElementMappings[short_name].remove(item)

    def getReferrableElements(self) -> List[Referrable]:
        return self.referrableElements

    def getTotalReferrableElement(self) -> int:
        return len(self.referrableElements)

    def IsReferrableElementExists(self, short_name: str, type=None) -> bool:
        if type is None:
            return short_name in self.referrableElementMappings
        if short_name in self.referrableElementMappings:
            return any(isinstance(a, type) for a in self.referrableElementMappings[short_name])
        return False

    def find(self, referred) -> Optional[Referrable]:
        if isinstance(referred, RefType):
            referred_name = referred.getValue()
            referred_type = referred.getDest()
        else:
            referred_name = referred
            referred_type = None

        short_name_list = cast(str, referred_name).split("/")
        element = AUTOSAR.getInstance()
        for short_name in short_name_list:
            if short_name == "":
                continue
            element = element.getReferrableElement(short_name)
            if element is None:
                return element

        # validate the dest
        if referred_type is not None and referred_type != "":
            base_type = self.getDestType(element)
            if base_type != referred_type:
                raise ValueError("The type does not matched of <%s> (Dest: %s, Actual: %s)" % (referred_name, referred_type, base_type))

        return element

    def getDestType(self, type) -> str:
        if isinstance(type, ImplementationDataType):
            return "IMPLEMENTATION-DATA-TYPE"
        elif isinstance(type, ApplicationDataType):
            return "APPLICATION-DATA-TYPE"
        elif isinstance(type, AtomicSwComponentType):
            return "ATOMIC-SW-COMPONENT-TYPE"
        elif isinstance(type, CompositionSwComponentType):
            return "COMPOSITION-SW-COMPONENT-TYPE"
        elif isinstance(type, SystemSignal):
            return "SYSTEM-SIGNAL"
        elif isinstance(type, SystemSignalGroup):
            return "SYSTEM-SIGNAL-GROUP"
        elif isinstance(type, RunnableEntity):
            return "RUNNABLE-ENTITY"
        elif isinstance(type, BswSchedulableEntity):
            return "BSW-SCHEDULABLE-ENTITY"
        elif isinstance(type, BswModuleEntry):
            return "BSW-MODULE-ENTRY"
        elif isinstance(type, BswCalledEntity):
            return "BSW-CALLED-ENTITY"

        raise NotImplementedError("The type <%s> is not implemented for getDestType method" % type.__class__.__name__)

    def findAtomicSwComponentType(self, referred) -> AtomicSwComponentType:
        return cast(AtomicSwComponentType, self.find(referred))

    def findSystemSignal(self, referred) -> SystemSignal:
        return cast(SystemSignal, self.find(referred))

    def findSystemSignalGroup(self, referred) -> SystemSignalGroup:
        return cast(SystemSignalGroup, self.find(referred))

    def findPort(self, referred: str) -> PortPrototype:
        return cast(PortPrototype, self.find(referred))

    def findVariableDataPrototype(self, referred) -> VariableDataPrototype:
        return cast(VariableDataPrototype, self.find(referred))

    def findImplementationDataType(self, referred) -> ImplementationDataType:
        return cast(ImplementationDataType, self.find(referred))

    def getDataType(self, data_type: ImplementationDataType) -> ImplementationDataType:
        if isinstance(data_type, ImplementationDataType) or isinstance(data_type, SwBaseType):
            if data_type.category == ImplementationDataType.CATEGORY_TYPE_REFERENCE:
                props = data_type.swDataDefProps
                ref = props.implementationDataTypeRef if props is not None else None
                referred_type = self.find(cast(RefType, ref).value)
                return self.getDataType(cast(ImplementationDataType, referred_type))
            if data_type.category == ImplementationDataType.CATEGORY_DATA_REFERENCE:
                props = data_type.swDataDefProps
                target = props.swPointerTargetProps if props is not None else None
                if target is not None and target.getTargetCategory() == "VALUE":
                    target_props = target.getSwDataDefProps()
                    base_ref = target_props.getBaseTypeRef() if target_props is not None else None
                    referred_type = self.find(base_ref)
                    return self.getDataType(cast(ImplementationDataType, referred_type))
            return data_type
        else:
            raise ValueError("%s is not ImplementationDataType." % data_type)

    def addDataTypeMap(self, data_type_map: DataTypeMap):
        if (data_type_map.applicationDataTypeRef is None) or (data_type_map.implementationDataTypeRef is None):
            return
        application_value = data_type_map.applicationDataTypeRef.value
        implementation_value = data_type_map.implementationDataTypeRef.value
        if application_value is None or implementation_value is None:
            return
        self._appl_impl_type_maps[application_value] = implementation_value
        self._impl_appl_type_maps[implementation_value] = application_value

    def convertToImplementationDataType(self, appl_data_type: str) -> ImplementationDataType:
        if appl_data_type not in self._appl_impl_type_maps.keys():
            raise IndexError("Invalid application data type <%s>" % appl_data_type)

        return cast(ImplementationDataType, self.find(self._appl_impl_type_maps[appl_data_type]))

    def convertToApplicationDataType(self, impl_data_type: str) -> ApplicationDataType:
        if impl_data_type not in self._impl_appl_type_maps.keys():
            raise IndexError("Invalid Implementation data type <%s>" % impl_data_type)

        return cast(ApplicationDataType, self.find(self._impl_appl_type_maps[impl_data_type]))

    def getRootSwCompositionPrototype(self):
        return self.rootSwCompositionPrototype

    def setRootSwCompositionPrototype(self, value: ARElement):
        if value is not None:
            if self.rootSwCompositionPrototype is not None:
                if value.getShortName() != self.rootSwCompositionPrototype.getShortName():
                    raise ValueError("RootSwCompositionPrototype already set to <%s>, cannot set to <%s>." % (self.rootSwCompositionPrototype.getShortName(), value.getShortName()))
            else:
                self.rootSwCompositionPrototype = cast(RootSwCompositionPrototype, value)
        return self

    def addImplementationBehaviorMap(self, impl: str, behavior: str) -> None:
        self._behavior_impl_maps[behavior] = impl
        self._impl_behavior_maps[impl] = behavior

    def getBehavior(self, impl_ref: str) -> Optional[InternalBehavior]:
        if impl_ref in self._impl_behavior_maps:
            return cast(InternalBehavior, self.find(self._impl_behavior_maps[impl_ref]))
        return None

    def getImplementation(self, behavior_ref: str):
        if behavior_ref in self._behavior_impl_maps:
            return self.find(self._behavior_impl_maps[behavior_ref])
        return None

    def addSystem(self, system: System):
        short_name = system.getShortName()
        if short_name not in self.systems:
            self.systems[short_name] = system

    def getSystems(self) -> List[System]:
        return list(sorted(self.systems.values(), key=lambda a: a.getShortName()))

    def getCompositionSwComponentTypes(self):
        return self.compositionSwComponentTypes

    def getCompositionSwComponentType(self, short_name: str):
        return self.compositionSwComponentTypes[short_name]

    def addCompositionSwComponentType(self, sw_component_type: CompositionSwComponentType):
        if sw_component_type is not None:
            short_name = sw_component_type.getShortName()
            if short_name not in self.compositionSwComponentTypes:
                self.compositionSwComponentTypes[short_name] = sw_component_type
        return self

    def getARObjectByUUID(self, uuid: str) -> List[ARObject]:
        return self.uuid_mgr.getObjects(uuid)

    def addARObject(self, value: ARObject):
        if value is not None:
            self.uuid_mgr.addObject(cast(Identifiable, value))
        return self

    def getDuplicateUUIDs(self) -> List[str]:
        return self.uuid_mgr.getDuplicateUUIDs()

    def getARRelease(self) -> Optional[str]:
        """Returns the AUTOSAR release selected for this document, if any."""
        return self.ar_release

    def setARRelease(self, release: str):
        if release not in self.release_xsd_mappings:
            raise ValueError("invalid AUTOSAR Release <%s>" % release)
        self.ar_release = release
        self.schema_location = AUTOSARRelease.schema_location_for_release(release)
        return self

    def setSchemaLocation(self, schema_location: Optional[str]):
        """Stores the document schema location and derives the release from the XSD filename."""
        self.schema_location = schema_location
        release = AUTOSARRelease.release_from_schema_location(schema_location)
        if release is not None:
            self.ar_release = release
        return self


class AUTOSAR(AbstractAUTOSAR):
    """
    Root element of an AUTOSAR description, also the root element in corresponding XML documents. Tags: xml.globalElement=true
    """

    # AUTOSAR method parity checklist:
    # Framework layer; extends AbstractAUTOSAR which holds the four spec attributes.
    # Spec: R26-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf, Table E.1, p.443
    # Spec verified: R26-11
    # Releases: R2.0 - R26-11
    # Heritage: AbstractAUTOSAR derives the spec Base ARObject and owns the four
    # Table E.1 attributes (synced to R26-11 alongside this class); root
    # serialization lives in writeAUTOSAR/readAUTOSAR.
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] getInstance  [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] new          [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  R26-11
    # [x] __init__     [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  R26-11

    __instance = None

    @staticmethod
    def getInstance():
        if AUTOSAR.__instance is None:
            AUTOSAR()
        return AUTOSAR.__instance

    def new(self):
        self.clear()

    def __init__(self):
        if AUTOSAR.__instance is not None:
            raise Exception("The AUTOSAR is singleton!")

        AUTOSAR.__instance = self

        super().__init__()


class AUTOSARDoc(AbstractAUTOSAR):
    """
    AUTOSAR documentation-specific top-level model.
    """

    # AUTOSARDoc method parity checklist:
    # Framework: no own spec table in any corpus and no XSD group; extends
    # AbstractAUTOSAR (cf. AUTOSAR, R26-11/AUTOSAR_FO_TPS_GenericStructureTemplate.pdf,
    # Table E.1, p.443 — not a defining table for this class).
    # Framework verified: no own spec table
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [ ] docstring  [x] test  [—] reader  [—] writer  framework

    def __init__(self):
        super().__init__()
