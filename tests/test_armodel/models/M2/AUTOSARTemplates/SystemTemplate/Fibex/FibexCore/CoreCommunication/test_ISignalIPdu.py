import inspect

from armodel import AUTOSAR
from armodel.models.M2.AUTOSARTemplates.GenericStructure.GeneralTemplateClasses.PrimitiveTypes import Integer
from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import (
    IPdu,
    IPduTiming,
    ISignalIPdu,
    ISignalToIPduMapping,
)

CLASS_NOTE = "Represents the IPdus handled by Com. The ISignalIPdu assembled and disassembled in AUTOSAR COM consists of one or more signals. In case no multiplexing is performed this IPdu is routed to/from the Interface Layer. A maximum of one dynamic length signal per IPdu is allowed. Tags: atp.recommendedPackage=Pdus"
NOTES = {
    "iPduTimingSpecification": "Timing specification for Com IPdus (Transmission Modes). This information is mandatory for the sender in a System Extract. This information may be omitted on receivers in a System Extract. atpVariation: The timing of a Pdu can vary. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=iPduTimingSpecification, iPduTiming Specification.variationPoint.shortLabel vh.latestBindingTime=postBuild",
    "iSignalToPduMapping": "Definition of SignalToIPduMappings included in the Signal IPdu. atpVariation: The content of a PDU can be variable. Stereotypes: atpSplitable; atpVariation Tags: atp.Splitkey=iSignalToPduMapping.shortName, iSignalTo PduMapping.variationPoint.shortLabel vh.latestBindingTime=postBuild",
    "unusedBitPattern": "AUTOSAR COM and AUTOSAR IPDUM are filling not used areas of an IPDU with this bit-pattern. This attribute is mandatory to avoid undefined behavior. This byte-pattern will be repeated throughout the IPdu.",
}


class TestISignalIPdu:
    """Test cases for ISignalIPdu (Table 6.19, p.342)."""

    def test_inheritance(self):
        assert issubclass(ISignalIPdu, IPdu)

    def test_initialization_defaults(self):
        ipdu = ISignalIPdu(AUTOSAR.getInstance(), "ISignalIPdu1")
        assert ipdu.getShortName() == "ISignalIPdu1"
        assert ipdu.getIPduTimingSpecification() is None
        assert ipdu.getISignalToPduMappings() == []
        assert ipdu.getUnusedBitPattern() is None

    def test_get_set_ipdu_timing_specification(self):
        ipdu = ISignalIPdu(AUTOSAR.getInstance(), "ISignalIPdu1")

        timing = IPduTiming()
        assert ipdu.setIPduTimingSpecification(timing) is ipdu
        assert ipdu.getIPduTimingSpecification() is timing
        ipdu.setIPduTimingSpecification(None)
        assert ipdu.getIPduTimingSpecification() is timing

    def test_create_isignal_to_pdu_mapping(self):
        ipdu = ISignalIPdu(AUTOSAR.getInstance(), "ISignalIPdu1")

        mapping = ipdu.createISignalToPduMapping("mapping1")
        assert isinstance(mapping, ISignalToIPduMapping)
        assert ipdu.getISignalToPduMappings() == [mapping]
        assert ipdu.createISignalToPduMapping("mapping1") is mapping

    def test_get_set_unused_bit_pattern(self):
        ipdu = ISignalIPdu(AUTOSAR.getInstance(), "ISignalIPdu1")

        pattern = Integer().setValue("255")
        assert ipdu.setUnusedBitPattern(pattern) is ipdu
        assert ipdu.getUnusedBitPattern() is pattern
        assert ipdu.getUnusedBitPattern().getValue() == 255
        ipdu.setUnusedBitPattern(None)
        assert ipdu.getUnusedBitPattern() is pattern

    def test_class_docstring_note(self):
        assert inspect.cleandoc(ISignalIPdu.__doc__) == CLASS_NOTE

    def test_accessor_docstrings_verbatim(self):
        ipdu = ISignalIPdu(AUTOSAR.getInstance(), "ISignalIPdu1")
        pairs = (
            ("getIPduTimingSpecification", "setIPduTimingSpecification", "iPduTimingSpecification"),
            ("getISignalToPduMappings", "createISignalToPduMapping", "iSignalToPduMapping"),
            ("getUnusedBitPattern", "setUnusedBitPattern", "unusedBitPattern"),
        )
        for getter_name, mutator_name, key in pairs:
            getter = getattr(ipdu, getter_name)
            mutator = getattr(ipdu, mutator_name)
            assert inspect.cleandoc(getter.__doc__) == NOTES[key], key
            assert inspect.cleandoc(mutator.__doc__).split("\n")[0] == NOTES[key], key

    def test_init_has_no_docstring(self):
        assert ISignalIPdu.__init__.__doc__ is None

    def test_set_get_pdu_replication(self):
        """Rule 0019 legacy combine member (R4.3.1 Table 6.21; R23-11 XSD PDU-REPLICATIONS, atp.Status="removed")."""
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import SignalIPduReplication

        ipdu = ISignalIPdu(AUTOSAR.getInstance(), "ISignalIPdu1")
        replication = SignalIPduReplication()
        assert ipdu.setPduReplication(replication) is ipdu
        assert ipdu.getPduReplication() is replication
        ipdu.setPduReplication(None)
        assert ipdu.getPduReplication() is replication

    def test_pdu_replication_docstrings_verbatim(self):
        note = (
            "Pdu Replication is a form of redundancy where the data content of one ISignalIPdu (source) is transmitted "
            "inside a set of replica ISignalIPdus. These ISignalIPdus (copies) have different Pdu IDs, identical "
            "PduCounters, identical data content and are transmitted with the same frequency. Stereotypes: atpVariation "
            "Tags: vh.latestBindingTime=preCompileTime"
        )
        assert inspect.cleandoc(ISignalIPdu.getPduReplication.__doc__) == note
        assert inspect.cleandoc(ISignalIPdu.setPduReplication.__doc__).split("\n")[0] == note

    def test_set_get_pdu_counter(self):
        """Rule 0019 legacy combine member (R4.3.1 Table 6.21; R23-11 XSD PDU-COUNTERS, atp.Status="removed")."""
        from armodel.models.M2.AUTOSARTemplates.SystemTemplate.Fibex.FibexCore.CoreCommunication import SignalIPduCounter

        ipdu = ISignalIPdu(AUTOSAR.getInstance(), "ISignalIPdu1")
        counter = SignalIPduCounter()
        assert ipdu.setPduCounter(counter) is ipdu
        assert ipdu.getPduCounter() is counter
        ipdu.setPduCounter(None)
        assert ipdu.getPduCounter() is counter

    def test_pdu_counter_docstrings_verbatim(self):
        note = "An included Pdu counter is used to ensure that a sequence of Pdus is maintained. " "Stereotypes: atpVariation Tags: vh.latestBindingTime=preCompileTime"
        assert inspect.cleandoc(ISignalIPdu.getPduCounter.__doc__) == note
        assert inspect.cleandoc(ISignalIPdu.setPduCounter.__doc__).split("\n")[0] == note
