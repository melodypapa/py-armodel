import inspect

from armodel.models.M2.AUTOSARTemplates.ECUCParameterDefTemplate import EcucConfigurationVariantEnum


class TestEcucConfigurationVariantEnum:
    def test_validate_enum_value_accepts_legacy_xsd_tokens(self):
        active_values = [
            "PRECONFIGURED-CONFIGURATION",
            "RECOMMENDED-CONFIGURATION",
            "VARIANT-LINK-TIME",
            "VARIANT-POST-BUILD",
            "VARIANT-PRE-COMPILE",
        ]
        for value in ("VARIANT-POST-BUILD-LOADABLE", "VARIANT-POST-BUILD-SELECTABLE"):
            variant = EcucConfigurationVariantEnum()
            variant.setValue(value)
            assert variant.getValue() == value
            assert list(variant.getEnumValues()) == active_values

    def test_each_literal_has_autosar_release_comment(self):
        source_lines = inspect.getsource(EcucConfigurationVariantEnum).splitlines()
        expected_comments = {
            "PRECONFIGURED_CONFIGURATION": "# AUTOSAR releases: R4.3.1, R23-11 (active PDF literal).",
            "RECOMMENDED_CONFIGURATION": "# AUTOSAR releases: R4.3.1, R23-11 (active PDF literal).",
            "VARIANT_LINK_TIME": "# AUTOSAR releases: R4.3.1, R23-11 (active PDF literal).",
            "VARIANT_POST_BUILD": "# AUTOSAR releases: R4.3.1, R23-11 (active PDF literal).",
            "VARIANT_POST_BUILD_LOADABLE": "# AUTOSAR releases: R4.3.1, R19-03, R23-11 (XSD-declared; atp.Status=removed).",
            "VARIANT_POST_BUILD_SELECTABLE": "# AUTOSAR releases: R4.3.1, R19-03, R23-11 (XSD-declared; atp.Status=removed).",
            "VARIANT_PRE_COMPILE": "# AUTOSAR releases: R4.3.1, R23-11 (active PDF literal).",
        }
        for member, expected_comment in expected_comments.items():
            member_index = next(index for index, line in enumerate(source_lines) if line.strip().startswith(f"{member} ="))
            release_comment = next(line.strip() for line in reversed(source_lines[:member_index]) if "AUTOSAR releases:" in line)
            assert release_comment == expected_comment
