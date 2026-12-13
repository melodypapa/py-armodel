from __future__ import annotations
from abc import ABC
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import (
    ARObject,
    DiagnosticSupportInfoByte,
)
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ARPackage import ARElement
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.Identifiable import Identifiable
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Boolean, PositiveInteger
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.StereotypeMixins import VariationPointCapable
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.RPTScenario import IdentCaption
from typing import TYPE_CHECKING, List, Optional, cast

if TYPE_CHECKING:
    from armodel.models.M2.AUTOSARTemplates.CommonStructure.ImplementationDataTypes import ArraySizeSemanticsEnum
    from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import DiagnosticParameterSupportInfo
    from armodel.models.M2.MSR.DataDictionary.DataDefProperties import SwDataDefProps

__all__ = [
    "DiagnosticAbstractDataIdentifier",
    "DiagnosticAbstractParameter",
    "DiagnosticCommonElement",
    "DiagnosticDataElement",
    "DiagnosticDataIdentifier",
    "DiagnosticDynamicDataIdentifier",
    "DiagnosticParameter",
    "DiagnosticParameterElement",
    "DiagnosticParameterIdent",
]


class DiagnosticCommonElement(ARElement, ABC):
    """This meta-class represents a common base class for all diagnostic elements. It does not contribute any specific functionality other than the ability to become the target of a reference."""

    # DiagnosticCommonElement method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.1, p.33
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is DiagnosticCommonElement:
            raise TypeError("DiagnosticCommonElement is an abstract class.")
        super().__init__(parent, short_name)


class DiagnosticAbstractParameter(ARObject, ABC):
    """
    This meta-class represents an abstract base class for modeling a diagnostic parameter.

    [constr_1790] Existence of attribute DiagnosticAbstractParameter.bitOffset: For each DiagnosticParameter, attribute bitOffset shall exist at the time when the DEXT is complete.
    [constr_1470] Value of DiagnosticAbstractParameter.bitOffset: The value of DiagnosticAbstractParameter.bitOffset shall only be set to a multiple of 8 at the time when the DEXT is complete.
    """

    # DiagnosticAbstractParameter method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.8, p.37
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__           [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getBitOffset       [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setBitOffset       [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createDataElement  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDataElement     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getParameterSize   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setParameterSize   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    #
    # Subclasses: DiagnosticParameter (Table 4.5), DiagnosticParameterElement
    # (Table 4.6). PDF Mult of dataElement is 0..1 — the XSD resolves the
    # atpVariation/atpSplitable stereotypes into the DATA-ELEMENTS wrapper with an
    # unbounded choice (single-field model stays PDF-correct, Rule 0001.4); the
    # wrapper is absorbed by the reusable read/write helpers (Rule 0001.7).
    # __init__ calls ARObject.__init__ directly (Referrable precedent): cooperative
    # super() would dispatch to Identifiable.__init__(parent, short_name) under the
    # DiagnosticParameterElement(DiagnosticAbstractParameter, Identifiable) MRO and
    # fail on missing arguments.

    def __init__(self):
        if type(self) is DiagnosticAbstractParameter:
            raise TypeError("DiagnosticAbstractParameter is an abstract class.")

        ARObject.__init__(self)

        # This represents the bitOffset of the DiagnosticParameter. The value of the bitOffset shall always be interpreted as relative to the start of the enclosing DiagnosticData Identifier, DiagnosticParameterIdentifier, or Diagnostic RoutineSubfunction.
        self.bitOffset: Optional[PositiveInteger] = None

        # This represents the related dataElement of the Diagnostic Parameter
        self.dataElement: Optional[DiagnosticDataElement] = None

        # This attribute allows for the specification of the parameter size. This information is relevant if there is a gap between one diagnostic parameter and the following diagnostic parameter (or the tail of the telegram). The unit is bit and the values shall be multiples of 8.
        self.parameterSize: Optional[PositiveInteger] = None

    def getBitOffset(self) -> Optional[PositiveInteger]:
        """
        This represents the bitOffset of the DiagnosticParameter. The value of the bitOffset shall always be interpreted as relative to the start of the enclosing DiagnosticData Identifier, DiagnosticParameterIdentifier, or Diagnostic RoutineSubfunction.
        """
        return self.bitOffset

    def setBitOffset(self, value: Optional[PositiveInteger]) -> DiagnosticAbstractParameter:
        """
        This represents the bitOffset of the DiagnosticParameter. The value of the bitOffset shall always be interpreted as relative to the start of the enclosing DiagnosticData Identifier, DiagnosticParameterIdentifier, or Diagnostic RoutineSubfunction.
        A None value is a no-op and does not overwrite an existing bitOffset.
        """
        if value is not None:
            self.bitOffset = value
        return self

    def createDataElement(self, short_name: str) -> DiagnosticDataElement:
        """
        This represents the related dataElement of the Diagnostic Parameter
        The existing data element is returned when the short name already exists (no duplicate creation).
        """
        if self.dataElement is None or self.dataElement.getShortName() != short_name:
            self.dataElement = DiagnosticDataElement(self, short_name)
        return self.dataElement

    def getDataElement(self) -> Optional[DiagnosticDataElement]:
        """
        This represents the related dataElement of the Diagnostic Parameter
        """
        return self.dataElement

    def getParameterSize(self) -> Optional[PositiveInteger]:
        """
        This attribute allows for the specification of the parameter size. This information is relevant if there is a gap between one diagnostic parameter and the following diagnostic parameter (or the tail of the telegram). The unit is bit and the values shall be multiples of 8.
        """
        return self.parameterSize

    def setParameterSize(self, value: Optional[PositiveInteger]) -> DiagnosticAbstractParameter:
        """
        This attribute allows for the specification of the parameter size. This information is relevant if there is a gap between one diagnostic parameter and the following diagnostic parameter (or the tail of the telegram). The unit is bit and the values shall be multiples of 8.
        A None value is a no-op and does not overwrite an existing parameterSize.
        """
        if value is not None:
            self.parameterSize = value
        return self


class DiagnosticParameter(DiagnosticAbstractParameter, VariationPointCapable):
    """
    This meta-class represents the ability to describe information relevant for the execution of a specific diagnostic service, i.e. it can be taken to parameterize the service.
    """

    # DiagnosticParameter method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.5, p.36
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__        [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createIdent     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIdent        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getSupportInfo  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSupportInfo  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # getVariationPoint / setVariationPoint provided by the VariationPointCapable base (mixin) — no spec row (stereotype-inherent)

    def __init__(self):
        super().__init__()

        # The aggregation in the role ident provides the ability to make the DiagnosticAbstractParameter identifiable. From the semantical point of view, the AbstractDiagnostic Parameter is considered a first-class Identifiable and therefore the aggregation in the role ident shall always exist (until it may be possible to let AbstractDiagnostic Parameter directly inherit from Identifiable). Stereotypes: atpIdentityContributor
        self.ident: Optional[DiagnosticParameterIdent] = None

        # This attribute represents the ability to define which bit of the support info byte is representing this part of the PID.
        self.supportInfo: Optional[DiagnosticParameterSupportInfo] = None

    def createIdent(self, short_name: str) -> DiagnosticParameterIdent:
        """
        The aggregation in the role ident provides the ability to make the DiagnosticAbstractParameter identifiable. From the semantical point of view, the AbstractDiagnostic Parameter is considered a first-class Identifiable and therefore the aggregation in the role ident shall always exist (until it may be possible to let AbstractDiagnostic Parameter directly inherit from Identifiable). Stereotypes: atpIdentityContributor
        The existing ident is returned when the short name already exists (no duplicate creation).
        """
        if self.ident is None or self.ident.getShortName() != short_name:
            self.ident = DiagnosticParameterIdent(self, short_name)
        return self.ident

    def getIdent(self) -> Optional[DiagnosticParameterIdent]:
        """
        The aggregation in the role ident provides the ability to make the DiagnosticAbstractParameter identifiable. From the semantical point of view, the AbstractDiagnostic Parameter is considered a first-class Identifiable and therefore the aggregation in the role ident shall always exist (until it may be possible to let AbstractDiagnostic Parameter directly inherit from Identifiable). Stereotypes: atpIdentityContributor
        """
        return self.ident

    def getSupportInfo(self) -> Optional[DiagnosticParameterSupportInfo]:
        """
        This attribute represents the ability to define which bit of the support info byte is representing this part of the PID.
        """
        return self.supportInfo

    def setSupportInfo(self, value: Optional[DiagnosticParameterSupportInfo]) -> DiagnosticParameter:
        """
        This attribute represents the ability to define which bit of the support info byte is representing this part of the PID.
        A None value is a no-op and does not overwrite an existing supportInfo.
        """
        if value is not None:
            self.supportInfo = value
        return self


class DiagnosticParameterElement(DiagnosticAbstractParameter, Identifiable):
    """
    This meta-class represents an element of a DiagnosticParameter if the DiagnosticParameter represents a structure.

    [constr_10369] Existence of attributes of DiagnosticParameterElement depending on the value of attribute category: LEAF — arraySize No, subElement No, dataElement Yes; ARRAY — arraySize Yes, subElement Yes (if dataElement does not exist), dataElement Yes (if subElement does not exist); STRUCTURE — arraySize No, subElement Yes, dataElement No. This rule shall be imposed at the time when the DEXT is complete.
    """

    # DiagnosticParameterElement method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.6, p.36
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getArraySize      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setArraySize      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createSubElement  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSubElements    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    #
    # Inherited DiagnosticAbstractParameter attributes (bitOffset, dataElement,
    # parameterSize — Table 4.8) live on the base class queued within this batch.

    def __init__(self, parent: ARObject, short_name: str):
        DiagnosticAbstractParameter.__init__(self)
        Identifiable.__init__(self, parent, short_name)

        # This attribute indicates that the enclosing Diagnostic ParameterElement represents an array and configures the array size in terms of the number of elements of the array.
        self.arraySize: Optional[PositiveInteger] = None

        # This collection represents the sub-elements on the next lower level.
        self.subElements: List[DiagnosticParameterElement] = []

    def getArraySize(self) -> Optional[PositiveInteger]:
        """
        This attribute indicates that the enclosing Diagnostic ParameterElement represents an array and configures the array size in terms of the number of elements of the array.
        """
        return self.arraySize

    def setArraySize(self, value: Optional[PositiveInteger]) -> DiagnosticParameterElement:
        """
        This attribute indicates that the enclosing Diagnostic ParameterElement represents an array and configures the array size in terms of the number of elements of the array.
        A None value is a no-op and does not overwrite an existing arraySize.
        """
        if value is not None:
            self.arraySize = value
        return self

    def createSubElement(self, short_name: str) -> DiagnosticParameterElement:
        """
        This collection represents the sub-elements on the next lower level.
        The existing sub element is returned when the short name already exists (no duplicate creation).
        """
        if not self.IsReferrableElementExists(short_name, DiagnosticParameterElement):
            sub_element = DiagnosticParameterElement(self, short_name)
            self.addReferrableElement(sub_element)
            self.subElements.append(sub_element)
        return cast(DiagnosticParameterElement, self.getReferrableElement(short_name, DiagnosticParameterElement))

    def getSubElements(self) -> List[DiagnosticParameterElement]:
        """
        This collection represents the sub-elements on the next lower level.
        """
        return self.subElements


class DiagnosticParameterIdent(IdentCaption):
    """
    This meta-class has been created to introduce the ability to become referenced into the meta-class AbstractDiagnosticParameter without breaking backwards compatibility.
    """

    # DiagnosticParameterIdent method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.7, p.37
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__          [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] createSubElement  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSubElements    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    #
    # XSD complexType DIAGNOSTIC-PARAMETER-IDENT (AUTOSAR_00052.xsd l.40756): the
    # ATP-CLASSIFIER / ATP-FEATURE / ATP-STRUCTURE-ELEMENT / IDENT-CAPTION /
    # DIAGNOSTIC-SERVICE-MAPPING-DIAG-TARGET groups are empty sequences — only the
    # Identifiable identity groups and SUB-ELEMENTS are serialized.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This collection represents the subElements on the top level.
        self.subElements: List[DiagnosticParameterElement] = []

    def createSubElement(self, short_name: str) -> DiagnosticParameterElement:
        """
        This collection represents the subElements on the top level.
        The existing sub element is returned when the short name already exists (no duplicate creation).
        """
        if not self.IsReferrableElementExists(short_name, DiagnosticParameterElement):
            sub_element = DiagnosticParameterElement(self, short_name)
            self.addReferrableElement(sub_element)
            self.subElements.append(sub_element)
        return cast(DiagnosticParameterElement, self.getReferrableElement(short_name, DiagnosticParameterElement))

    def getSubElements(self) -> List[DiagnosticParameterElement]:
        """
        This collection represents the subElements on the top level.
        """
        return self.subElements


class DiagnosticAbstractDataIdentifier(DiagnosticCommonElement, ABC):
    """
    This meta-class represents an abstract base class for the modeling of a diagnostic data identifier (DID).

    [constr_1793] Existence of attribute DiagnosticAbstractDataIdentifier.id: For each DiagnosticAbstractDataIdentifier, attribute id shall exist at the time when the DEXT is complete.
    """

    # DiagnosticAbstractDataIdentifier method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.4, p.34
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getId     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setId     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        if type(self) is DiagnosticAbstractDataIdentifier:
            raise TypeError("DiagnosticAbstractDataIdentifier is an abstract class.")

        super().__init__(parent, short_name)

        # This is the numerical identifier used to identify the DiagnosticAbstractDataIdentifier in the scope of diagnostic workflow Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime
        self.id: Optional[PositiveInteger] = None

    def getId(self) -> Optional[PositiveInteger]:
        """
        This is the numerical identifier used to identify the DiagnosticAbstractDataIdentifier in the scope of diagnostic workflow Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime
        """
        return self.id

    def setId(self, value: Optional[PositiveInteger]) -> DiagnosticAbstractDataIdentifier:
        """
        This is the numerical identifier used to identify the DiagnosticAbstractDataIdentifier in the scope of diagnostic workflow Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime
        A None value is a no-op and does not overwrite an existing id.
        """
        if value is not None:
            self.id = value
        return self


class DiagnosticDataIdentifier(DiagnosticAbstractDataIdentifier):
    """
    This meta-class represents the ability to model a diagnostic data identifier (DID) that is fully specified regarding the payload at configuration-time. Tags: atp.recommendedPackage=DiagnosticDataIdentifiers

    [constr_1792] Existence of DiagnosticDataIdentifier.dataElement: For each DiagnosticDataIdentifier, the aggregation of DiagnosticParameter in the role dataElement shall exist at lest once at the time when the DEXT is complete.
    """

    # DiagnosticDataIdentifier method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.2, p.34
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__            [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] addDataElement      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getDataElements     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] getDidSize          [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setDidSize          [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getRepresentsVin    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setRepresentsVin    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSupportInfoByte  [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSupportInfoByte  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This is the dataElement associated with the Diagnostic DataIdentifier. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=dataElement.bitOffset, data Element.ident.shortName, dataElement.variation Point.shortLabel vh.latestBindingTime=postBuild
        self.dataElements: List[DiagnosticParameter] = []

        # This attribute indicates the size in bytes of the Diagnostic DataIdentifier.
        self.didSize: Optional[PositiveInteger] = None

        # This attributes indicates whether the specific Diagnostic DataIdentifier represents the vehicle identification.
        self.representsVin: Optional[Boolean] = None

        # This attribute represents the supported information associated with the DiagnosticDataIdentifier.
        self.supportInfoByte: Optional[DiagnosticSupportInfoByte] = None

    def addDataElement(self, value: Optional[DiagnosticParameter]) -> DiagnosticDataIdentifier:
        """
        This is the dataElement associated with the Diagnostic DataIdentifier. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=dataElement.bitOffset, data Element.ident.shortName, dataElement.variation Point.shortLabel vh.latestBindingTime=postBuild
        A None value is a no-op and does not append a dataElement.
        """
        if value is not None:
            self.dataElements.append(value)
        return self

    def getDataElements(self) -> List[DiagnosticParameter]:
        """
        This is the dataElement associated with the Diagnostic DataIdentifier. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=dataElement.bitOffset, data Element.ident.shortName, dataElement.variation Point.shortLabel vh.latestBindingTime=postBuild
        """
        return self.dataElements

    def getDidSize(self) -> Optional[PositiveInteger]:
        """
        This attribute indicates the size in bytes of the Diagnostic DataIdentifier.
        """
        return self.didSize

    def setDidSize(self, value: Optional[PositiveInteger]) -> DiagnosticDataIdentifier:
        """
        This attribute indicates the size in bytes of the Diagnostic DataIdentifier.
        A None value is a no-op and does not overwrite an existing didSize.
        """
        if value is not None:
            self.didSize = value
        return self

    def getRepresentsVin(self) -> Optional[Boolean]:
        """
        This attributes indicates whether the specific Diagnostic DataIdentifier represents the vehicle identification.
        """
        return self.representsVin

    def setRepresentsVin(self, value: Optional[Boolean]) -> DiagnosticDataIdentifier:
        """
        This attributes indicates whether the specific Diagnostic DataIdentifier represents the vehicle identification.
        A None value is a no-op and does not overwrite an existing representsVin.
        """
        if value is not None:
            self.representsVin = value
        return self

    def getSupportInfoByte(self) -> Optional[DiagnosticSupportInfoByte]:
        """
        This attribute represents the supported information associated with the DiagnosticDataIdentifier.
        """
        return self.supportInfoByte

    def setSupportInfoByte(self, value: Optional[DiagnosticSupportInfoByte]) -> DiagnosticDataIdentifier:
        """
        This attribute represents the supported information associated with the DiagnosticDataIdentifier.
        A None value is a no-op and does not overwrite an existing supportInfoByte.
        """
        if value is not None:
            self.supportInfoByte = value
        return self


class DiagnosticDynamicDataIdentifier(DiagnosticAbstractDataIdentifier):
    """This meta-class represents the ability to define a diagnostic data identifier (DID) at run-time. Tags: atp.recommendedPackage=DiagnosticDataIdentifiers"""

    # DiagnosticDynamicDataIdentifier method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.3, p.34
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # (no own attributes; base id coverage via readDiagnosticAbstractDataIdentifier/writeDiagnosticAbstractDataIdentifier, own coverage via the DIAGNOSTIC-DYNAMIC-DATA-IDENTIFIER dispatch)

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class DiagnosticDataElement(Identifiable, VariationPointCapable):
    """
    This meta-class represents the ability to describe a concrete piece of data to be taken into account for diagnostic purposes.

    [constr_1394] Value of DiagnosticDataElement.maxNumberOfElements depending on its existence: If the attribute DiagnosticDataElement.maxNumberOfElements exists then its value shall be greater than 0 at the time when the DEXT is complete.
    """

    # DiagnosticDataElement method parity checklist:
    # Spec: AUTOSAR_CP_TPS_DiagnosticExtractTemplate.pdf, Table 4.9, p.41
    # Spec verified: R23-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__                  [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getArraySizeSemantics     [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setArraySizeSemantics     [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getMaxNumberOfElements    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setMaxNumberOfElements    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getScalingInfoSize        [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setScalingInfoSize        [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getSwDataDefProps         [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setSwDataDefProps         [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # getVariationPoint / setVariationPoint provided by the VariationPointCapable base (mixin) — no spec row (stereotype-inherent)
    #
    # VP-capable per Rule 0020: XSD group DIAGNOSTIC-DATA-ELEMENT (AUTOSAR_00052.xsd
    # l.34124) carries VARIATION-POINT with "Applicable for:
    # DiagnosticAbstractParameter.dataElement", sequenceOffset=10000 → last.
    # swDataDefProps is a plain ARObject child (no Referrable) → set/get pair per
    # Rule 0001.6, serialized through the shared SW-DATA-DEF-PROPS helpers.
    # ArraySizeSemanticsEnum / SwDataDefProps are cross-package types imported back
    # into this package — TYPE_CHECKING annotation names per the file-wide pattern
    # (AdminData, Annotation, …); a bottom-of-module runtime import explodes the
    # CommonStructure hub mid-bootstrap (Rule 0005 deviation recorded), so nothing
    # pins those two annotations at runtime.

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This attribute controls the meaning of the value of the array size.
        self.arraySizeSemantics: Optional[ArraySizeSemanticsEnum] = None

        # The existence of this attribute turns the data instance into an array of data. The attribute determines the size of the array in terms of how many elements the array can take.
        self.maxNumberOfElements: Optional[PositiveInteger] = None

        # Size in bytes of scaling information for the DiagnosticData Element if used with DiagnosticReadScalingDataBy Identifier
        self.scalingInfoSize: Optional[PositiveInteger] = None

        # This property allows to specify data definition properties in order to support the definition of e.g. computation formulae and data constraints.
        self.swDataDefProps: Optional[SwDataDefProps] = None

    def getArraySizeSemantics(self) -> Optional[ArraySizeSemanticsEnum]:
        """
        This attribute controls the meaning of the value of the array size.
        """
        return self.arraySizeSemantics

    def setArraySizeSemantics(self, value: Optional[ArraySizeSemanticsEnum]) -> DiagnosticDataElement:
        """
        This attribute controls the meaning of the value of the array size.
        A None value is a no-op and does not overwrite an existing arraySizeSemantics.
        """
        if value is not None:
            self.arraySizeSemantics = value
        return self

    def getMaxNumberOfElements(self) -> Optional[PositiveInteger]:
        """
        The existence of this attribute turns the data instance into an array of data. The attribute determines the size of the array in terms of how many elements the array can take.
        """
        return self.maxNumberOfElements

    def setMaxNumberOfElements(self, value: Optional[PositiveInteger]) -> DiagnosticDataElement:
        """
        The existence of this attribute turns the data instance into an array of data. The attribute determines the size of the array in terms of how many elements the array can take.
        A None value is a no-op and does not overwrite an existing maxNumberOfElements.
        """
        if value is not None:
            self.maxNumberOfElements = value
        return self

    def getScalingInfoSize(self) -> Optional[PositiveInteger]:
        """
        Size in bytes of scaling information for the DiagnosticData Element if used with DiagnosticReadScalingDataBy Identifier
        """
        return self.scalingInfoSize

    def setScalingInfoSize(self, value: Optional[PositiveInteger]) -> DiagnosticDataElement:
        """
        Size in bytes of scaling information for the DiagnosticData Element if used with DiagnosticReadScalingDataBy Identifier
        A None value is a no-op and does not overwrite an existing scalingInfoSize.
        """
        if value is not None:
            self.scalingInfoSize = value
        return self

    def getSwDataDefProps(self) -> Optional[SwDataDefProps]:
        """
        This property allows to specify data definition properties in order to support the definition of e.g. computation formulae and data constraints.
        """
        return self.swDataDefProps

    def setSwDataDefProps(self, value: Optional[SwDataDefProps]) -> DiagnosticDataElement:
        """
        This property allows to specify data definition properties in order to support the definition of e.g. computation formulae and data constraints.
        A None value is a no-op and does not overwrite an existing swDataDefProps.
        """
        if value is not None:
            self.swDataDefProps = value
        return self
