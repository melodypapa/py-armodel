"""Tests for the Url model class (R26-11 FO_TPS Table 9.38)."""

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import MimeTypeString, UriString
from armodel.models.M2.MSR.Documentation.BlockElements import Url


class TestUrl:
    def test_url_initialization(self):
        url = Url()

        assert url.value is None
        assert url.mimeType is None

    def test_url_value_get_set_and_none_noop(self):
        url = Url()
        value = UriString().setValue("https://example.com/resource")

        assert url.getValue() is None
        assert url.setValue(value) is url
        assert url.getValue() is value
        assert url.setValue(None) is url
        assert url.getValue() is value

    def test_url_mime_type_get_set_and_none_noop(self):
        url = Url()
        mime_type = MimeTypeString().setValue("application/xml")

        assert url.getMimeType() is None
        assert url.setMimeType(mime_type) is url
        assert url.getMimeType() is mime_type
        assert url.setMimeType(None) is url
        assert url.getMimeType() is mime_type

    def test_url_base_and_docstrings(self):
        assert issubclass(Url, ARObject)
        assert Url.__doc__.strip() == "This meta-class specifies an Uniform Resource Locator (URL)."
        assert Url.__init__.__doc__ is None
        assert Url.getMimeType.__doc__.strip() == "this denotes the mime type of the resource located by the url. Tags: xml.attribute=true"
        assert Url.setMimeType.__doc__.strip() == (
            "this denotes the mime type of the resource located by the url. Tags: xml.attribute=true. A None value is a no-op and does not overwrite an existing mimeType."
        )
        assert Url.getValue.__doc__.strip() == ("This is the url itself Tags: xml.roleElement=false xml.roleWrapperElement=false xml.typeElement=false xml.typeWrapperElement=false")
        assert Url.setValue.__doc__.strip() == (
            "This is the url itself Tags: xml.roleElement=false xml.roleWrapperElement=false xml.typeElement=false xml.typeWrapperElement=false. A None value is a no-op and does not overwrite an existing value."
        )

    def test_url_member_types(self):
        url = Url()
        assert isinstance(url.mimeType, type(None))
        assert isinstance(url.value, type(None))
        url.setMimeType(MimeTypeString().setValue("text/plain")).setValue(UriString().setValue("urn:test"))
        assert isinstance(url.getMimeType(), MimeTypeString)
        assert isinstance(url.getValue(), UriString)
