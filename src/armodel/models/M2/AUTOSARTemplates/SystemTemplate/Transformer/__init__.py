from __future__ import annotations

# This module contains AUTOSAR System Template classes for data transformation
# It defines transformation technologies and end-to-end protection profiles for data safety and security

from abc import ABC
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
from typing import List, Optional, cast

from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import AREnum, Boolean, ByteOrderEnum, Integer, NameToken, PositiveInteger
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import RefType, String
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Describable, Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Communication import TransformationComSpecProps
from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps


class DataTransformationKindEnum(AREnum):
    """
    This enumeration contributes to the definition of the scope of the DataTransformation.
    """

    # DataTransformationKindEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.40, p.150 (R23-11)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The DataTransformation shall only be applied to the receiving end only, i.e. transform from byte array to data type. Tags: atp.EnumerationLiteralIndex=0
    ASYMMETRIC_FROM_BYTE_ARRAY = "ASYMMETRIC-FROM-BYTE-ARRAY"

    # The DataTransformation shall be applied to the sending end only, i.e. from data type to byte array. Tags: atp.EnumerationLiteralIndex=1
    ASYMMETRIC_TO_BYTE_ARRAY = "ASYMMETRIC-TO-BYTE-ARRAY"

    # The DataTransformation shall be applied at both the sending and the receiving end of the communication. Tags: atp.EnumerationLiteralIndex=2
    SYMMETRIC = "SYMMETRIC"

    def __init__(self):
        super().__init__(
            (
                DataTransformationKindEnum.ASYMMETRIC_FROM_BYTE_ARRAY,
                DataTransformationKindEnum.ASYMMETRIC_TO_BYTE_ARRAY,
                DataTransformationKindEnum.SYMMETRIC,
            )
        )


class DataTransformation(Identifiable):
    """
    A DataTransformation represents a transformer chain. It is an ordered list of transformers.

    [constr_1888] Existence of attribute DataTransformation . executeDespiteDataUnavailability: For each DataTransformation, the attribute executeDespiteDataUnavailability shall exist at the time when the RTE is generated. ()
    """

    # DataTransformation method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.39, p.150 (R23-11)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDataTransformationKind             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDataTransformationKind             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getExecuteDespiteDataUnavailability   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setExecuteDespiteDataUnavailability   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTransformerChainRefs               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addTransformerChainRef                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This attribute controls the kind of DataTransformation to be applied.
        self.dataTransformationKind: Optional[DataTransformationKindEnum] = None

        # Specifies whether the transformer chain is executed even if no input data are available.
        self.executeDespiteDataUnavailability: Optional[Boolean] = None

        # This attribute represents the definition of a chain of transformers that are supposed to be executed according to the order of being referenced from DataTransformation.
        self.transformerChainRefs: List[RefType] = []

    def getDataTransformationKind(self) -> Optional[DataTransformationKindEnum]:
        """
        This attribute controls the kind of DataTransformation to be applied.
        """
        return self.dataTransformationKind

    def setDataTransformationKind(self, value: Optional[DataTransformationKindEnum]) -> DataTransformation:
        """
        This attribute controls the kind of DataTransformation to be applied.
        A None value is a no-op and does not overwrite an existing dataTransformationKind.
        """
        if value is not None:
            self.dataTransformationKind = value
        return self

    def getExecuteDespiteDataUnavailability(self) -> Optional[Boolean]:
        """
        Specifies whether the transformer chain is executed even if no input data are available.
        """
        return self.executeDespiteDataUnavailability

    def setExecuteDespiteDataUnavailability(self, value: Optional[Boolean]) -> DataTransformation:
        """
        Specifies whether the transformer chain is executed even if no input data are available.
        A None value is a no-op and does not overwrite an existing executeDespiteDataUnavailability.
        """
        if value is not None:
            self.executeDespiteDataUnavailability = value
        return self

    def getTransformerChainRefs(self) -> List[RefType]:
        """
        This attribute represents the definition of a chain of transformers that are supposed to be executed according to the order of being referenced from DataTransformation.
        """
        return self.transformerChainRefs

    def addTransformerChainRef(self, value: Optional[RefType]) -> DataTransformation:
        """
        This attribute represents the definition of a chain of transformers that are supposed to be executed according to the order of being referenced from DataTransformation.
        A None value is a no-op and does not add to transformerChainRefs.
        """
        if value is not None:
            self.transformerChainRefs.append(value)
        return self


class BufferProperties(ARObject):
    """
    Configuration of the buffer properties the transformer needs to work.

    [constr_9279] Existence of BufferProperties . headerLength: For each BufferProperties , the attribute headerLength shall exist at the time when the System Description is complete . ()
    [constr_9280] Existence of BufferProperties . inPlace: For each BufferProperties , the attribute inPlace shall exist at the time when the System Description is complete . ()
    """

    # BufferProperties method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.88, p.199
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getHeaderLength   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setHeaderLength   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getInPlace        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setInPlace        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Defines the length of the header (in bits) this transformer will add in front of the data.
        self.headerLength: Optional[Integer] = None

        # If set, the transformer uses the input buffer as output buffer.
        self.inPlace: Optional[Boolean] = None

    def getHeaderLength(self) -> Optional[Integer]:
        """
        Defines the length of the header (in bits) this transformer will add in front of the data.
        """
        return self.headerLength

    def setHeaderLength(self, value: Optional[Integer]) -> BufferProperties:
        """
        Defines the length of the header (in bits) this transformer will add in front of the data.
        A None value is a no-op and does not overwrite an existing headerLength.
        """
        if value is not None:
            self.headerLength = value
        return self

    def getInPlace(self) -> Optional[Boolean]:
        """
        If set, the transformer uses the input buffer as output buffer.
        """
        return self.inPlace

    def setInPlace(self, value: Optional[Boolean]) -> BufferProperties:
        """
        If set, the transformer uses the input buffer as output buffer.
        A None value is a no-op and does not overwrite an existing inPlace.
        """
        if value is not None:
            self.inPlace = value
        return self


class TransformationDescription(Describable, VariationPointCapable, ABC):
    """
    The TransformationDescription is the abstract class that can be used by specific transformers to add transformer specific properties.
    """

    # TransformationDescription method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.89, p.199
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # getVariationPoint / setVariationPoint provided by the VariationPointCapable base (mixin) — no spec row (stereotype-inherent);
    # the class's XML group (VARIATION-POINT) is covered by the reusable readTransformationDescription / writeTransformationDescription helpers
    # (parser/writer call readVariationPointCapable / writeVariationPointCapable at this level; concrete subclasses inherit the coverage).

    def __init__(self):
        if type(self) is TransformationDescription:
            raise TypeError("TransformationDescription is an abstract class.")
        super().__init__()


class DataIdModeEnum(AREnum):
    """
    Supported inclusion modes to include the implicit two-byte Data ID in the one-byte CRC.
    """

    # DataIdModeEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.24, p.807
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Two bytes are included in the CRC (double ID configuration). Tags: atp.EnumerationLiteralIndex=0
    ALL_16_BIT = "ALL-16-BIT"

    # One of the two bytes byte is included, alternating high and low byte, depending on parity of the counter (alternating ID configuration). For even counter low byte is included; For odd counters the high byte is included. Tags: atp.EnumerationLiteralIndex=1
    ALTERNATING_8_BIT = "ALTERNATING-8-BIT"

    # The low byte is included in the implicit CRC calculation, the low nibble of the high byte is transmitted along with the data (i.e. it is explicitly included), the high nibble of the high byte is not used. This is applicable for the IDs up to 12 bits. Tags: atp.EnumerationLiteralIndex=2
    LOWER_12_BIT = "LOWER-12-BIT"

    # Only low byte is included, high byte is never used. This is applicable if the IDs in a particular system are 8 bits. Tags: atp.EnumerationLiteralIndex=3
    LOWER_8_BIT = "LOWER-8-BIT"

    def __init__(self):
        super().__init__(
            (
                DataIdModeEnum.ALL_16_BIT,
                DataIdModeEnum.ALTERNATING_8_BIT,
                DataIdModeEnum.LOWER_12_BIT,
                DataIdModeEnum.LOWER_8_BIT,
            )
        )


class EndToEndProfileBehaviorEnum(AREnum):
    """
    Behavior of the check functionality
    """

    # EndToEndProfileBehaviorEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.26, p.808
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # Check has the legacy behavior, before AUTOSAR Release 4.2. Tags: atp.EnumerationLiteralIndex=0 xml.name=PRE-R-4-2
    PRE_R4_2 = "PRE--R-4--2"

    # Check behaves like new P4/P5/P6 profiles introduced in AUTOSAR Release 4.2. Tags: atp.EnumerationLiteralIndex=1 xml.name=R-4-2
    R4_2 = "R-4--2"

    def __init__(self):
        super().__init__(
            (
                EndToEndProfileBehaviorEnum.PRE_R4_2,
                EndToEndProfileBehaviorEnum.R4_2,
            )
        )


class E2EProfileCompatibilityProps(ARElement):
    """
    This meta-class collects settings for configuration of the E2E state machine. Tags: atp.recommendedPackage=E2EProfileCompatibilityPropsCollection
    """

    # E2EProfileCompatibilityProps method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.93, p.202
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getTransitToInvalidExtended    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTransitToInvalidExtended    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # E2E State machine behavior concerning transition from NODATA/INIT to INVALID value=0 (false): no direct transition from NODATA to INVALID, no transition from INIT to INVALID due to counter-related faults (Autosar R19-11 or former behavior) value=1 (true): direct transition from NODATA to INVALID covered, transition from INIT to INVALID due to counter-related faults covered (state machine extended)
        self.transitToInvalidExtended: Optional[Boolean] = None

    def getTransitToInvalidExtended(self) -> Optional[Boolean]:
        """
        E2E State machine behavior concerning transition from NODATA/INIT to INVALID value=0 (false): no direct transition from NODATA to INVALID, no transition from INIT to INVALID due to counter-related faults (Autosar R19-11 or former behavior) value=1 (true): direct transition from NODATA to INVALID covered, transition from INIT to INVALID due to counter-related faults covered (state machine extended)
        """
        return self.transitToInvalidExtended

    def setTransitToInvalidExtended(self, value: Optional[Boolean]) -> E2EProfileCompatibilityProps:
        """
        E2E State machine behavior concerning transition from NODATA/INIT to INVALID value=0 (false): no direct transition from NODATA to INVALID, no transition from INIT to INVALID due to counter-related faults (Autosar R19-11 or former behavior) value=1 (true): direct transition from NODATA to INVALID covered, transition from INIT to INVALID due to counter-related faults covered (state machine extended)

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.transitToInvalidExtended = value
        return self


class EndToEndTransformationDescription(TransformationDescription):
    """
    EndToEndTransformationDescription holds these attributes which are profile specific and have the same value for all E2E transformers.
    """

    # EndToEndTransformationDescription method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.23, p.807
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getClearFromValidToInvalid           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setClearFromValidToInvalid           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getCounterOffset                     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCounterOffset                     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getCrcOffset                         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCrcOffset                         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDataIdMode                        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDataIdMode                        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDataIdNibbleOffset                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDataIdNibbleOffset                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getE2eProfileCompatibilityPropsRef   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setE2eProfileCompatibilityPropsRef   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaxDeltaCounter                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxDeltaCounter                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaxErrorStateInit                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxErrorStateInit                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaxErrorStateInvalid              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxErrorStateInvalid              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaxErrorStateValid                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxErrorStateValid                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaxNoNewOrRepeatedData            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxNoNewOrRepeatedData            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMinOkStateInit                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMinOkStateInit                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMinOkStateInvalid                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMinOkStateInvalid                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMinOkStateValid                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMinOkStateValid                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getOffset                            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setOffset                            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getProfileBehavior                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setProfileBehavior                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getProfileName                       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setProfileName                       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSyncCounterInit                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSyncCounterInit                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getUpperHeaderBitsToShift            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setUpperHeaderBitsToShift            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getWindowSizeInit                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setWindowSizeInit                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getWindowSizeInvalid                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setWindowSizeInvalid                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getWindowSizeValid                   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setWindowSizeValid                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Clear monitoring window on transition from state Valid to state Invalid.
        self.clearFromValidToInvalid: Optional[Boolean] = None

        # Offset of the counter in the Data[] array in bits.
        self.counterOffset: Optional[PositiveInteger] = None

        # Offset of the CRC in the Data[] array in bits.
        self.crcOffset: Optional[PositiveInteger] = None

        # This attribute describes the inclusion mode that is used to include the implicit two-byte Data ID in the one-byte CRC.
        self.dataIdMode: Optional[DataIdModeEnum] = None

        # Offset of the Data ID nibble in the Data[] array in bits.
        self.dataIdNibbleOffset: Optional[PositiveInteger] = None

        # Reference to additional settings for the E2E state machine.
        self.e2eProfileCompatibilityPropsRef: Optional[RefType] = None

        # Maximum allowed difference between two counter values of two consecutively received valid messages. For example, if the receiver gets data with counter 1 and Max DeltaCounter is 3, then at the next reception the receiver can accept Counters with values 2, 3 or 4.
        self.maxDeltaCounter: Optional[PositiveInteger] = None

        # Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last Window Size checks, for the state E2E_SM_INIT.
        self.maxErrorStateInit: Optional[PositiveInteger] = None

        # Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last Window Size checks, for the state E2E_SM_INVALID.
        self.maxErrorStateInvalid: Optional[PositiveInteger] = None

        # Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last Window Size checks, for the state E2E_SM_VALID.
        self.maxErrorStateValid: Optional[PositiveInteger] = None

        # The maximum allowed amount of consecutive failed counter checks.
        self.maxNoNewOrRepeatedData: Optional[PositiveInteger] = None

        # Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_INIT.
        self.minOkStateInit: Optional[PositiveInteger] = None

        # Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_INVALID.
        self.minOkStateInvalid: Optional[PositiveInteger] = None

        # Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_VALID.
        self.minOkStateValid: Optional[PositiveInteger] = None

        # Offset of the E2E header in the Data[] array in bits.
        self.offset: Optional[PositiveInteger] = None

        # Behavior of the check functionality
        self.profileBehavior: Optional[EndToEndProfileBehaviorEnum] = None

        # Definition of the E2E profile.
        self.profileName: Optional[NameToken] = None

        # Number of checks required for validating the consistency of the counter that shall be received with a valid counter (i.e. counter within the allowed lock-in range) after the detection of an unexpected behavior of a received counter.
        self.syncCounterInit: Optional[PositiveInteger] = None

        # This attribute describes the number of upper-header bits to be shifted. value = 0 or not present: shift of upper header is NOT performed. value > 0: the E2E Transformer on the protect-side, takes the first upperHeaderBitsToShift bits from the upper buffer (e.g. SOME/IP header part generated by SOME/IP transformer) and shifts them towards the lower bytes and bits within the Data[] for the length of the E2E header (e.g. 12 bytes in case of E2E Profile 4). This means the shift distance is fixed - it depends on the E2E header size - what is configured here is the number of bits that are to be shifted. This option is defined because the Some/IP header generated by SOME/IP transformer shall be, due to compatibility between non-protected and E2E-protected communication, at the same position, which is before E2E header.
        self.upperHeaderBitsToShift: Optional[PositiveInteger] = None

        # Size of the monitoring window of state Init for the E2E state machine.
        self.windowSizeInit: Optional[PositiveInteger] = None

        # Size of the monitoring window of state Invalid for the E2E state machine.
        self.windowSizeInvalid: Optional[PositiveInteger] = None

        # Size of the monitoring window of state Valid for the E2E state machine.
        self.windowSizeValid: Optional[PositiveInteger] = None

    def getClearFromValidToInvalid(self) -> Optional[Boolean]:
        """
        Clear monitoring window on transition from state Valid to state Invalid.
        """
        return self.clearFromValidToInvalid

    def setClearFromValidToInvalid(self, value: Optional[Boolean]) -> EndToEndTransformationDescription:
        """
        Clear monitoring window on transition from state Valid to state Invalid.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.clearFromValidToInvalid = value
        return self

    def getCounterOffset(self) -> Optional[PositiveInteger]:
        """
        Offset of the counter in the Data[] array in bits.
        """
        return self.counterOffset

    def setCounterOffset(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Offset of the counter in the Data[] array in bits.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.counterOffset = value
        return self

    def getCrcOffset(self) -> Optional[PositiveInteger]:
        """
        Offset of the CRC in the Data[] array in bits.
        """
        return self.crcOffset

    def setCrcOffset(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Offset of the CRC in the Data[] array in bits.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.crcOffset = value
        return self

    def getDataIdMode(self) -> Optional[DataIdModeEnum]:
        """
        This attribute describes the inclusion mode that is used to include the implicit two-byte Data ID in the one-byte CRC.
        """
        return self.dataIdMode

    def setDataIdMode(self, value: Optional[DataIdModeEnum]) -> EndToEndTransformationDescription:
        """
        This attribute describes the inclusion mode that is used to include the implicit two-byte Data ID in the one-byte CRC.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.dataIdMode = value
        return self

    def getDataIdNibbleOffset(self) -> Optional[PositiveInteger]:
        """
        Offset of the Data ID nibble in the Data[] array in bits.
        """
        return self.dataIdNibbleOffset

    def setDataIdNibbleOffset(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Offset of the Data ID nibble in the Data[] array in bits.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.dataIdNibbleOffset = value
        return self

    def getE2eProfileCompatibilityPropsRef(self) -> Optional[RefType]:
        """
        Reference to additional settings for the E2E state machine.
        """
        return self.e2eProfileCompatibilityPropsRef

    def setE2eProfileCompatibilityPropsRef(self, value: Optional[RefType]) -> EndToEndTransformationDescription:
        """
        Reference to additional settings for the E2E state machine.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.e2eProfileCompatibilityPropsRef = value
        return self

    def getMaxDeltaCounter(self) -> Optional[PositiveInteger]:
        """
        Maximum allowed difference between two counter values of two consecutively received valid messages. For example, if the receiver gets data with counter 1 and Max DeltaCounter is 3, then at the next reception the receiver can accept Counters with values 2, 3 or 4.
        """
        return self.maxDeltaCounter

    def setMaxDeltaCounter(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Maximum allowed difference between two counter values of two consecutively received valid messages. For example, if the receiver gets data with counter 1 and Max DeltaCounter is 3, then at the next reception the receiver can accept Counters with values 2, 3 or 4.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.maxDeltaCounter = value
        return self

    def getMaxErrorStateInit(self) -> Optional[PositiveInteger]:
        """
        Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last Window Size checks, for the state E2E_SM_INIT.
        """
        return self.maxErrorStateInit

    def setMaxErrorStateInit(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last Window Size checks, for the state E2E_SM_INIT.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.maxErrorStateInit = value
        return self

    def getMaxErrorStateInvalid(self) -> Optional[PositiveInteger]:
        """
        Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last Window Size checks, for the state E2E_SM_INVALID.
        """
        return self.maxErrorStateInvalid

    def setMaxErrorStateInvalid(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last Window Size checks, for the state E2E_SM_INVALID.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.maxErrorStateInvalid = value
        return self

    def getMaxErrorStateValid(self) -> Optional[PositiveInteger]:
        """
        Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last Window Size checks, for the state E2E_SM_VALID.
        """
        return self.maxErrorStateValid

    def setMaxErrorStateValid(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last Window Size checks, for the state E2E_SM_VALID.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.maxErrorStateValid = value
        return self

    def getMaxNoNewOrRepeatedData(self) -> Optional[PositiveInteger]:
        """
        The maximum allowed amount of consecutive failed counter checks.
        """
        return self.maxNoNewOrRepeatedData

    def setMaxNoNewOrRepeatedData(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        The maximum allowed amount of consecutive failed counter checks.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.maxNoNewOrRepeatedData = value
        return self

    def getMinOkStateInit(self) -> Optional[PositiveInteger]:
        """
        Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_INIT.
        """
        return self.minOkStateInit

    def setMinOkStateInit(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_INIT.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.minOkStateInit = value
        return self

    def getMinOkStateInvalid(self) -> Optional[PositiveInteger]:
        """
        Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_INVALID.
        """
        return self.minOkStateInvalid

    def setMinOkStateInvalid(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_INVALID.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.minOkStateInvalid = value
        return self

    def getMinOkStateValid(self) -> Optional[PositiveInteger]:
        """
        Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_VALID.
        """
        return self.minOkStateValid

    def setMinOkStateValid(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_VALID.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.minOkStateValid = value
        return self

    def getOffset(self) -> Optional[PositiveInteger]:
        """
        Offset of the E2E header in the Data[] array in bits.
        """
        return self.offset

    def setOffset(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Offset of the E2E header in the Data[] array in bits.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.offset = value
        return self

    def getProfileBehavior(self) -> Optional[EndToEndProfileBehaviorEnum]:
        """
        Behavior of the check functionality
        """
        return self.profileBehavior

    def setProfileBehavior(self, value: Optional[EndToEndProfileBehaviorEnum]) -> EndToEndTransformationDescription:
        """
        Behavior of the check functionality

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.profileBehavior = value
        return self

    def getProfileName(self) -> Optional[NameToken]:
        """
        Definition of the E2E profile.
        """
        return self.profileName

    def setProfileName(self, value: Optional[NameToken]) -> EndToEndTransformationDescription:
        """
        Definition of the E2E profile.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.profileName = value
        return self

    def getSyncCounterInit(self) -> Optional[PositiveInteger]:
        """
        Number of checks required for validating the consistency of the counter that shall be received with a valid counter (i.e. counter within the allowed lock-in range) after the detection of an unexpected behavior of a received counter.
        """
        return self.syncCounterInit

    def setSyncCounterInit(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Number of checks required for validating the consistency of the counter that shall be received with a valid counter (i.e. counter within the allowed lock-in range) after the detection of an unexpected behavior of a received counter.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.syncCounterInit = value
        return self

    def getUpperHeaderBitsToShift(self) -> Optional[PositiveInteger]:
        """
        This attribute describes the number of upper-header bits to be shifted. value = 0 or not present: shift of upper header is NOT performed. value > 0: the E2E Transformer on the protect-side, takes the first upperHeaderBitsToShift bits from the upper buffer (e.g. SOME/IP header part generated by SOME/IP transformer) and shifts them towards the lower bytes and bits within the Data[] for the length of the E2E header (e.g. 12 bytes in case of E2E Profile 4). This means the shift distance is fixed - it depends on the E2E header size - what is configured here is the number of bits that are to be shifted. This option is defined because the Some/IP header generated by SOME/IP transformer shall be, due to compatibility between non-protected and E2E-protected communication, at the same position, which is before E2E header.
        """
        return self.upperHeaderBitsToShift

    def setUpperHeaderBitsToShift(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        This attribute describes the number of upper-header bits to be shifted. value = 0 or not present: shift of upper header is NOT performed. value > 0: the E2E Transformer on the protect-side, takes the first upperHeaderBitsToShift bits from the upper buffer (e.g. SOME/IP header part generated by SOME/IP transformer) and shifts them towards the lower bytes and bits within the Data[] for the length of the E2E header (e.g. 12 bytes in case of E2E Profile 4). This means the shift distance is fixed - it depends on the E2E header size - what is configured here is the number of bits that are to be shifted. This option is defined because the Some/IP header generated by SOME/IP transformer shall be, due to compatibility between non-protected and E2E-protected communication, at the same position, which is before E2E header.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.upperHeaderBitsToShift = value
        return self

    def getWindowSizeInit(self) -> Optional[PositiveInteger]:
        """
        Size of the monitoring window of state Init for the E2E state machine.
        """
        return self.windowSizeInit

    def setWindowSizeInit(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Size of the monitoring window of state Init for the E2E state machine.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.windowSizeInit = value
        return self

    def getWindowSizeInvalid(self) -> Optional[PositiveInteger]:
        """
        Size of the monitoring window of state Invalid for the E2E state machine.
        """
        return self.windowSizeInvalid

    def setWindowSizeInvalid(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Size of the monitoring window of state Invalid for the E2E state machine.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.windowSizeInvalid = value
        return self

    def getWindowSizeValid(self) -> Optional[PositiveInteger]:
        """
        Size of the monitoring window of state Valid for the E2E state machine.
        """
        return self.windowSizeValid

    def setWindowSizeValid(self, value: Optional[PositiveInteger]) -> EndToEndTransformationDescription:
        """
        Size of the monitoring window of state Valid for the E2E state machine.

        If value is None, this method does nothing and returns self (no-op for None).
        """
        if value is not None:
            self.windowSizeValid = value
        return self


class TransformerClassEnum(AREnum):
    """
    Specifies the transformer class of a transformer.
    """

    # TransformerClassEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.90, p.200
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on TransformationTechnology.transformerClass (TRANSFORMER-CLASS element)

    # The transformer is a custom transformer. Tags: atp.EnumerationLiteralIndex=0
    CUSTOM = "CUSTOM"

    # The transformer is a safety transformer. Tags: atp.EnumerationLiteralIndex=1
    SAFETY = "SAFETY"

    # The transformer is a security transformer. Tags: atp.EnumerationLiteralIndex=2
    SECURITY = "SECURITY"

    # The transformer is a serializing transformer. Tags: atp.EnumerationLiteralIndex=3
    SERIALIZER = "SERIALIZER"

    def __init__(self):
        super().__init__([TransformerClassEnum.CUSTOM, TransformerClassEnum.SAFETY, TransformerClassEnum.SECURITY, TransformerClassEnum.SERIALIZER])


class TransformationTechnology(Identifiable):
    """
    A TransformationTechnology is a transformer inside a transformer chain.
    """

    # TransformationTechnology method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.87, p.199 (R23-11)
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBufferProperties             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBufferProperties             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getHasInternalState             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setHasInternalState             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getNeedsOriginalData            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setNeedsOriginalData            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getProtocol                     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setProtocol                     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTransformationDescription    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTransformationDescription    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTransformerClass             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTransformerClass             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getVersion                      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setVersion                      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Aggregation of the mandatory BufferProperties.
        self.bufferProperties: Optional[BufferProperties] = None

        # This attribute defines whether the Transformer has an internal state or not.
        self.hasInternalState: Optional[Boolean] = None

        # Specifies whether this transformer gets access to the SWC's original data.
        self.needsOriginalData: Optional[Boolean] = None

        # Specifies the protocol that is implemented by this transformer.
        self.protocol: Optional[String] = None

        # A transformer can be configured with transformer specific parameters which are represented by the Transformer Description.
        self.transformationDescription: Optional[TransformationDescription] = None

        # Specifies to which transformer class this transformer belongs.
        self.transformerClass: Optional[TransformerClassEnum] = None

        # Version of the implemented protocol.
        self.version: Optional[String] = None

    def getBufferProperties(self) -> Optional[BufferProperties]:
        """
        Aggregation of the mandatory BufferProperties.
        """
        return self.bufferProperties

    def setBufferProperties(self, value: Optional[BufferProperties]) -> TransformationTechnology:
        """
        Aggregation of the mandatory BufferProperties.
        A None value is a no-op and does not overwrite an existing bufferProperties.
        """
        if value is not None:
            self.bufferProperties = value
        return self

    def getHasInternalState(self) -> Optional[Boolean]:
        """
        This attribute defines whether the Transformer has an internal state or not.
        """
        return self.hasInternalState

    def setHasInternalState(self, value: Optional[Boolean]) -> TransformationTechnology:
        """
        This attribute defines whether the Transformer has an internal state or not.
        A None value is a no-op and does not overwrite an existing hasInternalState.
        """
        if value is not None:
            self.hasInternalState = value
        return self

    def getNeedsOriginalData(self) -> Optional[Boolean]:
        """
        Specifies whether this transformer gets access to the SWC's original data.
        """
        return self.needsOriginalData

    def setNeedsOriginalData(self, value: Optional[Boolean]) -> TransformationTechnology:
        """
        Specifies whether this transformer gets access to the SWC's original data.
        A None value is a no-op and does not overwrite an existing needsOriginalData.
        """
        if value is not None:
            self.needsOriginalData = value
        return self

    def getProtocol(self) -> Optional[String]:
        """
        Specifies the protocol that is implemented by this transformer.
        """
        return self.protocol

    def setProtocol(self, value: Optional[String]) -> TransformationTechnology:
        """
        Specifies the protocol that is implemented by this transformer.
        A None value is a no-op and does not overwrite an existing protocol.
        """
        if value is not None:
            self.protocol = value
        return self

    def getTransformationDescription(self) -> Optional[TransformationDescription]:
        """
        A transformer can be configured with transformer specific parameters which are represented by the Transformer Description.
        """
        return self.transformationDescription

    def setTransformationDescription(self, value: Optional[TransformationDescription]) -> TransformationTechnology:
        """
        A transformer can be configured with transformer specific parameters which are represented by the Transformer Description.
        A None value is a no-op and does not overwrite an existing transformationDescription.
        """
        if value is not None:
            self.transformationDescription = value
        return self

    def getTransformerClass(self) -> Optional[TransformerClassEnum]:
        """
        Specifies to which transformer class this transformer belongs.
        """
        return self.transformerClass

    def setTransformerClass(self, value: Optional[TransformerClassEnum]) -> TransformationTechnology:
        """
        Specifies to which transformer class this transformer belongs.
        A None value is a no-op and does not overwrite an existing transformerClass.
        """
        if value is not None:
            self.transformerClass = value
        return self

    def getVersion(self) -> Optional[String]:
        """
        Version of the implemented protocol.
        """
        return self.version

    def setVersion(self, value: Optional[String]) -> TransformationTechnology:
        """
        Version of the implemented protocol.
        A None value is a no-op and does not overwrite an existing version.
        """
        if value is not None:
            self.version = value
        return self


class DataTransformationSet(ARElement):
    """This element is the system wide container of DataTransformations which represent transformer chains. Tags: atp.recommendedPackage=DataTransformationSets"""

    # DataTransformationSet method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.1, p.763
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                       [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDataTransformations         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createDataTransformation       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTransformationTechnologies  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] createTransformationTechnology [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This container consists of all transformer chains which can be used for transformation of data communication. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=dataTransformation.shortName, dataTransformation.variationPoint.shortLabel vh.latestBindingTime=codeGenerationTime
        self.dataTransformations: List[DataTransformation] = []

        # Transformer that is used in a transformer chain for transformation of data communication. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=transformationTechnology.shortName, transformationTechnology.variationPoint.shortLabel vh.latestBindingTime=codeGenerationTime
        self.transformationTechnologies: List[TransformationTechnology] = []

    def getDataTransformations(self) -> List[DataTransformation]:
        """
        This container consists of all transformer chains which can be used for transformation of data communication. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=dataTransformation.shortName, dataTransformation.variationPoint.shortLabel vh.latestBindingTime=codeGenerationTime
        """
        return self.dataTransformations

    def createDataTransformation(self, short_name: str) -> DataTransformation:
        if not self.IsReferrableElementExists(short_name, DataTransformation):
            dfs = DataTransformation(self, short_name)
            self.addReferrableElement(dfs)
            self.dataTransformations.append(dfs)
        return cast(DataTransformation, self.getReferrableElement(short_name, DataTransformation))

    def getTransformationTechnologies(self) -> List[TransformationTechnology]:
        """
        Transformer that is used in a transformer chain for transformation of data communication. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=transformationTechnology.shortName, transformationTechnology.variationPoint.shortLabel vh.latestBindingTime=codeGenerationTime
        """
        return self.transformationTechnologies

    def createTransformationTechnology(self, short_name: str) -> TransformationTechnology:
        if not self.IsReferrableElementExists(short_name, TransformationTechnology):
            tech = TransformationTechnology(self, short_name)
            self.addReferrableElement(tech)
            self.transformationTechnologies.append(tech)
        return cast(TransformationTechnology, self.getReferrableElement(short_name, TransformationTechnology))


class CSTransformerErrorReactionEnum(AREnum):
    """
    Possible kinds of error reaction in case of a hard transformer error.
    """

    # CSTransformerErrorReactionEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.9, p.773
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    # The application is responsible for any error reaction. No autonomous error reaction of RTE and transformer. Tags: atp.EnumerationLiteralIndex=0
    APPLICATION_ONLY = "APPLICATION-ONLY"

    # RTE and Transformer coordinate an autonomous error reaction on their own. Tags: atp.EnumerationLiteralIndex=1
    AUTONOMOUS = "AUTONOMOUS"

    def __init__(self):
        super().__init__([CSTransformerErrorReactionEnum.APPLICATION_ONLY, CSTransformerErrorReactionEnum.AUTONOMOUS])


class SOMEIPMessageTypeEnum(AREnum):
    """
    Depending on the style of the communication different message types shall be set in the header of a SOME/IP message.
    """

    # SOMEIPMessageTypeEnum method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.13, p.779
    # Spec verified: R23-11
    # (no methods) — enum value form serialized on SOMEIPTransformationISignalProps.messageType

    # A response containing an error. Tags: atp.EnumerationLiteralIndex=0 xml.name=ERROR
    ERROR = "ERROR"

    # A request of a notification expecting no response. Tags: atp.EnumerationLiteralIndex=1 xml.name=NOTIFICATION
    NOTIFICATION = "NOTIFICATION"

    # A request expecting a response. Tags: atp.EnumerationLiteralIndex=2 xml.name=REQUEST
    REQUEST = "REQUEST"

    # A fire&forget request. Tags: atp.EnumerationLiteralIndex=3 xml.name=REQUEST-NO-RETURN
    REQUEST_NO_RETURN = "REQUEST-NO-RETURN"

    # The response message. Tags: atp.EnumerationLiteralIndex=4 xml.name=RESPONSE
    RESPONSE = "RESPONSE"

    def __init__(self):
        super().__init__(
            [
                SOMEIPMessageTypeEnum.ERROR,
                SOMEIPMessageTypeEnum.NOTIFICATION,
                SOMEIPMessageTypeEnum.REQUEST,
                SOMEIPMessageTypeEnum.REQUEST_NO_RETURN,
                SOMEIPMessageTypeEnum.RESPONSE,
            ]
        )


class SOMEIPTransformerSessionHandlingEnum(AREnum):
    """
    Enables or disable session handling for SOME/IP transformer
    """

    # SOMEIPTransformerSessionHandlingEnum method parity checklist:
    # Spec: AUTOSAR_TPS_SystemTemplate.pdf (R22-11), Table 7.14, p.633
    # Spec verified: R22-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # (no methods) — enum value form serialized on ApSomeipTransformationProps.sessionHandling / SOMEIPTransformationISignalProps.sessionHandlingSR
    # [x] __init__     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R22-11

    # The SOME/IP Transformer shall use session handling Tags: atp.EnumerationLiteralIndex=0
    # Active PDF literal (R22-11 Table 7.14; R4.3.1 Table 7.14); atp.Status="removed" in R23-11 XSD
    ENUM_SESSION_HANDLING_ACTIVE = "SESSION-HANDLING-ACTIVE"

    # The SOME/IP Transformer doesn't use session handling Tags: atp.EnumerationLiteralIndex=1
    # Active PDF literal (R22-11 Table 7.14; R4.3.1 Table 7.14); atp.Status="removed" in R23-11 XSD
    ENUM_SESSION_HANDLING_INACTIVE = "SESSION-HANDLING-INACTIVE"

    def __init__(self):
        super().__init__(
            [
                SOMEIPTransformerSessionHandlingEnum.ENUM_SESSION_HANDLING_ACTIVE,
                SOMEIPTransformerSessionHandlingEnum.ENUM_SESSION_HANDLING_INACTIVE,
            ]
        )


class TlvDataIdDefinition(ARObject):
    """
    This meta-class represents the ability to define the tlvDataId.
    """

    # TlvDataIdDefinition method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.31, p.831
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getId                                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setId                                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTlvArgumentRef                      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTlvArgumentRef                      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTlvImplementationDataTypeElementRef [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTlvImplementationDataTypeElementRef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTlvRecordElementRef                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTlvRecordElementRef                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This attribute represents the definition of the value of the TlvDataId Stereotypes: atpIdentityContributor
        self.id: Optional[PositiveInteger] = None

        # This reference assigns a tlvDataId to a given argument of a ClientServerOperation.
        self.tlvArgumentRef: Optional[RefType] = None

        # This reference associates the definition of a TLV data id with a given AbstractImplementationDataTypeElement.
        self.tlvImplementationDataTypeElementRef: Optional[RefType] = None

        # This reference associates the definition of a TLV data id with a given ApplicationRecordElement.
        self.tlvRecordElementRef: Optional[RefType] = None

    def getId(self) -> Optional[PositiveInteger]:
        """This attribute represents the definition of the value of the TlvDataId Stereotypes: atpIdentityContributor"""
        return self.id

    def setId(self, value: Optional[PositiveInteger]) -> TlvDataIdDefinition:
        """
        This attribute represents the definition of the value of the TlvDataId Stereotypes: atpIdentityContributor
        A None value is a no-op and does not overwrite an existing id.
        """
        if value is not None:
            self.id = value
        return self

    def getTlvArgumentRef(self) -> Optional[RefType]:
        """This reference assigns a tlvDataId to a given argument of a ClientServerOperation."""
        return self.tlvArgumentRef

    def setTlvArgumentRef(self, value: Optional[RefType]) -> TlvDataIdDefinition:
        """
        This reference assigns a tlvDataId to a given argument of a ClientServerOperation.
        A None value is a no-op and does not overwrite an existing tlvArgumentRef.
        """
        if value is not None:
            self.tlvArgumentRef = value
        return self

    def getTlvImplementationDataTypeElementRef(self) -> Optional[RefType]:
        """This reference associates the definition of a TLV data id with a given AbstractImplementationDataTypeElement."""
        return self.tlvImplementationDataTypeElementRef

    def setTlvImplementationDataTypeElementRef(self, value: Optional[RefType]) -> TlvDataIdDefinition:
        """
        This reference associates the definition of a TLV data id with a given AbstractImplementationDataTypeElement.
        A None value is a no-op and does not overwrite an existing tlvImplementationDataTypeElementRef.
        """
        if value is not None:
            self.tlvImplementationDataTypeElementRef = value
        return self

    def getTlvRecordElementRef(self) -> Optional[RefType]:
        """This reference associates the definition of a TLV data id with a given ApplicationRecordElement."""
        return self.tlvRecordElementRef

    def setTlvRecordElementRef(self, value: Optional[RefType]) -> TlvDataIdDefinition:
        """
        This reference associates the definition of a TLV data id with a given ApplicationRecordElement.
        A None value is a no-op and does not overwrite an existing tlvRecordElementRef.
        """
        if value is not None:
            self.tlvRecordElementRef = value
        return self


class TlvDataIdDefinitionSet(ARElement):
    """
    This meta-class acts as a container of TlvDataIdDefinitions to be used in a given context Tags: atp.recommendedPackage=TlvDataDefinitionSets
    """

    # TlvDataIdDefinitionSet method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.30, p.830
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                 [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getTlvDataIdDefinitions  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] addTlvDataIdDefinition   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This aggregation represents the collection of TlVDataTidDefinitions aggregated by the TlvDataIdDefinitionSet
        self.tlvDataIdDefinitions: List[TlvDataIdDefinition] = []

    def getTlvDataIdDefinitions(self) -> List[TlvDataIdDefinition]:
        """
        This aggregation represents the collection of TlVDataTidDefinitions aggregated by the TlvDataIdDefinitionSet
        """
        return self.tlvDataIdDefinitions

    def addTlvDataIdDefinition(self, value: Optional[TlvDataIdDefinition]) -> TlvDataIdDefinitionSet:
        """
        This aggregation represents the collection of TlVDataTidDefinitions aggregated by the TlvDataIdDefinitionSet
        A None value is a no-op and does not add to tlvDataIdDefinitions.
        """
        if value is not None:
            self.tlvDataIdDefinitions.append(value)
        return self


class TransformationISignalProps(Describable, ABC):
    """TransformationISignalProps holds all the attributes for the different TransformationTechnologies that are ISignal specific. Tags: vh.latestBindingTime=postBuild"""

    # TransformationISignalProps method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.8, p.772
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getCsErrorReaction           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCsErrorReaction           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDataPrototypeTransformationProps [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDataPrototypeTransformationProps [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addDataPrototypeTransformationProps [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTransformerRef            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTransformerRef            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        if type(self) is TransformationISignalProps:
            raise TypeError("TransformationISignalProps is an abstract class.")
        super().__init__()

        # Defines whether the transformer chain of client/server communication coordinates an autonomous error reaction together with the RTE or whether any error reaction is the responsibility of the application.
        self.csErrorReaction: Optional[CSTransformerErrorReactionEnum] = None

        # Fine granular modeling of TransfromationProps on the level of DataPrototypes. Note: This atpSplitable property has no atp.Splitkey due to atpVariation (PropertySetPattern). Stereotypes: atpSplitable
        self.dataPrototypeTransformationProps: List[DataPrototypeTransformationProps] = []

        # Reference to the TransformationTechnology description that contains transformer specific and ISignal independent configuration properties.
        self.transformerRef: Optional[RefType] = None

    def getCsErrorReaction(self) -> Optional[CSTransformerErrorReactionEnum]:
        """
        Defines whether the transformer chain of client/server communication coordinates an autonomous error reaction together with the RTE or whether any error reaction is the responsibility of the application.
        """
        return self.csErrorReaction

    def setCsErrorReaction(self, value: Optional[CSTransformerErrorReactionEnum]) -> TransformationISignalProps:
        """
        Defines whether the transformer chain of client/server communication coordinates an autonomous error reaction together with the RTE or whether any error reaction is the responsibility of the application.
        A None value is a no-op and does not overwrite an existing csErrorReaction.
        """
        if value is not None:
            self.csErrorReaction = value
        return self

    def getDataPrototypeTransformationProps(self) -> List[DataPrototypeTransformationProps]:
        """
        Fine granular modeling of TransfromationProps on the level of DataPrototypes. Note: This atpSplitable property has no atp.Splitkey due to atpVariation (PropertySetPattern). Stereotypes: atpSplitable
        """
        return self.dataPrototypeTransformationProps

    def setDataPrototypeTransformationProps(self, value: Optional[List[DataPrototypeTransformationProps]]) -> TransformationISignalProps:
        """
        Fine granular modeling of TransfromationProps on the level of DataPrototypes. Note: This atpSplitable property has no atp.Splitkey due to atpVariation (PropertySetPattern). Stereotypes: atpSplitable
        A None value is a no-op and does not overwrite an existing dataPrototypeTransformationProps.
        """
        if value is not None:
            self.dataPrototypeTransformationProps = value
        return self

    def addDataPrototypeTransformationProps(self, value: Optional[DataPrototypeTransformationProps]) -> TransformationISignalProps:
        """
        Fine granular modeling of TransfromationProps on the level of DataPrototypes. Note: This atpSplitable property has no atp.Splitkey due to atpVariation (PropertySetPattern). Stereotypes: atpSplitable
        A None value is a no-op and does not add to dataPrototypeTransformationProps.
        """
        if value is not None:
            self.dataPrototypeTransformationProps.append(value)
        return self

    def getTransformerRef(self) -> Optional[RefType]:
        """
        Reference to the TransformationTechnology description that contains transformer specific and ISignal independent configuration properties.
        """
        return self.transformerRef

    def setTransformerRef(self, value: Optional[RefType]) -> TransformationISignalProps:
        """
        Reference to the TransformationTechnology description that contains transformer specific and ISignal independent configuration properties.
        A None value is a no-op and does not overwrite an existing transformerRef.
        """
        if value is not None:
            self.transformerRef = value
        return self


class DataPrototypeInSystemRef(ARObject, ABC):
    """
    This meta-class provides the ability to reference a DataPrototype.
    """

    # DataPrototypeInSystemRef method parity checklist:
    # Spec: AUTOSAR_TPS_SystemTemplate.pdf (R4.3.1), Table 7.19, p.473
    # Spec verified: R4.3.1
    # Releases: R4.3.0 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1

    def __init__(self):
        if type(self) is DataPrototypeInSystemRef:
            raise TypeError("DataPrototypeInSystemRef is an abstract class.")
        super().__init__()


class DataPrototypeWithApplicationDataTypeInSystemRef(DataPrototypeInSystemRef):
    """
    This class represents a DataPrototype that is typed by an ApplicationDataType and may be aggregated within a composite application data type (record or array).
    """

    # DataPrototypeWithApplicationDataTypeInSystemRef method parity checklist:
    # Spec: AUTOSAR_TPS_SystemTemplate.pdf (R4.3.1), Table 7.20, p.473
    # Spec verified: R4.3.1
    # Releases: R4.3.0 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__             [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1
    # [x] getDataPrototypeIRef [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.3.1
    # [x] setDataPrototypeIRef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1

    def __init__(self):
        super().__init__()

        # This represents the referenced ApplicationCompositeDataPrototype.
        self.dataPrototypeIRef: Optional[ApplicationDataPrototypeInSystemInstanceRef] = None

    def getDataPrototypeIRef(self) -> Optional[ApplicationDataPrototypeInSystemInstanceRef]:
        """
        This represents the referenced ApplicationCompositeDataPrototype.
        """
        return self.dataPrototypeIRef

    def setDataPrototypeIRef(self, value: Optional[ApplicationDataPrototypeInSystemInstanceRef]) -> DataPrototypeWithApplicationDataTypeInSystemRef:
        """
        This represents the referenced ApplicationCompositeDataPrototype.
        A None value is a no-op and does not overwrite an existing dataPrototypeIRef.
        """
        if value is not None:
            self.dataPrototypeIRef = value
        return self


class ImplementationDataTypeElementInSystemRef(DataPrototypeInSystemRef):
    """
    This class represents the ability to reference an ImplementationDataTypeElement in the context of a System.
    """

    # ImplementationDataTypeElementInSystemRef method parity checklist:
    # Spec: AUTOSAR_TPS_SystemTemplate.pdf (R4.3.1), Table 7.21, p.474
    # Spec verified: R4.3.1
    # Releases: R4.3.0 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                                     [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R4.3.1
    # [x] getBaseRef                                   [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.3.1
    # [x] setBaseRef                                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] getContextImplementationDataElementRefs      [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.3.1
    # [x] addContextImplementationDataElementRef       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] getContextPortPrototypeRef                   [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.3.1
    # [x] setContextPortPrototypeRef                   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] getContextSwcPrototypeRefs                   [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.3.1
    # [x] addContextSwcPrototypeRef                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] getRootDataPrototypeRef                      [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.3.1
    # [x] setRootDataPrototypeRef                      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] getTargetImplementationDataTypeElementRef    [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.3.1
    # [x] setTargetImplementationDataTypeElementRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1

    def __init__(self):
        super().__init__()

        # System that defines the context in which the ImplementationDataTypeElement is defined. Tags: atp.Status=obsolete
        self.baseRef: Optional[RefType] = None

        # This is a context in case there are subelements with explicit types. The reference has to be ordered to properly reflect the nested structure. Tags: xml.sequenceOffset=40
        self.contextImplementationDataElementRefs: List[RefType] = []

        # This is the port providing/receiving the referenced DataPrototype. Tags: xml.sequenceOffset=20
        self.contextPortPrototypeRef: Optional[RefType] = None

        # This is the Software Component Prototype providing/receiving the referenced DataPrototype. Tags: xml.sequenceOffset=10
        self.contextSwcPrototypeRefs: List[RefType] = []

        # This refers to the AutosarDataPrototype which is typed by the implementationDatatype that may be: • the target of the ImplementationCompositeDataTypeSubElementInSwcRef in case that no targetImplementationDataTypeElement is used. • the context of the ImplementationCompositeDataTypeSubElementInSwcRef in which the target can be found in case that the targetImplementationDataTypeElement is used.
        self.rootDataPrototypeRef: Optional[RefType] = None

        # Tags: xml.sequenceOffset=30 This is a target ImplementationDataTypeElement in case that the rootDataPrototype is composite and the target of ImplementationCompositeDataTypeSubElementInSwcRef is a subElement of the rootDataPrototype. Tags: xml.sequenceOffset=50
        self.targetImplementationDataTypeElementRef: Optional[RefType] = None

    def getBaseRef(self) -> Optional[RefType]:
        """
        System that defines the context in which the ImplementationDataTypeElement is defined. Tags: atp.Status=obsolete
        """
        return self.baseRef

    def setBaseRef(self, value: Optional[RefType]) -> ImplementationDataTypeElementInSystemRef:
        """
        System that defines the context in which the ImplementationDataTypeElement is defined. Tags: atp.Status=obsolete
        A None value is a no-op and does not overwrite an existing baseRef.
        """
        if value is not None:
            self.baseRef = value
        return self

    def getContextImplementationDataElementRefs(self) -> List[RefType]:
        """
        This is a context in case there are subelements with explicit types. The reference has to be ordered to properly reflect the nested structure. Tags: xml.sequenceOffset=40
        """
        return self.contextImplementationDataElementRefs

    def addContextImplementationDataElementRef(self, value: Optional[RefType]) -> ImplementationDataTypeElementInSystemRef:
        """
        This is a context in case there are subelements with explicit types. The reference has to be ordered to properly reflect the nested structure. Tags: xml.sequenceOffset=40
        A None value is a no-op and does not append anything.
        """
        if value is not None:
            self.contextImplementationDataElementRefs.append(value)
        return self

    def getContextPortPrototypeRef(self) -> Optional[RefType]:
        """
        This is the port providing/receiving the referenced DataPrototype. Tags: xml.sequenceOffset=20
        """
        return self.contextPortPrototypeRef

    def setContextPortPrototypeRef(self, value: Optional[RefType]) -> ImplementationDataTypeElementInSystemRef:
        """
        This is the port providing/receiving the referenced DataPrototype. Tags: xml.sequenceOffset=20
        A None value is a no-op and does not overwrite an existing contextPortPrototypeRef.
        """
        if value is not None:
            self.contextPortPrototypeRef = value
        return self

    def getContextSwcPrototypeRefs(self) -> List[RefType]:
        """
        This is the Software Component Prototype providing/receiving the referenced DataPrototype. Tags: xml.sequenceOffset=10
        """
        return self.contextSwcPrototypeRefs

    def addContextSwcPrototypeRef(self, value: Optional[RefType]) -> ImplementationDataTypeElementInSystemRef:
        """
        This is the Software Component Prototype providing/receiving the referenced DataPrototype. Tags: xml.sequenceOffset=10
        A None value is a no-op and does not append anything.
        """
        if value is not None:
            self.contextSwcPrototypeRefs.append(value)
        return self

    def getRootDataPrototypeRef(self) -> Optional[RefType]:
        """
        This refers to the AutosarDataPrototype which is typed by the implementationDatatype that may be: • the target of the ImplementationCompositeDataTypeSubElementInSwcRef in case that no targetImplementationDataTypeElement is used. • the context of the ImplementationCompositeDataTypeSubElementInSwcRef in which the target can be found in case that the targetImplementationDataTypeElement is used.
        """
        return self.rootDataPrototypeRef

    def setRootDataPrototypeRef(self, value: Optional[RefType]) -> ImplementationDataTypeElementInSystemRef:
        """
        This refers to the AutosarDataPrototype which is typed by the implementationDatatype that may be: • the target of the ImplementationCompositeDataTypeSubElementInSwcRef in case that no targetImplementationDataTypeElement is used. • the context of the ImplementationCompositeDataTypeSubElementInSwcRef in which the target can be found in case that the targetImplementationDataTypeElement is used.
        A None value is a no-op and does not overwrite an existing rootDataPrototypeRef.
        """
        if value is not None:
            self.rootDataPrototypeRef = value
        return self

    def getTargetImplementationDataTypeElementRef(self) -> Optional[RefType]:
        """
        Tags: xml.sequenceOffset=30 This is a target ImplementationDataTypeElement in case that the rootDataPrototype is composite and the target of ImplementationCompositeDataTypeSubElementInSwcRef is a subElement of the rootDataPrototype. Tags: xml.sequenceOffset=50
        """
        return self.targetImplementationDataTypeElementRef

    def setTargetImplementationDataTypeElementRef(self, value: Optional[RefType]) -> ImplementationDataTypeElementInSystemRef:
        """
        Tags: xml.sequenceOffset=30 This is a target ImplementationDataTypeElement in case that the rootDataPrototype is composite and the target of ImplementationCompositeDataTypeSubElementInSwcRef is a subElement of the rootDataPrototype. Tags: xml.sequenceOffset=50
        A None value is a no-op and does not overwrite an existing targetImplementationDataTypeElementRef.
        """
        if value is not None:
            self.targetImplementationDataTypeElementRef = value
        return self


class DataPrototypeReference(ARObject, ABC):
    """
    This meta-class provides the ability to reference a DataPrototype.
    """

    # DataPrototypeReference method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.18, p.787
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getTagId  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setTagId  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        if type(self) is DataPrototypeReference:
            raise TypeError("DataPrototypeReference is an abstract class.")
        super().__init__()

        # This attribute represents the ability to specify a tag-id for the serialization of a specific DataPrototype in the context of a (potentially deeply-nested) composite data structure.
        self.tagId: Optional[PositiveInteger] = None

    def getTagId(self) -> Optional[PositiveInteger]:
        """
        This attribute represents the ability to specify a tag-id for the serialization of a specific DataPrototype in the context of a (potentially deeply-nested) composite data structure.
        """
        return self.tagId

    def setTagId(self, value: Optional[PositiveInteger]) -> DataPrototypeReference:
        """
        This attribute represents the ability to specify a tag-id for the serialization of a specific DataPrototype in the context of a (potentially deeply-nested) composite data structure.
        A None value is a no-op and does not overwrite an existing tagId.
        """
        if value is not None:
            self.tagId = value
        return self


class DataPrototypeInPortInterfaceRef(DataPrototypeReference):
    """
    This class represents a RootDataPrototype that is typed by an ApplicationDataType or Implementation DataType or a DataTypeElement that is aggregated within a composite application data type (record or array).
    """

    # DataPrototypeInPortInterfaceRef method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.19, p.788
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDataPrototypeInClientServerInterface   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDataPrototypeInClientServerInterface   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDataPrototypeInSenderReceiverInterface [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDataPrototypeInSenderReceiverInterface [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This element defines a reference to a DataPrototype in the context of a ClientServerInterface. InstanceRef implemented by: DataPrototypeInClientServerInterfaceInstanceRef
        self.dataPrototypeInClientServerInterface: Optional[DataPrototypeInClientServerInterfaceInstanceRef] = None

        # This element defines a reference to a DataPrototype in the context of a SenderReceiverInterface. InstanceRef implemented by: DataPrototypeInSenderReceiverInterfaceInstanceRef
        self.dataPrototypeInSenderReceiverInterface: Optional[DataPrototypeInSenderReceiverInterfaceInstanceRef] = None

    def getDataPrototypeInClientServerInterface(self) -> Optional[DataPrototypeInClientServerInterfaceInstanceRef]:
        """
        This element defines a reference to a DataPrototype in the context of a ClientServerInterface. InstanceRef implemented by: DataPrototypeInClientServerInterfaceInstanceRef
        """
        return self.dataPrototypeInClientServerInterface

    def setDataPrototypeInClientServerInterface(self, value: Optional[DataPrototypeInClientServerInterfaceInstanceRef]) -> DataPrototypeInPortInterfaceRef:
        """
        This element defines a reference to a DataPrototype in the context of a ClientServerInterface. InstanceRef implemented by: DataPrototypeInClientServerInterfaceInstanceRef
        A None value is a no-op and does not overwrite an existing dataPrototypeInClientServerInterface.
        """
        if value is not None:
            self.dataPrototypeInClientServerInterface = value
        return self

    def getDataPrototypeInSenderReceiverInterface(self) -> Optional[DataPrototypeInSenderReceiverInterfaceInstanceRef]:
        """
        This element defines a reference to a DataPrototype in the context of a SenderReceiverInterface. InstanceRef implemented by: DataPrototypeInSenderReceiverInterfaceInstanceRef
        """
        return self.dataPrototypeInSenderReceiverInterface

    def setDataPrototypeInSenderReceiverInterface(self, value: Optional[DataPrototypeInSenderReceiverInterfaceInstanceRef]) -> DataPrototypeInPortInterfaceRef:
        """
        This element defines a reference to a DataPrototype in the context of a SenderReceiverInterface. InstanceRef implemented by: DataPrototypeInSenderReceiverInterfaceInstanceRef
        A None value is a no-op and does not overwrite an existing dataPrototypeInSenderReceiverInterface.
        """
        if value is not None:
            self.dataPrototypeInSenderReceiverInterface = value
        return self


class DataPrototypeTransformationProps(ARObject):
    """
    DataPrototypeTransformationProps allows to set the attributes for the different Transformation Technologies that are DataPrototype specific.
    """

    # DataPrototypeTransformationProps method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.17, p.787
    # Spec: R4.3.1/AUTOSAR_TPS_SystemTemplate.pdf, Table 7.18, p.473 (R4.3.1 legacy combine member)
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getDataPrototypeInPortInterfaceRef [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] setDataPrototypeInPortInterfaceRef [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDataPrototypeRef                [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R4.3.1
    # [x] setDataPrototypeRef                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R4.3.1
    # [x] getNetworkRepresentationProps      [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] setNetworkRepresentationProps      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTransformationPropsRef          [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R23-11
    # [x] setTransformationPropsRef          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Reference to a DataPrototype that is transported in the serialized ISignal.
        self.dataPrototypeInPortInterfaceRef: Optional[DataPrototypeReference] = None

        # Reference to a DataPrototype that is transported in the serialized ISignal.
        self.dataPrototypeRef: Optional[DataPrototypeWithApplicationDataTypeInSystemRef] = None

        # Specification of the actual network representation for the referenced primitive DataPrototype. If a network representation is provided then the baseType shall be used by the Transformer as input for the serialization/deserilaization. Stereotypes: atpSplitable Tags: atp.Splitkey=networkRepresentationProps
        self.networkRepresentationProps: Optional[SwDataDefProps] = None

        # Collection of AutosarDataPrototype related configuration settings for a transformer.
        self.transformationPropsRef: Optional[RefType] = None

    def getDataPrototypeInPortInterfaceRef(self) -> Optional[DataPrototypeReference]:
        """
        Reference to a DataPrototype that is transported in the serialized ISignal.
        """
        return self.dataPrototypeInPortInterfaceRef

    def setDataPrototypeInPortInterfaceRef(self, value: Optional[DataPrototypeReference]) -> DataPrototypeTransformationProps:
        """
        Reference to a DataPrototype that is transported in the serialized ISignal.
        A None value is a no-op and does not overwrite an existing dataPrototypeInPortInterfaceRef.
        """
        if value is not None:
            self.dataPrototypeInPortInterfaceRef = value
        return self

    def getDataPrototypeRef(self) -> Optional[DataPrototypeWithApplicationDataTypeInSystemRef]:
        """
        Reference to a DataPrototype that is transported in the serialized ISignal.
        """
        return self.dataPrototypeRef

    def setDataPrototypeRef(self, value: Optional[DataPrototypeWithApplicationDataTypeInSystemRef]) -> DataPrototypeTransformationProps:
        """
        Reference to a DataPrototype that is transported in the serialized ISignal.
        A None value is a no-op and does not overwrite an existing dataPrototypeRef.
        """
        if value is not None:
            self.dataPrototypeRef = value
        return self

    def getNetworkRepresentationProps(self) -> Optional[SwDataDefProps]:
        """
        Specification of the actual network representation for the referenced primitive DataPrototype. If a network representation is provided then the baseType shall be used by the Transformer as input for the serialization/deserilaization. Stereotypes: atpSplitable Tags: atp.Splitkey=networkRepresentationProps
        """
        return self.networkRepresentationProps

    def setNetworkRepresentationProps(self, value: Optional[SwDataDefProps]) -> DataPrototypeTransformationProps:
        """
        Specification of the actual network representation for the referenced primitive DataPrototype. If a network representation is provided then the baseType shall be used by the Transformer as input for the serialization/deserilaization. Stereotypes: atpSplitable Tags: atp.Splitkey=networkRepresentationProps
        A None value is a no-op and does not overwrite an existing networkRepresentationProps.
        """
        if value is not None:
            self.networkRepresentationProps = value
        return self

    def getTransformationPropsRef(self) -> Optional[RefType]:
        """
        Collection of AutosarDataPrototype related configuration settings for a transformer.
        """
        return self.transformationPropsRef

    def setTransformationPropsRef(self, value: Optional[RefType]) -> DataPrototypeTransformationProps:
        """
        Collection of AutosarDataPrototype related configuration settings for a transformer.
        A None value is a no-op and does not overwrite an existing transformationPropsRef.
        """
        if value is not None:
            self.transformationPropsRef = value
        return self


class EndToEndTransformationISignalProps(TransformationISignalProps):
    """
    Holds all the ISignal specific attributes for the EndToEndTransformer.
    """

    # EndToEndTransformationISignalProps method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.27, p.809
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addDataId             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDataIds            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getDataLength         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDataLength         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaxDataLength      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxDataLength      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMinDataLength      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMinDataLength      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSourceId           [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSourceId           [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # This represents a unique numerical identifier. Note: ID is used for protection against masquerading. The details concerning the maximum number of values (this information is specific for each E2E profile) applicable for this attribute are controlled by a semantic constraint that depends on the category of the EndToEnd Protection.
        self.dataIds: List[PositiveInteger] = []

        # Length of payload and E2E header in bits.
        self.dataLength: Optional[PositiveInteger] = None

        # Maximum length of payload and E2E header in bits.
        self.maxDataLength: Optional[PositiveInteger] = None

        # Minimum length of payload and E2E header in bits.
        self.minDataLength: Optional[PositiveInteger] = None

        # This attribute represents a unique numerical identifier identifying the source of a certain transmission. In case of C/S communication, this ID uniquely identifies the client. Note: ID is used for protection against masquerading. The details concerning the maximum number of values (this information is specific for each E2E profile) applicable for this attribute are controlled by a semantic constraint that depends on the category of the EndToEnd Protection.
        self.sourceId: Optional[PositiveInteger] = None

    def addDataId(self, value: Optional[PositiveInteger]) -> EndToEndTransformationISignalProps:
        """
        This represents a unique numerical identifier. Note: ID is used for protection against masquerading. The details concerning the maximum number of values (this information is specific for each E2E profile) applicable for this attribute are controlled by a semantic constraint that depends on the category of the EndToEnd Protection.
        A None value is a no-op and does not extend the dataIds list.
        """
        if value is not None:
            self.dataIds.append(value)
        return self

    def getDataIds(self) -> List[PositiveInteger]:
        """This represents a unique numerical identifier. Note: ID is used for protection against masquerading. The details concerning the maximum number of values (this information is specific for each E2E profile) applicable for this attribute are controlled by a semantic constraint that depends on the category of the EndToEnd Protection."""
        return self.dataIds

    def getDataLength(self) -> Optional[PositiveInteger]:
        """Length of payload and E2E header in bits."""
        return self.dataLength

    def setDataLength(self, value: Optional[PositiveInteger]) -> EndToEndTransformationISignalProps:
        """
        Length of payload and E2E header in bits.
        A None value is a no-op and does not overwrite an existing dataLength.
        """
        if value is not None:
            self.dataLength = value
        return self

    def getMaxDataLength(self) -> Optional[PositiveInteger]:
        """Maximum length of payload and E2E header in bits."""
        return self.maxDataLength

    def setMaxDataLength(self, value: Optional[PositiveInteger]) -> EndToEndTransformationISignalProps:
        """
        Maximum length of payload and E2E header in bits.
        A None value is a no-op and does not overwrite an existing maxDataLength.
        """
        if value is not None:
            self.maxDataLength = value
        return self

    def getMinDataLength(self) -> Optional[PositiveInteger]:
        """Minimum length of payload and E2E header in bits."""
        return self.minDataLength

    def setMinDataLength(self, value: Optional[PositiveInteger]) -> EndToEndTransformationISignalProps:
        """
        Minimum length of payload and E2E header in bits.
        A None value is a no-op and does not overwrite an existing minDataLength.
        """
        if value is not None:
            self.minDataLength = value
        return self

    def getSourceId(self) -> Optional[PositiveInteger]:
        """This attribute represents a unique numerical identifier identifying the source of a certain transmission. In case of C/S communication, this ID uniquely identifies the client. Note: ID is used for protection against masquerading. The details concerning the maximum number of values (this information is specific for each E2E profile) applicable for this attribute are controlled by a semantic constraint that depends on the category of the EndToEnd Protection."""
        return self.sourceId

    def setSourceId(self, value: Optional[PositiveInteger]) -> EndToEndTransformationISignalProps:
        """
        This attribute represents a unique numerical identifier identifying the source of a certain transmission. In case of C/S communication, this ID uniquely identifies the client. Note: ID is used for protection against masquerading. The details concerning the maximum number of values (this information is specific for each E2E profile) applicable for this attribute are controlled by a semantic constraint that depends on the category of the EndToEnd Protection.
        A None value is a no-op and does not overwrite an existing sourceId.
        """
        if value is not None:
            self.sourceId = value
        return self


class SOMEIPTransformationISignalProps(TransformationISignalProps):
    """
    The class SOMEIPTransformationISignalProps specifies ISignal specific configuration properties for SOME/IP transformer attributes.
    """

    # SOMEIPTransformationISignalProps method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.11, p.778
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                               [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getImplementsLegacyStringSerialization [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setImplementsLegacyStringSerialization [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getInterfaceVersion                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setInterfaceVersion                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIsDynamicLengthFieldSize            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIsDynamicLengthFieldSize            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMessageType                         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMessageType                         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSizeOfArrayLengthFields             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSizeOfArrayLengthFields             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSizeOfStringLengthFields            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSizeOfStringLengthFields            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSizeOfStructLengthFields            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSizeOfStructLengthFields            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSizeOfUnionLengthFields             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSizeOfUnionLengthFields             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] addTlvDataIdDefinitionRef              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getTlvDataIdDefinitionRefs             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11

    def __init__(self):
        super().__init__()

        # This attribute indicates that Strings in the SOME/IP message shall NOT be serialized according to the SOME/IP specification for Strings. If this attribute is set to true, BOM and null-termination shall NOT be added in the serialization for Strings in the payload. If this attribute is set to false (or not set) BOM and null-termination shall be added in the serialization for Strings in the payload according to the SOME/IP specification for Strings. NOTE! This attribute is not future safe, and will be removed in an upcoming AUTOSAR release!" Tags: atp.Status=obsolete
        self.implementsLegacyStringSerialization: Optional[Boolean] = None

        # The interface version the SOME/IP transformer shall use.
        self.interfaceVersion: Optional[PositiveInteger] = None

        # This attribute shall be used to determine the wire type in the context of using the TLV encoding.
        self.isDynamicLengthFieldSize: Optional[Boolean] = None

        # The Message Type which shall be placed into the SOME/IP header.
        self.messageType: Optional[SOMEIPMessageTypeEnum] = None

        # The size of all length fields (in Bytes) of fixed-size arrays or dynamic size arrays in the SOME/IP message. This attribute is valid for all available occurrences of fixed-size arrays or dynamic size arrays in the SOME/IP message.
        self.sizeOfArrayLengthFields: Optional[PositiveInteger] = None

        # The size of all length fields (in Bytes) of dynamic length strings in the SOME/IP message. This attribute is valid for all available occurrences of strings in the SOME/IP message.
        self.sizeOfStringLengthFields: Optional[PositiveInteger] = None

        # The size of all length fields (in Bytes) of structs in the SOME/IP message. This attribute is valid for all available occurrences of structures in the SOME/IP message. For a more fine granular modeling on the level of DataPrototypes the DataPrototypeTransformationProps shall be used.
        self.sizeOfStructLengthFields: Optional[PositiveInteger] = None

        # The size of all length fields (in Bytes) of unions in the SOME/IP message. This attribute is valid for all available occurrences of Unions in the SOME/IP message. For a more fine granular modeling on the level of DataPrototypes the DataPrototypeTransformationProps shall be used.
        self.sizeOfUnionLengthFields: Optional[PositiveInteger] = None

        # This reference identifies the TlvDataIdDefinitions relevant for the enclosing SOMEIPTransformationISignalProps
        self.tlvDataIdDefinitionRefs: List[RefType] = []

    def getImplementsLegacyStringSerialization(self) -> Optional[Boolean]:
        """
        This attribute indicates that Strings in the SOME/IP message shall NOT be serialized according to the SOME/IP specification for Strings. If this attribute is set to true, BOM and null-termination shall NOT be added in the serialization for Strings in the payload. If this attribute is set to false (or not set) BOM and null-termination shall be added in the serialization for Strings in the payload according to the SOME/IP specification for Strings. NOTE! This attribute is not future safe, and will be removed in an upcoming AUTOSAR release!" Tags: atp.Status=obsolete
        """
        return self.implementsLegacyStringSerialization

    def setImplementsLegacyStringSerialization(self, value: Optional[Boolean]) -> SOMEIPTransformationISignalProps:
        """
        This attribute indicates that Strings in the SOME/IP message shall NOT be serialized according to the SOME/IP specification for Strings. If this attribute is set to true, BOM and null-termination shall NOT be added in the serialization for Strings in the payload. If this attribute is set to false (or not set) BOM and null-termination shall be added in the serialization for Strings in the payload according to the SOME/IP specification for Strings. NOTE! This attribute is not future safe, and will be removed in an upcoming AUTOSAR release!" Tags: atp.Status=obsolete
        A None value is a no-op and does not overwrite an existing implementsLegacyStringSerialization.
        """
        if value is not None:
            self.implementsLegacyStringSerialization = value
        return self

    def getInterfaceVersion(self) -> Optional[PositiveInteger]:
        """
        The interface version the SOME/IP transformer shall use.
        """
        return self.interfaceVersion

    def setInterfaceVersion(self, value: Optional[PositiveInteger]) -> SOMEIPTransformationISignalProps:
        """
        The interface version the SOME/IP transformer shall use.
        A None value is a no-op and does not overwrite an existing interfaceVersion.
        """
        if value is not None:
            self.interfaceVersion = value
        return self

    def getIsDynamicLengthFieldSize(self) -> Optional[Boolean]:
        """
        This attribute shall be used to determine the wire type in the context of using the TLV encoding.
        """
        return self.isDynamicLengthFieldSize

    def setIsDynamicLengthFieldSize(self, value: Optional[Boolean]) -> SOMEIPTransformationISignalProps:
        """
        This attribute shall be used to determine the wire type in the context of using the TLV encoding.
        A None value is a no-op and does not overwrite an existing isDynamicLengthFieldSize.
        """
        if value is not None:
            self.isDynamicLengthFieldSize = value
        return self

    def getMessageType(self) -> Optional[SOMEIPMessageTypeEnum]:
        """
        The Message Type which shall be placed into the SOME/IP header.
        """
        return self.messageType

    def setMessageType(self, value: Optional[SOMEIPMessageTypeEnum]) -> SOMEIPTransformationISignalProps:
        """
        The Message Type which shall be placed into the SOME/IP header.
        A None value is a no-op and does not overwrite an existing messageType.
        """
        if value is not None:
            self.messageType = value
        return self

    def getSizeOfArrayLengthFields(self) -> Optional[PositiveInteger]:
        """
        The size of all length fields (in Bytes) of fixed-size arrays or dynamic size arrays in the SOME/IP message. This attribute is valid for all available occurrences of fixed-size arrays or dynamic size arrays in the SOME/IP message.
        """
        return self.sizeOfArrayLengthFields

    def setSizeOfArrayLengthFields(self, value: Optional[PositiveInteger]) -> SOMEIPTransformationISignalProps:
        """
        The size of all length fields (in Bytes) of fixed-size arrays or dynamic size arrays in the SOME/IP message. This attribute is valid for all available occurrences of fixed-size arrays or dynamic size arrays in the SOME/IP message.
        A None value is a no-op and does not overwrite an existing sizeOfArrayLengthFields.
        """
        if value is not None:
            self.sizeOfArrayLengthFields = value
        return self

    def getSizeOfStringLengthFields(self) -> Optional[PositiveInteger]:
        """
        The size of all length fields (in Bytes) of dynamic length strings in the SOME/IP message. This attribute is valid for all available occurrences of strings in the SOME/IP message.
        """
        return self.sizeOfStringLengthFields

    def setSizeOfStringLengthFields(self, value: Optional[PositiveInteger]) -> SOMEIPTransformationISignalProps:
        """
        The size of all length fields (in Bytes) of dynamic length strings in the SOME/IP message. This attribute is valid for all available occurrences of strings in the SOME/IP message.
        A None value is a no-op and does not overwrite an existing sizeOfStringLengthFields.
        """
        if value is not None:
            self.sizeOfStringLengthFields = value
        return self

    def getSizeOfStructLengthFields(self) -> Optional[PositiveInteger]:
        """
        The size of all length fields (in Bytes) of structs in the SOME/IP message. This attribute is valid for all available occurrences of structures in the SOME/IP message. For a more fine granular modeling on the level of DataPrototypes the DataPrototypeTransformationProps shall be used.
        """
        return self.sizeOfStructLengthFields

    def setSizeOfStructLengthFields(self, value: Optional[PositiveInteger]) -> SOMEIPTransformationISignalProps:
        """
        The size of all length fields (in Bytes) of structs in the SOME/IP message. This attribute is valid for all available occurrences of structures in the SOME/IP message. For a more fine granular modeling on the level of DataPrototypes the DataPrototypeTransformationProps shall be used.
        A None value is a no-op and does not overwrite an existing sizeOfStructLengthFields.
        """
        if value is not None:
            self.sizeOfStructLengthFields = value
        return self

    def getSizeOfUnionLengthFields(self) -> Optional[PositiveInteger]:
        """
        The size of all length fields (in Bytes) of unions in the SOME/IP message. This attribute is valid for all available occurrences of Unions in the SOME/IP message. For a more fine granular modeling on the level of DataPrototypes the DataPrototypeTransformationProps shall be used.
        """
        return self.sizeOfUnionLengthFields

    def setSizeOfUnionLengthFields(self, value: Optional[PositiveInteger]) -> SOMEIPTransformationISignalProps:
        """
        The size of all length fields (in Bytes) of unions in the SOME/IP message. This attribute is valid for all available occurrences of Unions in the SOME/IP message. For a more fine granular modeling on the level of DataPrototypes the DataPrototypeTransformationProps shall be used.
        A None value is a no-op and does not overwrite an existing sizeOfUnionLengthFields.
        """
        if value is not None:
            self.sizeOfUnionLengthFields = value
        return self

    def addTlvDataIdDefinitionRef(self, value: Optional[RefType]) -> SOMEIPTransformationISignalProps:
        """
        This reference identifies the TlvDataIdDefinitions relevant for the enclosing SOMEIPTransformationISignalProps
        A None value is a no-op and does not add to tlvDataIdDefinitionRefs.
        """
        if value is not None:
            self.tlvDataIdDefinitionRefs.append(value)
        return self

    def getTlvDataIdDefinitionRefs(self) -> List[RefType]:
        """
        This reference identifies the TlvDataIdDefinitions relevant for the enclosing SOMEIPTransformationISignalProps
        """
        return self.tlvDataIdDefinitionRefs


class UserDefinedTransformationISignalProps(TransformationISignalProps):
    """
    The UserDefinedTransformationISignalProps is used to specify ISignal specific configuration properties for custom transformers.
    """

    # UserDefinedTransformationISignalProps method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.28, p.828
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # (no own attributes; reader/writer coverage via the USER-DEFINED-TRANSFORMATION-I-SIGNAL-PROPS dispatch)

    def __init__(self):
        super().__init__()


class EndToEndTransformationComSpecProps(TransformationComSpecProps):
    """
    The class EndToEndTransformationIComSpecProps specifies port specific configuration properties for EndToEnd transformer attributes.
    """

    # EndToEndTransformationComSpecProps method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SoftwareComponentTemplate.pdf, Table 4.92, p.201
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                              [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getClearFromValidToInvalid            [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setClearFromValidToInvalid            [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDisableEndToEndCheck               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDisableEndToEndCheck               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDisableEndToEndStateMachine        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDisableEndToEndStateMachine        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getE2eProfileCompatibilityPropsRef    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setE2eProfileCompatibilityPropsRef    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaxDeltaCounter                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxDeltaCounter                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaxErrorStateInit                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxErrorStateInit                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaxErrorStateInvalid               [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxErrorStateInvalid               [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaxErrorStateValid                 [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxErrorStateValid                 [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaxNoNewOrRepeatedData             [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxNoNewOrRepeatedData             [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMinOkStateInit                     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMinOkStateInit                     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMinOkStateInvalid                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMinOkStateInvalid                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMinOkStateValid                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMinOkStateValid                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSyncCounterInit                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSyncCounterInit                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getWindowSizeInit                     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setWindowSizeInit                     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getWindowSizeInvalid                  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setWindowSizeInvalid                  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getWindowSizeValid                    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setWindowSizeValid                    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Clear monitoring window on transition from state Valid to state Invalid.
        self.clearFromValidToInvalid: Optional[Boolean] = None

        # Disables/Enables the E2E check. The E2Eheader is removed from the payload independent from the setting of this attribute.
        self.disableEndToEndCheck: Optional[Boolean] = None

        # Disables the E2EStateMachine (only E2E check functionality is performed)
        self.disableEndToEndStateMachine: Optional[Boolean] = None

        # Reference to additional settings for the E2E state machine.
        self.e2eProfileCompatibilityPropsRef: Optional[RefType] = None

        # Maximum allowed difference between two counter values of two consecutively received valid messages. For example, if the receiver gets data with counter 1 and MaxDeltaCounter is 3, then at the next reception the receiver can accept Counters with values 2, 3 or 4.
        self.maxDeltaCounter: Optional[PositiveInteger] = None

        # Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last WindowSize checks, for the state E2E_SM_INIT. The minimum value is 0.
        self.maxErrorStateInit: Optional[PositiveInteger] = None

        # Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last WindowSize checks, for the state E2E_SM_INVALID. The minimum value is 0.
        self.maxErrorStateInvalid: Optional[PositiveInteger] = None

        # Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last WindowSize checks, for the state E2E_SM_VALID. The minimum value is 0.
        self.maxErrorStateValid: Optional[PositiveInteger] = None

        # EndToEndTransformationDescription holds these attributes which are profile specific and have the same value for all E2E transformers.
        self.maxNoNewOrRepeatedData: Optional[PositiveInteger] = None

        # Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_INIT. The minimum value is 1.
        self.minOkStateInit: Optional[PositiveInteger] = None

        # Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_INVALID. The minimum value is 1.
        self.minOkStateInvalid: Optional[PositiveInteger] = None

        # Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_VALID. The minimum value is 1.
        self.minOkStateValid: Optional[PositiveInteger] = None

        # EndToEndTransformationDescription holds these attributes which are profile specific and have the same value for all E2E transformers.
        self.syncCounterInit: Optional[PositiveInteger] = None

        # Size of the monitoring window of state Init for the E2E state machine.
        self.windowSizeInit: Optional[PositiveInteger] = None

        # Size of the monitoring window of state Invalid for the E2E state machine.
        self.windowSizeInvalid: Optional[PositiveInteger] = None

        # Size of the monitoring window of state Valid for the E2E state machine.
        self.windowSizeValid: Optional[PositiveInteger] = None

    def getClearFromValidToInvalid(self) -> Optional[Boolean]:
        """
        Clear monitoring window on transition from state Valid to state Invalid.
        """
        return self.clearFromValidToInvalid

    def setClearFromValidToInvalid(self, value: Optional[Boolean]) -> EndToEndTransformationComSpecProps:
        """
        Clear monitoring window on transition from state Valid to state Invalid.
        A None value is a no-op and does not overwrite an existing clearFromValidToInvalid.
        """
        if value is not None:
            self.clearFromValidToInvalid = value
        return self

    def getDisableEndToEndCheck(self) -> Optional[Boolean]:
        """
        Disables/Enables the E2E check. The E2Eheader is removed from the payload independent from the setting of this attribute.
        """
        return self.disableEndToEndCheck

    def setDisableEndToEndCheck(self, value: Optional[Boolean]) -> EndToEndTransformationComSpecProps:
        """
        Disables/Enables the E2E check. The E2Eheader is removed from the payload independent from the setting of this attribute.
        A None value is a no-op and does not overwrite an existing disableEndToEndCheck.
        """
        if value is not None:
            self.disableEndToEndCheck = value
        return self

    def getDisableEndToEndStateMachine(self) -> Optional[Boolean]:
        """
        Disables the E2EStateMachine (only E2E check functionality is performed)
        """
        return self.disableEndToEndStateMachine

    def setDisableEndToEndStateMachine(self, value: Optional[Boolean]) -> EndToEndTransformationComSpecProps:
        """
        Disables the E2EStateMachine (only E2E check functionality is performed)
        A None value is a no-op and does not overwrite an existing disableEndToEndStateMachine.
        """
        if value is not None:
            self.disableEndToEndStateMachine = value
        return self

    def getE2eProfileCompatibilityPropsRef(self) -> Optional[RefType]:
        """
        Reference to additional settings for the E2E state machine.
        """
        return self.e2eProfileCompatibilityPropsRef

    def setE2eProfileCompatibilityPropsRef(self, value: Optional[RefType]) -> EndToEndTransformationComSpecProps:
        """
        Reference to additional settings for the E2E state machine.
        A None value is a no-op and does not overwrite an existing e2eProfileCompatibilityPropsRef.
        """
        if value is not None:
            self.e2eProfileCompatibilityPropsRef = value
        return self

    def getMaxDeltaCounter(self) -> Optional[PositiveInteger]:
        """
        Maximum allowed difference between two counter values of two consecutively received valid messages. For example, if the receiver gets data with counter 1 and MaxDeltaCounter is 3, then at the next reception the receiver can accept Counters with values 2, 3 or 4.
        """
        return self.maxDeltaCounter

    def setMaxDeltaCounter(self, value: Optional[PositiveInteger]) -> EndToEndTransformationComSpecProps:
        """
        Maximum allowed difference between two counter values of two consecutively received valid messages. For example, if the receiver gets data with counter 1 and MaxDeltaCounter is 3, then at the next reception the receiver can accept Counters with values 2, 3 or 4.
        A None value is a no-op and does not overwrite an existing maxDeltaCounter.
        """
        if value is not None:
            self.maxDeltaCounter = value
        return self

    def getMaxErrorStateInit(self) -> Optional[PositiveInteger]:
        """
        Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last WindowSize checks, for the state E2E_SM_INIT. The minimum value is 0.
        """
        return self.maxErrorStateInit

    def setMaxErrorStateInit(self, value: Optional[PositiveInteger]) -> EndToEndTransformationComSpecProps:
        """
        Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last WindowSize checks, for the state E2E_SM_INIT. The minimum value is 0.
        A None value is a no-op and does not overwrite an existing maxErrorStateInit.
        """
        if value is not None:
            self.maxErrorStateInit = value
        return self

    def getMaxErrorStateInvalid(self) -> Optional[PositiveInteger]:
        """
        Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last WindowSize checks, for the state E2E_SM_INVALID. The minimum value is 0.
        """
        return self.maxErrorStateInvalid

    def setMaxErrorStateInvalid(self, value: Optional[PositiveInteger]) -> EndToEndTransformationComSpecProps:
        """
        Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last WindowSize checks, for the state E2E_SM_INVALID. The minimum value is 0.
        A None value is a no-op and does not overwrite an existing maxErrorStateInvalid.
        """
        if value is not None:
            self.maxErrorStateInvalid = value
        return self

    def getMaxErrorStateValid(self) -> Optional[PositiveInteger]:
        """
        Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last WindowSize checks, for the state E2E_SM_VALID. The minimum value is 0.
        """
        return self.maxErrorStateValid

    def setMaxErrorStateValid(self, value: Optional[PositiveInteger]) -> EndToEndTransformationComSpecProps:
        """
        Maximal number of checks in which ProfileStatus equal to E2E_P_ERROR was determined, within the last WindowSize checks, for the state E2E_SM_VALID. The minimum value is 0.
        A None value is a no-op and does not overwrite an existing maxErrorStateValid.
        """
        if value is not None:
            self.maxErrorStateValid = value
        return self

    def getMaxNoNewOrRepeatedData(self) -> Optional[PositiveInteger]:
        """
        EndToEndTransformationDescription holds these attributes which are profile specific and have the same value for all E2E transformers.
        """
        return self.maxNoNewOrRepeatedData

    def setMaxNoNewOrRepeatedData(self, value: Optional[PositiveInteger]) -> EndToEndTransformationComSpecProps:
        """
        EndToEndTransformationDescription holds these attributes which are profile specific and have the same value for all E2E transformers.
        A None value is a no-op and does not overwrite an existing maxNoNewOrRepeatedData.
        """
        if value is not None:
            self.maxNoNewOrRepeatedData = value
        return self

    def getMinOkStateInit(self) -> Optional[PositiveInteger]:
        """
        Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_INIT. The minimum value is 1.
        """
        return self.minOkStateInit

    def setMinOkStateInit(self, value: Optional[PositiveInteger]) -> EndToEndTransformationComSpecProps:
        """
        Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_INIT. The minimum value is 1.
        A None value is a no-op and does not overwrite an existing minOkStateInit.
        """
        if value is not None:
            self.minOkStateInit = value
        return self

    def getMinOkStateInvalid(self) -> Optional[PositiveInteger]:
        """
        Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_INVALID. The minimum value is 1.
        """
        return self.minOkStateInvalid

    def setMinOkStateInvalid(self, value: Optional[PositiveInteger]) -> EndToEndTransformationComSpecProps:
        """
        Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_INVALID. The minimum value is 1.
        A None value is a no-op and does not overwrite an existing minOkStateInvalid.
        """
        if value is not None:
            self.minOkStateInvalid = value
        return self

    def getMinOkStateValid(self) -> Optional[PositiveInteger]:
        """
        Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_VALID. The minimum value is 1.
        """
        return self.minOkStateValid

    def setMinOkStateValid(self, value: Optional[PositiveInteger]) -> EndToEndTransformationComSpecProps:
        """
        Minimal number of checks in which ProfileStatus equal to E2E_P_OK was determined, within the last WindowSize checks, for the state E2E_SM_VALID. The minimum value is 1.
        A None value is a no-op and does not overwrite an existing minOkStateValid.
        """
        if value is not None:
            self.minOkStateValid = value
        return self

    def getSyncCounterInit(self) -> Optional[PositiveInteger]:
        """
        EndToEndTransformationDescription holds these attributes which are profile specific and have the same value for all E2E transformers.
        """
        return self.syncCounterInit

    def setSyncCounterInit(self, value: Optional[PositiveInteger]) -> EndToEndTransformationComSpecProps:
        """
        EndToEndTransformationDescription holds these attributes which are profile specific and have the same value for all E2E transformers.
        A None value is a no-op and does not overwrite an existing syncCounterInit.
        """
        if value is not None:
            self.syncCounterInit = value
        return self

    def getWindowSizeInit(self) -> Optional[PositiveInteger]:
        """
        Size of the monitoring window of state Init for the E2E state machine.
        """
        return self.windowSizeInit

    def setWindowSizeInit(self, value: Optional[PositiveInteger]) -> EndToEndTransformationComSpecProps:
        """
        Size of the monitoring window of state Init for the E2E state machine.
        A None value is a no-op and does not overwrite an existing windowSizeInit.
        """
        if value is not None:
            self.windowSizeInit = value
        return self

    def getWindowSizeInvalid(self) -> Optional[PositiveInteger]:
        """
        Size of the monitoring window of state Invalid for the E2E state machine.
        """
        return self.windowSizeInvalid

    def setWindowSizeInvalid(self, value: Optional[PositiveInteger]) -> EndToEndTransformationComSpecProps:
        """
        Size of the monitoring window of state Invalid for the E2E state machine.
        A None value is a no-op and does not overwrite an existing windowSizeInvalid.
        """
        if value is not None:
            self.windowSizeInvalid = value
        return self

    def getWindowSizeValid(self) -> Optional[PositiveInteger]:
        """
        Size of the monitoring window of state Valid for the E2E state machine.
        """
        return self.windowSizeValid

    def setWindowSizeValid(self, value: Optional[PositiveInteger]) -> EndToEndTransformationComSpecProps:
        """
        Size of the monitoring window of state Valid for the E2E state machine.
        A None value is a no-op and does not overwrite an existing windowSizeValid.
        """
        if value is not None:
            self.windowSizeValid = value
        return self


# Spec package …::SystemTemplate::Transformer::InstanceRef (Rule 0007 A)
# Imported at the bottom because the classes inherit from DataPrototypeReference /
# DataPrototypeInPortInterfaceRef defined above (circular-import safe).
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Transformer.InstanceRef import (  # noqa: F401,E402
    ApplicationDataPrototypeInSystemInstanceRef,
    DataPrototypeInClientServerInterfaceInstanceRef,
    DataPrototypeInSenderReceiverInterfaceInstanceRef,
    ImplementationDataTypeElementInPortInterfaceRef,
)


class SOMEIPTransformationDescription(TransformationDescription):
    """
    The SOMEIPTransformationDescription is used to specify SOME/IP transformer specific attributes.

    [constr_9282] Existence of SOMEIPTransformationDescription . alignment: For each SOMEIPTransformationDescription , the attribute alignment shall exist at the time when the System Description is complete . ()
    [constr_9283] Existence of SOMEIPTransformationDescription . byteOrder: For each SOMEIPTransformationDescription , the attribute byteOrder shall exist at the time when the System Description is complete . ()
    [constr_9284] Existence of SOMEIPTransformationDescription . interfaceVersion: For each SOMEIPTransformationDescription , the attribute interfaceVersion shall exist at the time when the System Description is complete . ()
    """

    # SOMEIPTransformationDescription method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.10, p.777
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAlignment              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setAlignment              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getByteOrder              [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setByteOrder              [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getInterfaceVersion       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setInterfaceVersion       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self):
        super().__init__()

        # Defines the padding for alignment purposes that will be added by the SOME/IP transformer after the serialized data of the variable data length data element. The alignment shall be specified in Bits.
        self.alignment: Optional[PositiveInteger] = None

        # Defines which byte order shall be serialized by the SOME/IP transformer
        self.byteOrder: Optional[ByteOrderEnum] = None

        # The interface version the SOME/IP transformer shall use.
        self.interfaceVersion: Optional[PositiveInteger] = None

    def getAlignment(self) -> Optional[PositiveInteger]:
        """
        Defines the padding for alignment purposes that will be added by the SOME/IP transformer after the serialized data of the variable data length data element. The alignment shall be specified in Bits.
        """
        return self.alignment

    def setAlignment(self, value: Optional[PositiveInteger]) -> SOMEIPTransformationDescription:
        """
        Defines the padding for alignment purposes that will be added by the SOME/IP transformer after the serialized data of the variable data length data element. The alignment shall be specified in Bits.
        A None value is a no-op and does not overwrite an existing alignment.
        """
        if value is not None:
            self.alignment = value
        return self

    def getByteOrder(self) -> Optional[ByteOrderEnum]:
        """
        Defines which byte order shall be serialized by the SOME/IP transformer
        """
        return self.byteOrder

    def setByteOrder(self, value: Optional[ByteOrderEnum]) -> SOMEIPTransformationDescription:
        """
        Defines which byte order shall be serialized by the SOME/IP transformer
        A None value is a no-op and does not overwrite an existing byteOrder.
        """
        if value is not None:
            self.byteOrder = value
        return self

    def getInterfaceVersion(self) -> Optional[PositiveInteger]:
        """
        The interface version the SOME/IP transformer shall use.
        """
        return self.interfaceVersion

    def setInterfaceVersion(self, value: Optional[PositiveInteger]) -> SOMEIPTransformationDescription:
        """
        The interface version the SOME/IP transformer shall use.
        A None value is a no-op and does not overwrite an existing interfaceVersion.
        """
        if value is not None:
            self.interfaceVersion = value
        return self


class UserDefinedTransformationDescription(TransformationDescription):
    """
    The UserDefinedTransformationDescription is used to specify details and documentation for custom transformers.
    """

    # UserDefinedTransformationDescription method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.7, p.771
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # (no own attributes; reader/writer coverage via the USER-DEFINED-TRANSFORMATION-DESCRIPTION dispatch)

    def __init__(self):
        super().__init__()


class TransformationProps(Identifiable, ABC):
    """
    This meta-class represents a abstract base class for transformation settings.
    """

    # TransformationProps method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.15, p.783
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    #
    # Table 7.15 has no Attribute rows (the column renders a single "-") and the XSD
    # TRANSFORMATION-PROPS group (AUTOSAR_00052.xsd l.125529) has an empty sequence, so
    # the class owns no attributes of its own. The reusable readTransformationProps /
    # writeTransformationProps helpers own the Identifiable level of the concrete subclass
    # elements (AP-SOMEIP-/SOMEIP-/USER-DEFINED-TRANSFORMATION-PROPS); aggregator dispatch
    # (TransformationPropsSet.transformationProps) is pending — the subclasses are later-wave
    # stubs.

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is TransformationProps:
            raise TypeError("TransformationProps is an abstract class.")

        super().__init__(parent, short_name)


class SOMEIPTransformationProps(TransformationProps):
    """
    The class SOMEIPTransformationProps specifies SOME/IP specific configuration properties.
    """

    # SOMEIPTransformationProps method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.16, p.783
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                    [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAlignment                [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setAlignment                [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSizeOfArrayLengthField   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSizeOfArrayLengthField   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSizeOfStringLengthField  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSizeOfStringLengthField  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSizeOfStructLengthField  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSizeOfStructLengthField  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSizeOfUnionLengthField   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSizeOfUnionLengthField   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # Rehoused from GeneralTemplateClasses.Identifiable per the Table 7.16 Base row (most-derived
    # base TransformationProps) and the Package row …::SystemTemplate::Transformer (Rule 0007).
    # The reader/writer call readTransformationProps/writeTransformationProps exactly once; the
    # XSD SOMEIP-TRANSFORMATION-PROPS group (AUTOSAR_00052.xsd l.111546) element order is
    # ALIGNMENT, SIZE-OF-ARRAY-LENGTH-FIELD, SIZE-OF-STRING-LENGTH-FIELD, SIZE-OF-STRUCT-LENGTH-FIELD,
    # SIZE-OF-UNION-LENGTH-FIELD. Aggregator dispatch (TransformationPropsSet.transformationProps)
    # is pending — TransformationPropsSet is a later-wave stub.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # Defines the padding for alignment purposes that will be added by the SOME/IP transformer after the serialized data of the variable data length data element. The alignment shall be specified in Bits.
        self.alignment: Optional[PositiveInteger] = None

        # This attribute describes the size of the length field (in Bytes) that will be put in front of the referenced Array in the SOME/IP message.
        self.sizeOfArrayLengthField: Optional[PositiveInteger] = None

        # This attribute describes the size of the length field (in Bytes) that will be put in front of the referenced String in the SOME/IP message.
        self.sizeOfStringLengthField: Optional[PositiveInteger] = None

        # This attribute describes the size of the length field (in Bytes) that will be put in front of a Structure in the SOME/IP message.
        self.sizeOfStructLengthField: Optional[PositiveInteger] = None

        # This attribute describes the size of the length field (in Bytes) that will be put in front of a Union in the SOME/IP message.
        self.sizeOfUnionLengthField: Optional[PositiveInteger] = None

    def getAlignment(self) -> Optional[PositiveInteger]:
        """
        Defines the padding for alignment purposes that will be added by the SOME/IP transformer after the serialized data of the variable data length data element. The alignment shall be specified in Bits.
        """
        return self.alignment

    def setAlignment(self, value: Optional[PositiveInteger]) -> SOMEIPTransformationProps:
        """
        Defines the padding for alignment purposes that will be added by the SOME/IP transformer after the serialized data of the variable data length data element. The alignment shall be specified in Bits.

        A None value is a no-op and does not overwrite an existing alignment.
        """
        if value is not None:
            self.alignment = value
        return self

    def getSizeOfArrayLengthField(self) -> Optional[PositiveInteger]:
        """
        This attribute describes the size of the length field (in Bytes) that will be put in front of the referenced Array in the SOME/IP message.
        """
        return self.sizeOfArrayLengthField

    def setSizeOfArrayLengthField(self, value: Optional[PositiveInteger]) -> SOMEIPTransformationProps:
        """
        This attribute describes the size of the length field (in Bytes) that will be put in front of the referenced Array in the SOME/IP message.

        A None value is a no-op and does not overwrite an existing sizeOfArrayLengthField.
        """
        if value is not None:
            self.sizeOfArrayLengthField = value
        return self

    def getSizeOfStringLengthField(self) -> Optional[PositiveInteger]:
        """
        This attribute describes the size of the length field (in Bytes) that will be put in front of the referenced String in the SOME/IP message.
        """
        return self.sizeOfStringLengthField

    def setSizeOfStringLengthField(self, value: Optional[PositiveInteger]) -> SOMEIPTransformationProps:
        """
        This attribute describes the size of the length field (in Bytes) that will be put in front of the referenced String in the SOME/IP message.

        A None value is a no-op and does not overwrite an existing sizeOfStringLengthField.
        """
        if value is not None:
            self.sizeOfStringLengthField = value
        return self

    def getSizeOfStructLengthField(self) -> Optional[PositiveInteger]:
        """
        This attribute describes the size of the length field (in Bytes) that will be put in front of a Structure in the SOME/IP message.
        """
        return self.sizeOfStructLengthField

    def setSizeOfStructLengthField(self, value: Optional[PositiveInteger]) -> SOMEIPTransformationProps:
        """
        This attribute describes the size of the length field (in Bytes) that will be put in front of a Structure in the SOME/IP message.

        A None value is a no-op and does not overwrite an existing sizeOfStructLengthField.
        """
        if value is not None:
            self.sizeOfStructLengthField = value
        return self

    def getSizeOfUnionLengthField(self) -> Optional[PositiveInteger]:
        """
        This attribute describes the size of the length field (in Bytes) that will be put in front of a Union in the SOME/IP message.
        """
        return self.sizeOfUnionLengthField

    def setSizeOfUnionLengthField(self, value: Optional[PositiveInteger]) -> SOMEIPTransformationProps:
        """
        This attribute describes the size of the length field (in Bytes) that will be put in front of a Union in the SOME/IP message.

        A None value is a no-op and does not overwrite an existing sizeOfUnionLengthField.
        """
        if value is not None:
            self.sizeOfUnionLengthField = value
        return self


class UserDefinedTransformationProps(TransformationProps):
    """
    The class UserDefinedTransformationProps specifies specific configuration properties of a user defined serializer.
    """

    # UserDefinedTransformationProps method parity checklist:
    # Spec: AUTOSAR_CP_TPS_SystemTemplate.pdf, Table 7.29, p.829
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    #
    # Table 7.29 has no Attribute rows (the column renders a single "-") and the XSD
    # USER-DEFINED-TRANSFORMATION-PROPS group (AUTOSAR_00052.xsd l.129197) has an empty
    # sequence, so the class owns no attributes of its own. Rehoused from
    # GeneralTemplateClasses.Identifiable per the Table 7.29 Base row (most-derived base
    # TransformationProps) and the Package row …::SystemTemplate::Transformer (Rule 0007).
    # The reader/writer call readTransformationProps/writeTransformationProps exactly once.
    # Aggregator dispatch (TransformationPropsSet.transformationProps) is pending —
    # TransformationPropsSet is a later-wave stub.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)
