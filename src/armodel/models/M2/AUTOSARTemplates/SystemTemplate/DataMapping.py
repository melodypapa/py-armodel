# This module contains AUTOSAR System Template classes for data mapping between sender/receiver interfaces and signals
# It includes classes for mapping data elements between software component ports and system signals

from __future__ import annotations

from abc import ABC
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
from typing import TYPE_CHECKING, List, Optional

if TYPE_CHECKING:
    from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import CommunicationDirectionType

from armodel.models.M2.AUTOSARTemplates.SystemTemplate.InstanceRefs import OperationInSystemInstanceRef, TriggerInSystemInstanceRef, VariableDataPrototypeInSystemInstanceRef
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import TextTableMapping
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum, Integer, RefType, String
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.MSR.Documentation.BlockElements import DocumentationBlock


class DataMapping(ARObject, VariationPointCapable, ABC):
    """
    Mapping of port elements (data elements and parameters) to frames and signals.
    """

    # DataMapping method parity checklist:
    # Spec: R23-11/AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 5.22, p.217 (R23-11)
    # Spec: R4.3.1/AUTOSAR_TPS_SystemTemplate.pdf, Table 5.14, p.142 (R4.3.1)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCommunicationDirection [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
    # [x] setCommunicationDirection [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] getEventGroupRefs         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
    # [x] addEventGroupRef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] getEventHandlerRefs       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
    # [x] addEventHandlerRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] getIntroduction           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIntroduction           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getServiceInstanceRefs    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.3.1
    # [x] addServiceInstanceRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1

    def __init__(self):
        if type(self) is DataMapping:
            raise TypeError("DataMapping is an abstract class.")

        super().__init__()

        # This attribute controls the direction into which the mapped SystemSignal is communicated with respect to the kind of PortPrototype used as the context element of the DataMapping.
        self.communicationDirection: Optional[CommunicationDirectionType] = None

        # Via this reference a connection between the VFB View and the Ethernet EventGroups can be created.
        self.eventGroupRefs: List[RefType] = []

        # Via this reference a connection between the VFB View and the Ethernet EventHandlers can be created.
        self.eventHandlerRefs: List[RefType] = []

        # This represents introductory documentation about the data mapping.
        self.introduction: Optional[DocumentationBlock] = None

        # Via this reference a connection between the VFB View and the Ethernet Services can be created.
        self.serviceInstanceRefs: List[RefType] = []

    def getCommunicationDirection(self) -> Optional[CommunicationDirectionType]:
        """
        This attribute controls the direction into which the mapped SystemSignal is communicated with respect to the kind of PortPrototype used as the context element of the DataMapping.
        """
        return self.communicationDirection

    def setCommunicationDirection(self, value: Optional[CommunicationDirectionType]) -> DataMapping:
        """
        This attribute controls the direction into which the mapped SystemSignal is communicated with respect to the kind of PortPrototype used as the context element of the DataMapping.
        A None value is a no-op and does not overwrite an existing communicationDirection.
        """
        if value is not None:
            self.communicationDirection = value
        return self

    def getEventGroupRefs(self) -> List[RefType]:
        """
        Via this reference a connection between the VFB View and the Ethernet EventGroups can be created.
        """
        return self.eventGroupRefs

    def addEventGroupRef(self, value: Optional[RefType]) -> DataMapping:
        """
        Via this reference a connection between the VFB View and the Ethernet EventGroups can be created.
        A None value is a no-op and does not extend the eventGroupRefs list.
        """
        if value is not None:
            self.eventGroupRefs.append(value)
        return self

    def getEventHandlerRefs(self) -> List[RefType]:
        """
        Via this reference a connection between the VFB View and the Ethernet EventHandlers can be created.
        """
        return self.eventHandlerRefs

    def addEventHandlerRef(self, value: Optional[RefType]) -> DataMapping:
        """
        Via this reference a connection between the VFB View and the Ethernet EventHandlers can be created.
        A None value is a no-op and does not extend the eventHandlerRefs list.
        """
        if value is not None:
            self.eventHandlerRefs.append(value)
        return self

    def getIntroduction(self) -> Optional[DocumentationBlock]:
        """
        This represents introductory documentation about the data mapping.
        """
        return self.introduction

    def setIntroduction(self, value: Optional[DocumentationBlock]) -> DataMapping:
        """
        This represents introductory documentation about the data mapping.
        A None value is a no-op and does not overwrite an existing introduction.
        """
        if value is not None:
            self.introduction = value
        return self

    def getServiceInstanceRefs(self) -> List[RefType]:
        """
        Via this reference a connection between the VFB View and the Ethernet Services can be created.
        """
        return self.serviceInstanceRefs

    def addServiceInstanceRef(self, value: Optional[RefType]) -> DataMapping:
        """
        Via this reference a connection between the VFB View and the Ethernet Services can be created.
        A None value is a no-op and does not extend the serviceInstanceRefs list.
        """
        if value is not None:
            self.serviceInstanceRefs.append(value)
        return self


class SenderReceiverToSignalMapping(DataMapping):
    """
    Mapping of a sender receiver communication data element to a signal.

    [constr_5466] Existence of SenderReceiverToSignalMapping.dataElement: For each SenderReceiverToSignalMapping, the reference to VariableDataPrototype in the role dataElement shall exist at the time when the Ecu Extract is complete.

    [constr_5467] Existence of SenderReceiverToSignalMapping.systemSignal: For each SenderReceiverToSignalMapping, the reference to SystemSignal in the role systemSignal shall exist at the time when the Ecu Extract is complete.
    """

    # SenderReceiverToSignalMapping method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 5.24, p.229
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDataElementIRef                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDataElementIRef                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSenderToSignalTextTableMapping   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSenderToSignalTextTableMapping   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSignalToReceiverTextTableMapping [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSignalToReceiverTextTableMapping [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSystemSignalRef                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSystemSignalRef                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Reference to the data element. InstanceRef implemented by: VariableDataPrototypeInSystemInstanceRef
        self.dataElementIRef: Optional[VariableDataPrototypeInSystemInstanceRef] = None

        # This mapping allows for the text-table translation between the sending DataPrototype that is defined in the Port Prototype and the physicalProps defined for the System Signal.
        self.senderToSignalTextTableMapping: Optional[TextTableMapping] = None

        # This mapping allows for the text-table translation between the physicalProps defined for the SystemSignal and a receiving DataPrototype that is defined in the Port Prototype.
        self.signalToReceiverTextTableMapping: Optional[TextTableMapping] = None

        # Reference to the system signal used to carry the data element.
        self.systemSignalRef: Optional[RefType] = None

    def getDataElementIRef(self) -> Optional[VariableDataPrototypeInSystemInstanceRef]:
        """
        Reference to the data element. InstanceRef implemented by: VariableDataPrototypeInSystemInstanceRef
        """
        return self.dataElementIRef

    def setDataElementIRef(self, value: Optional[VariableDataPrototypeInSystemInstanceRef]) -> SenderReceiverToSignalMapping:
        """
        Reference to the data element. InstanceRef implemented by: VariableDataPrototypeInSystemInstanceRef
        A None value is a no-op and does not overwrite an existing dataElementIRef.
        """
        if value is not None:
            self.dataElementIRef = value
        return self

    def getSenderToSignalTextTableMapping(self) -> Optional[TextTableMapping]:
        """
        This mapping allows for the text-table translation between the sending DataPrototype that is defined in the Port Prototype and the physicalProps defined for the System Signal.
        """
        return self.senderToSignalTextTableMapping

    def setSenderToSignalTextTableMapping(self, value: Optional[TextTableMapping]) -> SenderReceiverToSignalMapping:
        """
        This mapping allows for the text-table translation between the sending DataPrototype that is defined in the Port Prototype and the physicalProps defined for the System Signal.
        A None value is a no-op and does not overwrite an existing senderToSignalTextTableMapping.
        """
        if value is not None:
            self.senderToSignalTextTableMapping = value
        return self

    def getSignalToReceiverTextTableMapping(self) -> Optional[TextTableMapping]:
        """
        This mapping allows for the text-table translation between the physicalProps defined for the SystemSignal and a receiving DataPrototype that is defined in the Port Prototype.
        """
        return self.signalToReceiverTextTableMapping

    def setSignalToReceiverTextTableMapping(self, value: Optional[TextTableMapping]) -> SenderReceiverToSignalMapping:
        """
        This mapping allows for the text-table translation between the physicalProps defined for the SystemSignal and a receiving DataPrototype that is defined in the Port Prototype.
        A None value is a no-op and does not overwrite an existing signalToReceiverTextTableMapping.
        """
        if value is not None:
            self.signalToReceiverTextTableMapping = value
        return self

    def getSystemSignalRef(self) -> Optional[RefType]:
        """
        Reference to the system signal used to carry the data element.
        """
        return self.systemSignalRef

    def setSystemSignalRef(self, value: Optional[RefType]) -> SenderReceiverToSignalMapping:
        """
        Reference to the system signal used to carry the data element.
        A None value is a no-op and does not overwrite an existing systemSignalRef.
        """
        if value is not None:
            self.systemSignalRef = value
        return self


class SenderRecCompositeTypeMapping(ARObject, ABC):
    """Two mappings exist for the composite data types: "ArrayTypeMapping" and "RecordTypeMapping". In both, a primitive datatype will be mapped to a system signal. But it is also possible to combine the arrays and the records, so that an "array" could be an element of a "record" and in the same manner a "record" could be an element of an "array". Nesting these data types is also possible. If an element of a composite data type is again a composite one, the "CompositeTypeMapping" element will be used one more time (aggregation between the ArrayElementMapping and CompositeTypeMapping or aggregation between the RecordElementMapping and CompositeTypeMapping)."""

    # SenderRecCompositeTypeMapping method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 5.27, p.235
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self):
        if type(self) is SenderRecCompositeTypeMapping:
            raise TypeError("SenderRecCompositeTypeMapping is an abstract class.")

        super().__init__()


class SenderRecRecordElementMapping(ARObject):
    """
    Mapping of a primitive record element to a SystemSignal. If the VariableDataPrototype that is referenced by SenderReceiverToSignalGroupMapping is typed by an ApplicationDataType the reference application RecordElement shall be used. If the VariableDataPrototype is typed by the ImplementationDataType the reference implementationRecordElement shall be used. Either the implementationRecordElement or applicationRecordElement reference shall be used. If the element is composite, there will be no mapping to the SystemSignal (multiplicity 0). In this case the RecordElementMapping element will aggregate the complexTypeMapping element. In that way also the composite datatypes can be mapped to SystemSignals.
    """

    # SenderRecRecordElementMapping method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 5.30, p.236
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getApplicationRecordElementRef       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setApplicationRecordElementRef       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getComplexTypeMapping                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setComplexTypeMapping                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getImplementationRecordElementRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setImplementationRecordElementRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSenderToSignalTextTableMapping    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSenderToSignalTextTableMapping    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSignalToReceiverTextTableMapping  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSignalToReceiverTextTableMapping  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSystemSignalRef                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSystemSignalRef                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Reference to an ApplicationRecordElement in the context of the dataElement or in the context of a composite element.
        self.applicationRecordElementRef: Optional[RefType] = None

        # This aggregation will be used if the element is composite.
        self.complexTypeMapping: Optional[SenderRecCompositeTypeMapping] = None

        # Reference to an ImplementationRecordElement in the context of the dataElement or in the context of a composite element.
        self.implementationRecordElementRef: Optional[RefType] = None

        # This mapping allows for the text-table translation between the sending DataPrototype that is defined in the Port Prototype and the physicalProps defined for the System Signal.
        self.senderToSignalTextTableMapping: Optional[TextTableMapping] = None

        # This mapping allows for the text-table translation between the physicalProps defined for the SystemSignal and a receiving DataPrototype that is defined in the Port Prototype.
        self.signalToReceiverTextTableMapping: Optional[TextTableMapping] = None

        # Reference to the system signal used to carry the primitive ApplicationRecordElement.
        self.systemSignalRef: Optional[RefType] = None

    def getApplicationRecordElementRef(self) -> Optional[RefType]:
        """
        Reference to an ApplicationRecordElement in the context of the dataElement or in the context of a composite element.
        """
        return self.applicationRecordElementRef

    def setApplicationRecordElementRef(self, value: Optional[RefType]) -> SenderRecRecordElementMapping:
        """
        Reference to an ApplicationRecordElement in the context of the dataElement or in the context of a composite element.
        A None value is a no-op and does not overwrite an existing applicationRecordElementRef.
        """
        if value is not None:
            self.applicationRecordElementRef = value
        return self

    def getComplexTypeMapping(self) -> Optional[SenderRecCompositeTypeMapping]:
        """
        This aggregation will be used if the element is composite.
        """
        return self.complexTypeMapping

    def setComplexTypeMapping(self, value: Optional[SenderRecCompositeTypeMapping]) -> SenderRecRecordElementMapping:
        """
        This aggregation will be used if the element is composite.
        A None value is a no-op and does not overwrite an existing complexTypeMapping.
        """
        if value is not None:
            self.complexTypeMapping = value
        return self

    def getImplementationRecordElementRef(self) -> Optional[RefType]:
        """
        Reference to an ImplementationRecordElement in the context of the dataElement or in the context of a composite element.
        """
        return self.implementationRecordElementRef

    def setImplementationRecordElementRef(self, value: Optional[RefType]) -> SenderRecRecordElementMapping:
        """
        Reference to an ImplementationRecordElement in the context of the dataElement or in the context of a composite element.
        A None value is a no-op and does not overwrite an existing implementationRecordElementRef.
        """
        if value is not None:
            self.implementationRecordElementRef = value
        return self

    def getSenderToSignalTextTableMapping(self) -> Optional[TextTableMapping]:
        """
        This mapping allows for the text-table translation between the sending DataPrototype that is defined in the Port Prototype and the physicalProps defined for the System Signal.
        """
        return self.senderToSignalTextTableMapping

    def setSenderToSignalTextTableMapping(self, value: Optional[TextTableMapping]) -> SenderRecRecordElementMapping:
        """
        This mapping allows for the text-table translation between the sending DataPrototype that is defined in the Port Prototype and the physicalProps defined for the System Signal.
        A None value is a no-op and does not overwrite an existing senderToSignalTextTableMapping.
        """
        if value is not None:
            self.senderToSignalTextTableMapping = value
        return self

    def getSignalToReceiverTextTableMapping(self) -> Optional[TextTableMapping]:
        """
        This mapping allows for the text-table translation between the physicalProps defined for the SystemSignal and a receiving DataPrototype that is defined in the Port Prototype.
        """
        return self.signalToReceiverTextTableMapping

    def setSignalToReceiverTextTableMapping(self, value: Optional[TextTableMapping]) -> SenderRecRecordElementMapping:
        """
        This mapping allows for the text-table translation between the physicalProps defined for the SystemSignal and a receiving DataPrototype that is defined in the Port Prototype.
        A None value is a no-op and does not overwrite an existing signalToReceiverTextTableMapping.
        """
        if value is not None:
            self.signalToReceiverTextTableMapping = value
        return self

    def getSystemSignalRef(self) -> Optional[RefType]:
        """
        Reference to the system signal used to carry the primitive ApplicationRecordElement.
        """
        return self.systemSignalRef

    def setSystemSignalRef(self, value: Optional[RefType]) -> SenderRecRecordElementMapping:
        """
        Reference to the system signal used to carry the primitive ApplicationRecordElement.
        A None value is a no-op and does not overwrite an existing systemSignalRef.
        """
        if value is not None:
            self.systemSignalRef = value
        return self


class SenderRecRecordTypeMapping(SenderRecCompositeTypeMapping):
    """If the ApplicationCompositeDataType is a Record, the "RecordTypeMapping" will be used."""

    # SenderRecRecordTypeMapping method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 5.29, p.236
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getRecordElementMappings     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addRecordElementMapping      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Each ApplicationRecordElement shall be mapped on a SystemSignal.
        self.recordElementMappings: List[SenderRecRecordElementMapping] = []

    def getRecordElementMappings(self) -> List[SenderRecRecordElementMapping]:
        """
        Each ApplicationRecordElement shall be mapped on a SystemSignal.
        """
        return self.recordElementMappings

    def addRecordElementMapping(self, value: Optional[SenderRecRecordElementMapping]) -> SenderRecRecordTypeMapping:
        """
        Each ApplicationRecordElement shall be mapped on a SystemSignal.
        A None value is a no-op and does not extend the recordElementMappings list.
        """
        if value is not None:
            self.recordElementMappings.append(value)
        return self


class IndexedArrayElement(ARObject):
    """
    This element represents exactly one indexed element in the array. Either the applicationArrayElement or implementationArrayElement reference shall be used.

    [constr_5471] Existence of SenderRecArrayElementMapping.indexedArrayElement: For each SenderRecArrayElementMapping, the aggregation in the role indexedArrayElement shall exist at the time when the Ecu Extract is complete.

    [constr_5472] Existence of IndexedArrayElement.index: For each IndexedArrayElement, the attribute index shall exist at the time when the Ecu Extract is complete.

    [constr_3231] Usage of IndexedArrayElement.applicationArrayElement: IndexedArrayElement.applicationArrayElement shall only be used if the referenced context element (VariableDataPrototype that is referenced by the SenderReceiverToSignalGroupMapping.dataElement) is typed by an ApplicationDataType.

    [constr_3245] Usage of IndexedArrayElement.implementationArrayElement: IndexedArrayElement.implementationArrayElement shall only be used if the referenced context element (VariableDataPrototype that is referenced by the SenderReceiverToSignalGroupMapping.dataElement) is typed by an ImplementationDataType.
    """

    # IndexedArrayElement method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 5.32, p.237
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getApplicationArrayElementRef        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setApplicationArrayElementRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getImplementationArrayElementRef     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setImplementationArrayElementRef     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIndex                             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIndex                             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Reference to an ApplicationArrayElement in an array.
        self.applicationArrayElementRef: Optional[RefType] = None

        # Reference to an ImplementationDataTypeElement in an array.
        self.implementationArrayElementRef: Optional[RefType] = None

        # Position of an element in an array. Starting position is 0.
        self.index: Optional[Integer] = None

    def getApplicationArrayElementRef(self) -> Optional[RefType]:
        """
        Reference to an ApplicationArrayElement in an array.
        """
        return self.applicationArrayElementRef

    def setApplicationArrayElementRef(self, value: Optional[RefType]) -> IndexedArrayElement:
        """
        Reference to an ApplicationArrayElement in an array.
        A None value is a no-op and does not overwrite an existing applicationArrayElementRef.
        """
        if value is not None:
            self.applicationArrayElementRef = value
        return self

    def getImplementationArrayElementRef(self) -> Optional[RefType]:
        """
        Reference to an ImplementationDataTypeElement in an array.
        """
        return self.implementationArrayElementRef

    def setImplementationArrayElementRef(self, value: Optional[RefType]) -> IndexedArrayElement:
        """
        Reference to an ImplementationDataTypeElement in an array.
        A None value is a no-op and does not overwrite an existing implementationArrayElementRef.
        """
        if value is not None:
            self.implementationArrayElementRef = value
        return self

    def getIndex(self) -> Optional[Integer]:
        """
        Position of an element in an array. Starting position is 0.
        """
        return self.index

    def setIndex(self, value: Optional[Integer]) -> IndexedArrayElement:
        """
        Position of an element in an array. Starting position is 0.
        A None value is a no-op and does not overwrite an existing index.
        """
        if value is not None:
            self.index = value
        return self


class SenderRecArrayElementMapping(ARObject):
    """
    The SenderRecArrayElement may be a primitive one or a composite one. If the element is primitive, it will be mapped to the SystemSignal (multiplicity 1). If the VariableDataPrototype that is referenced by Sender ReceiverToSignalGroupMapping is typed by an ApplicationDataType the reference to the Application ArrayElement shall be used. If the VariableDataPrototype is typed by the ImplementationDataType the reference to the ImplementationArrayElement shall be used. If the element is composite, there will be no mapping to the SystemSignal (multiplicity 0). In this case the ArrayElementMapping element will aggregate the TypeMapping element. In that way also the composite datatypes can be mapped to SystemSignals. Regardless whether composite or primitive array element is mapped the indexed element always needs to be specified.
    """

    # SenderRecArrayElementMapping method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 5.31, p.237
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getComplexTypeMapping     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setComplexTypeMapping     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIndexedArrayElement    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIndexedArrayElement    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSystemSignalRef        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSystemSignalRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This aggregation will be used if the element is composite.
        self.complexTypeMapping: Optional[SenderRecCompositeTypeMapping] = None

        # Reference to an indexed array element in the context of the dataElement or in the context of a composite element.
        self.indexedArrayElement: Optional[IndexedArrayElement] = None

        # Reference to the system signal used to carry the primitive ApplicationArrayElement.
        self.systemSignalRef: Optional[RefType] = None

    def getComplexTypeMapping(self) -> Optional[SenderRecCompositeTypeMapping]:
        """
        This aggregation will be used if the element is composite.
        """
        return self.complexTypeMapping

    def setComplexTypeMapping(self, value: Optional[SenderRecCompositeTypeMapping]) -> SenderRecArrayElementMapping:
        """
        This aggregation will be used if the element is composite.
        A None value is a no-op and does not overwrite an existing complexTypeMapping.
        """
        if value is not None:
            self.complexTypeMapping = value
        return self

    def getIndexedArrayElement(self) -> Optional[IndexedArrayElement]:
        """
        Reference to an indexed array element in the context of the dataElement or in the context of a composite element.
        """
        return self.indexedArrayElement

    def setIndexedArrayElement(self, value: Optional[IndexedArrayElement]) -> SenderRecArrayElementMapping:
        """
        Reference to an indexed array element in the context of the dataElement or in the context of a composite element.
        A None value is a no-op and does not overwrite an existing indexedArrayElement.
        """
        if value is not None:
            self.indexedArrayElement = value
        return self

    def getSystemSignalRef(self) -> Optional[RefType]:
        """
        Reference to the system signal used to carry the primitive ApplicationArrayElement.
        """
        return self.systemSignalRef

    def setSystemSignalRef(self, value: Optional[RefType]) -> SenderRecArrayElementMapping:
        """
        Reference to the system signal used to carry the primitive ApplicationArrayElement.
        A None value is a no-op and does not overwrite an existing systemSignalRef.
        """
        if value is not None:
            self.systemSignalRef = value
        return self


class SenderRecArrayTypeMapping(SenderRecCompositeTypeMapping):
    """If the ApplicationCompositeDataType is an Array, the "ArrayTypeMapping" will be used."""

    # SenderRecArrayTypeMapping method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 5.28, p.235
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getArrayElementMappings              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addArrayElementMapping               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSenderToSignalTextTableMapping    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSenderToSignalTextTableMapping    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSignalToReceiverTextTableMapping  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSignalToReceiverTextTableMapping  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Each ApplicationArrayElement shall be mapped on a SystemSignal.
        self.arrayElementMappings: List[SenderRecArrayElementMapping] = []

        # This mapping allows for the text-table translation between the sending DataPrototype that is defined in the PortPrototype and the physicalProps defined for the SystemSignal.
        self.senderToSignalTextTableMapping: Optional[TextTableMapping] = None

        # This mapping allows for the text-table translation between the physicalProps defined for the SystemSignal and a receiving DataPrototype that is defined in the PortPrototype.
        self.signalToReceiverTextTableMapping: Optional[TextTableMapping] = None

    def getArrayElementMappings(self) -> List[SenderRecArrayElementMapping]:
        """
        Each ApplicationArrayElement shall be mapped on a SystemSignal.
        """
        return self.arrayElementMappings

    def addArrayElementMapping(self, value: Optional[SenderRecArrayElementMapping]) -> SenderRecArrayTypeMapping:
        """
        Each ApplicationArrayElement shall be mapped on a SystemSignal.
        A None value is a no-op and does not extend the arrayElementMappings list.
        """
        if value is not None:
            self.arrayElementMappings.append(value)
        return self

    def getSenderToSignalTextTableMapping(self) -> Optional[TextTableMapping]:
        """
        This mapping allows for the text-table translation between the sending DataPrototype that is defined in the PortPrototype and the physicalProps defined for the SystemSignal.
        """
        return self.senderToSignalTextTableMapping

    def setSenderToSignalTextTableMapping(self, value: Optional[TextTableMapping]) -> SenderRecArrayTypeMapping:
        """
        This mapping allows for the text-table translation between the sending DataPrototype that is defined in the PortPrototype and the physicalProps defined for the SystemSignal.
        A None value is a no-op and does not overwrite an existing senderToSignalTextTableMapping.
        """
        if value is not None:
            self.senderToSignalTextTableMapping = value
        return self

    def getSignalToReceiverTextTableMapping(self) -> Optional[TextTableMapping]:
        """
        This mapping allows for the text-table translation between the physicalProps defined for the SystemSignal and a receiving DataPrototype that is defined in the PortPrototype.
        """
        return self.signalToReceiverTextTableMapping

    def setSignalToReceiverTextTableMapping(self, value: Optional[TextTableMapping]) -> SenderRecArrayTypeMapping:
        """
        This mapping allows for the text-table translation between the physicalProps defined for the SystemSignal and a receiving DataPrototype that is defined in the PortPrototype.
        A None value is a no-op and does not overwrite an existing signalToReceiverTextTableMapping.
        """
        if value is not None:
            self.signalToReceiverTextTableMapping = value
        return self


class SenderReceiverToSignalGroupMapping(DataMapping):
    """
    Mapping of a sender receiver communication data element with a composite datatype to a signal group.

    [constr_5468] Existence of SenderReceiverToSignalGroupMapping.dataElement: For each SenderReceiverToSignalGroupMapping, the reference to VariableDataPrototype in the role dataElement shall exist at the time when the Ecu Extract is complete.

    [constr_5469] Existence of SenderReceiverToSignalGroupMapping.signalGroup: For each SenderReceiverToSignalGroupMapping, the reference to SystemSignalGroup in the role signalGroup shall exist at the time when the Ecu Extract is complete.

    [constr_5470] Existence of SenderReceiverToSignalGroupMapping.typeMapping: For each SenderReceiverToSignalGroupMapping, the aggregation of SenderRecCompositeTypeMapping in the role typeMapping shall exist at the time when the Ecu Extract is complete.
    """

    # SenderReceiverToSignalGroupMapping method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 5.26, p.234
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDataElementIRef  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDataElementIRef  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSignalGroupRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSignalGroupRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTypeMapping      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTypeMapping      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Reference to a data element with a composite datatype which is mapped to a signal group. InstanceRef implemented by: VariableDataPrototypeInSystemInstanceRef
        self.dataElementIRef: Optional[VariableDataPrototypeInSystemInstanceRef] = None

        # Reference to the signal group, which contain all primitive datatypes of the composite type
        self.signalGroupRef: Optional[RefType] = None

        # The CompositeTypeMapping maps the ApplicationArrayElements and ApplicationRecordElements to Signals of the SignalGroup.
        self.typeMapping: Optional[SenderRecCompositeTypeMapping] = None

    def getDataElementIRef(self) -> Optional[VariableDataPrototypeInSystemInstanceRef]:
        """
        Reference to a data element with a composite datatype which is mapped to a signal group. InstanceRef implemented by: VariableDataPrototypeInSystemInstanceRef
        """
        return self.dataElementIRef

    def setDataElementIRef(self, value: Optional[VariableDataPrototypeInSystemInstanceRef]) -> SenderReceiverToSignalGroupMapping:
        """
        Reference to a data element with a composite datatype which is mapped to a signal group. InstanceRef implemented by: VariableDataPrototypeInSystemInstanceRef
        A None value is a no-op and does not overwrite an existing dataElementIRef.
        """
        if value is not None:
            self.dataElementIRef = value
        return self

    def getSignalGroupRef(self) -> Optional[RefType]:
        """
        Reference to the signal group, which contain all primitive datatypes of the composite type
        """
        return self.signalGroupRef

    def setSignalGroupRef(self, value: Optional[RefType]) -> SenderReceiverToSignalGroupMapping:
        """
        Reference to the signal group, which contain all primitive datatypes of the composite type
        A None value is a no-op and does not overwrite an existing signalGroupRef.
        """
        if value is not None:
            self.signalGroupRef = value
        return self

    def getTypeMapping(self) -> Optional[SenderRecCompositeTypeMapping]:
        """
        The CompositeTypeMapping maps the ApplicationArrayElements and ApplicationRecordElements to Signals of the SignalGroup.
        """
        return self.typeMapping

    def setTypeMapping(self, value: Optional[SenderRecCompositeTypeMapping]) -> SenderReceiverToSignalGroupMapping:
        """
        The CompositeTypeMapping maps the ApplicationArrayElements and ApplicationRecordElements to Signals of the SignalGroup.
        A None value is a no-op and does not overwrite an existing typeMapping.
        """
        if value is not None:
            self.typeMapping = value
        return self


class DataTypePolicyEnum(AREnum):
    """
    This class lists the supported DataTypePolicies.
    """

    # DataTypePolicyEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 6.8, p.322
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on the consuming attribute
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # This literal indicates that this ISignal is used to transport a message as part of a service for Dds. Tags: atp.EnumerationLiteralIndex=6 atp.Status=candidate
    DDS_SERVICE = "DDS-SERVICE"

    # This literal indicates that this ISignal is used to transport a signal based signal for Dds. Tags: atp.EnumerationLiteralIndex=5 atp.Status=candidate
    DDS_SIGNAL = "DDS-SIGNAL"

    # In case the System Description doesn't use a complete Software Component Description (VFB View) this value can be chosen. This supports the inclusion of legacy signals. The aggregation of SwDataDefProps shall be used to configure the "ComSignalDataInvalidValue" and the Data Semantics. Tags: atp.EnumerationLiteralIndex=0
    LEGACY = "LEGACY"

    # Ignore any networkRepresentationProps of this ISignal and use the networkRepresentation from the ComSpec. Please note that the usage does not imply the existence of the SwDataDefProps in the role networkRepresentation aggregated by the SenderComSpec or ReceiverComSpec if an ImplementationDataType is defined. Tags: atp.EnumerationLiteralIndex=1
    NETWORK_REPRESENTATION_FROM_COM_SPEC = "NETWORK-REPRESENTATION-FROM-COM-SPEC"

    # If this value is chosen the requirements specified in the ComSpec (networkRepresentationFromComSpec) are not fullfilled by the aggregated SwDataDefProps. In this case the networkRepresentation is specified by the aggregated swDataDefProps. Tags: atp.EnumerationLiteralIndex=2
    OVERRIDE = "OVERRIDE"

    # This literal indicates that a transformer chain shall be used to communicate the ISignal as UINT8_N over the bus. Tags: atp.EnumerationLiteralIndex=4
    TRANSFORMING_I_SIGNAL = "TRANSFORMING-I-SIGNAL"

    def __init__(self):
        super().__init__(
            (
                DataTypePolicyEnum.DDS_SERVICE,
                DataTypePolicyEnum.DDS_SIGNAL,
                DataTypePolicyEnum.LEGACY,
                DataTypePolicyEnum.NETWORK_REPRESENTATION_FROM_COM_SPEC,
                DataTypePolicyEnum.OVERRIDE,
                DataTypePolicyEnum.TRANSFORMING_I_SIGNAL,
            )
        )


class ClientServerToSignalMapping(DataMapping):
    """
    This element maps the ClientServerOperation to call- and return-SystemSignals.
    """

    # ClientServerToSignalMapping method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 5.33, p.242
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCallSignalRef                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCallSignalRef                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getClientServerOperationIRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setClientServerOperationIRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getReturnSignalRef              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setReturnSignalRef              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Reference to the callSignal to which the IN and INOUT ArgumentDataPrototypes are mapped.
        self.callSignalRef: Optional[RefType] = None

        # Reference to a ClientServerOperation, which is mapped to a call SystemSignal and a return SystemSignal. InstanceRef implemented by: OperationInSystem InstanceRef
        self.clientServerOperationIRef: Optional[OperationInSystemInstanceRef] = None

        # Reference to the returnSignal to which the OUT and INOUT ArgumentDataPrototypes are mapped.
        self.returnSignalRef: Optional[RefType] = None

    def getCallSignalRef(self) -> Optional[RefType]:
        """
        Reference to the callSignal to which the IN and INOUT ArgumentDataPrototypes are mapped.
        """
        return self.callSignalRef

    def setCallSignalRef(self, value: Optional[RefType]) -> ClientServerToSignalMapping:
        """
        Reference to the callSignal to which the IN and INOUT ArgumentDataPrototypes are mapped.
        A None value is a no-op and does not overwrite an existing callSignalRef.
        """
        if value is not None:
            self.callSignalRef = value
        return self

    def getClientServerOperationIRef(self) -> Optional[OperationInSystemInstanceRef]:
        """
        Reference to a ClientServerOperation, which is mapped to a call SystemSignal and a return SystemSignal. InstanceRef implemented by: OperationInSystem InstanceRef
        """
        return self.clientServerOperationIRef

    def setClientServerOperationIRef(self, value: Optional[OperationInSystemInstanceRef]) -> ClientServerToSignalMapping:
        """
        Reference to a ClientServerOperation, which is mapped to a call SystemSignal and a return SystemSignal. InstanceRef implemented by: OperationInSystem InstanceRef
        A None value is a no-op and does not overwrite an existing clientServerOperationIRef.
        """
        if value is not None:
            self.clientServerOperationIRef = value
        return self

    def getReturnSignalRef(self) -> Optional[RefType]:
        """
        Reference to the returnSignal to which the OUT and INOUT ArgumentDataPrototypes are mapped.
        """
        return self.returnSignalRef

    def setReturnSignalRef(self, value: Optional[RefType]) -> ClientServerToSignalMapping:
        """
        Reference to the returnSignal to which the OUT and INOUT ArgumentDataPrototypes are mapped.
        A None value is a no-op and does not overwrite an existing returnSignalRef.
        """
        if value is not None:
            self.returnSignalRef = value
        return self


class SenderReceiverCompositeElementToSignalMapping(DataMapping):
    """
    Mapping of an Variable Data Prototype which is aggregated within a composite datatype to a System Signal (only one element of the composite data type is mapped).
    """

    # SenderReceiverCompositeElementToSignalMapping method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 5.34, p.247
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDataElementIRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDataElementIRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSystemSignalRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSystemSignalRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTypeMapping        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTypeMapping        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Reference to a data element with a composite datatype from which one element is mapped to a SystemSignal. InstanceRef implemented by: VariableDataPrototypeIn SystemInstanceRef
        self.dataElementIRef: Optional[VariableDataPrototypeInSystemInstanceRef] = None

        # Reference to the SystemSignal to which one primitive of the composite type is mapped.
        self.systemSignalRef: Optional[RefType] = None

        # The CompositeTypeMapping maps one VariableData Prototype of the composite data type to a SystemSignal.
        self.typeMapping: Optional[SenderRecCompositeTypeMapping] = None

    def getDataElementIRef(self) -> Optional[VariableDataPrototypeInSystemInstanceRef]:
        """
        Reference to a data element with a composite datatype from which one element is mapped to a SystemSignal. InstanceRef implemented by: VariableDataPrototypeIn SystemInstanceRef
        """
        return self.dataElementIRef

    def setDataElementIRef(self, value: Optional[VariableDataPrototypeInSystemInstanceRef]) -> SenderReceiverCompositeElementToSignalMapping:
        """
        Reference to a data element with a composite datatype from which one element is mapped to a SystemSignal. InstanceRef implemented by: VariableDataPrototypeIn SystemInstanceRef
        A None value is a no-op and does not overwrite an existing dataElementIRef.
        """
        if value is not None:
            self.dataElementIRef = value
        return self

    def getSystemSignalRef(self) -> Optional[RefType]:
        """
        Reference to the SystemSignal to which one primitive of the composite type is mapped.
        """
        return self.systemSignalRef

    def setSystemSignalRef(self, value: Optional[RefType]) -> SenderReceiverCompositeElementToSignalMapping:
        """
        Reference to the SystemSignal to which one primitive of the composite type is mapped.
        A None value is a no-op and does not overwrite an existing systemSignalRef.
        """
        if value is not None:
            self.systemSignalRef = value
        return self

    def getTypeMapping(self) -> Optional[SenderRecCompositeTypeMapping]:
        """
        The CompositeTypeMapping maps one VariableData Prototype of the composite data type to a SystemSignal.
        """
        return self.typeMapping

    def setTypeMapping(self, value: Optional[SenderRecCompositeTypeMapping]) -> SenderReceiverCompositeElementToSignalMapping:
        """
        The CompositeTypeMapping maps one VariableData Prototype of the composite data type to a SystemSignal.
        A None value is a no-op and does not overwrite an existing typeMapping.
        """
        if value is not None:
            self.typeMapping = value
        return self


class EmptySignalMapping(ARObject):
    """
    If no actual data is configured for a client server communication the element EmptySignalMapping shall be used. An EmptySignalMapping shall only reference a SystemSignal that is referenced by an ISignal with length equal to zero. In this case there shall be an "update-bit" configured. The EmptySignal can be mapped to the response group or to request group.
    """

    # EmptySignalMapping method parity checklist:
    # Spec: R4.1.3/AUTOSAR_TPS_SystemTemplate.pdf, Table 5.25, p.136 (R4.1.3)
    # Spec verified: R4.1.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3
    # [x] getSystemSignal [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setSystemSignal [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3

    def __init__(self):
        super().__init__()

        # Reference to a SystemSignal with "signalLength" = 0 and an UpdateBit.
        self.systemSignal: Optional[RefType] = None

    def getSystemSignal(self) -> Optional[RefType]:
        """
        Reference to a SystemSignal with "signalLength" = 0 and an UpdateBit.
        """
        return self.systemSignal

    def setSystemSignal(self, value: Optional[RefType]) -> EmptySignalMapping:
        """
        Reference to a SystemSignal with "signalLength" = 0 and an UpdateBit.
        A None value is a no-op and does not overwrite an existing systemSignal.
        """
        if value is not None:
            self.systemSignal = value
        return self


class SequenceCounterMapping(ARObject):
    """
    The purpose of sequence counters is to map a response to the correct request of a known client. The SequenceCounter is mapped to the requestGroup and to the responseGroup.
    """

    # SequenceCounterMapping method parity checklist:
    # Spec: R4.1.3/AUTOSAR_TPS_SystemTemplate.pdf, Table 5.23, p.135 (R4.1.3)
    # Spec verified: R4.1.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3
    # [x] getSystemSignal [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setSystemSignal [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3

    def __init__(self):
        super().__init__()

        # Reference to the SystemSignal with the SequenceCounter.
        self.systemSignal: Optional[RefType] = None

    def getSystemSignal(self) -> Optional[RefType]:
        """
        Reference to the SystemSignal with the SequenceCounter.
        """
        return self.systemSignal

    def setSystemSignal(self, value: Optional[RefType]) -> SequenceCounterMapping:
        """
        Reference to the SystemSignal with the SequenceCounter.
        A None value is a no-op and does not overwrite an existing systemSignal.
        """
        if value is not None:
            self.systemSignal = value
        return self


class ClientServerToSignalGroupMapping(DataMapping):
    """
    This mapping is deprecated and will be removed in future. It is replaced by the ClientServerToSignalMapping. Old description: Mapping of client server operation arguments to signals of a signal group. Arguments with a primitive datatype will be mapped via the "ClientServerPrimitiveTypeMapping" element. Arguments with composite datatypes will be mapped via the "CompositeTypeMapping" element. Tags: atp.Status=obsolete
    """

    # ClientServerToSignalGroupMapping method parity checklist:
    # Spec: R4.1.3/AUTOSAR_TPS_SystemTemplate.pdf, Table 5.21, p.133 (R4.1.3)
    # Spec verified: R4.1.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3
    # [x] getApplicationError      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setApplicationError      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getClientID              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setClientID              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] addCompositeTypeMapping  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getCompositeTypeMappings [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] getEmptySignal           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setEmptySignal           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getMappedOperationIRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setMappedOperationIRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] addPrimitiveTypeMapping  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getPrimitiveTypeMappings [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] getRequestGroupRef       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setRequestGroupRef       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getResponseGroupRef      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setResponseGroupRef      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getSequenceCounter       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setSequenceCounter       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3

    def __init__(self):
        super().__init__()

        # In client server communication, the server may return any value within the application error range.
        self.applicationError: Optional[ApplicationErrorMapping] = None

        # In case of a server on one ECU with multiple clients on other ECUs, the client server communication shall use different unique COM signals and signal groups for each client to allow the identification of the client associated with each system signal.
        self.clientID: Optional[ClientIdMapping] = None

        # Mapping of arguments with composite datatypes.
        self.compositeTypeMappings: List[ClientServerCompositeTypeMapping] = []

        # An emptySignal is created if no actual data is configured for a client-server communication, but if the RTE shall send a SignalGroup to initiate the communication. An EmptySignalMapping shall only reference a SystemSignal that is referenced by an ISignal with length equal to zero.
        self.emptySignal: Optional[EmptySignalMapping] = None

        # Reference to a Operation, which is mapped to a signal group.
        self.mappedOperationIRef: Optional[OperationInSystemInstanceRef] = None

        # Mapping of an argument with a primitive datatype to a signal.
        self.primitiveTypeMappings: List[ClientServerPrimitiveTypeMapping] = []

        # Reference to the signal group which contains the references to request signals used to transport the IN and INOUT arguments of the operation.
        self.requestGroupRef: Optional[RefType] = None

        # Reference to the signal group which contains the references to response signals used to transport the OUT and INOUT arguments of the operation.
        self.responseGroupRef: Optional[RefType] = None

        # The purpose of sequence counters is to map a response to the correct request of a known client.
        self.sequenceCounter: Optional[SequenceCounterMapping] = None

    def getApplicationError(self) -> Optional[ApplicationErrorMapping]:
        """
        In client server communication, the server may return any value within the application error range.
        """
        return self.applicationError

    def setApplicationError(self, value: Optional[ApplicationErrorMapping]) -> ClientServerToSignalGroupMapping:
        """
        In client server communication, the server may return any value within the application error range.
        A None value is a no-op and does not overwrite an existing applicationError.
        """
        if value is not None:
            self.applicationError = value
        return self

    def getClientID(self) -> Optional[ClientIdMapping]:
        """
        In case of a server on one ECU with multiple clients on other ECUs, the client server communication shall use different unique COM signals and signal groups for each client to allow the identification of the client associated with each system signal.
        """
        return self.clientID

    def setClientID(self, value: Optional[ClientIdMapping]) -> ClientServerToSignalGroupMapping:
        """
        In case of a server on one ECU with multiple clients on other ECUs, the client server communication shall use different unique COM signals and signal groups for each client to allow the identification of the client associated with each system signal.
        A None value is a no-op and does not overwrite an existing clientID.
        """
        if value is not None:
            self.clientID = value
        return self

    def addCompositeTypeMapping(self, value: Optional[ClientServerCompositeTypeMapping]) -> ClientServerToSignalGroupMapping:
        """
        Mapping of arguments with composite datatypes.
        A None value is a no-op and does not extend the compositeTypeMappings list.
        """
        if value is not None:
            self.compositeTypeMappings.append(value)
        return self

    def getCompositeTypeMappings(self) -> List[ClientServerCompositeTypeMapping]:
        """
        Mapping of arguments with composite datatypes.
        """
        return self.compositeTypeMappings

    def getEmptySignal(self) -> Optional[EmptySignalMapping]:
        """
        An emptySignal is created if no actual data is configured for a client-server communication, but if the RTE shall send a SignalGroup to initiate the communication. An EmptySignalMapping shall only reference a SystemSignal that is referenced by an ISignal with length equal to zero.
        """
        return self.emptySignal

    def setEmptySignal(self, value: Optional[EmptySignalMapping]) -> ClientServerToSignalGroupMapping:
        """
        An emptySignal is created if no actual data is configured for a client-server communication, but if the RTE shall send a SignalGroup to initiate the communication. An EmptySignalMapping shall only reference a SystemSignal that is referenced by an ISignal with length equal to zero.
        A None value is a no-op and does not overwrite an existing emptySignal.
        """
        if value is not None:
            self.emptySignal = value
        return self

    def getMappedOperationIRef(self) -> Optional[OperationInSystemInstanceRef]:
        """
        Reference to a Operation, which is mapped to a signal group.
        """
        return self.mappedOperationIRef

    def setMappedOperationIRef(self, value: Optional[OperationInSystemInstanceRef]) -> ClientServerToSignalGroupMapping:
        """
        Reference to a Operation, which is mapped to a signal group.
        A None value is a no-op and does not overwrite an existing mappedOperationIRef.
        """
        if value is not None:
            self.mappedOperationIRef = value
        return self

    def addPrimitiveTypeMapping(self, value: Optional[ClientServerPrimitiveTypeMapping]) -> ClientServerToSignalGroupMapping:
        """
        Mapping of an argument with a primitive datatype to a signal.
        A None value is a no-op and does not extend the primitiveTypeMappings list.
        """
        if value is not None:
            self.primitiveTypeMappings.append(value)
        return self

    def getPrimitiveTypeMappings(self) -> List[ClientServerPrimitiveTypeMapping]:
        """
        Mapping of an argument with a primitive datatype to a signal.
        """
        return self.primitiveTypeMappings

    def getRequestGroupRef(self) -> Optional[RefType]:
        """
        Reference to the signal group which contains the references to request signals used to transport the IN and INOUT arguments of the operation.
        """
        return self.requestGroupRef

    def setRequestGroupRef(self, value: Optional[RefType]) -> ClientServerToSignalGroupMapping:
        """
        Reference to the signal group which contains the references to request signals used to transport the IN and INOUT arguments of the operation.
        A None value is a no-op and does not overwrite an existing requestGroupRef.
        """
        if value is not None:
            self.requestGroupRef = value
        return self

    def getResponseGroupRef(self) -> Optional[RefType]:
        """
        Reference to the signal group which contains the references to response signals used to transport the OUT and INOUT arguments of the operation.
        """
        return self.responseGroupRef

    def setResponseGroupRef(self, value: Optional[RefType]) -> ClientServerToSignalGroupMapping:
        """
        Reference to the signal group which contains the references to response signals used to transport the OUT and INOUT arguments of the operation.
        A None value is a no-op and does not overwrite an existing responseGroupRef.
        """
        if value is not None:
            self.responseGroupRef = value
        return self

    def getSequenceCounter(self) -> Optional[SequenceCounterMapping]:
        """
        The purpose of sequence counters is to map a response to the correct request of a known client.
        """
        return self.sequenceCounter

    def setSequenceCounter(self, value: Optional[SequenceCounterMapping]) -> ClientServerToSignalGroupMapping:
        """
        The purpose of sequence counters is to map a response to the correct request of a known client.
        A None value is a no-op and does not overwrite an existing sequenceCounter.
        """
        if value is not None:
            self.sequenceCounter = value
        return self


class ClientIdMapping(ARObject):
    """
    In case of a server on one ECU with multiple clients on other ECUs, the client server communication shall use different unique COM signals and signal groups for each client to allow the identification of the client associated with each system signal. The ClientId is mapped to the requestGroup and to the responseGroup.
    """

    # ClientIdMapping method parity checklist:
    # Spec: R4.1.3/AUTOSAR_TPS_SystemTemplate.pdf, Table 5.22, p.135 (R4.1.3)
    # Spec verified: R4.1.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__         [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3
    # [x] getSystemSignal  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setSystemSignal  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3

    def __init__(self):
        super().__init__()

        # Reference to the SystemSignal with the ClientID.
        self.systemSignal: Optional[RefType] = None

    def getSystemSignal(self) -> Optional[RefType]:
        """
        Reference to the SystemSignal with the ClientID.
        """
        return self.systemSignal

    def setSystemSignal(self, value: Optional[RefType]) -> ClientIdMapping:
        """
        Reference to the SystemSignal with the ClientID.
        A None value is a no-op and does not overwrite an existing systemSignal.
        """
        if value is not None:
            self.systemSignal = value
        return self


class TriggerToSignalMapping(DataMapping):
    """
    This meta-class represents the ability to map a trigger to a SystemSignal of size 0. The Trigger does not transport any other information than its existence, therefore the limitation in terms of signal length.

    [constr_5477] Existence of TriggerToSignalMapping.systemSignal: For each TriggerToSignalMapping, the reference to SystemSignal in the role systemSignal shall exist at the time when the Ecu Extract is complete.

    [constr_5478] Existence of TriggerToSignalMapping.trigger: For each TriggerToSignalMapping, the reference to Trigger in the role trigger shall exist at the time when the Ecu Extract is complete.
    """

    # TriggerToSignalMapping method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 5.35, p.250
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getSystemSignalRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSystemSignalRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTriggerIRef        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTriggerIRef        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This is the SystemSignal taken to transport the Trigger over the network. Tags: xml.sequenceOffset=20
        self.systemSignalRef: Optional[RefType] = None

        # This represents the Trigger that shall be used to trigger RunnableEntities deployed to a remote ECU. Tags: xml.sequenceOffset=10 InstanceRef implemented by: TriggerInSystemInstanceRef
        self.triggerIRef: Optional[TriggerInSystemInstanceRef] = None

    def getSystemSignalRef(self) -> Optional[RefType]:
        """
        This is the SystemSignal taken to transport the Trigger over the network. Tags: xml.sequenceOffset=20
        """
        return self.systemSignalRef

    def setSystemSignalRef(self, value: Optional[RefType]) -> TriggerToSignalMapping:
        """
        This is the SystemSignal taken to transport the Trigger over the network. Tags: xml.sequenceOffset=20

        A None value is a no-op and does not overwrite an existing systemSignalRef.
        """
        if value is not None:
            self.systemSignalRef = value
        return self

    def getTriggerIRef(self) -> Optional[TriggerInSystemInstanceRef]:
        """
        This represents the Trigger that shall be used to trigger RunnableEntities deployed to a remote ECU. Tags: xml.sequenceOffset=10 InstanceRef implemented by: TriggerInSystemInstanceRef
        """
        return self.triggerIRef

    def setTriggerIRef(self, value: Optional[TriggerInSystemInstanceRef]) -> TriggerToSignalMapping:
        """
        This represents the Trigger that shall be used to trigger RunnableEntities deployed to a remote ECU. Tags: xml.sequenceOffset=10 InstanceRef implemented by: TriggerInSystemInstanceRef

        A None value is a no-op and does not overwrite an existing triggerIRef.
        """
        if value is not None:
            self.triggerIRef = value
        return self


class ApplicationErrorMapping(ARObject):
    """
    In client server communication, the server may return any value within the application error range. The ApplicationError is mapped to the responseGroup.
    """

    # ApplicationErrorMapping method parity checklist:
    # Spec: R4.1.3/AUTOSAR_TPS_SystemTemplate.pdf, Table 5.24, p.135 (R4.1.3)
    # Spec verified: R4.1.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__         [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3
    # [x] getSystemSignal  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setSystemSignal  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3

    def __init__(self):
        super().__init__()

        # Reference to the SystemSignal with the ApplicationError.
        self.systemSignal: Optional[RefType] = None

    def getSystemSignal(self) -> Optional[RefType]:
        """
        Reference to the SystemSignal with the ApplicationError.
        """
        return self.systemSignal

    def setSystemSignal(self, value: Optional[RefType]) -> ApplicationErrorMapping:
        """
        Reference to the SystemSignal with the ApplicationError.
        A None value is a no-op and does not overwrite an existing systemSignal.
        """
        if value is not None:
            self.systemSignal = value
        return self


class ClientServerPrimitiveTypeMapping(ARObject):
    """
    Mapping of an argument with a primitive datatype to a signal.
    """

    # ClientServerPrimitiveTypeMapping method parity checklist:
    # Spec: R4.1.3/AUTOSAR_TPS_SystemTemplate.pdf, Table 5.26, p.136 (R4.1.3)
    # Spec verified: R4.1.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3
    # [x] getArgument     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setArgument     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getSystemSignal [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setSystemSignal [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3

    def __init__(self):
        super().__init__()

        # Reference to an argument in the context of the mappedOperation.
        self.argument: Optional[RefType] = None

        # Reference to the system signal used to carry the argument
        self.systemSignal: Optional[RefType] = None

    def getArgument(self) -> Optional[RefType]:
        """
        Reference to an argument in the context of the mappedOperation.
        """
        return self.argument

    def setArgument(self, value: Optional[RefType]) -> ClientServerPrimitiveTypeMapping:
        """
        Reference to an argument in the context of the mappedOperation.
        A None value is a no-op and does not overwrite an existing argument.
        """
        if value is not None:
            self.argument = value
        return self

    def getSystemSignal(self) -> Optional[RefType]:
        """
        Reference to the system signal used to carry the argument
        """
        return self.systemSignal

    def setSystemSignal(self, value: Optional[RefType]) -> ClientServerPrimitiveTypeMapping:
        """
        Reference to the system signal used to carry the argument
        A None value is a no-op and does not overwrite an existing systemSignal.
        """
        if value is not None:
            self.systemSignal = value
        return self


class ClientServerCompositeTypeMapping(ARObject, ABC):
    """
    Two mappings exist for the composite data types: "ArrayTypeMapping" and "RecordTypeMapping". In both, a primitive datatype will be mapped to a system signal. But it is also possible to combine the arrays and the records, so that an "array" could be an element of a "record" and in the same manner a "record" could be an element of an "array". Nesting these data types is also possible. If an element of a composite data type is again a composite one, the "CompositeTypeMapping" element will be used one more time (aggregation between the ArrayElementMapping and CompositeTypeMapping or aggregation between the RecordElementMapping and CompositeTypeMapping).
    """

    # ClientServerCompositeTypeMapping method parity checklist:
    # Spec: R4.1.3/AUTOSAR_TPS_SystemTemplate.pdf, Table 5.27, p.136 (R4.1.3)
    # Spec verified: R4.1.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3
    # [x] getArgument [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setArgument [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3

    def __init__(self):
        if type(self) is ClientServerCompositeTypeMapping:
            raise TypeError("ClientServerCompositeTypeMapping is an abstract class.")

        super().__init__()

        # Reference to an argument in the context of the mappedOperation. Only ClientServerCompositeTypeMapping elements that are directly aggregated by the ClientServerToSignalGroupMapping shall contain this reference.
        self.argument: Optional[RefType] = None

    def getArgument(self) -> Optional[RefType]:
        """
        Reference to an argument in the context of the mappedOperation. Only ClientServerCompositeTypeMapping elements that are directly aggregated by the ClientServerToSignalGroupMapping shall contain this reference.
        """
        return self.argument

    def setArgument(self, value: Optional[RefType]) -> ClientServerCompositeTypeMapping:
        """
        Reference to an argument in the context of the mappedOperation. Only ClientServerCompositeTypeMapping elements that are directly aggregated by the ClientServerToSignalGroupMapping shall contain this reference.
        A None value is a no-op and does not overwrite an existing argument.
        """
        if value is not None:
            self.argument = value
        return self


class ClientServerArrayElementMapping(ARObject):
    """
    The ApplicationArrayElement may be a primitive one or a composite one. If the element is primitive, it will be mapped to the "SystemSignal" (multiplicity 1). If the ArgumentDataPrototype that is referenced by ClientServerCompositeTypeMapping is typed by an ApplicationDataType the reference to the ApplicationArrayElement shall be used. If the VariableDataPrototype is typed by the ImplementationDataType the reference to the ImplementationArrayElement shall be used. If the element is composite, there will be no mapping to the "SystemSignal" (multiplicity 0). In this case the "ArrayElementMapping" Element will aggregate the "TypeMapping" Element. In that way also the composite datatypes can be mapped to SystemSignals. Regardless whether composite or primitive array element is mapped the indexed array element always needs to be specified.
    """

    # ClientServerArrayElementMapping method parity checklist:
    # Spec: R4.1.3/AUTOSAR_TPS_SystemTemplate.pdf, Table 5.29, p.137 (R4.1.3)
    # Spec verified: R4.1.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3
    # [x] getComplexTypeMapping  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setComplexTypeMapping  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getIndexedArrayElement [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setIndexedArrayElement [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getSystemSignal        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setSystemSignal        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3

    def __init__(self):
        super().__init__()

        # This aggregation will be used if the element is composite.
        self.complexTypeMapping: Optional[ClientServerCompositeTypeMapping] = None

        # Reference to an indexed array element in the context of the mappedOperation or in the context of a composite element.
        self.indexedArrayElement: Optional[IndexedArrayElement] = None

        # Reference to the system signal used to carry the primitive ApplicationArrayElement.
        self.systemSignal: Optional[RefType] = None

    def getComplexTypeMapping(self) -> Optional[ClientServerCompositeTypeMapping]:
        """
        This aggregation will be used if the element is composite.
        """
        return self.complexTypeMapping

    def setComplexTypeMapping(self, value: Optional[ClientServerCompositeTypeMapping]) -> ClientServerArrayElementMapping:
        """
        This aggregation will be used if the element is composite.
        A None value is a no-op and does not overwrite an existing complexTypeMapping.
        """
        if value is not None:
            self.complexTypeMapping = value
        return self

    def getIndexedArrayElement(self) -> Optional[IndexedArrayElement]:
        """
        Reference to an indexed array element in the context of the mappedOperation or in the context of a composite element.
        """
        return self.indexedArrayElement

    def setIndexedArrayElement(self, value: Optional[IndexedArrayElement]) -> ClientServerArrayElementMapping:
        """
        Reference to an indexed array element in the context of the mappedOperation or in the context of a composite element.
        A None value is a no-op and does not overwrite an existing indexedArrayElement.
        """
        if value is not None:
            self.indexedArrayElement = value
        return self

    def getSystemSignal(self) -> Optional[RefType]:
        """
        Reference to the system signal used to carry the primitive ApplicationArrayElement.
        """
        return self.systemSignal

    def setSystemSignal(self, value: Optional[RefType]) -> ClientServerArrayElementMapping:
        """
        Reference to the system signal used to carry the primitive ApplicationArrayElement.
        A None value is a no-op and does not overwrite an existing systemSignal.
        """
        if value is not None:
            self.systemSignal = value
        return self


class ClientServerArrayTypeMapping(ClientServerCompositeTypeMapping):
    """
    If the ApplicationCompositeDataType is an Array, the "ArrayTypeMapping" will be used.
    """

    # ClientServerArrayTypeMapping method parity checklist:
    # Spec: R4.1.3/AUTOSAR_TPS_SystemTemplate.pdf, Table 5.28, p.137 (R4.1.3)
    # Spec verified: R4.1.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3
    # [x] addArrayElementMapping  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getArrayElementMappings [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3

    def __init__(self):
        super().__init__()

        # Each ApplicationArrayElement must be mapped on a SystemSignal.
        self.arrayElementMappings: List[ClientServerArrayElementMapping] = []

    def addArrayElementMapping(self, value: Optional[ClientServerArrayElementMapping]) -> ClientServerArrayTypeMapping:
        """
        Each ApplicationArrayElement must be mapped on a SystemSignal.
        A None value is a no-op and does not extend the arrayElementMappings list.
        """
        if value is not None:
            self.arrayElementMappings.append(value)
        return self

    def getArrayElementMappings(self) -> List[ClientServerArrayElementMapping]:
        """
        Each ApplicationArrayElement must be mapped on a SystemSignal.
        """
        return self.arrayElementMappings


class ClientServerRecordElementMapping(ARObject):
    """
    Mapping of a primitive record element to a SystemSignal. If the ArgumentDataPrototype that is referenced by ClientServerCompositeTypeMapping is typed by an ApplicationDataType the reference to the ApplicationRecordElement shall be used. If the VariableDataPrototype is typed by the ImplementationDataType the reference to the ImplementationRecordElement shall be used. If the element is composite, there will be no mapping (multiplicity 0). In this case the "RecordElementMapping" Element will aggregate the "TypeMapping" Element. In that way also the composite datatypes can be mapped to SystemSignals. Regardless whether composite or primitive record element is mapped the record element always needs to be specified.
    """

    # ClientServerRecordElementMapping method parity checklist:
    # Spec: R4.1.3/AUTOSAR_TPS_SystemTemplate.pdf, Table 5.32, p.139 (R4.1.3)
    # Spec verified: R4.1.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3
    # [x] getApplicationRecordElement [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setApplicationRecordElement [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getComplexTypeMapping       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setComplexTypeMapping       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getImplementationRecordElement [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setImplementationRecordElement [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getSystemSignal             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3
    # [x] setSystemSignal             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3

    def __init__(self):
        super().__init__()

        # Reference to a applicationRecordElement in the context of the mappedOperation or in the context of a composite element. This reference shall only be used if the ArgumentDataPrototype that is referenced by the ClientServerCompositeTypeMapping is typed by an ApplicationDataType.
        self.applicationRecordElement: Optional[RefType] = None

        # This aggregation will be used if the element is composite.
        self.complexTypeMapping: Optional[ClientServerCompositeTypeMapping] = None

        # Reference to a ImplementationRecordElement in the context of the mappedOperation or in the context of a composite element. This reference shall only be used if the ArgumentDataPrototype that is referenced by the ClientServerCompositeTypeMapping is typed by an ImplementationDataType.
        self.implementationRecordElement: Optional[RefType] = None

        # Reference to the system signal used to carry the primitive ApplicationRecordElement.
        self.systemSignal: Optional[RefType] = None

    def getApplicationRecordElement(self) -> Optional[RefType]:
        """
        Reference to a applicationRecordElement in the context of the mappedOperation or in the context of a composite element. This reference shall only be used if the ArgumentDataPrototype that is referenced by the ClientServerCompositeTypeMapping is typed by an ApplicationDataType.
        """
        return self.applicationRecordElement

    def setApplicationRecordElement(self, value: Optional[RefType]) -> ClientServerRecordElementMapping:
        """
        Reference to a applicationRecordElement in the context of the mappedOperation or in the context of a composite element. This reference shall only be used if the ArgumentDataPrototype that is referenced by the ClientServerCompositeTypeMapping is typed by an ApplicationDataType.
        A None value is a no-op and does not overwrite an existing applicationRecordElement.
        """
        if value is not None:
            self.applicationRecordElement = value
        return self

    def getComplexTypeMapping(self) -> Optional[ClientServerCompositeTypeMapping]:
        """
        This aggregation will be used if the element is composite.
        """
        return self.complexTypeMapping

    def setComplexTypeMapping(self, value: Optional[ClientServerCompositeTypeMapping]) -> ClientServerRecordElementMapping:
        """
        This aggregation will be used if the element is composite.
        A None value is a no-op and does not overwrite an existing complexTypeMapping.
        """
        if value is not None:
            self.complexTypeMapping = value
        return self

    def getImplementationRecordElement(self) -> Optional[RefType]:
        """
        Reference to a ImplementationRecordElement in the context of the mappedOperation or in the context of a composite element. This reference shall only be used if the ArgumentDataPrototype that is referenced by the ClientServerCompositeTypeMapping is typed by an ImplementationDataType.
        """
        return self.implementationRecordElement

    def setImplementationRecordElement(self, value: Optional[RefType]) -> ClientServerRecordElementMapping:
        """
        Reference to a ImplementationRecordElement in the context of the mappedOperation or in the context of a composite element. This reference shall only be used if the ArgumentDataPrototype that is referenced by the ClientServerCompositeTypeMapping is typed by an ImplementationDataType.
        A None value is a no-op and does not overwrite an existing implementationRecordElement.
        """
        if value is not None:
            self.implementationRecordElement = value
        return self

    def getSystemSignal(self) -> Optional[RefType]:
        """
        Reference to the system signal used to carry the primitive ApplicationRecordElement.
        """
        return self.systemSignal

    def setSystemSignal(self, value: Optional[RefType]) -> ClientServerRecordElementMapping:
        """
        Reference to the system signal used to carry the primitive ApplicationRecordElement.
        A None value is a no-op and does not overwrite an existing systemSignal.
        """
        if value is not None:
            self.systemSignal = value
        return self


class ClientServerRecordTypeMapping(ClientServerCompositeTypeMapping):
    """
    If the ApplicationCompositeDataType is a Record, the "RecordTypeMapping" will be used.
    """

    # ClientServerRecordTypeMapping method parity checklist:
    # Spec: R4.1.3/AUTOSAR_TPS_SystemTemplate.pdf, Table 5.30, p.138 (R4.1.3)
    # Spec verified: R4.1.3
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.1.3
    # [x] addRecordElementMapping   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.1.3
    # [x] getRecordElementMappings  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.1.3

    def __init__(self):
        super().__init__()

        # Each ApplicationRecordElement must be mapped on a SystemSignal.
        self.recordElementMappings: List[ClientServerRecordElementMapping] = []

    def addRecordElementMapping(self, value: Optional[ClientServerRecordElementMapping]) -> ClientServerRecordTypeMapping:
        """
        Each ApplicationRecordElement must be mapped on a SystemSignal.
        A None value is a no-op and does not extend the recordElementMappings list.
        """
        if value is not None:
            self.recordElementMappings.append(value)
        return self

    def getRecordElementMappings(self) -> List[ClientServerRecordElementMapping]:
        """
        Each ApplicationRecordElement must be mapped on a SystemSignal.
        """
        return self.recordElementMappings


class SerializationTechnology(ARElement):
    """
    Identifies the used serialization technology. The corresponding serialization plugin has to be provided on each affected ECU by the integrator. Tags: atp.Status=draft; atp.recommendedPackage=SerializationTechnologies
    """

    # SerializationTechnology method parity checklist:
    # Spec: R4.2.1/AUTOSAR_TPS_SystemTemplate.pdf, Table 6.143, p.292 (R4.2.1; no R23-11 table)
    # Spec verified: R4.2.1
    # Columns: impl / docstring / test / reader / writer / release
    # [x] __init__       [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.2.1
    # [x] getProtocol    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.2.1
    # [x] setProtocol    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.2.1
    # [x] getVersion     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R4.2.1
    # [x] setVersion     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.2.1

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Payload serialization technology.
        self.protocol: Optional[String] = None

        # Version of the used serialization technology.
        self.version: Optional[String] = None

    def getProtocol(self) -> Optional[String]:
        """
        Payload serialization technology.
        """
        return self.protocol

    def setProtocol(self, value: Optional[String]) -> SerializationTechnology:
        """
        Payload serialization technology.
        A None value is a no-op and does not overwrite an existing protocol.
        """
        if value is not None:
            self.protocol = value
        return self

    def getVersion(self) -> Optional[String]:
        """
        Version of the used serialization technology.
        """
        return self.version

    def setVersion(self, value: Optional[String]) -> SerializationTechnology:
        """
        Version of the used serialization technology.
        A None value is a no-op and does not overwrite an existing version.
        """
        if value is not None:
            self.version = value
        return self
