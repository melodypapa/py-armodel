from typing import List

from armodel.models.M2.AUTOSARTemplates.AdaptivePlatform.ApplicationDesign.PortInterface import Field
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.ArObject import ARObject
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.Datatypes import ApplicationDataType
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.Datatype.DataPrototypes import VariableDataPrototype
from armodel.models.M2.AUTOSARTemplates.SWComponentTemplate.PortInterface import ClientServerOperation, PortInterface


class ApplicationDeferredDataType(ApplicationDataType):
    """A placeholder data type in which the precise application data type is deferred to a later stage."""

    # ApplicationDeferredDataType method parity checklist:
    # Spec: AUTOSAR_FO_TPS_AbstractPlatformSpecification.pdf, Table 3.17, p.39
    # Spec verified: R26-11
    # Releases: R20-11 - R26-11
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__     [x] impl  [x] docstring  [x] test  [x] reader  [x] writer  R26-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)


class ApplicationInterface(PortInterface):
    """
    This represents the ability to define a PortInterface that consists of a composition of commands (method calls), indications (events) and attributes (fields) Tags: atp.Status=draft atp.recommendedPackage=Interfaces
    """

    # ApplicationInterface method parity checklist:
    # Spec: AUTOSAR_FO_TPS_AbstractPlatformSpecification.pdf, Table 3.7, p.28
    # Columns: impl / docstring / test / reader / writer / release   ([—] = no XML element)
    # [x] __init__         [x] impl  [x] docstring  [x] test  [—] reader  [—] writer  R23-11
    # [x] getAttributes    [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setAttributes    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createAttribute  [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getCommands      [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setCommands      [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createCommand    [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] getIndications   [x] impl  [x] docstring  [x] test  [—] reader  [x] writer  R23-11
    # [x] setIndications   [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11
    # [x] createIndication [x] impl  [x] docstring  [x] test  [x] reader  [—] writer  R23-11

    def __init__(self, parent: ARObject, short_name: str):
        super().__init__(parent, short_name)

        # This represents the set of attributes defined in the context of an Abstract Platform ApplicationInterface. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=attribute.shortName, attribute.variation Point.shortLabel atp.Status=draft vh.latestBindingTime=blueprintDerivationTime
        self.attributes: List[Field] = []

        # This represents the collection of commands or function calls (with optional data arguments) defined in the context of an ApplicationInterface. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=command.shortName, command.variation Point.shortLabel atp.Status=draft vh.latestBindingTime=blueprintDerivationTime
        self.commands: List[ClientServerOperation] = []

        # This represents the collection of indication or events (with optional data argument) defined in the context of an ApplicationInterface. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=indication.shortName, indication.variation Point.shortLabel atp.Status=draft vh.latestBindingTime=blueprintDerivationTime
        self.indications: List[VariableDataPrototype] = []

    def getAttributes(self) -> List[Field]:
        """
        This represents the set of attributes defined in the context of an Abstract Platform ApplicationInterface. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=attribute.shortName, attribute.variation Point.shortLabel atp.Status=draft vh.latestBindingTime=blueprintDerivationTime
        """
        return self.attributes

    def setAttributes(self, value: List[Field]) -> "ApplicationInterface":
        """
        This represents the set of attributes defined in the context of an Abstract Platform ApplicationInterface. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=attribute.shortName, attribute.variation Point.shortLabel atp.Status=draft vh.latestBindingTime=blueprintDerivationTime
        """
        self.attributes = value
        return self

    def createAttribute(self, short_name: str) -> Field:
        """
        This represents the set of attributes defined in the context of an Abstract Platform ApplicationInterface. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=attribute.shortName, attribute.variation Point.shortLabel atp.Status=draft vh.latestBindingTime=blueprintDerivationTime

        Args:
            short_name: The short name of the Field

        Returns:
            The created (or existing) Field
        """
        for item in self.attributes:
            if item.getShortName() == short_name:
                return item
        item = Field(self, short_name)
        self.attributes.append(item)
        return item

    def getCommands(self) -> List[ClientServerOperation]:
        """
        This represents the collection of commands or function calls (with optional data arguments) defined in the context of an ApplicationInterface. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=command.shortName, command.variation Point.shortLabel atp.Status=draft vh.latestBindingTime=blueprintDerivationTime
        """
        return self.commands

    def setCommands(self, value: List[ClientServerOperation]) -> "ApplicationInterface":
        """
        This represents the collection of commands or function calls (with optional data arguments) defined in the context of an ApplicationInterface. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=command.shortName, command.variation Point.shortLabel atp.Status=draft vh.latestBindingTime=blueprintDerivationTime
        """
        self.commands = value
        return self

    def createCommand(self, short_name: str) -> ClientServerOperation:
        """
        This represents the collection of commands or function calls (with optional data arguments) defined in the context of an ApplicationInterface. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=command.shortName, command.variation Point.shortLabel atp.Status=draft vh.latestBindingTime=blueprintDerivationTime

        Args:
            short_name: The short name of the ClientServerOperation

        Returns:
            The created (or existing) ClientServerOperation
        """
        for item in self.commands:
            if item.getShortName() == short_name:
                return item
        item = ClientServerOperation(self, short_name)
        self.commands.append(item)
        return item

    def getIndications(self) -> List[VariableDataPrototype]:
        """
        This represents the collection of indication or events (with optional data argument) defined in the context of an ApplicationInterface. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=indication.shortName, indication.variation Point.shortLabel atp.Status=draft vh.latestBindingTime=blueprintDerivationTime
        """
        return self.indications

    def setIndications(self, value: List[VariableDataPrototype]) -> "ApplicationInterface":
        """
        This represents the collection of indication or events (with optional data argument) defined in the context of an ApplicationInterface. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=indication.shortName, indication.variation Point.shortLabel atp.Status=draft vh.latestBindingTime=blueprintDerivationTime
        """
        self.indications = value
        return self

    def createIndication(self, short_name: str) -> VariableDataPrototype:
        """
        This represents the collection of indication or events (with optional data argument) defined in the context of an ApplicationInterface. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=indication.shortName, indication.variation Point.shortLabel atp.Status=draft vh.latestBindingTime=blueprintDerivationTime

        Args:
            short_name: The short name of the VariableDataPrototype

        Returns:
            The created (or existing) VariableDataPrototype
        """
        for item in self.indications:
            if item.getShortName() == short_name:
                return item
        item = VariableDataPrototype(self, short_name)
        self.indications.append(item)
        return item
