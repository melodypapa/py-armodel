"""
Test suite for BswImplementation class in armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswImplementation.

This module tests the BSW (Basic Software) implementation class which extends the base Implementation class.
It includes functionality for managing BSW-specific implementation properties like release version,
behavior references, configuration references, and vendor-specific information.
"""

import os
import tempfile

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswImplementation import BswImplementation
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Identifier, RefType, RevisionLabelString
from armodel.parser.arxml_parser import ARXMLParser
from armodel.writer.r4x.arxml_writer_r4_0_3 import ARXMLWriterR4_0_3


class TestBswImplementation:
    """Test cases for BswImplementation class - represents BSW module implementation details."""

    def test_initialization(self):
        """Test BswImplementation initialization with default values."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        impl = BswImplementation(ar_root, "test_bsw_implementation")

        assert impl.shortName == "test_bsw_implementation"
        assert impl.getArReleaseVersion() is None
        assert impl.getBehaviorRef() is None
        assert impl.getPreconfiguredConfigurationRefs() == []
        assert impl.getRecommendedConfigurationRefs() == []
        assert impl.getVendorApiInfix() is None
        assert impl.getVendorSpecificModuleDefRefs() == []

    def test_get_set_ar_release_version(self):
        """Test getter and setter for AR release version."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        impl = BswImplementation(ar_root, "test_bsw_implementation")

        version = RevisionLabelString()
        version.setValue("4.3.0")
        result = impl.setArReleaseVersion(version)

        assert result == impl
        assert impl.getArReleaseVersion() == version

        impl.setArReleaseVersion(None)
        assert impl.getArReleaseVersion() == version

    def test_get_set_behavior_ref(self):
        """Test getter and setter for behavior reference."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        impl = BswImplementation(ar_root, "test_bsw_implementation")

        ref = RefType()
        ref.setValue("/path/to/behavior")
        result = impl.setBehaviorRef(ref)

        assert result == impl
        assert impl.getBehaviorRef() == ref

        impl.setBehaviorRef(None)
        assert impl.getBehaviorRef() == ref

    def test_get_preconfigured_configuration_refs(self):
        """Test getter for preconfigured configuration references."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        impl = BswImplementation(ar_root, "test_bsw_implementation")

        assert impl.getPreconfiguredConfigurationRefs() == []

    def test_add_preconfigured_configuration_ref(self):
        """Test adding preconfigured configuration reference."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        impl = BswImplementation(ar_root, "test_bsw_implementation")

        ref = RefType()
        ref.setValue("/path/to/config")
        result = impl.addPreconfiguredConfigurationRef(ref)

        assert result == impl
        assert impl.getPreconfiguredConfigurationRefs() == [ref]

        impl.addPreconfiguredConfigurationRef(None)
        assert impl.getPreconfiguredConfigurationRefs() == [ref]

    def test_get_recommended_configuration_refs(self):
        """Test getter for recommended configuration references."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        impl = BswImplementation(ar_root, "test_bsw_implementation")

        assert impl.getRecommendedConfigurationRefs() == []

    def test_add_recommended_configuration_ref(self):
        """Test adding recommended configuration reference."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        impl = BswImplementation(ar_root, "test_bsw_implementation")

        ref = RefType()
        ref.setValue("/path/to/recommended/config")
        result = impl.addRecommendedConfigurationRef(ref)

        assert result == impl
        assert impl.getRecommendedConfigurationRefs() == [ref]

        impl.addRecommendedConfigurationRef(None)
        assert impl.getRecommendedConfigurationRefs() == [ref]

    def test_get_set_vendor_api_infix(self):
        """Test getter and setter for vendor API infix."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        impl = BswImplementation(ar_root, "test_bsw_implementation")

        infix = Identifier()
        infix.setValue("VENDOR")
        result = impl.setVendorApiInfix(infix)

        assert result == impl
        assert impl.getVendorApiInfix() == infix

        impl.setVendorApiInfix(None)
        assert impl.getVendorApiInfix() == infix

    def test_get_vendor_specific_module_def_refs(self):
        """Test getter for vendor-specific module definition references."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        impl = BswImplementation(ar_root, "test_bsw_implementation")

        assert impl.getVendorSpecificModuleDefRefs() == []

    def test_add_vendor_specific_module_def_ref(self):
        """Test adding vendor-specific module definition reference."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        impl = BswImplementation(ar_root, "test_bsw_implementation")

        ref = RefType()
        ref.setValue("/path/to/vendor/module")
        result = impl.addVendorSpecificModuleDefRef(ref)

        assert result == impl
        assert impl.getVendorSpecificModuleDefRefs() == [ref]

        impl.addVendorSpecificModuleDefRef(None)
        assert impl.getVendorSpecificModuleDefRefs() == [ref]

    def test_round_trip(self):
        """Test full parse -> write -> re-parse round trip of all BswImplementation attributes."""

        def make_ref(value, dest):
            ref = RefType()
            ref.setValue(value)
            ref.setDest(dest)
            return ref

        version = RevisionLabelString()
        version.setValue("4.3.0")
        infix = Identifier()
        infix.setValue("infix")

        AUTOSAR.getInstance().setARRelease("R23-11")
        document = AUTOSAR.getInstance()
        document.clear()
        ar_root = document.createARPackage("AUTOSAR")
        impl = ar_root.createBswImplementation("test_bsw_implementation")
        impl.setArReleaseVersion(version).setBehaviorRef(make_ref("/Behavior", "BSW-INTERNAL-BEHAVIOR")).setVendorApiInfix(infix)
        impl.addPreconfiguredConfigurationRef(make_ref("/preconfigured", "ECUC-MODULE-CONFIGURATION-VALUES"))
        impl.addRecommendedConfigurationRef(make_ref("/recommended", "ECUC-MODULE-CONFIGURATION-VALUES"))
        impl.addVendorSpecificModuleDefRef(make_ref("/vendor", "ECUC-MODULE-DEF"))

        file_path = tempfile.mktemp(suffix=".arxml")
        try:
            ARXMLWriterR4_0_3().save(file_path, document)

            document_2 = AUTOSAR.getInstance()
            document_2.clear()
            ARXMLParser().load(file_path, document_2)
            impl_2 = document_2.getARPackages()[0].getBswImplementations()[0]

            assert impl_2.getArReleaseVersion().getValue() == "4.3.0"
            assert impl_2.getBehaviorRef().getValue() == "/Behavior"
            assert impl_2.getPreconfiguredConfigurationRefs()[0].getValue() == "/preconfigured"
            assert impl_2.getRecommendedConfigurationRefs()[0].getValue() == "/recommended"
            assert impl_2.getVendorSpecificModuleDefRefs()[0].getValue() == "/vendor"
            assert impl_2.getVendorApiInfix().getValue() == "infix"
        finally:
            os.remove(file_path)

    def test_create_debug_info(self):
        """Test the legacy debugInfo aggregation (R4.1.3 Table 7.1, p.125; R23-11 XSD DEBUG-INFOS, atp.Status="removed")."""
        from armodel.models.M2.AUTOSARTemplates.BswModuleTemplate.BswImplementation import BswDebugInfo

        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        impl = BswImplementation(ar_root, "test_bsw_implementation")

        debug_info = impl.createDebugInfo("DebugInfo")
        assert isinstance(debug_info, BswDebugInfo)
        assert debug_info.shortName == "DebugInfo"
        assert impl.getDebugInfo() is debug_info

    def test_create_debug_info_duplicate_returns_existing(self):
        """Test that a second createDebugInfo returns the already-set 0..1 child."""
        document = AUTOSAR.getInstance()
        ar_root = document.createARPackage("AUTOSAR")
        impl = BswImplementation(ar_root, "test_bsw_implementation")

        debug_info = impl.createDebugInfo("DebugInfo")
        assert impl.createDebugInfo("OtherDebugInfo") is debug_info
        assert impl.getDebugInfo() is debug_info
