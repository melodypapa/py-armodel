"""AUTOSAR R19-11 writer."""

import xml.etree.ElementTree as ET
from typing import cast

from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import (
    MetaDataItem,
    MetaDataItemSet,
    SenderReceiverInterface,
)
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.DataMapping import ClientServerToSignalGroupMapping
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer import DataPrototypeTransformationProps
from armodel.writer.base.arxml_writer import ARXMLWriter
from armodel.writer.r4x.arxml_writer_r19_03 import ARXMLWriterR19_03


class ARXMLWriterR19_11(ARXMLWriterR19_03):
    """Writer for AUTOSAR R19-11."""

    def writeDataPrototypeTransformationProps(self, element: ET.Element, props: DataPrototypeTransformationProps):
        """
        Writer for AUTOSAR versions:
          - R19-11 - R26-11
        """
        child_element = ET.SubElement(element, "DATA-PROTOTYPE-TRANSFORMATION-PROPS")
        self.writeARObject(child_element, props)
        # DATA-PROTOTYPE-REF is atp.Status="removed" in R19-11 - R26-11; skip it silently (Rule 0044).
        writer = cast(ARXMLWriter, self)
        writer.setSwDataDefProps(child_element, "NETWORK-REPRESENTATION-PROPS", props.getNetworkRepresentationProps())
        self.setChildElementOptionalRefType(child_element, "TRANSFORMATION-PROPS-REF", props.getTransformationPropsRef())

    def writeClientServerToSignalGroupMapping(self, element: ET.Element, mapping: ClientServerToSignalGroupMapping):
        """
        Writer for AUTOSAR versions:
          - R19-11
        """
        if mapping is not None:
            child_element = ET.SubElement(element, "CLIENT-SERVER-TO-SIGNAL-GROUP-MAPPING")
            cast(ARXMLWriter, self).writeDataMapping(child_element, mapping)
            self.setOperationInSystemInstanceRef(child_element, "MAPPED-OPERATION-IREF", mapping.getMappedOperationIRef())
            self.setChildElementOptionalRefType(child_element, "REQUEST-GROUP-REF", mapping.getRequestGroupRef())
            self.setChildElementOptionalRefType(child_element, "RESPONSE-GROUP-REF", mapping.getResponseGroupRef())

    def writeSenderReceiverInterface(self, element: ET.Element, sr_interface: SenderReceiverInterface):
        """
        Writer for AUTOSAR versions:
          - R19-11 - R26-11
        """
        self.logger.debug("writeSenderReceiverInterface %s", sr_interface.getShortName())
        child_element = ET.SubElement(element, "SENDER-RECEIVER-INTERFACE")
        writer = cast(ARXMLWriter, self)
        writer.writePortInterface(child_element, sr_interface)
        writer.writeSenderReceiverInterfaceDataElements(child_element, sr_interface)
        writer.writeSenderReceiverInterfaceInvalidationPolicies(child_element, sr_interface)
        self.writeSenderReceiverInterfaceMetaDataItemSets(child_element, sr_interface)

    def writeMetaDataItemSet(self, element: ET.Element, mapping_set: MetaDataItemSet):
        """
        Writer for AUTOSAR versions:
          - R19-11 - R26-11
        """
        child_element = ET.SubElement(element, "META-DATA-ITEM-SET")
        self.writeARObject(child_element, mapping_set)
        refs = mapping_set.getDataElementRefs()
        if len(refs) > 0:
            refs_tag = ET.SubElement(child_element, "DATA-ELEMENT-REFS")
            for ref in refs:
                self.setChildElementOptionalRefType(refs_tag, "DATA-ELEMENT-REF", ref)
        items = mapping_set.getMetaDataItems()
        if len(items) > 0:
            items_tag = ET.SubElement(child_element, "META-DATA-ITEMS")
            for item in items:
                self.writeMetaDataItem(items_tag, item)

    def writeMetaDataItem(self, element: ET.Element, item: MetaDataItem):
        """
        Writer for AUTOSAR versions:
          - R19-11 - R26-11
        """
        child_element = ET.SubElement(element, "META-DATA-ITEM")
        self.writeARObject(child_element, item)
        self.setChildElementOptionalPositiveInteger(child_element, "LENGTH", item.getLength())
        value_spec = item.getMetaDataItemType()
        if value_spec is not None:
            type_element = ET.SubElement(child_element, "META-DATA-ITEM-TYPE")
            self.writeValueSpecification(type_element, value_spec)
            self.setChildElementOptionalLiteral(type_element, "VALUE", value_spec.getValue())
