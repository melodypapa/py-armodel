import inspect
import typing
from typing import Optional

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.PlatformModuleDeployment.Firewall import DdsRule
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import PositiveInteger

APP_ID_NOTE = "Filter for DDSI-RTPS messages in which the appId in the DDSI-RTPS header and the INFO_DST (0x0E) submessage matches."
HOST_ID_NOTE = "Filter for DDSI-RTPS messages in which the hostId in the DDSI-RTPS header and the INFO_DST (0x0E) submessage matches."
INSTANCE_ID_NOTE = "Filter for DDSI-RTPS messages in which the instanceId in the DDSI-RTPS header and the INFO_DST (0x0E) submessage matches."
MAJOR_PROTOCOL_VERSION_NOTE = "Filter for DDSI-RTPS messages in which the majorProtocolVersion in the DDSI-RTPS header matches."
MINOR_PROTOCOL_VERSION_NOTE = "Filter for DDSI-RTPS messages in which the minorProtocolVersion in the DDSI-RTPS header matches."
PRODUCT_ID_NOTE = "Filter for DDSI-RTPS messages in which the productId in the DDSI-RTPS header matches."
READER_ENTITY_ID_NOTE = "Filter for DDSI-RTPS messages in which the readerEntityID in a DDSI-RTPS submessage matches"
SUBMESSAGE_TYPE_NOTE = "Defines the allowed submessage type in the DDSI-RTPS message"
VENDOR_ID_NOTE = "Filter for DDSI-RTPS messages in which the vendorId in the DDSI-RTPS header matches."
WRITER_ENTITY_ID_NOTE = "Filter for DDSI-RTPS messages in which the writerEntityID in a DDSI-RTPS submessage matches"


def _pos_int(value):
    p = PositiveInteger()
    p.setValue(value)
    return p


class TestDdsRule:
    def test_defaults_in_spec_displayed_order(self):
        obj = DdsRule()
        assert isinstance(obj, ARObject)
        assert obj.getAppId() is None
        assert obj.getHostId() is None
        assert obj.getInstanceId() is None
        assert obj.getMajorProtocolVersion() is None
        assert obj.getMinorProtocolVersion() is None
        assert obj.getProductId() is None
        assert obj.getReaderEntityId() is None
        assert obj.getSubmessageType() is None
        assert obj.getVendorId() is None
        assert obj.getWriterEntityId() is None

    def test_class_docstring_is_spec_note_verbatim(self):
        assert DdsRule.__doc__.strip() == "Configuration of a DDS firewall rule"

    def test_init_has_no_docstring(self):
        assert DdsRule.__init__.__doc__ is None

    def test_docstrings_are_spec_note_verbatim(self):
        assert inspect.cleandoc(DdsRule.getAppId.__doc__) == APP_ID_NOTE
        assert inspect.cleandoc(DdsRule.setAppId.__doc__) == APP_ID_NOTE + "\nA None value is a no-op and does not overwrite an existing appId."
        assert inspect.cleandoc(DdsRule.getHostId.__doc__) == HOST_ID_NOTE
        assert inspect.cleandoc(DdsRule.setHostId.__doc__) == HOST_ID_NOTE + "\nA None value is a no-op and does not overwrite an existing hostId."
        assert inspect.cleandoc(DdsRule.getInstanceId.__doc__) == INSTANCE_ID_NOTE
        assert inspect.cleandoc(DdsRule.setInstanceId.__doc__) == INSTANCE_ID_NOTE + "\nA None value is a no-op and does not overwrite an existing instanceId."
        assert inspect.cleandoc(DdsRule.getMajorProtocolVersion.__doc__) == MAJOR_PROTOCOL_VERSION_NOTE
        assert inspect.cleandoc(DdsRule.setMajorProtocolVersion.__doc__) == MAJOR_PROTOCOL_VERSION_NOTE + "\nA None value is a no-op and does not overwrite an existing majorProtocolVersion."
        assert inspect.cleandoc(DdsRule.getMinorProtocolVersion.__doc__) == MINOR_PROTOCOL_VERSION_NOTE
        assert inspect.cleandoc(DdsRule.setMinorProtocolVersion.__doc__) == MINOR_PROTOCOL_VERSION_NOTE + "\nA None value is a no-op and does not overwrite an existing minorProtocolVersion."
        assert inspect.cleandoc(DdsRule.getProductId.__doc__) == PRODUCT_ID_NOTE
        assert inspect.cleandoc(DdsRule.setProductId.__doc__) == PRODUCT_ID_NOTE + "\nA None value is a no-op and does not overwrite an existing productId."
        assert inspect.cleandoc(DdsRule.getReaderEntityId.__doc__) == READER_ENTITY_ID_NOTE
        assert inspect.cleandoc(DdsRule.setReaderEntityId.__doc__) == READER_ENTITY_ID_NOTE + "\nA None value is a no-op and does not overwrite an existing readerEntityId."
        assert inspect.cleandoc(DdsRule.getSubmessageType.__doc__) == SUBMESSAGE_TYPE_NOTE
        assert inspect.cleandoc(DdsRule.setSubmessageType.__doc__) == SUBMESSAGE_TYPE_NOTE + "\nA None value is a no-op and does not overwrite an existing submessageType."
        assert inspect.cleandoc(DdsRule.getVendorId.__doc__) == VENDOR_ID_NOTE
        assert inspect.cleandoc(DdsRule.setVendorId.__doc__) == VENDOR_ID_NOTE + "\nA None value is a no-op and does not overwrite an existing vendorId."
        assert inspect.cleandoc(DdsRule.getWriterEntityId.__doc__) == WRITER_ENTITY_ID_NOTE
        assert inspect.cleandoc(DdsRule.setWriterEntityId.__doc__) == WRITER_ENTITY_ID_NOTE + "\nA None value is a no-op and does not overwrite an existing writerEntityId."

    def test_get_set_round_trip_and_none_noop(self):
        obj = DdsRule()
        app_id = _pos_int(1)
        host_id = _pos_int(2)
        instance_id = _pos_int(3)
        major_protocol_version = _pos_int(4)
        minor_protocol_version = _pos_int(5)
        product_id = _pos_int(6)
        reader_entity_id = _pos_int(7)
        submessage_type = _pos_int(8)
        vendor_id = _pos_int(9)
        writer_entity_id = _pos_int(10)

        assert obj.setAppId(app_id) is obj
        assert obj.setHostId(host_id) is obj
        assert obj.setInstanceId(instance_id) is obj
        assert obj.setMajorProtocolVersion(major_protocol_version) is obj
        assert obj.setMinorProtocolVersion(minor_protocol_version) is obj
        assert obj.setProductId(product_id) is obj
        assert obj.setReaderEntityId(reader_entity_id) is obj
        assert obj.setSubmessageType(submessage_type) is obj
        assert obj.setVendorId(vendor_id) is obj
        assert obj.setWriterEntityId(writer_entity_id) is obj

        assert obj.getAppId() is app_id
        assert obj.getHostId() is host_id
        assert obj.getInstanceId() is instance_id
        assert obj.getMajorProtocolVersion() is major_protocol_version
        assert obj.getMinorProtocolVersion() is minor_protocol_version
        assert obj.getProductId() is product_id
        assert obj.getReaderEntityId() is reader_entity_id
        assert obj.getSubmessageType() is submessage_type
        assert obj.getVendorId() is vendor_id
        assert obj.getWriterEntityId() is writer_entity_id

        obj.setAppId(None)
        obj.setHostId(None)
        obj.setInstanceId(None)
        obj.setMajorProtocolVersion(None)
        obj.setMinorProtocolVersion(None)
        obj.setProductId(None)
        obj.setReaderEntityId(None)
        obj.setSubmessageType(None)
        obj.setVendorId(None)
        obj.setWriterEntityId(None)
        assert obj.getAppId() is app_id
        assert obj.getHostId() is host_id
        assert obj.getInstanceId() is instance_id
        assert obj.getMajorProtocolVersion() is major_protocol_version
        assert obj.getMinorProtocolVersion() is minor_protocol_version
        assert obj.getProductId() is product_id
        assert obj.getReaderEntityId() is reader_entity_id
        assert obj.getSubmessageType() is submessage_type
        assert obj.getVendorId() is vendor_id
        assert obj.getWriterEntityId() is writer_entity_id

    def test_get_type_hints_pins(self):
        hints = typing.get_type_hints(DdsRule.setAppId)
        assert hints["return"] is DdsRule
        assert hints["value"] == Optional[PositiveInteger]
        hints = typing.get_type_hints(DdsRule.setWriterEntityId)
        assert hints["return"] is DdsRule
        assert hints["value"] == Optional[PositiveInteger]
